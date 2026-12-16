#!/usr/bin/env python3
"""Integração do time BIM com o OpenConstructionERP (servidor local sob demanda).

Rodar com ~/.venvs/ocerp/bin/python (stdlib + openpyxl). Subcomandos:
  gerar    gera o pacote de fechamento (BOQ, cronograma, 5D...) em projetos/<id>/erp/
  sinapi   baixa/importa a base SINAPI (insumos + composições) de uma UF
  status   servidor no ar? SINAPI carregada (mês)?
  teste    auto-teste com o IFC e o CSV do piloto, em pasta temporária

Todos os documentos são RASCUNHO para revisão do responsável técnico.
"""
import argparse, csv, hashlib, io, json, os, re, shutil, signal, subprocess, sys
import tempfile, time, unicodedata, urllib.error, urllib.parse, urllib.request, uuid, zipfile
from datetime import datetime
from pathlib import Path

DATA = Path(os.environ.get("OCERP_DATA", Path.home() / ".openconstructionerp-bim"))
PORT = int(os.environ.get("OCERP_PORT", "8091"))
BASE = f"http://127.0.0.1:{PORT}"
API = BASE + "/api/v1"
BIN = Path(sys.executable).parent / "openconstructionerp"
SINAPI_DIR = DATA / "sinapi"
SINAPI_META = SINAPI_DIR / "sinapi.json"
PILOTO = Path(os.environ.get("OCERP_PILOTO", Path(__file__).resolve().parents[3] / "case/2026-01-residencia-toledo/arq"))
AVISO = "RASCUNHO para revisão do responsável técnico. Não é orçamento nem cronograma oficial."


# ---------------------------------------------------------------- HTTP
class ApiError(Exception):
    pass


def http(method, path, token=None, body=None, files=None, fields=None, query=None, raw=False, timeout=600):
    url = (path if path.startswith("http") else API + path)
    if query:
        url += "?" + urllib.parse.urlencode({k: v for k, v in query.items() if v is not None})
    headers, data = {}, None
    if token:
        headers["Authorization"] = "Bearer " + token
    if files or fields:
        b = "----erp" + uuid.uuid4().hex
        buf = io.BytesIO()
        for k, v in (fields or {}).items():
            buf.write(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
        for k, (fn, content) in (files or {}).items():
            buf.write(f'--{b}\r\nContent-Disposition: form-data; name="{k}"; filename="{fn}"\r\n'
                      f'Content-Type: application/octet-stream\r\n\r\n'.encode() + content + b"\r\n")
        buf.write(f"--{b}--\r\n".encode())
        data = buf.getvalue()
        headers["Content-Type"] = "multipart/form-data; boundary=" + b
    elif body is not None:
        data = json.dumps(body).encode()
        headers["Content-Type"] = "application/json"
    elif method == "POST":
        data = b""
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            out = r.read()
    except urllib.error.HTTPError as e:
        raise ApiError(f"{method} {path} -> HTTP {e.code}: {e.read()[:300].decode(errors='replace')}")
    except Exception as e:
        raise ApiError(f"{method} {path} -> {type(e).__name__}: {e}")
    if raw:
        return out
    return json.loads(out) if out else {}


def load_env():
    f = DATA / "credenciais.env"
    if not f.exists():
        raise ApiError(f"credenciais ausentes: {f} (veja README, primeira configuração)")
    env = {}
    for ln in f.read_text().splitlines():
        if "=" in ln and not ln.startswith("#"):
            k, v = ln.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def login():
    e = load_env()
    return http("POST", "/users/auth/login/", body={"email": e["OCERP_EMAIL"], "password": e["OCERP_PASSWORD"]})["access_token"]


# ---------------------------------------------------------------- servidor
def server_up():
    try:
        with urllib.request.urlopen(BASE + "/api/health", timeout=3) as r:
            return json.load(r).get("status") == "healthy"
    except Exception:
        return False


def start_server():
    """Sobe o servidor se preciso. Devolve o Popen se foi este processo quem subiu, senão None."""
    if server_up():
        return None
    DATA.mkdir(parents=True, exist_ok=True)
    log = open(DATA / "serve.log", "ab")
    p = subprocess.Popen([str(BIN), "serve", "--embedded-pg", "--port", str(PORT), "--data-dir", str(DATA),
                          "--no-demo", "--quiet"], stdout=log, stderr=log, start_new_session=True)
    for _ in range(90):
        if server_up():
            return p
        if p.poll() is not None:
            raise ApiError(f"servidor encerrou ao subir (veja {DATA/'serve.log'})")
        time.sleep(2)
    stop_server(p)
    raise ApiError("servidor não ficou saudável em 180 s")


def stop_server(p):
    if p is None:
        return
    try:
        os.killpg(p.pid, signal.SIGTERM)
        p.wait(timeout=60)
    except Exception:
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except Exception:
            pass


# ---------------------------------------------------------------- SINAPI
STOP = set("de da do das dos com em para por sobre tipo ate nao sem uma uns umas the e ou a o as os ao na no nas nos "
           "cm mm m2 m3 un fora parede piso externo interno clara claro".split())


def norm_tokens(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    out = set()
    for t in re.findall(r"[a-z]{3,}", s):
        if t in STOP:
            continue
        out.add(t[:-1] if t.endswith("s") and len(t) > 4 else t)
    return out


def sinapi_meta():
    return json.loads(SINAPI_META.read_text()) if SINAPI_META.exists() else None


def sinapi_prep(xlsx, uf, out_xlsx):
    """Lê SINAPI_Referência (ISD insumos + CSD composições, sem desoneração) da UF e escreve xlsx limpo."""
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, read_only=True)
    rows, mes = [], None
    hdr = None
    for r in wb["ISD"].iter_rows(values_only=True):
        if r[0] == "Mês de Referência:":
            mes = str(r[1])
        if r[0] == "Classificação":
            hdr = list(r)
            ci = hdr.index(uf)
            continue
        if hdr and isinstance(r[1], (int, float)) and isinstance(r[ci], (int, float)) and r[ci] > 0:
            rows.append((f"I{int(r[1])}", str(r[2]).strip(), str(r[3]).strip(), float(r[ci]), "Insumo - " + str(r[0])))
    ci = None
    for r in wb["CSD"].iter_rows(values_only=True):
        if r[0] is None and "AC" in r and uf in r:
            ci = list(r).index(uf)
            continue
        if ci is None or not r[0] or r[0] == "Grupo" or not r[1]:
            continue
        m = re.search(r"MATCH\((\d+)", str(r[1])) or re.match(r"(\d+)$", str(r[1]))
        if m and isinstance(r[ci], (int, float)) and r[ci] > 0:
            rows.append((f"C{m.group(1)}", str(r[2]).strip(), str(r[3]).strip(), float(r[ci]), "Composição - " + str(r[0])))
    if not rows:
        raise ApiError(f"nenhum preço para a UF {uf} no arquivo")
    o = openpyxl.Workbook()
    w = o.active
    w.append(["Code", "Description", "Unit", "Rate", "Classification"])
    for x in rows:
        w.append(list(x))
    o.save(out_xlsx)
    return mes, rows


def sinapi_download(dest, ano_mes=None):
    """Baixa o zip mensal (xlsx) do site da Caixa; sem mês, tenta do mês atual para trás."""
    ck = urllib.request.HTTPCookieProcessor()
    op = urllib.request.build_opener(ck)
    ua = {"User-Agent": "Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
    try:  # a Caixa exige o cookie "security" antes de servir os arquivos
        op.open(urllib.request.Request("https://www.caixa.gov.br/poder-publico/modernizacao-gestao/sinapi/Paginas/default.aspx", headers=ua), timeout=60).read(1)
    except Exception:
        pass
    d = datetime.now()
    cands = [ano_mes] if ano_mes else []
    if not ano_mes:
        y, m = d.year, d.month
        for _ in range(8):
            cands.append(f"{y}-{m:02d}")
            m -= 1
            if m == 0:
                y, m = y - 1, 12
    for c in cands:
        url = f"https://www.caixa.gov.br/Downloads/sinapi-relatorios-mensais/SINAPI-{c}-formato-xlsx.zip"
        try:
            with op.open(urllib.request.Request(url, headers=ua), timeout=600) as r:
                if "zip" not in r.headers.get("Content-Type", ""):
                    continue
                z = dest / f"SINAPI-{c}-formato-xlsx.zip"
                z.write_bytes(r.read())
        except Exception:
            continue
        with zipfile.ZipFile(z) as zf:  # nomes com acento vêm quebrados: casa por "Refer"
            for i in zf.infolist():
                if "Refer" in i.filename and i.filename.endswith(".xlsx"):
                    x = dest / f"SINAPI_Referencia_{c.replace('-', '_')}.xlsx"
                    x.write_bytes(zf.read(i))
                    return c, x
    raise ApiError("não consegui baixar o SINAPI do site da Caixa (sem arquivo nos últimos 8 meses)")


def cmd_sinapi(a):
    SINAPI_DIR.mkdir(parents=True, exist_ok=True)
    if a.xlsx:
        c, x = None, Path(a.xlsx)
    else:
        c, x = sinapi_download(SINAPI_DIR, a.mes)
    mes, rows = sinapi_prep(x, a.uf, SINAPI_DIR / f"{a.uf}.xlsx")
    ref = f"{mes[3:]}-{mes[:2]}"  # 11/2026 -> 2026-11
    nome = f"SINAPI-{a.uf}-{ref}-SD"
    p = start_server()
    try:
        t = login()
        cats = http("GET", "/costs/catalogs/", t)
        for c in (cats if isinstance(cats, list) else cats.get("items", [])):
            if c.get("name") == nome:  # reimportar o mesmo mês substitui o catálogo
                http("DELETE", f"/costs/catalogs/{c['id']}", t)
        res = http("POST", "/costs/import/file/", t, files={"file": (f"{a.uf}.xlsx", (SINAPI_DIR / f"{a.uf}.xlsx").read_bytes())},
                   fields={"catalog_name": nome, "catalog_currency": "BRL"})
        meta = {"uf": a.uf, "mes_referencia": mes, "regime": "sem desoneração (não desonerado)", "catalogo": nome,
                "catalog_id": res.get("catalog_id"), "itens": res.get("imported"), "arquivo": x.name,
                "importado_em": datetime.now().isoformat(timespec="seconds")}
        SINAPI_META.write_text(json.dumps(meta, ensure_ascii=False, indent=1))
        (SINAPI_DIR / f"{a.uf}.json").write_text(json.dumps(
            [{"c": r[0], "d": r[1], "u": r[2], "p": r[3]} for r in rows], ensure_ascii=False))
        print(json.dumps(meta, ensure_ascii=False))
    finally:
        stop_server(p)


def sinapi_match(desc, unit, cat):
    """Casamento lexical conservador: todas as palavras da consulta na descrição SINAPI, que não pode ter
    mais que o dobro de palavras; mesma unidade. Preferível preencher codigo_sinapi no CSV."""
    q = norm_tokens(desc)
    if len(q) < 2:
        return None, 0
    best = None
    for it in cat:
        if it["u"].lower() != unit.lower():
            continue
        if len(q & it["t"]) < len(q) or len(q) / len(it["t"]) < 0.5:  # cobre toda a consulta e é específico
            continue
        key = (it["c"][0] == "C", -len(it["t"]))  # prefere composição e descrição mais enxuta
        if best is None or key > best[0]:
            best = (key, it)
    return (best[1], 1.0) if best else (None, 0)


def load_cat():
    meta = sinapi_meta()
    if not meta:
        return None, None
    f = SINAPI_DIR / f"{meta['uf']}.json"
    if not f.exists():
        return meta, None
    cat = json.loads(f.read_text())
    for it in cat:
        it["t"] = norm_tokens(it["d"])
    return meta, cat


# ---------------------------------------------------------------- gerar
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


def read_csv(path):
    txt = Path(path).read_text(encoding="utf-8-sig")
    dl = ";" if txt.split("\n", 1)[0].count(";") >= txt.split("\n", 1)[0].count(",") else ","
    return list(csv.DictReader(io.StringIO(txt), delimiter=dl))


def to_float(s):
    try:
        return float(str(s).replace(",", ".")) if str(s).strip() else 0.0
    except ValueError:
        return 0.0


def build_boq_xlsx(rows, meta, cat, out_xlsx, relat_csv):
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.append(["Pos", "Description", "Unit", "Quantity", "Unit Rate", "Classification"])
    rel = [["pos", "codigo_15965", "descricao", "unidade", "quantidade", "sinapi", "sinapi_descricao", "preco_unit", "origem"]]
    n_pr = 0
    for i, r in enumerate(rows, 1):
        desc = (r.get("descricao") or "").strip()
        un = (r.get("unidade") or "").strip()
        qt = to_float(r.get("quantidade"))
        cod = (r.get("codigo_sinapi") or "").strip()
        it, orig = None, "sem preço"
        if cat:
            if cod:
                it = next((x for x in cat if x["c"] in (cod, "C" + cod, "I" + cod)), None)
                orig = "codigo_sinapi do CSV" if it else "codigo_sinapi do CSV não encontrado na UF"
            elif not re.match(r"^\d+\s", desc) and "fora do or" not in desc.lower():
                it, _ = sinapi_match(desc, un, cat)
                orig = "casamento automático (conferir)" if it else "sem preço"
        rate = it["p"] if it else 0
        n_pr += bool(it)
        tag = f" [SINAPI {it['c'][1:]} {meta['mes_referencia']} - {orig}]" if it else " [sem preço]"
        ws.append([f"{i:03d}", desc + tag, un, qt, rate, (r.get("codigo_15965") or "").strip()])
        rel.append([f"{i:03d}", (r.get("codigo_15965") or "").strip(), desc, un, qt, it["c"] if it else "",
                    it["d"] if it else "", rate, orig])
    wb.save(out_xlsx)
    with open(relat_csv, "w", newline="", encoding="utf-8") as f:
        csv.writer(f, delimiter=";").writerows(rel)
    return n_pr


def cmd_gerar(a):
    out = Path(a.saida)
    out.mkdir(parents=True, exist_ok=True)
    ifc, qcsv = Path(a.ifc), Path(a.quantitativos)
    man = {"projeto": a.projeto, "gerado_em": datetime.now().isoformat(timespec="seconds"), "aviso": AVISO,
           "entradas": {"ifc": {"arquivo": ifc.name, "sha256_16": sha(ifc)},
                        "quantitativos": {"arquivo": qcsv.name, "sha256_16": sha(qcsv)}},
           "documentos": {}, "boq": {}}
    docs = man["documentos"]

    def reg(nome, fn, *args):
        try:
            res = fn(*args)
            docs[nome] = {"status": "ok", "bytes": (out / nome).stat().st_size}
            return res
        except Exception as e:
            docs[nome] = {"status": "falha", "motivo": str(e)[:300]}
            return None

    def save(nome, data):
        if not data:
            raise ApiError("resposta vazia")
        (out / nome).write_bytes(data)

    srv = None
    try:
        srv = start_server()
        t = login()
        man["erp_versao"] = json.load(urllib.request.urlopen(BASE + "/api/health", timeout=5)).get("version")
        meta, cat = load_cat()
        man["sinapi"] = meta if (meta and cat) else {"status": "não carregada: documentos saem 'sem preço'"}
        # projeto ERP
        pj = http("GET", "/projects/", t)
        pj = pj if isinstance(pj, list) else pj.get("items", [])
        proj = next((p for p in pj if p.get("name") == a.projeto), None)
        if not proj:
            proj = http("POST", "/projects/", t, body={"name": a.projeto, "country_code": "BR", "currency": "BRL",
                        "locale": "pt-BR", "unit_system": "metric", "region": "BR-PR",
                        "description": "Pacote ERP do time BIM - " + AVISO})
        pid = proj["id"]
        man["projeto_erp_id"] = pid
        # IFC
        mid = None
        try:
            r = http("POST", "/bim-hub/upload-cad/", t, files={"file": (ifc.name, ifc.read_bytes())},
                     query={"project_id": pid, "name": f"{a.projeto} {ifc.stem}"[:120], "discipline": "architecture"})
            mid = r.get("model_id") or r.get("id") or (r.get("model") or {}).get("id")
            for _ in range(120):
                st = http("GET", f"/bim-hub/models/{mid}", t)
                if st.get("status") in ("ready", "failed", "error"):
                    break
                time.sleep(3)
            man["modelo_ifc"] = {"id": mid, "status": st.get("status"), "elementos": st.get("element_count")}
        except Exception as e:
            docs["qto-modelo.xlsx"] = {"status": "falha", "motivo": "upload IFC: " + str(e)[:250]}
        if mid and "qto-modelo.xlsx" not in docs:
            reg("qto-modelo.xlsx", lambda: save("qto-modelo.xlsx", http("POST", f"/bim-hub/models/{mid}/export/boq.xlsx", t, raw=True)))
        # BOQ
        rows = [r for r in read_csv(qcsv) if (r.get("descricao") or "").strip() and to_float(r.get("quantidade")) > 0]
        tmp = Path(tempfile.mkdtemp(prefix="erp-"))
        n_pr = build_boq_xlsx(rows, meta or {"mes_referencia": "-"}, cat, tmp / "boq-in.xlsx", out / "casamento-sinapi.csv")
        man["boq"] = {"itens": len(rows), "com_preco": n_pr, "sem_preco": len(rows) - n_pr}
        docs["casamento-sinapi.csv"] = {"status": "ok", "bytes": (out / "casamento-sinapi.csv").stat().st_size}
        boq = http("POST", "/boq/boqs/", t, body={"project_id": pid, "name": f"{a.projeto} BOQ {datetime.now():%Y-%m-%d %H:%M}",
                   "description": AVISO})
        bid = boq["id"]
        imp = http("POST", f"/boq/boqs/{bid}/import/excel/", t, files={"file": ("boq.xlsx", (tmp / "boq-in.xlsx").read_bytes())})
        man["boq"]["importacao"] = {k: imp.get(k) for k in ("created", "updated", "skipped") if k in imp}
        for nome, ep in (("boq.xlsx", "excel"), ("boq.pdf", "pdf"), ("boq.csv", "csv")):
            reg(nome, lambda n=nome, e=ep: save(n, http("GET", f"/boq/boqs/{bid}/export/{e}/", t, raw=True)))
        # cronograma
        sid = None
        try:
            sc = http("POST", "/schedule/schedules/", t, body={"project_id": pid, "name": f"{a.projeto} cronograma (rascunho)",
                      "start_date": datetime.now().strftime("%Y-%m-%d")})
            sid = sc["id"]
            g = http("POST", f"/schedule/schedules/{sid}/generate-from-boq/", t,
                     body={"boq_id": bid, "total_project_days": a.dias, "replace": True})
            man["cronograma"] = {"id": sid, "atividades": len(g) if isinstance(g, list) else (g.get("activities_created") or g.get("created"))}
        except Exception as e:
            for n in ("cronograma-gantt.pdf", "cronograma.xml", "cronograma.csv"):
                docs[n] = {"status": "falha", "motivo": "gerar cronograma: " + str(e)[:250]}
        if sid and "cronograma-gantt.pdf" not in docs:
            reg("cronograma-gantt.pdf", lambda: save("cronograma-gantt.pdf", http("GET", f"/schedule/schedules/{sid}/gantt.pdf", t, raw=True)))
            reg("cronograma.xml", lambda: save("cronograma.xml", http("GET", "/schedule/schedule/export/msp-xml/", t, query={"schedule_id": sid}, raw=True)))
            reg("cronograma.csv", lambda: save("cronograma.csv", http("GET", "/schedule/schedule/export/csv/", t, query={"schedule_id": sid}, raw=True)))
        # 5D
        if n_pr and sid:
            def cinco_d():
                http("POST", f"/costmodel/projects/{pid}/5d/generate-budget/", t, body={})
                http("POST", f"/costmodel/projects/{pid}/5d/generate-cash-flow/", t, body={})
                sc_ = http("GET", f"/costmodel/projects/{pid}/5d/s-curve/", t)
                (out / "5d-curva-s.json").write_text(json.dumps(sc_, ensure_ascii=False, indent=1))
            reg("5d-curva-s.json", cinco_d)
            reg("5d-fluxo-caixa.xlsx", lambda: save("5d-fluxo-caixa.xlsx", http("GET", f"/costmodel/projects/{pid}/5d/cashflow-forecast/export/", t, query={"format": "xlsx"}, raw=True)))
        else:
            for n in ("5d-curva-s.json", "5d-fluxo-caixa.xlsx"):
                docs[n] = {"status": "pulado", "motivo": "sem preços SINAPI casados" if not n_pr else "sem cronograma"}
        # validação
        def valid():
            r = http("POST", "/validation/run/", t, body={"project_id": pid, "boq_id": bid})
            rid = r.get("report_id") or r.get("id")
            save("relatorio-validacao.xlsx", http("GET", f"/validation/reports/{rid}/export.xlsx", t, raw=True))
        reg("relatorio-validacao.xlsx", valid)
        shutil.rmtree(tmp, ignore_errors=True)
    except Exception as e:
        man["erro_fatal"] = str(e)[:400]
    finally:
        stop_server(srv)
        man["servidor"] = "derrubado ao final" if srv else "já estava no ar (mantido)"
        (out / "manifesto.json").write_text(json.dumps(man, ensure_ascii=False, indent=1))
    ok = [n for n, d in docs.items() if d["status"] == "ok"]
    ko = {n: d.get("motivo") for n, d in docs.items() if d["status"] != "ok"}
    print(f"ok ({len(ok)}): {', '.join(ok)}")
    for n, m in ko.items():
        print(f"NÃO gerado: {n}: {m}")
    if man.get("erro_fatal"):
        print("ERRO:", man["erro_fatal"])
    return 0 if ok and not man.get("erro_fatal") else 1


# ---------------------------------------------------------------- status / teste
def cmd_status(a):
    up = server_up()
    m = sinapi_meta()
    print(f"servidor: {'no ar' if up else 'desligado'} ({BASE})")
    print(f"SINAPI: {m['catalogo'] + ', mês ' + m['mes_referencia'] + ', ' + str(m['itens']) + ' itens' if m else 'não carregada'}")
    print(f"credenciais: {'ok' if (DATA / 'credenciais.env').exists() else 'ausentes'}")
    return 0


def cmd_teste(a):
    d = Path(tempfile.mkdtemp(prefix="erp-teste-"))
    ifc = next(PILOTO.glob("modelo/*R09.ifc"), None)
    q = PILOTO / "quantitativos.csv"
    if not ifc or not q.exists():
        print("piloto não encontrado:", PILOTO)
        return 2
    # o piloto não tem codigo_sinapi: injeta alguns códigos (cópia temporária) para exercitar cronograma e 5D
    _, cat = load_cat()
    rows = read_csv(q)
    if cat:
        alv = next((x for x in cat if x["c"][0] == "C" and x["u"] == "M2" and x["d"].startswith("ALVENARIA DE VEDAÇÃO DE BLOCOS CERÂMICOS")), None)
        pis = next((x for x in cat if x["c"][0] == "C" and x["u"] == "M2" and x["d"].startswith("CONTRAPISO")), None)
        for r in rows:
            if alv and "Alvenaria bloco" in r["descricao"]:
                r["codigo_sinapi"] = alv["c"][1:]
            elif pis and r["descricao"].startswith("Piso - Contrapiso"):
                r["codigo_sinapi"] = pis["c"][1:]
    q = d / "quantitativos-teste.csv"
    with open(q, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) + (["codigo_sinapi"] if "codigo_sinapi" not in rows[0] else []), delimiter=";")
        w.writeheader()
        w.writerows(rows)
    ns = argparse.Namespace(projeto="teste-erp-auto", ifc=str(ifc), quantitativos=str(q), saida=str(d / "erp"), dias=180)
    cmd_gerar(ns)
    man = json.loads((d / "erp" / "manifesto.json").read_text())
    falta = []
    for n, dd in man["documentos"].items():
        if dd["status"] == "ok":
            f = d / "erp" / n
            if not f.exists() or f.stat().st_size == 0:
                falta.append(n + " (vazio/ausente)")
    obrig = ["boq.xlsx", "boq.csv", "casamento-sinapi.csv"]
    falta += [n for n in obrig if man["documentos"].get(n, {}).get("status") != "ok"]
    if not (d / "erp" / "manifesto.json").stat().st_size:
        falta.append("manifesto.json")
    print("saída:", d / "erp")
    print("TESTE", "FALHOU: " + ", ".join(falta) if falta else "OK (documentos obrigatórios presentes e não vazios)")
    return 1 if falta else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("gerar")
    g.add_argument("--projeto", required=True)
    g.add_argument("--ifc", required=True)
    g.add_argument("--quantitativos", required=True)
    g.add_argument("--saida", required=True)
    g.add_argument("--dias", type=int, default=180, help="prazo total do cronograma (dias)")
    s = sp.add_parser("sinapi")
    s.add_argument("--uf", default="PR")
    s.add_argument("--mes", help="AAAA-MM (padrão: mais recente disponível)")
    s.add_argument("--xlsx", help="usar arquivo SINAPI_Referência local em vez de baixar")
    sp.add_parser("status")
    sp.add_parser("teste")
    a = ap.parse_args()
    sys.exit({"gerar": cmd_gerar, "sinapi": cmd_sinapi, "status": cmd_status, "teste": cmd_teste}[a.cmd](a) or 0)


if __name__ == "__main__":
    main()
