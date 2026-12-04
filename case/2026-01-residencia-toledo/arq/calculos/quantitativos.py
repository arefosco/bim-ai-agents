"""Gera quantitativos.csv a partir do IFC exportado do modelo (nunca digitado).

Uso: python3 -I quantitativos.py ../modelo/2026-01-residencia-toledo_arq_P3A_R03.ifc ../quantitativos.csv
Quantidades: Qto_*BaseQuantities do IFC (NetSideArea de paredes, NetArea/GrossArea de pisos e coberturas,
NetFloorArea de ambientes, Length de vigas); portas, janelas, pilares e equipamentos por contagem.
Mobiliario (3E 56 04) fora do orçamento (BEP 7), listado só por contagem.
"""
import re, sys, csv, collections

ifc, out = sys.argv[1], sys.argv[2]
OVR = dict(a.split("=") for a in sys.argv[3:])  # ex.: "06 Garagem=36.96" (room sem Qto no IFC; valor do schedule Quadro de áreas)
t = open(ifc, encoding="utf8", errors="ignore").read()
ent = {int(m.group(1)): (m.group(2), m.group(3))
       for m in re.finditer(r"#(\d+)=\s*(IFC\w+)\((.*?)\);\s*$", t, re.M | re.S)}
refs = lambda s: [int(x) for x in re.findall(r"#(\d+)", s)]

def dec(s):  # \X2\00E9\X0\ -> é
    return re.sub(r"\\X2\\([0-9A-F]{4})\\X0\\", lambda m: chr(int(m.group(1), 16)), s)

qty = collections.defaultdict(dict)   # elemento -> {nome: valor}
code = {}                             # elemento ou tipo -> código de classificação
typ = {}                              # elemento -> tipo
for c, a in ent.values():
    r = refs(a)
    if c == "IFCRELDEFINESBYPROPERTIES" and r[-1] in ent and ent[r[-1]][0] == "IFCELEMENTQUANTITY":
        for q in refs(ent[r[-1]][1])[1:]:
            if ent[q][0].startswith("IFCQUANTITY"):
                m = re.match(r"'(\w+)',\$,\$,([-\d.eE+]+)", ent[q][1])
                for e in r[:-1]:
                    qty[e][m.group(1)] = float(m.group(2))
    if c == "IFCRELASSOCIATESCLASSIFICATION":
        ident = re.findall(r"'([^']*)'", ent[r[-1]][1])
        ident = [x for x in ident if re.match(r"[0-9][A-Z] ", x)]
        for e in r[:-1]:
            code[e] = ident[0] if ident else ""
    if c == "IFCRELDEFINESBYTYPE":
        for e in r[:-1]:
            typ[e] = r[-1]

CLS = {"IFCWALL": "wall", "IFCSLAB": "floor", "IFCROOF": "roof", "IFCDOOR": "door", "IFCWINDOW": "window",
       "IFCBEAM": "beam", "IFCCOLUMN": "column", "IFCSPACE": "room", "IFCFURNITURE": "furn",
       "IFCBUILDINGELEMENTPROXY": "proxy", "IFCSANITARYTERMINAL": "proxy", "IFCELECTRICAPPLIANCE": "proxy",
       "IFCUNITARYEQUIPMENT": "proxy", "IFCTANK": "proxy",
       "IFCWASTETERMINAL": "proxy", "IFCRAILING": "rail"}  # R09: ralos e guarda-corpo (o IFC nao traz Qto do guarda-corpo: comprimento do eixo por override)  # R08: familias da biblioteca saem com essas classes
grp = collections.OrderedDict()
for i, (c, a) in sorted(ent.items()):
    if c not in CLS:
        continue
    m = re.match(r"'[^']*',[^,]*,'([^']*)'", a)
    name = dec(m.group(1)) if m else ""
    if c == "IFCSPACE":
        name = dec(re.findall(r"'([^']*)'", a)[2])
    cd = code.get(i) or code.get(typ.get(i), "")
    k = (CLS[c], name, cd)
    g = grp.setdefault(k, {"n": 0, "ids": [], "q": collections.Counter()})
    g["n"] += 1
    g["ids"].append(i)
    for n, v in qty.get(i, {}).items():
        g["q"][n] += v

def footprint(i):  # área da planta do IFCSPACE (perfil do IFCEXTRUDEDAREASOLID, fórmula de Gauss), p/ room sem Qto (forro inclinado)
    def walk(j, cls):
        for r in refs(ent[j][1]):
            if r in ent and ent[r][0] == cls: return r
            if r in ent and ent[r][0] in ("IFCPRODUCTDEFINITIONSHAPE", "IFCSHAPEREPRESENTATION", "IFCEXTRUDEDAREASOLID", "IFCARBITRARYCLOSEDPROFILEDEF"):
                x = walk(r, cls)
                if x: return x
    pl = walk(i, "IFCPOLYLINE")
    if not pl: return 0.0
    pts = [tuple(float(v) for v in re.findall(r"[-\d.]+", ent[r][1])[:2]) for r in refs(ent[pl][1])]
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:]))) / 2e6

def pick(cl, q, n, name=""):
    if cl == "wall":
        return round(q["NetSideArea"], 2), "m2", f"área bruta {q['GrossSideArea']:.2f} m2; volume líquido {q['NetVolume']:.2f} m3"
    if cl in ("floor", "roof"):
        # pisos inclinados não trazem área no IFC: área = volume bruto / 0,100 m (todos os tipos de piso têm 100 mm)
        esp = int((re.search(r"(\d+)mm", name) or [0, 100])[1]) / 1000  # R08: espessura do nome do tipo (laje de 120 mm)
        a = q["GrossVolume"] / esp if cl == "floor" else (q.get("NetArea") or 0)
        return round(a, 2), "m2", (f"volume {q['GrossVolume']:.2f} m3; área = volume / {esp:.3f} m" if cl == "floor" else "área inclinada (NetArea do IFC)")
    if cl == "room":
        return round(q.get("NetFloorArea") or q.get("GrossFloorArea") or 0, 2), "m2", "room_area=finish"
    if cl == "beam":
        return round(n * q["GrossVolume"] / q["CrossSectionArea"], 2), "m", f"{n} un; comprimento = volume / seção"
    if cl == "rail":
        return n, "m", "comprimento do eixo no modelo (IFC sem Qto): informar por override NOME=valor"
    return n, "un", ""

rows = []
for (cl, name, cd), g in grp.items():
    if cl == "furn":
        continue
    v, u, obs = pick(cl, g["q"], g["n"], name)
    if cl == "room" and not v:
        v, obs = sum(footprint(i) for i in g["ids"]), "room_area=finish; área da planta do IFCSPACE (IFC sem NetFloorArea no room de forro inclinado)"
    if name in OVR:
        v = float(OVR[name])
        obs = ("eixo do guarda-corpo 100971: 1,625 + 0,550 m (path 7710,11330; 9335,11330; 9335,10780)" if cl == "rail"
               else "room_area=finish; valor do schedule 'Quadro de áreas' (IFC sem Qto do room)")
    rows.append([cd, name, u, f"{v:.2f}" if u != "un" else v, "arq", "modelo/arq.bimc",
                 f"{CLS[[k for k, x in CLS.items() if x == cl][0]] if False else cl} {len(g['ids'])} un", obs])
nf = sum(g["n"] for (cl, _, _), g in grp.items() if cl == "furn")
rows.append(["3E 56 04 00 00 00 00", "Mobiliario (layout LOD 200; fora do orçamento, BEP 7)", "un", nf, "arq",
             "modelo/arq.bimc", "furniture", "contagem apenas"])
with open(out, "w", encoding="utf8", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["codigo_15965", "descricao", "unidade", "quantidade", "disciplina", "origem_modelo",
                "elemento_ifc", "observacao"])
    w.writerows(rows)
print(len(rows), "linhas")
