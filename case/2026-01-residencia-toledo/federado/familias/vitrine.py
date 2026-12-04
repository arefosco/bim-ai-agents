#!/usr/bin/env python3
"""Monta cenas de conferencia (vitrines) com as familias e renderiza 3D (NE) e planta.
Uso: python3 vitrine.py [grupo ...]   -> previews/vitrine_<grupo>_3d.png e _plan.png"""
import subprocess, json, glob, os, sys
F = os.path.dirname(os.path.abspath(__file__))
PV = F + "/previews"
os.makedirs(PV, exist_ok=True)
CLI = os.environ.get("BIMCRAFT_CLI", "bimcraft-cli")  # no PATH, ou defina BIMCRAFT_CLI

def C(fam, typ, x, y, a=0, **p):
    d = {"family": fam, "type": typ, "at": [x, y], "angle": a}
    if p: d["params"] = p
    return "component " + json.dumps(d)

G = {
 "dormitorio": [
    C("Cama", "Cama - Casal 1400x1900x450", 1000, 1000),
    C("Cama", "Cama - Solteiro 900x1900x450", 2800, 1000),
    C("Criado-mudo", "Criado-mudo - 500x500x500", 1900, 250),
    C("Guarda-roupa", "Guarda-roupa - 1600x500x2200", 4300, 250),
    C("Guarda-roupa", "Guarda-roupa - 1500x500x2200", 6100, 250),
 ],
 "sala": [
    C("Sofa", "Sofa - 3 lugares 2100x900x850", 1300, 700),
    C("Sofa", "Sofa - 2 lugares 1500x850x850", 3500, 700),
    C("Poltrona", "Poltrona - 850x850x850", 5000, 700),
    C("Mesa de Centro", "Mesa de centro - 900x500x400", 1300, 2200),
    C("Rack TV", "Rack TV - 1800x400x550 com TV 55pol", 3500, 2200),
    C("Mesa de Jantar", "Mesa de jantar - 4 lugares 1200x800x750", 6000, 1800),
 ],
 "cozinha": [
    C("Bancada Pia", "Bancada - Pia com cuba 1800x600x900", 1000, 300),
    C("Armario Aereo", "Armario aereo - 1800x350x700", 1000, 175),
    C("Fogao", "Fogao - 4 bocas 550x600x900", 2800, 300),
    C("Geladeira", "Geladeira - 700x700x1800", 3700, 350),
    C("Bancada Pia", "Bancada - Pia com cuba 1200x550x900", 5000, 275),
 ],
 "banheiro": [
    C("Vaso Sanitario", "Vaso sanitario - Caixa acoplada 360x700x830", 500, 350),
    C("Lavatorio", "Lavatorio - Coluna 500x400x850", 1500, 200),
    C("Lavatorio", "Lavatorio - Gabinete 600x450x850", 2500, 225),
    C("Box Chuveiro", "Box - Chuveiro 900x900x2000", 3800, 450),
    C("Tanque", "Tanque - Coluna 600x550x900", 5200, 275),
    C("Maquina de Lavar", "Maquina de lavar - 600x700x1000", 6300, 350),
 ],
 "externos": [
    C("Carro Sedan", "Carro - Sedan 1800x4700x1450", 1500, 2500),
    C("Condensadora Split", "Condensadora split - 9000 a 12000 BTU 780x290x540", 4000, 300),
    C("Evaporadora Hi-Wall", "Evaporadora hi-wall - 9000 a 12000 BTU 840x200x290", 5500, 300),
    C("Reservatorio Polietileno", "Reservatorio - Polietileno 1000 L 1220x1220x1040", 7000, 800),
 ],
}
WALL = ['wall {"points": [[0,0],[14000,0]], "height": 3000}']
OPEN = [
 'door ' + json.dumps({"at":[1000,0],"family":"Single Door","type":"Porta - Madeira 800x2100"}),
 'door ' + json.dumps({"at":[2400,0],"family":"Single Door","type":"Porta - Madeira 900x2100"}),
 'door ' + json.dumps({"at":[3900,0],"family":"Porta Correr Aparente","type":"Porta - Correr aparente 800x2100"}),
 'door ' + json.dumps({"at":[5600,0],"family":"Porta Correr Aparente","type":"Porta - Correr aparente 900x2100"}),
 'window ' + json.dumps({"at":[7400,0],"family":"Sliding Window","type":"Janela - Correr 1525x2350"}),
 'window ' + json.dumps({"at":[9200,0],"family":"Sliding Window","type":"Janela - Correr 1250x1500"}),
 'window ' + json.dumps({"at":[10800,0],"family":"Janela Maxim-ar","type":"Janela - Maxim-ar 1000x600"}),
 'door ' + json.dumps({"at":[12000,0],"family":"Portao Pedestre","type":"Portao - Pedestre 1000x1800"}),
]
G["esquadrias"] = WALL + OPEN
G["portao"] = ['wall {"points": [[0,0],[7000,0]], "height": 3000}',
               'door ' + json.dumps({"at":[3500,0],"family":"Portao Enrolar","type":"Portao - Enrolar 5500x2400"})]

def run(g, az=45, el=30):
    cmds = []
    for f in sorted(glob.glob(F + "/*.bimf")):
        cmds += ["--cmd", "family " + json.dumps({"path": f})]
    for c in G[g]:
        cmds += ["--cmd", c]
    cmds += ["--cmd", "render " + json.dumps({"view": "{3D}", "azimuth": az, "elevation": el, "width": 1400, "height": 900, "path": f"{PV}/vitrine_{g}_3d.png"})]
    cmds += ["--cmd", "render " + json.dumps({"view": "Level 1", "width": 1400, "height": 900, "path": f"{PV}/vitrine_{g}_plan.png"})]
    r = subprocess.run([CLI, "run", "--script", F + "/materiais.script"] + cmds, capture_output=True, text=True)
    for l in (r.stdout + r.stderr).splitlines():
        if "line " in l[:8] or "rror" in l: print(g, l[:400])

if __name__ == "__main__":
    for g in (sys.argv[1:] or G):
        run(g)
    print("ok")
