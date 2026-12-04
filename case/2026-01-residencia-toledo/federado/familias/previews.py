#!/usr/bin/env python3
"""Gera previews/<Familia>_3d.png e _plan.png (1o tipo de cada familia, cena propria, vista NE) e a prancha-catalogo.
Uso: python3 previews.py [familia ...]   (sem argumento: todas + prancha)"""
import subprocess, json, glob, os, sys
from PIL import Image, ImageDraw
F = os.path.dirname(os.path.abspath(__file__))
PV = F + "/previews"
CLI = os.environ.get("BIMCRAFT_CLI", "bimcraft-cli")  # no PATH, ou defina BIMCRAFT_CLI
os.makedirs(PV, exist_ok=True)

def crop(path, plan):
    im = Image.open(path).convert("RGB")
    W, H = im.size
    px = im.load()
    x0, y0, x1, y1 = W, H, 0, 0
    for y in range(H):
        for x in range(W):
            r, g, b = px[x, y]
            if r > 240 and g > 240 and b > 240:
                continue
            if b > r + 25 and r < 190 and b > g and not plan:   # linhas/rotulos de nivel
                continue
            if plan and x < 220 and y > H * 0.88:     # rotulo LEVEL 1
                continue
            x0, y0, x1, y1 = min(x0, x), min(y0, y), max(x1, x), max(y1, y)
    if x1 <= x0:
        return
    m = 30
    im.crop((max(x0 - m, 0), max(y0 - m, 0), min(x1 + m, W), min(y1 + m, H))).save(path)

def scene(d):
    n = d["name"]
    t = next(iter(d["types"]))
    c = d["category"]
    if c in ("door", "window"):
        w = 7000 if "Enrolar" in n else 3000
        return ['wall ' + json.dumps({"points": [[-w / 2, 0], [w / 2, 0]], "height": 3000}),
                ("door " if c == "door" else "window ") + json.dumps({"at": [0, 0], "family": n, "type": t})]
    a = 0
    return ["component " + json.dumps({"family": n, "type": t, "at": [0, 0], "angle": a})]

def run(fams):
    ds = {}
    for f in sorted(glob.glob(F + "/*.bimf")):
        d = json.load(open(f)); ds[d["name"]] = d
    load = []
    for f in sorted(glob.glob(F + "/*.bimf")):
        load += ["--cmd", "family " + json.dumps({"path": f})]
    for n in fams:
        d = ds[n]; f = n.replace(" ", "")
        cmds = list(load)
        for l in scene(d):
            cmds += ["--cmd", l]
        el = 20 if d["category"] in ("door", "window") else 30
        cmds += ["--cmd", "render " + json.dumps({"view": "{3D}", "azimuth": 45, "elevation": el, "width": 1400, "height": 900, "path": f"{PV}/{f}_3d.png"})]
        cmds += ["--cmd", "render " + json.dumps({"view": "Level 1", "width": 1400, "height": 900, "path": f"{PV}/{f}_plan.png"})]
        r = subprocess.run([CLI, "run", "--script", F + "/materiais.script"] + cmds, capture_output=True, text=True)
        for l in (r.stdout + r.stderr).splitlines():
            if "line " in l[:8] or "rror" in l:
                print(n, l[:300])
        crop(f"{PV}/{f}_3d.png", False); crop(f"{PV}/{f}_plan.png", True)
        print("ok", n)
    return ds

def prancha(ds):
    names = sorted(ds)
    cols, cw, ch = 5, 520, 560
    rows = (len(names) + cols - 1) // cols
    S = Image.new("RGB", (cols * cw, rows * ch + 90), "white")
    dr = ImageDraw.Draw(S)
    dr.text((20, 20), "Biblioteca de familias do time - Residencia Toledo (BIMCraft 0.12.0) - vista NE, 1o tipo de cada familia; planta = simbolo NBR 6492", fill="black")
    for i, n in enumerate(names):
        f = n.replace(" ", "")
        ox, oy = (i % cols) * cw, 90 + (i // cols) * ch
        for k, (suf, box) in enumerate((("3d", (cw - 20, 330)), ("plan", (cw - 20, 170)))):
            p = f"{PV}/{f}_{suf}.png"
            if not os.path.exists(p):
                continue
            im = Image.open(p).convert("RGB"); im.thumbnail(box)
            S.paste(im, (ox + 10 + (box[0] - im.width) // 2, oy + 30 + (0 if k == 0 else 335) + (box[1] - im.height) // 2))
        t = next(iter(ds[n]["types"]))
        dr.text((ox + 12, oy + 8), f"{n} - {t}"[:78], fill="red")
        dr.rectangle((ox + 4, oy + 2, ox + cw - 4, oy + ch - 6), outline=(200, 200, 200))
    S.save(F + "/prancha-catalogo.png")

if __name__ == "__main__":
    ds = {}
    for f in sorted(glob.glob(F + "/*.bimf")):
        d = json.load(open(f)); ds[d["name"]] = d
    sel = [a for a in sys.argv[1:]] or sorted(ds)
    run(sel)
    prancha(ds)
