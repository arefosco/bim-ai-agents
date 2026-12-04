#!/usr/bin/env python3
"""Gera catalogo.md a partir dos .bimf."""
import json, glob, os
F = os.path.dirname(os.path.abspath(__file__))
ARQ = "pegada do tipo `Mobiliario - ...` do modelo arq P3A (substitui 1:1 o cubo)"
FONTE = {
 "Cama": f"Casal 1400x1900 e solteiro 800x1900: {ARQ}; solteiro 900 e alturas: padrao comercial BR de colchao",
 "Criado-mudo": f"500x500x500: {ARQ}; 450x400x500: padrao comercial",
 "Guarda-roupa": f"1500/1600x500x2200: {ARQ}; 1600x600x2400: pedido do GP (1,50-1,60 x 0,50-0,60)",
 "Sofa": f"3 lugares 1700x700x800: {ARQ}; 2 lugares e 3 lugares 2100: padrao comercial",
 "Poltrona": f"800x700x800: {ARQ}; 850x850x850: padrao comercial",
 "Mesa de Centro": f"600x600x400: {ARQ}; 900x500x400 padrao comercial",
 "Rack TV": f"800x500x600: {ARQ}; 1500/1800x400x550 e TV 43/55 pol: padrao comercial",
 "Mesa de Jantar": f"1200x800x750: {ARQ}; 1000x1000: padrao comercial (cadeiras 450x450 ficam sob/ao redor do tampo)",
 "Bancada Pia": f"1200x550x900: {ARQ}; 1500/1800x600x900 e cuba 560x360: padrao comercial",
 "Fogao": f"550x600x900: {ARQ}; 500 e 760: padrao comercial",
 "Geladeira": f"700x700x1800: {ARQ}; 600x700x1700: padrao comercial",
 "Armario Aereo": "pedido do GP (opcional); 350 de profundidade e base a 1450: padrao comercial BR",
 "Vaso Sanitario": "360x700x830: medida real de bacia com caixa acoplada (o tipo do arq, 600x700, inclui folga)",
 "Lavatorio": f"500x400x850: {ARQ}; gabinete 600x450x850: padrao comercial",
 "Box Chuveiro": f"800x800x2000: {ARQ}; 900x900 e 800x1200: padrao comercial",
 "Tanque": f"520x530x850: {ARQ}; 600x550x900 padrao comercial",
 "Maquina de Lavar": f"600x650x850: {ARQ}; 600x700x1000: padrao comercial",
 "Carro Sedan": f"1800x4700x1450: {ARQ}",
 "Condensadora Split": "dimensoes tipicas de mercado (9-12 mil BTU e 18 mil BTU); HVAC confirma o fabricante",
 "Evaporadora Hi-Wall": "dimensoes tipicas de mercado; base a 1900 mm; HVAC confirma o fabricante",
 "Reservatorio Polietileno": "1000 L: dimensoes tipicas de mercado (D topo 1220, D base ~1020, h 1040) - CONFERIR no catalogo do fabricante escolhido",
 "Janela Maxim-ar": "tipos e peitoris do modelo arq P3A (1000x600 sill 1500 etc.)",
 "Porta Correr Aparente": "800/900x2100: modelo arq P3A",
 "Portao Enrolar": "5500x2400: PG02 do modelo arq P3A; 3000x2400 padrao comercial",
 "Portao Pedestre": "1000x1800: PG01 do modelo arq P3A; 900x1800 padrao comercial",
 "Single Door": "nativa BIMCraft (batente, folha, macaneta, arco de giro), tipos do arq P3A",
 "Sliding Window": "nativa BIMCraft (caixilho, 2 folhas, vidro), tipos/peitoris do arq P3A (1525x2350 peitoril 550; 1250x1500 e 1400x1500 peitoril 900)",
}
out = ["# Catalogo da biblioteca de familias (BEP R03, secao 6.3)", "",
       "Gerado por `gerar_catalogo.py` a partir dos `.bimf`. Origem das familias: `gerar_familias.py` (novas) e `exportar_nativas.py` (nativas BIMCraft reaproveitadas). "
       "Prancha: `prancha-catalogo.png`; conferencia por grupo: `previews/vitrine_*`. Antes de carregar, rodar `materiais.script` (materiais exigidos pelas familias). "
       "Eixos: origem no centro da pegada, frente = +y (costas na parede = -y); esquadrias: x ao longo da parede, +y = exterior.", "",
       "Fonte das medidas: a biblioteca Revit do cliente (Google Drive, `RESIDENCIAL/...`) foi consultada pelos nomes de arquivo, que nao trazem medidas, e os `.csv` de type catalog "
       "encontrados sao so de conexoes hidraulicas (Tigre/Aquatherm), sem relacao com mobiliario; por isso as medidas vem do modelo arq P3A (pegadas dos cubos) e do padrao comercial brasileiro, como indicado por familia.", "",
       "| Familia | Categoria | Tipos (LxPxA ou LxA, mm) | Fonte da medida | 3E | operation / kind / IFC | Preview |", "|---|---|---|---|---|---|---|"]
for f in sorted(glob.glob(F + "/*.bimf")):
    d = json.load(open(f)); n = d["name"]
    pv = {p["name"]: p["value"] for p in d["parameters"]}
    ts = []
    for t, v in d["types"].items():
        w = v.get("Width", pv.get("Width")); dp = v.get("Depth", pv.get("Depth")); h = v.get("Height", pv.get("Height"))
        ts.append(f"{t} ({w}x{dp}x{h})" if dp else f"{t} ({w}x{h})")
    ex = [d[k] for k in ("operation", "kind") if k in d]
    if "ifc" in d: ex.append(d["ifc"]["class"] + "/" + d["ifc"].get("predefined", ""))
    pn = n.replace(" ", "")
    out.append(f"| {n} (`{pn}.bimf`) | {d['category']} | " + "<br>".join(ts) + f" | {FONTE.get(n,'')} | {pv['Classificacao 3E']} | {', '.join(ex)} | ![{n}](previews/{pn}_3d.png) |")
open(F + "/catalogo.md", "w").write("\n".join(out) + "\n")
