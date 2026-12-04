#!/usr/bin/env python3
"""Gera a biblioteca de familias .bimf do projeto (BIMCraft 0.12.0).

Uso: python3 gerar_familias.py            -> escreve os .bimf nesta pasta
Cada familia e um dict no formato `family {definition: ...}` do BIMCraft.
Convencoes: mm; origem no centro da area em planta, no piso; frente da peca = +y
(costas contra a parede = -y). Esquadrias: x ao longo da parede, y atravessa
(+ = exterior), z a partir do peitoril.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, D, H = "Width", "Depth", "Height"


# ---------- primitivas ----------
def R(x0, x1, y0, y1):
    return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]


def ext(pts, z0, z1, mat, plane="xy", vis=None, void=False, plan=False, fine=False):
    f = {"plane": plane, "profile": pts, "from": z0, "to": z1, "material": mat}
    return _fin(f, vis, void, plan, fine)


def box(x0, x1, y0, y1, z0, z1, mat, **k):
    return ext(R(x0, x1, y0, y1), z0, z1, mat, **k)


def multi(rects, z0, z1, mat, vis=None, plan=False, fine=False):
    """varias caixas em uma forma (loops separados)."""
    sk = []
    for r in rects:
        sk += _loop(r)
    f = {"plane": "xy", "sketch": sk, "from": z0, "to": z1, "material": mat}
    return _fin(f, vis, False, plan, fine)


def _loop(pts):
    return [{"start": pts[i], "end": pts[(i + 1) % len(pts)]} for i in range(len(pts))]


def cyl(cx, cy, r, z0, z1, mat, vis=None, void=False, plan=False, fine=False):
    f = {"plane": "xy", "circle": {"centre": [cx, cy], "radius": r},
         "from": z0, "to": z1, "material": mat}
    return _fin(f, vis, void, plan, fine)


def cyl_x(cy, cz, r, x0, x1, mat, vis=None, void=False, fine=False):
    """cilindro de eixo x (plano yz)."""
    f = {"plane": "yz", "circle": {"centre": [cy, cz], "radius": r},
         "from": x0, "to": x1, "material": mat}
    return _fin(f, vis, void, False, fine)


def cyl_y(cx, cz, r, y0, y1, mat, vis=None, void=False, fine=False):
    """cilindro de eixo y (plano xz)."""
    f = {"plane": "xz", "circle": {"centre": [cx, cz], "radius": r},
         "from": y0, "to": y1, "material": mat}
    return _fin(f, vis, void, False, fine)


def rings_y(cx, cz, radii, y0, y1, mat, fine=False):
    """aneis concentricos de eixo y (lacos aninhados)."""
    sk = [{"centre": [cx, cz], "radius": r} for r in radii]
    f = {"plane": "xz", "sketch": sk, "from": y0, "to": y1, "material": mat}
    return _fin(f, None, False, False, fine)


def blend(base, top, z0, z1, mat, vis=None, plan=False):
    f = {"plane": "xy", "sketch": base, "top": top, "from": z0, "to": z1, "material": mat}
    return _fin(f, vis, False, plan, False)


def revolve(pts, mat, vis=None, fine=False):
    """pts em (r, z) ao redor do eixo vertical; r >= 0."""
    sk = _loop(pts) + [{"start": [0, 0], "end": [0, 1000], "axis": True}]
    f = {"host": {"plane": "9e3c0a10-1f0b-4d8c-8a5e-0000000000a2"}, "sketch": sk,
         "axis": None, "from": 0, "to": 360, "material": mat}
    f.pop("axis")
    return _fin(f, vis, False, False, fine)


def _fin(f, vis, void, plan, fine):
    if vis:
        f["visible"] = vis
    if void:
        f["void"] = True
    v = {}
    if not plan:
        v["plan"] = False
    if fine:
        v["coarse"] = False
    if v and not void:
        f["visibility"] = v
    return f


def stad(hw, yb, yf):
    """laco 'estadio': costas retas em yb, laterais ate yf-hw, semicirculo na frente."""
    ya = f"({yf})-({hw})"
    return [
        {"start": [f"-({hw})", yb], "end": [hw, yb]},
        {"start": [hw, yb], "end": [hw, ya]},
        {"start": [hw, ya], "end": [f"-({hw})", ya], "turn": 180},
        {"start": [f"-({hw})", ya], "end": [f"-({hw})", yb]},
    ]


# ---------- simbolos 2D (planta) ----------
def sl(*pts, vis=None):
    if not isinstance(pts[0], (list, tuple)):  # coordenadas soltas x,y,x,y...
        pts = [[pts[i], pts[i + 1]] for i in range(0, len(pts), 2)]
    s = {"line": [list(p) for p in pts]}
    if vis:
        s["visible"] = vis
    return s


def srect(x0, x1, y0, y1, vis=None):
    return sl([x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0], vis=vis)


def sarc(cx, cy, r, a0=0, a1=360, vis=None):
    s = {"arc": {"centre": [cx, cy], "radius": r, "from": a0, "to": a1}}
    if vis:
        s["visible"] = vis
    return s


def sdot(cx, cy, r):
    return {"dot": {"centre": [cx, cy], "radius": r}}


def stxt(x, y, h, v, align="center"):
    return {"text": {"at": [x, y], "height": h, "value": v, "align": align}}


# ---------- familia ----------
def fam(name, category, params, types, forms, symbols=(), **extra):
    P = [{"name": n, "kind": k, "value": v} for n, k, v in params]
    P.append({"name": "Classificacao 3E", "kind": "text", "value": extra.pop("c3e")})
    d = {"name": name, "category": category, "parameters": P, "types": types,
         "forms": forms, "symbols": list(symbols)}
    d.update(extra)
    return d


L = lambda n, v: (n, "length", v)
M = lambda n, v: (n, "material", v)
I = lambda n, v: (n, "integer", v)

C_MOB = "3E 56 04 00 00 00 00"      # Elementos de mobiliario
C_ELE = "3E 56 06 00 00 00 00"      # Equipamentos moveis conectados a instalacoes eletricas
C_LOU = "3E 38 16 00 00 00 00"      # Elementos terminais em instalacoes hidraulicas
C_MOV = "3E 56 00 00 00 00 00"      # Elementos moveis
FAMS = []


def add(d):
    FAMS.append(d)


# ===================== DORMITORIO =====================
def cama():
    forms = [
        ext(R("-Width/2+40", "Width/2-40", "-Depth/2+40", "Depth/2-40"), 0, 90, "Timber"),  # pes/rodape
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", 90, 280, "Timber"),                # estrado
        box("-Width/2+15", "Width/2-15", "-Depth/2+70", "Depth/2-15", 280, H, "Roupa de cama"),  # colchao
        box("-Width/2-0", "Width/2", "-Depth/2", "-Depth/2+60", 0, "Headboard Height", "Timber"),  # cabeceira
        box("-Width/2+15", "Width/2-15", "-Depth/2+520", "Depth/2-10", H, f"{H}+50", "Fabric"),  # edredom
        box("-Width/2+60", "if(Width>1000,-20,Width/2-60)", "-Depth/2+90", "-Depth/2+450",
            H, f"{H}+110", "Roupa de cama", fine=True),                                      # travesseiro A
        box("20", "Width/2-60", "-Depth/2+90", "-Depth/2+450", H, f"{H}+110", "Roupa de cama",
            vis="Width>1000", fine=True),                                                    # travesseiro B
    ]
    sy = [
        srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"),
        sl("-Width/2", "-Depth/2+60", "Width/2", "-Depth/2+60"),
        srect("-Width/2+60", "if(Width>1000,-20,Width/2-60)", "-Depth/2+90", "-Depth/2+450"),
        srect("20", "Width/2-60", "-Depth/2+90", "-Depth/2+450", vis="Width>1000"),
        sl("-Width/2", "-Depth/2+520", "Width/2", "-Depth/2+520"),
        sl("-Width/2", "-Depth/2+600", "Width/2", "-Depth/2+600"),
    ]
    t = {"Cama - Casal 1400x1900x450": {W: 1400, D: 1900, H: 450, "Headboard Height": 1000},
         "Cama - Solteiro 800x1900x450": {W: 800, D: 1900, H: 450, "Headboard Height": 850},
         "Cama - Solteiro 900x1900x450": {W: 900, D: 1900, H: 450, "Headboard Height": 850}}
    add(fam("Cama", "furniture", [L(W, 1400), L(D, 1900), L(H, 450), L("Headboard Height", 1000),
                                   M("Material", "Timber")], t, forms, sy, c3e=C_MOB))


def criado():
    forms = [
        box("-Width/2+25", "Width/2-25", "-Depth/2+25", "Depth/2-35", 0, 90, "Timber"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2-18", 90, f"{H}-25", "Timber"),
        box("-Width/2-10", "Width/2+10", "-Depth/2-10", "Depth/2+10", f"{H}-25", H, "Timber"),
        box("-Width/2+8", "Width/2-8", "Depth/2-18", "Depth/2", 105, f"{H}/2", "Timber"),
        box("-Width/2+8", "Width/2-8", "Depth/2-18", "Depth/2", f"{H}/2+4", f"{H}-35", "Timber"),
        box("-70", "70", "Depth/2", "Depth/2+18", f"{H}/4+60", f"{H}/4+75", "Metal", fine=True),
        box("-70", "70", "Depth/2", "Depth/2+18", f"{H}*3/4+10", f"{H}*3/4+25", "Metal", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), sl("-Width/2", "Depth/2-18", "Width/2", "Depth/2-18")]
    t = {"Criado-mudo - 500x500x500": {W: 500, D: 500, H: 500},
         "Criado-mudo - 450x400x500": {W: 450, D: 400, H: 500}}
    add(fam("Criado-mudo", "furniture", [L(W, 500), L(D, 500), L(H, 500)], t, forms, sy, c3e=C_MOB))


def guarda_roupa():
    n = "Portas"
    forms = [
        box("-Width/2+20", "Width/2-20", "-Depth/2+20", "Depth/2-40", 0, 80, "Timber"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2-18", 80, H, "Timber"),
    ]
    for k in (1, 2, 3):
        x0 = f"-Width/2+({k-1})*Width/{n}+1.5"
        x1 = f"-Width/2+{k}*Width/{n}-1.5"
        forms.append(box(x0, x1, "Depth/2-18", "Depth/2", 85, f"{H}-5", "Timber",
                         vis=None if k < 3 else f"{n}>=3"))
    for k in (1, 2):
        xj = f"-Width/2+{k}*Width/{n}"
        v = None if k == 1 else f"{n}>=3"
        forms.append(box(f"{xj}-45", f"{xj}-35", "Depth/2", "Depth/2+22", f"{H}/2-200", f"{H}/2+200",
                         "Metal", vis=v, fine=True))
        forms.append(box(f"{xj}+35", f"{xj}+45", "Depth/2", "Depth/2+22", f"{H}/2-200", f"{H}/2+200",
                         "Metal", vis=v, fine=True))
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"),
          sl("-Width/2", "Depth/2-18", "Width/2", "Depth/2-18"),
          sl(f"-Width/2+Width/{n}", "Depth/2-18", f"-Width/2+Width/{n}", "Depth/2"),
          sl(f"-Width/2+2*Width/{n}", "Depth/2-18", f"-Width/2+2*Width/{n}", "Depth/2", vis=f"{n}>=3")]
    t = {"Guarda-roupa - 1500x500x2200": {W: 1500, D: 500, H: 2200, n: 2},
         "Guarda-roupa - 1600x500x2200": {W: 1600, D: 500, H: 2200, n: 3},
         "Guarda-roupa - 1600x600x2400": {W: 1600, D: 600, H: 2400, n: 3}}
    add(fam("Guarda-roupa", "casework", [L(W, 1500), L(D, 500), L(H, 2200), I(n, 2)], t, forms, sy, c3e=C_MOB))


# ===================== SALA =====================
def sofa():
    n = "Lugares"
    forms = [
        box("-Width/2+60", "Width/2-60", "-Depth/2+60", "Depth/2-60", 0, 100, "Timber"),         # base/pes
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", 100, 330, "Fabric"),                   # chassi
        box("-Width/2", "Width/2", "-Depth/2", "-Depth/2+220", 330, H, "Fabric"),                # encosto
        box("-Width/2", "-Width/2+170", "-Depth/2+220", "Depth/2", 330, "Height-170", "Fabric"), # braco E
        box("Width/2-170", "Width/2", "-Depth/2+220", "Depth/2", 330, "Height-170", "Fabric"),   # braco D
    ]
    for k in (1, 2, 3):
        x0 = f"-Width/2+170+({k-1})*(Width-340)/{n}+6"
        x1 = f"-Width/2+170+{k}*(Width-340)/{n}-6"
        v = None if k < 3 else f"{n}>=3"
        forms.append(box(x0, x1, "-Depth/2+220", "Depth/2-10", 330, 430, "Fabric", vis=v, fine=True))
        forms.append(box(x0, x1, "-Depth/2+220", "-Depth/2+330", 430, f"{H}-110", "Fabric", vis=v, fine=True))
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"),
          srect("-Width/2+170", "Width/2-170", "-Depth/2+220", "Depth/2-10"),
          sl("-Width/2+170", "-Depth/2+220", "-Width/2+170", "Depth/2"),
          sl("Width/2-170", "-Depth/2+220", "Width/2-170", "Depth/2"),
          sl(f"-Width/2+170+(Width-340)/{n}", "-Depth/2+220", f"-Width/2+170+(Width-340)/{n}", "Depth/2-10"),
          sl(f"-Width/2+170+2*(Width-340)/{n}", "-Depth/2+220", f"-Width/2+170+2*(Width-340)/{n}", "Depth/2-10", vis=f"{n}>=3")]
    t = {"Sofa - 2 lugares 1500x850x850": {W: 1500, D: 850, H: 850, n: 2},
         "Sofa - 3 lugares 1700x700x800": {W: 1700, D: 700, H: 800, n: 3},
         "Sofa - 3 lugares 2100x900x850": {W: 2100, D: 900, H: 850, n: 3}}
    add(fam("Sofa", "furniture", [L(W, 1700), L(D, 700), L(H, 800), I(n, 3)], t, forms, sy, c3e=C_MOB))


def poltrona():
    forms = [
        multi([R("-Width/2+60", "-Width/2+110", "-Depth/2+60", "-Depth/2+110"),
               R("Width/2-110", "Width/2-60", "-Depth/2+60", "-Depth/2+110"),
               R("-Width/2+60", "-Width/2+110", "Depth/2-110", "Depth/2-60"),
               R("Width/2-110", "Width/2-60", "Depth/2-110", "Depth/2-60")], 0, 130, "Timber"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", 130, 330, "Fabric"),
        box("-Width/2", "Width/2", "-Depth/2", "-Depth/2+180", 330, H, "Fabric"),
        box("-Width/2", "-Width/2+130", "-Depth/2+180", "Depth/2", 330, 620, "Fabric"),
        box("Width/2-130", "Width/2", "-Depth/2+180", "Depth/2", 330, 620, "Fabric"),
        box("-Width/2+130", "Width/2-130", "-Depth/2+180", "Depth/2-10", 330, 430, "Fabric", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"),
          srect("-Width/2+130", "Width/2-130", "-Depth/2+180", "Depth/2-10"),
          sl("-Width/2+130", "-Depth/2+180", "-Width/2+130", "Depth/2"),
          sl("Width/2-130", "-Depth/2+180", "Width/2-130", "Depth/2")]
    add(fam("Poltrona", "furniture", [L(W, 800), L(D, 700), L(H, 800)],
            {"Poltrona - 800x700x800": {}, "Poltrona - 850x850x850": {W: 850, D: 850, H: 850}},
            forms, sy, c3e=C_MOB))


def mesa_centro():
    forms = [
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", f"{H}-30", H, "Glass"),
        box("-Width/2-5", "Width/2+5", "-Depth/2-5", "Depth/2+5", f"{H}-50", f"{H}-30", "Metal"),
        multi([R("-Width/2+30", "-Width/2+70", "-Depth/2+30", "-Depth/2+70"),
               R("Width/2-70", "Width/2-30", "-Depth/2+30", "-Depth/2+70"),
               R("-Width/2+30", "-Width/2+70", "Depth/2-70", "Depth/2-30"),
               R("Width/2-70", "Width/2-30", "Depth/2-70", "Depth/2-30")], 0, f"{H}-50", "Metal"),
        box("-Width/2+60", "Width/2-60", "-Depth/2+60", "Depth/2-60", 120, 140, "Timber", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), srect("-Width/2+40", "Width/2-40", "-Depth/2+40", "Depth/2-40")]
    add(fam("Mesa de Centro", "furniture", [L(W, 600), L(D, 600), L(H, 400)],
            {"Mesa de centro - 600x600x400": {}, "Mesa de centro - 900x500x400": {W: 900, D: 500}},
            forms, sy, c3e=C_MOB))


def rack_tv():
    forms = [
        box("-Width/2+30", "Width/2-30", "-Depth/2+30", "Depth/2-30", 0, 90, "Timber"),
        box("-Width/2", "-Width/2+450", "-Depth/2", "Depth/2-18", 90, H, "Timber"),
        box("Width/2-450", "Width/2", "-Depth/2", "Depth/2-18", 90, H, "Timber"),
        box("-Width/2+450", "Width/2-450", "-Depth/2", "Depth/2-18", 90, 110, "Timber"),
        box("-Width/2+450", "Width/2-450", "-Depth/2", "-Depth/2+18", 110, H, "Timber"),
        box("-Width/2+450", "Width/2-450", "-Depth/2", "Depth/2-18", f"{H}-20", H, "Timber"),
        box("-Width/2+3", "-Width/2+447", "Depth/2-18", "Depth/2", 95, f"{H}-5", "Timber"),
        box("Width/2-447", "Width/2-3", "Depth/2-18", "Depth/2", 95, f"{H}-5", "Timber"),
        box("-Width/2+400", "-Width/2+410", "Depth/2", "Depth/2+20", f"{H}/2-100", f"{H}/2+100", "Metal", fine=True),
        box("Width/2-410", "Width/2-400", "Depth/2", "Depth/2+20", f"{H}/2-100", f"{H}/2+100", "Metal", fine=True),
        # TV sobre o rack
        box("-300", "300", "-60", "60", H, f"{H}+12", "Preto", vis="TV"),
        box("-TV Width/2", "TV Width/2", "-20", "20", f"{H}+60", f"{H}+60+TV Height", "Preto", vis="TV"),
        box("-TV Width/2+25", "TV Width/2-25", "20", "22", f"{H}+85", f"{H}+35+TV Height", "Glass", vis="TV", fine=True),
        box("-30", "30", "-40", "20", f"{H}+12", f"{H}+60", "Preto", vis="TV"),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"),
          sl("-Width/2+450", "-Depth/2", "-Width/2+450", "Depth/2-18"),
          sl("Width/2-450", "-Depth/2", "Width/2-450", "Depth/2-18"),
          sl("-Width/2", "Depth/2-18", "Width/2", "Depth/2-18"),
          srect("-TV Width/2", "TV Width/2", "-20", "20", vis="TV")]
    add(fam("Rack TV", "furniture",
            [L(W, 1800), L(D, 400), L(H, 550), L("TV Width", 1230), L("TV Height", 710), ("TV", "yesno", True)],
            {"Rack TV - 1800x400x550 com TV 55pol": {},
             "Rack TV - 800x500x600 com TV 32pol": {W: 800, D: 500, H: 600, "TV Width": 720, "TV Height": 430},
             "Rack TV - 1500x400x550 com TV 43pol": {W: 1500, "TV Width": 960, "TV Height": 560}},
            forms, sy, c3e=C_MOB))


def mesa_jantar():
    forms = [
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", f"{H}-40", H, "Timber"),
        multi([R("-Width/2+60", "-Width/2+120", "-Depth/2+60", "-Depth/2+120"),
               R("Width/2-120", "Width/2-60", "-Depth/2+60", "-Depth/2+120"),
               R("-Width/2+60", "-Width/2+120", "Depth/2-120", "Depth/2-60"),
               R("Width/2-120", "Width/2-60", "Depth/2-120", "Depth/2-60")], 0, f"{H}-40", "Timber"),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2")]
    # 4 cadeiras (2 por lado maior), recolhidas 100 mm sob o tampo
    for sx in (-1, 1):
        for sy_ in (-1, 1):
            cx = f"{sx}*Width/4"
            ys = sy_
            y_in = f"{ys}*(Depth/2-100)"
            y_out = f"{ys}*(Depth/2+350)"
            y0, y1 = (y_in, y_out) if ys > 0 else (y_out, y_in)
            x0, x1 = f"{cx}-225", f"{cx}+225"
            forms.append(box(x0, x1, y0, y1, 410, 450, "Timber"))
            # encosto na borda externa
            yb0, yb1 = (f"{ys}*(Depth/2+310)", f"{ys}*(Depth/2+350)")
            if ys < 0:
                yb0, yb1 = yb1, yb0
            forms.append(box(x0, x1, yb0, yb1, 450, 900, "Timber"))
            lg = []
            for (ax, ay) in ((x0, y0), (x1, y1)):
                pass
            forms.append(multi([R(f"{cx}-215", f"{cx}-175", (y_in if ys > 0 else f"{ys}*(Depth/2+340)"), (f"{ys}*(Depth/2+340)" if ys > 0 else y_in)),
                                R(f"{cx}+175", f"{cx}+215", (y_in if ys > 0 else f"{ys}*(Depth/2+340)"), (f"{ys}*(Depth/2+340)" if ys > 0 else y_in))],
                               0, 410, "Timber"))
            sy.append(srect(x0, x1, y0, y1))
            sy.append(sl(x0, yb0, x1, yb0))
    add(fam("Mesa de Jantar", "furniture", [L(W, 1200), L(D, 800), L(H, 750)],
            {"Mesa de jantar - 4 lugares 1200x800x750": {},
             "Mesa de jantar - 4 lugares 1000x1000x750": {W: 1000, D: 1000}},
            forms, sy, c3e=C_MOB))


# ===================== COZINHA =====================
def bancada_pia():
    n = "Portas"
    cx0, cx1 = "-Width/2+180", "-Width/2+740"  # cuba 560 mm
    cy0, cy1 = "-Depth/2+110", "Depth/2-110"
    forms = [
        box("-Width/2+30", "Width/2-30", "-Depth/2+30", "Depth/2-50", 0, 100, "Timber"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2-20", 100, f"{H}-30", "Timber"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2+30", f"{H}-30", H, "Granito"),
    ]
    for k in (1, 2, 3, 4):
        forms.append(box(f"-Width/2+({k-1})*Width/{n}+2", f"-Width/2+{k}*Width/{n}-2", "Depth/2-20", "Depth/2",
                         105, f"{H}-35", "Timber", vis=None if k == 1 else f"{n}>={k}"))
        forms.append(box(f"-Width/2+{k}*Width/{n}-90", f"-Width/2+{k}*Width/{n}-80", "Depth/2", "Depth/2+20",
                         f"{H}-300", f"{H}-100", "Metal", vis=f"{n}>={k}", fine=True))
    forms += [
        box(cx0, cx1, cy0, cy1, f"{H}-250", f"{H}+1", "Metal", void=True),
        ext([[cx0 + "-15" if False else cx0, cy0], [cx1, cy0], [cx1, cy1], [cx0, cy1]], f"{H}-250", f"{H}-235", "Inox"),
    ]
    ring = R(f"({cx0})-15", f"({cx1})+15", f"({cy0})-15", f"({cy1})+15")
    ring_in = R(cx0, cx1, cy0, cy1)
    forms.append({"plane": "xy", "sketch": _loop(ring) + _loop(ring_in), "from": f"{H}-250", "to": f"{H}",
                  "material": "Inox", "visibility": {"plan": False}})
    cxm = f"(({cx0})+({cx1}))/2"
    forms += [
        cyl(cxm, "-Depth/2+55", 20, H, f"{H}+40", "Inox", fine=True),
        cyl(cxm, "-Depth/2+55", 12, f"{H}+40", f"{H}+230", "Inox", fine=True),
        box(f"{cxm}-12", f"{cxm}+12", "-Depth/2+55", "-Depth/2+280", f"{H}+210", f"{H}+230", "Inox", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2+30"), srect(cx0, cx1, cy0, cy1),
          srect(f"({cx0})+25", f"({cx1})-25", f"({cy0})+25", f"({cy1})-25"),
          sdot(cxm, 0, 25), sdot(cxm, "-Depth/2+55", 20), sl("-Width/2", "Depth/2-20", "Width/2", "Depth/2-20")]
    conn = [{"kind": "pipe", "name": "Agua fria", "domain": "cold", "flow": "in", "at": [cxm, "-Depth/2", 600], "direction": [0, -1, 0], "size": 20},
            {"kind": "pipe", "name": "Esgoto", "domain": "waste", "flow": "out", "at": [cxm, 0, 450], "direction": [0, 0, -1], "size": 40}]
    add(fam("Bancada Pia", "plumbing", [L(W, 1200), L(D, 550), L(H, 900), I(n, 2)],
            {"Bancada - Pia com cuba 1200x550x900": {},
             "Bancada - Pia com cuba 1500x600x900": {W: 1500, D: 600, n: 3},
             "Bancada - Pia com cuba 1800x600x900": {W: 1800, D: 600, n: 4}},
            forms, sy, c3e=C_LOU, kind="sink", connectors=conn))


def fogao():
    forms = [
        multi([R("-Width/2+30", "-Width/2+80", "-Depth/2+30", "-Depth/2+80"),
               R("Width/2-80", "Width/2-30", "-Depth/2+30", "-Depth/2+80"),
               R("-Width/2+30", "-Width/2+80", "Depth/2-80", "Depth/2-30"),
               R("Width/2-80", "Width/2-30", "Depth/2-80", "Depth/2-30")], 0, 60, "Metal"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", 60, f"{H}-20", "Esmalte branco"),
        box("-Width/2+5", "Width/2-5", "-Depth/2+5", "Depth/2-5", f"{H}-20", f"{H}-8", "Inox"),
        box("-Width/2", "Width/2", "-Depth/2", "-Depth/2+60", f"{H}-8", f"{H}+110", "Esmalte branco"),  # espelho
        box("-Width/2+60", "Width/2-60", "Depth/2", "Depth/2+10", 110, 560, "Glass", fine=True),
        box("-Width/2+60", "Width/2-60", "Depth/2+10", "Depth/2+40", 600, 625, "Inox", fine=True),
        box("-Width/2+60", "Width/2-60", "Depth/2", "Depth/2+8", 640, 770, "Preto", fine=True),
    ]
    bx, by = "Width/4", "Depth/4"
    for sx, sy_ in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        r = 45 if sy_ < 0 else 35
        forms.append(cyl(f"{sx}*{bx}", f"{sy_}*{by}-30" if False else f"{sy_}*{by}", r, f"{H}-8", f"{H}+8", "Preto", fine=True))
        forms.append(cyl(f"{sx}*{bx}", f"{sy_}*{by}", r - 20, f"{H}+8", f"{H}+30", "Preto", fine=True))
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), sl("-Width/2", "Depth/2-70", "Width/2", "Depth/2-70")]
    for sx, sy_ in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        r = 45 if sy_ < 0 else 35
        sy += [sarc(f"{sx}*{bx}", f"{sy_}*{by}-40", r), sarc(f"{sx}*{bx}", f"{sy_}*{by}-40", r - 20)]
    conn = [{"kind": "pipe", "name": "Gas", "domain": "gas", "flow": "in", "at": ["Width/2", "-Depth/2+80", 450], "direction": [1, 0, 0], "size": 15}]
    add(fam("Fogao", "generic",
            [L(W, 550), L(D, 600), L(H, 900)],
            {"Fogao - 4 bocas 550x600x900": {}, "Fogao - 4 bocas 500x600x900": {W: 500}, "Fogao - 4 bocas 760x650x900": {W: 760, D: 650}},
            forms, sy, c3e=C_ELE, ifc={"class": "IFCELECTRICAPPLIANCE", "predefined": "USERDEFINED", "object_type": "Fogao a gas 4 bocas"},
            connectors=conn))


def geladeira():
    forms = [
        box("-Width/2+30", "Width/2-30", "-Depth/2+30", "Depth/2-60", 0, 60, "Metal"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2-25", 60, H, "Inox"),
        box("-Width/2+4", "Width/2-4", "Depth/2-25", "Depth/2", 70, f"{H}*0.30", "Inox"),
        box("-Width/2+4", "Width/2-4", "Depth/2-25", "Depth/2", f"{H}*0.30+6", f"{H}-6", "Inox"),
        box("Width/2-90", "Width/2-70", "Depth/2", "Depth/2+30", f"{H}*0.30+60", f"{H}-140", "Preto", fine=True),
        box("Width/2-90", "Width/2-70", "Depth/2", "Depth/2+30", f"{H}*0.30-420", f"{H}*0.30-40", "Preto", fine=True) if False else
        box("Width/2-90", "Width/2-70", "Depth/2", "Depth/2+30", 150, f"{H}*0.30-40", "Preto", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), sl("-Width/2", "Depth/2-25", "Width/2", "Depth/2-25"),
          stxt(0, 0, 140, "GEL")]
    add(fam("Geladeira", "generic", [L(W, 700), L(D, 700), L(H, 1800)],
            {"Geladeira - 700x700x1800": {}, "Geladeira - 600x700x1700": {W: 600, H: 1700}},
            forms, sy, c3e=C_ELE, ifc={"class": "IFCELECTRICAPPLIANCE", "predefined": "FRIDGE_FREEZER"}))


def armario_aereo():
    n = "Portas"
    forms = [box("-Width/2", "Width/2", "-Depth/2", "Depth/2-18", "Base Height", "Base Height+Height", "Timber")]
    for k in (1, 2, 3):
        forms.append(box(f"-Width/2+({k-1})*Width/{n}+2", f"-Width/2+{k}*Width/{n}-2", "Depth/2-18", "Depth/2",
                         "Base Height+5", "Base Height+Height-5", "Timber", vis=None if k < 3 else f"{n}>=3"))
    for k in (1, 2):
        xj = f"-Width/2+{k}*Width/{n}"
        forms.append(box(f"{xj}-40", f"{xj}-30", "Depth/2", "Depth/2+20", "Base Height+Height-250", "Base Height+Height-80",
                         "Metal", vis=None if k == 1 else f"{n}>=3", fine=True))
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), sl("-Width/2", "-Depth/2", "Width/2", "Depth/2"), sl("-Width/2", "Depth/2", "Width/2", "-Depth/2")]
    add(fam("Armario Aereo", "casework", [L(W, 1200), L(D, 350), L(H, 700), L("Base Height", 1450), I(n, 2)],
            {"Armario aereo - 1200x350x700": {}, "Armario aereo - 1800x350x700": {W: 1800, n: 3}, "Armario aereo - 800x350x700": {W: 800}},
            forms, sy, c3e=C_MOB))


# ===================== BANHEIRO =====================
def vaso():
    hw = "Width/2"
    base_in = stad("Width/2-70", "-Depth/2+110", "Depth/2-80")
    full = stad(hw, "-Depth/2+190", "Depth/2")
    forms = [
        blend(stad("Width/2-90", "-Depth/2+260", "Depth/2-90"), full, 0, 400, "Porcelain"),
        {"plane": "xy", "sketch": stad(hw, "-Depth/2+190", "Depth/2") + stad("Width/2-55", "-Depth/2+215", "Depth/2-55"),
         "from": 400, "to": 430, "material": "PVC", "visibility": {"plan": False}},
        {"plane": "xy", "sketch": stad("Width/2-10", "-Depth/2+200", "Depth/2-10"),
         "from": 430, "to": 445, "material": "PVC", "visibility": {"plan": False, "coarse": False}},
        box("-Width/2", "Width/2", "-Depth/2", "-Depth/2+190", 0, 80, "Porcelain") if False else
        box("-Width/2+30", "Width/2-30", "-Depth/2", "-Depth/2+220", 90, 400, "Porcelain"),
        box("-Width/2", "Width/2", "-Depth/2", "-Depth/2+190", 400, "Height-30", "Porcelain"),
        box("-Width/2-5", "Width/2+5", "-Depth/2-5", "-Depth/2+200", "Height-30", H, "Porcelain"),
        cyl(0, "-Depth/2+110", 28, H, f"{H}+10", "Inox", fine=True),
    ]
    sy = [sl(f"-({hw})", "-Depth/2", hw, "-Depth/2", hw, "Depth/2-Width/2"),
          sarc(0, "Depth/2-Width/2", hw, 0, 180),
          sl(f"-({hw})", "Depth/2-Width/2", f"-({hw})", "-Depth/2"),
          srect("-Width/2", "Width/2", "-Depth/2", "-Depth/2+190"),
          sl("-Width/2+55", "-Depth/2+215", "Width/2-55", "-Depth/2+215"),
          sarc(0, "Depth/2-Width/2", "Width/2-55", 0, 180), sdot(0, "-Depth/2+105", 25)]
    sy = [sl(f"-({hw})", "-Depth/2", hw, "-Depth/2", hw, "Depth/2-Width/2"),
          sarc(0, "Depth/2-Width/2", hw, 0, 180),
          sl(f"-({hw})", "Depth/2-Width/2", f"-({hw})", "-Depth/2"),
          srect("-Width/2", "Width/2", "-Depth/2", "-Depth/2+190"),
          sl("-Width/2+55", "-Depth/2+190", "-Width/2+55", "Depth/2-Width/2"),
          sl("Width/2-55", "-Depth/2+190", "Width/2-55", "Depth/2-Width/2"),
          sarc(0, "Depth/2-Width/2", "Width/2-55", 0, 180), sdot(0, "-Depth/2+105", 25)]
    conn = [{"kind": "pipe", "name": "Esgoto DN100", "domain": "waste", "flow": "out", "at": [0, "-Depth/2", 110], "direction": [0, -1, 0], "size": 100},
            {"kind": "pipe", "name": "Agua fria", "domain": "cold", "flow": "in", "at": [100, "-Depth/2", 200], "direction": [0, -1, 0], "size": 20}]
    add(fam("Vaso Sanitario", "plumbing", [L(W, 360), L(D, 700), L(H, 830)],
            {"Vaso sanitario - Caixa acoplada 360x700x830": {}, "Vaso sanitario - Caixa acoplada 380x720x830": {W: 380, D: 720}},
            forms, sy, c3e=C_LOU, kind="wc", connectors=conn))


def lavatorio():
    forms = [
        # gabinete
        box("-Width/2+10", "Width/2-10", "-Depth/2+10", "Depth/2-30", 60, f"{H}-90", "Timber", vis="Gabinete"),
        box("-Width/2+30", "Width/2-30", "-Depth/2+30", "Depth/2-50", 0, 60, "Timber", vis="Gabinete"),
        box("-Width/2+22", "Width/2-22", "Depth/2-30", "Depth/2-10", 70, f"{H}-95", "Timber", vis="Gabinete"),
        # coluna
        cyl(0, "-Depth/2+80", 65, 0, f"{H}-110", "Porcelain", vis="not(Gabinete)"),
        # louca
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", f"{H}-110", f"{H}-50", "Porcelain"),
        box("-Width/2", "Width/2", "-Depth/2", "-Depth/2+60", f"{H}-50", H, "Porcelain"),
        box("-Width/2", "-Width/2+40", "-Depth/2+60", "Depth/2", f"{H}-50", f"{H}-30", "Porcelain"),
        box("Width/2-40", "Width/2", "-Depth/2+60", "Depth/2", f"{H}-50", f"{H}-30", "Porcelain"),
        box("-Width/2+40", "Width/2-40", "Depth/2-40", "Depth/2", f"{H}-50", f"{H}-30", "Porcelain"),
        cyl(0, "-Depth/2+35+0", 14, f"{H}-50", f"{H}+30", "Inox", fine=True),
        box("-10", "10", "-Depth/2+30", "-Depth/2+160", f"{H}+10", f"{H}+30", "Inox", fine=True),
        cyl(0, "10", 22, f"{H}-50", f"{H}-49", "Inox", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"),
          sl("-Width/2", "-Depth/2+60", "Width/2", "-Depth/2+60"),
          sarc(0, "10", "min(Width,Depth)/2-60", 0, 360), sdot(0, "10", 22), sdot(0, "-Depth/2+35", 14)]
    conn = [{"kind": "pipe", "name": "Agua fria", "domain": "cold", "flow": "in", "at": ["Width/4", "-Depth/2", "Height-250"], "direction": [0, -1, 0], "size": 20},
            {"kind": "pipe", "name": "Esgoto", "domain": "waste", "flow": "out", "at": [0, "-Depth/2", 500], "direction": [0, -1, 0], "size": 40}]
    add(fam("Lavatorio", "plumbing", [L(W, 500), L(D, 400), L(H, 850), ("Gabinete", "yesno", False)],
            {"Lavatorio - Coluna 500x400x850": {}, "Lavatorio - Gabinete 600x450x850": {W: 600, D: 450, "Gabinete": True}},
            forms, sy, c3e=C_LOU, kind="lav", connectors=conn))


def box_chuveiro():
    forms = [
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", 0, 90, "Ceramic tile"),
        box("-Width/2", "Width/2", "Depth/2-30", "Depth/2", 90, 130, "Metal"),
        box("-Width/2", "-Width/2+30", "Depth/2-30", "Depth/2", 130, "Height-100", "Metal"),
        box("Width/2-30", "Width/2", "Depth/2-30", "Depth/2", 130, "Height-100", "Metal"),
        box("-Width/2", "Width/2", "Depth/2-30", "Depth/2", "Height-130", "Height-100", "Metal"),
        box("-Width/2+30", "0", "Depth/2-20", "Depth/2-12", 130, "Height-130", "Glass"),
        box("-5", "Width/2-30", "Depth/2-12", "Depth/2-4", 130, "Height-130", "Glass"),
        box("-4", "6", "Depth/2-30", "Depth/2", 130, "Height-130", "Metal"),
        box("-Width/2-0", "-Width/2+8", "-Depth/2+280", "Depth/2-30", 130, "Height-130", "Glass") if False else
        box("-Width/2+0", "-Width/2+0", "-Depth/2", "-Depth/2", 0, 0, "Glass") if False else
        box("Width/2-12", "Width/2-4", "-Depth/2+10", "Depth/2-30", 130, "Height-130", "Glass"),
        box("-Width/2+300", "-Width/2+500", "Depth/2-60", "Depth/2-30", 1000, 1030, "Inox", fine=True),
        # ducha
        cyl("-Width/2+150", "-Depth/2+8", 14, 0, 0.01, "Inox", void=True) if False else
        box("-8", "8", "-Depth/2", "-Depth/2+240", 2000, 2020, "Inox", fine=True),
        cyl(0, "-Depth/2+240", 90, 1980, 2000, "Inox", fine=True),
        box("-Width/2+50", "-Width/2+130", "-Depth/2", "-Depth/2+30", 1100, 1180, "Inox", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"),
          sl("-Width/2", "Depth/2-20", "Width/2", "Depth/2-20"),
          sl("-Width/2", "Depth/2-30", "Width/2", "Depth/2-30"),
          sl("Width/2-8", "-Depth/2", "Width/2-8", "Depth/2-30"),
          sarc(0, 0, 40, 0, 360), sdot(0, 0, 14), sarc(0, "-Depth/2+240", 90, 0, 360), sarc(0, "-Depth/2+240", 55, 0, 360)]
    conn = [{"kind": "pipe", "name": "Agua fria", "domain": "cold", "flow": "in", "at": [0, "-Depth/2", 2000], "direction": [0, -1, 0], "size": 20},
            {"kind": "pipe", "name": "Ralo", "domain": "waste", "flow": "out", "at": [0, 0, 0], "direction": [0, 0, -1], "size": 40}]
    add(fam("Box Chuveiro", "plumbing", [L(W, 800), L(D, 800), L(H, 2000)],
            {"Box - Chuveiro 800x800x2000": {}, "Box - Chuveiro 900x900x2000": {W: 900, D: 900}, "Box - Chuveiro 800x1200x2000": {D: 1200}},
            forms, sy, c3e=C_LOU, kind="shower", connectors=conn))


# ===================== LAVANDERIA =====================
def tanque():
    forms = [
        cyl(0, "-Depth/2+110", 70, 0, f"{H}-190", "Porcelain"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", f"{H}-190", H, "Porcelain"),
        box("-Width/2+40", "Width/2-40", "-Depth/2+70", "Depth/2-190", f"{H}-170", f"{H}+1", "Metal", void=True),
        box("-Width/2", "Width/2", "Depth/2-170", "Depth/2", f"{H}-60", f"{H}+30", "Porcelain"),
        box("-Width/2+60", "Width/2-60", "Depth/2-140", "Depth/2-30", f"{H}+30", f"{H}+34", "Porcelain", fine=True),
        cyl(0, "-Depth/2+50", 14, H, f"{H}+160", "Inox", fine=True),
        box("-8", "8", "-Depth/2+50", "-Depth/2+240", f"{H}+140", f"{H}+160", "Inox", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), srect("-Width/2+40", "Width/2-40", "-Depth/2+70", "Depth/2-190"),
          sl("-Width/2", "Depth/2-170", "Width/2", "Depth/2-170"),
          sl("-Width/2+60", "Depth/2-130", "Width/2-60", "Depth/2-130"), sl("-Width/2+60", "Depth/2-90", "Width/2-60", "Depth/2-90"),
          sdot(0, "-Depth/2+130", 22), sdot(0, "-Depth/2+50", 14)]
    conn = [{"kind": "pipe", "name": "Agua fria", "domain": "cold", "flow": "in", "at": [0, "-Depth/2", "Height+100"], "direction": [0, -1, 0], "size": 20},
            {"kind": "pipe", "name": "Esgoto", "domain": "waste", "flow": "out", "at": [0, "-Depth/2+130", "Height-190"], "direction": [0, 0, -1], "size": 40}]
    add(fam("Tanque", "plumbing", [L(W, 520), L(D, 530), L(H, 850)],
            {"Tanque - Coluna 520x530x850": {}, "Tanque - Coluna 600x550x900": {W: 600, D: 550, H: 900}},
            forms, sy, c3e=C_LOU, kind="laundry", connectors=conn))


def maquina_lavar():
    forms = [
        multi([R("-Width/2+30", "-Width/2+80", "-Depth/2+30", "-Depth/2+80"),
               R("Width/2-80", "Width/2-30", "-Depth/2+30", "-Depth/2+80"),
               R("-Width/2+30", "-Width/2+80", "Depth/2-80", "Depth/2-30"),
               R("Width/2-80", "Width/2-30", "Depth/2-80", "Depth/2-30")], 0, 20, "Preto"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", 20, H, "Esmalte branco"),
        box("-Width/2+20", "Width/2-20", "Depth/2", "Depth/2+8", f"{H}-170", f"{H}-30", "Preto", fine=True),
        rings_y(0, f"({H}-170)/2+10", [210, 175], "Depth/2", "Depth/2+25", "Inox", fine=True),
        cyl_y(0, f"({H}-170)/2+10", 175, "Depth/2", "Depth/2+12", "Glass", fine=True),
        cyl_y("Width/2-90", f"{H}-100", 22, "Depth/2+8", "Depth/2+30", "Inox", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), sl("-Width/2", "Depth/2-70", "Width/2", "Depth/2-70"),
          sarc(0, "Depth/2-70-Width/4", "Width/4", 0, 360), stxt(0, "-Depth/4", 110, "MLR")]
    conn = [{"kind": "pipe", "name": "Agua fria", "domain": "cold", "flow": "in", "at": ["Width/2-100", "-Depth/2", 900], "direction": [0, -1, 0], "size": 20},
            {"kind": "pipe", "name": "Esgoto", "domain": "waste", "flow": "out", "at": ["-Width/2+100", "-Depth/2", 700], "direction": [0, -1, 0], "size": 40}]
    add(fam("Maquina de Lavar", "generic", [L(W, 600), L(D, 650), L(H, 850)],
            {"Maquina de lavar - 600x650x850": {}, "Maquina de lavar - 600x700x1000": {D: 700, H: 1000}},
            forms, sy, c3e=C_ELE, ifc={"class": "IFCELECTRICAPPLIANCE", "predefined": "WASHINGMACHINE"}, connectors=conn))


# ===================== EXTERNOS / EQUIPAMENTOS =====================
def carro():
    def Y(p): return f"Depth*{p/4700:.6f}"
    def Z(p): return f"Height*{p/1450:.6f}"
    body = [(-2350, 300), (2350, 300), (2350, 640), (2230, 780), (1500, 800), (-1900, 800), (-2350, 700)]
    deck = [(-2300, 760), (2200, 760), (1500, 960), (900, 960), (-1000, 960), (-1850, 960)]
    cab_b = R(f"{Y(-1000)}", f"{Y(1100)}", 0, 0)  # placeholder (nao usado)
    forms = [
        ext([[Y(y), Z(z)] for y, z in body], f"-Width/2", f"Width/2", "Lataria", plane="yz"),
        ext([[Y(y), Z(z)] for y, z in deck], f"-Width/2+80", f"Width/2-80", "Lataria", plane="yz"),
    ]
    # cabine: base trapezio em planta (z=960) -> topo menor (z=1420)
    def cab(inset_x, y0, y1, z):
        return _loop([[f"-Width/2+{inset_x}", Y(y0)], [f"Width/2-{inset_x}", Y(y0)], [f"Width/2-{inset_x}", Y(y1)], [f"-Width/2+{inset_x}", Y(y1)]])
    forms.append({"plane": "xy", "sketch": cab(130, -950, 1000, 0), "top": cab(260, -450, 300, 0),
                  "from": Z(960), "to": Z(1390), "material": "Vidro escuro", "visibility": {"plan": False}})
    forms.append({"plane": "xy", "sketch": cab(260, -450, 300, 0), "top": cab(262, -440, 290, 0),
                  "from": Z(1390), "to": Z(1450), "material": "Lataria", "visibility": {"plan": False}})
    for yc in (-1350, 1350):
        for sx in (-1, 1):
            x0, x1 = (f"Width/2-260", f"Width/2-40") if sx > 0 else (f"-Width/2+40", f"-Width/2+260")
            forms.append(cyl_x(Y(yc), Z(320), Z(330), x0, x1, "Preto"))
            xa, xb = (f"Width/2-120", f"Width/2+1") if sx > 0 else (f"-Width/2-1", f"-Width/2+120")
            forms.append(cyl_x(Y(yc), Z(320), Z(190), xa, xb, "Inox", fine=True))
    for sx in (-1, 1):
        xl = "Width/2-290" if sx > 0 else "-Width/2+170"
        xr = "Width/2-170" if sx > 0 else "-Width/2+290"
        forms.append(box(xl, xr, Y(2350), Y(2380) if False else Y(2352), Z(560), Z(650), "Glass", fine=True))
        forms.append(box(xl, xr, Y(-2352), Y(-2350), Z(600), Z(680), "Lataria", fine=True))
    r = 250
    sy = [sl(f"-Width/2+{r}", Y(-2350), f"Width/2-{r}", Y(-2350)), sarc(f"Width/2-{r}", f"{Y(-2350)}+{r}", r, 270, 360),
          sl("Width/2", f"{Y(-2350)}+{r}", "Width/2", f"{Y(2350)}-{r}"), sarc(f"Width/2-{r}", f"{Y(2350)}-{r}", r, 0, 90),
          sl(f"Width/2-{r}", Y(2350), f"-Width/2+{r}", Y(2350)), sarc(f"-Width/2+{r}", f"{Y(2350)}-{r}", r, 90, 180),
          sl("-Width/2", f"{Y(2350)}-{r}", "-Width/2", f"{Y(-2350)}+{r}"), sarc(f"-Width/2+{r}", f"{Y(-2350)}+{r}", r, 180, 270),
          # cabine / para-brisa / vidro traseiro
          sl("-Width/2+260", Y(-450), "Width/2-260", Y(-450), "Width/2-260", Y(300), "-Width/2+260", Y(300), "-Width/2+260", Y(-450)),
          sl("-Width/2+130", Y(-950), "-Width/2+260", Y(-450)), sl("Width/2-130", Y(-950), "Width/2-260", Y(-450)),
          sl("-Width/2+130", Y(1000), "-Width/2+260", Y(300)), sl("Width/2-130", Y(1000), "Width/2-260", Y(300)),
          sl("-Width/2+130", Y(-950), "Width/2-130", Y(-950)), sl("-Width/2+130", Y(1000), "Width/2-130", Y(1000)),
          sl("-Width/2+130", Y(-950), "-Width/2+130", Y(1000)), sl("Width/2-130", Y(-950), "Width/2-130", Y(1000)),
          # espelhos
          sl("-Width/2", Y(950), "-Width/2-110", Y(900), "-Width/2-110", Y(820), "-Width/2", Y(850)),
          sl("Width/2", Y(950), "Width/2+110", Y(900), "Width/2+110", Y(820), "Width/2", Y(850)),
          # farois
          sl("-Width/2+110", Y(2350), "-Width/2+110", Y(2290), "-Width/2+420", Y(2290)),
          sl("Width/2-110", Y(2350), "Width/2-110", Y(2290), "Width/2-420", Y(2290))]
    add(fam("Carro Sedan", "generic", [L(W, 1800), L(D, 4700), L(H, 1450)],
            {"Carro - Sedan 1800x4700x1450": {}}, forms, sy, c3e=C_MOV,
            ifc={"class": "IFCBUILDINGELEMENTPROXY", "predefined": "USERDEFINED", "object_type": "Veiculo - sedan"}))


def condensadora():
    forms = [
        box("-Width/2", "-Width/2+30", "-Depth/2-0", "Depth/2", 0, 40, "Metal"),
        box("Width/2-30", "Width/2", "-Depth/2", "Depth/2", 0, 40, "Metal"),
        box("-Width/2", "Width/2", "-Depth/2", "Depth/2", 40, H, "Esmalte branco"),
        box("-Width/2", "Width/2", "-Depth/2", "-Depth/2+3", 40, H, "Esmalte branco"),
        box("Width/2-110", "Width/2", "-Depth/2", "-Depth/2+80", 40, 260, "Metal", fine=True) if False else
        box("Width/2-60", "Width/2", "-Depth/2+40", "Depth/2-30", 80, 180, "Metal", fine=True),
    ]
    fcz = f"{H}*0.52+20"
    fr = f"min(Width*0.30,{H}*0.38)"
    forms.append(rings_y("-Width/2+Width*0.40", fcz, [fr, f"{fr}-8", f"{fr}-40", f"{fr}-48", f"{fr}-80", f"{fr}-88"],
                         "Depth/2", "Depth/2+6", "Inox", fine=True))
    forms.append(box(f"-Width/2+Width*0.40-4", f"-Width/2+Width*0.40+4", "Depth/2", "Depth/2+6", f"({fcz})-({fr})", f"({fcz})+({fr})", "Inox", fine=True))
    forms.append(box(f"-Width/2+Width*0.40-({fr})", f"-Width/2+Width*0.40+({fr})", "Depth/2", "Depth/2+6", f"({fcz})-4", f"({fcz})+4", "Inox", fine=True))
    forms.append(cyl_y("-Width/2+Width*0.40", fcz, 35, "Depth/2", "Depth/2+22", "Preto", fine=True))
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), sl("-Width/2", "-Depth/2+30", "Width/2", "-Depth/2+30"),
          sl("-Width/2", "Depth/2", "Width/2", "-Depth/2"), sl("-Width/2", "-Depth/2", "Width/2", "Depth/2")]
    add(fam("Condensadora Split", "generic", [L(W, 780), L(D, 290), L(H, 540)],
            {"Condensadora split - 9000 a 12000 BTU 780x290x540": {}, "Condensadora split - 18000 BTU 850x330x650": {W: 850, D: 330, H: 650}},
            forms, sy, c3e="3E 50 06 04 00 00 00", ifc={"class": "IFCUNITARYEQUIPMENT", "predefined": "SPLITSYSTEM"}))


def evaporadora():
    zb = "Base Height"
    prof = [[-100, 0], [60, 0], [100, 50], [100, 250], [60, 290], [-100, 290]]
    forms = [
        ext([[f"Depth*{y/200:.4f}", f"{zb}+Height*{z/290:.5f}"] for y, z in prof], "-Width/2", "Width/2", "Esmalte branco", plane="yz"),
        box("-Width/2+40", "Width/2-40", "Depth/2-60", "Depth/2+1", f"{zb}+Height*0.06", f"{zb}+Height*0.18", "Preto", fine=True),
        box("Width/2-110", "Width/2-60", "Depth/2-20", "Depth/2+3", f"{zb}+Height*0.55", f"{zb}+Height*0.65", "Preto", fine=True),
    ]
    sy = [srect("-Width/2", "Width/2", "-Depth/2", "Depth/2"), sl("-Width/2", "Depth/2-50", "Width/2", "Depth/2-50"),
          sl("-Width/2", "-Depth/2", "Width/2", "Depth/2"), sl("-Width/2", "Depth/2", "Width/2", "-Depth/2")]
    add(fam("Evaporadora Hi-Wall", "generic", [L(W, 840), L(D, 200), L(H, 290), L("Base Height", 1900)],
            {"Evaporadora hi-wall - 9000 a 12000 BTU 840x200x290": {}, "Evaporadora hi-wall - 18000 BTU 1000x230x320": {W: 1000, D: 230, H: 320}},
            forms, sy, c3e="3E 50 06 02 00 00 00", ifc={"class": "IFCUNITARYEQUIPMENT", "predefined": "SPLITSYSTEM"}))


def reservatorio():
    rb = "Width/2*0.84"
    rt = "Width/2"
    body = [[0, 0], [rb, 0], [rt, "Height-140"], [0, "Height-140"]]
    lid = [[0, "Height-140"], [f"{rt}-15", "Height-140"], [f"{rt}-60", "Height-95"], [220, "Height-30"],
           [160, "Height"], [0, "Height"]]
    forms = [
        revolve(body, "Polietileno azul"),
        revolve(lid, "Polietileno azul"),
        revolve([[f"{rb}+((Height-140)*0.25)*({rt}-{rb})/(Height-140)", "Height*0.22"], [f"({rb}+(Height-140)*0.25*(({rt})-({rb}))/(Height-140))+14", "Height*0.22"],
                 [f"({rb}+(Height-140)*0.25*(({rt})-({rb}))/(Height-140))+14", "Height*0.22+26"], [f"{rb}+((Height-140)*0.25)*({rt}-{rb})/(Height-140)", "Height*0.22+26"]],
                "Polietileno azul", fine=True),
        revolve([[f"{rb}+((Height-140)*0.6)*({rt}-{rb})/(Height-140)", "Height*0.56"], [f"({rb}+(Height-140)*0.6*(({rt})-({rb}))/(Height-140))+14", "Height*0.56"],
                 [f"({rb}+(Height-140)*0.6*(({rt})-({rb}))/(Height-140))+14", "Height*0.56+26"], [f"{rb}+((Height-140)*0.6)*({rt}-{rb})/(Height-140)", "Height*0.56+26"]],
                "Polietileno azul", fine=True),
        cyl_x(0, 110, 30, "Width/2*0.86", "Width/2*0.86+110", "Metal", fine=True),
        cyl(0, 0, 90, "Height", "Height+30", "Polietileno azul", fine=True) if False else
        cyl(0, 0, 90, "Height-6", "Height+24", "Polietileno azul", fine=True),
    ]
    sy = [sarc(0, 0, "Width/2", 0, 360), sarc(0, 0, "Width/2*0.84", 0, 360), sarc(0, 0, "Width/2-60", 0, 360),
          sarc(0, 0, 90, 0, 360), sl("Width/2*0.86", 0, "Width/2*0.86+110", 0), stxt(0, "-Width/4", 120, "1000 L")]
    conn = [{"kind": "pipe", "name": "Saida", "domain": "cold", "flow": "out", "at": ["Width/2*0.86+110", 0, 110], "direction": [1, 0, 0], "size": 32}]
    add(fam("Reservatorio Polietileno", "generic", [L(W, 1220), L(D, 1220), L(H, 1040)],
            {"Reservatorio - Polietileno 1000 L 1220x1220x1040": {}},
            forms, sy, c3e="3E 36 12 00 00 00 00", ifc={"class": "IFCTANK", "predefined": "STORAGE"}, connectors=conn))


# ===================== ESQUADRIAS =====================
def janela_maxim():
    fw, fd = "Frame Width", "Frame Depth"
    outer = R("-Width/2", "Width/2", "-Wall Thickness/2+20", f"-Wall Thickness/2+20+{fd}")
    forms = [
        {"plane": "xz", "sketch": _loop(R("-Width/2", "Width/2", 0, "Height")) + _loop(R(f"-Width/2+{fw}", f"Width/2-{fw}", fw, f"Height-{fw}")),
         "from": "-Wall Thickness/2+20", "to": f"-Wall Thickness/2+20+{fd}", "material": "Frame Material"},
        {"plane": "xz", "sketch": _loop(R(f"-Width/2+{fw}", f"Width/2-{fw}", fw, f"Height-{fw}")) + _loop(R(f"-Width/2+{fw}+30", f"Width/2-{fw}-30", f"{fw}+30", f"Height-{fw}-30")),
         "from": "-Wall Thickness/2+30", "to": "-Wall Thickness/2+30+35", "material": "Frame Material"},
        ext(R(f"-Width/2+{fw}+30", f"Width/2-{fw}-30", "-Wall Thickness/2+36", "-Wall Thickness/2+40"), f"{fw}+30", f"Height-{fw}-30", "Glass", plane="xy") if False else
        {"plane": "xz", "profile": R(f"-Width/2+{fw}+30", f"Width/2-{fw}-30", f"{fw}+30", f"Height-{fw}-30"),
         "from": "-Wall Thickness/2+44", "to": "-Wall Thickness/2+48", "material": "Glass"},
        {"plane": "xz", "profile": R("-Width/2-20", "Width/2+20", "-30", 0), "from": "-Wall Thickness/2+30", "to": "Wall Thickness/2+30", "material": "Frame Material"},
        box("-30", "30", "-Wall Thickness/2+30", "-Wall Thickness/2+55", f"Height-{fw}-130", f"Height-{fw}-100", "Metal", fine=True),
    ]
    # xz e z a partir do peitoril: remover caixa errada ----
    forms = [f for f in forms if f is not None]
    sy = [sl("-Width/2", "-Wall Thickness/2+36", "Width/2", "-Wall Thickness/2+36"),
          sl("-Width/2", "-Wall Thickness/2+44", "Width/2", "-Wall Thickness/2+44"),
          sl("-Width/2+Frame Width", "Wall Thickness/2", "-Width/2+Frame Width", "Wall Thickness/2+160"),
          sl("Width/2-Frame Width", "Wall Thickness/2", "Width/2-Frame Width", "Wall Thickness/2+160"),
          sl("-Width/2+Frame Width", "Wall Thickness/2+160", "Width/2-Frame Width", "Wall Thickness/2+160")]
    t = {}
    for w, h, s in ((1000, 600, 1500), (1000, 550, 3000), (700, 600, 1500), (800, 600, 1500)):
        t[f"Janela - Maxim-ar {w}x{h}"] = {W: w, H: h, "Sill Height": s}
    add(fam("Janela Maxim-ar", "window",
            [L(W, 1000), L(H, 600), L("Sill Height", 1500), L("Frame Width", 40), L("Frame Depth", 70), M("Frame Material", "Aluminio")],
            t, forms, sy, c3e="3E 20 04 02 08 00 00", operation="swing"))


def porta_correr_aparente():
    forms = [
        # batente (arremate) do vao: 2 ombreiras + verga
        ext(R("-Width/2-30", "-Width/2", 0, "Height+30"), "-Wall Thickness/2", "Wall Thickness/2", "Frame Material", plane="xz", plan=True),
        ext(R("Width/2", "Width/2+30", 0, "Height+30"), "-Wall Thickness/2", "Wall Thickness/2", "Frame Material", plane="xz", plan=True),
        ext(R("-Width/2", "Width/2", "Height", "Height+30"), "-Wall Thickness/2", "Wall Thickness/2", "Frame Material", plane="xz", plan=True),
        # folha sobreposta, por fora da parede
        box("-Width/2-Overlap", "Width/2+Overlap", "Wall Thickness/2+25", "Wall Thickness/2+25+Leaf Thickness", 15, "Height+10", "Leaf Material", plan=True),
        # trilho
        box("-Width/2-Overlap", "Width/2*3+Overlap", "Wall Thickness/2+10", "Wall Thickness/2+60", "Height+30", "Height+70", "Metal", plan=True),
        box("-Width/2-Overlap", "Width/2*3+Overlap", "Wall Thickness/2+10", "Wall Thickness/2+30", "Height+10", "Height+30", "Metal", fine=True),
        # roldanas
        cyl("-Width/2", "Wall Thickness/2+45", 18, "Height+10", "Height+30", "Metal", fine=True),
        cyl("Width/2", "Wall Thickness/2+45", 18, "Height+10", "Height+30", "Metal", fine=True),
        # guia de piso
        box("-Width/2-Overlap", "Width/2*3", "Wall Thickness/2+25+Leaf Thickness/2-5", "Wall Thickness/2+25+Leaf Thickness/2+5", 0, 12, "Metal", fine=True),
        # puxador
        box("Width/2-120", "Width/2-90", "Wall Thickness/2+25+Leaf Thickness", "Wall Thickness/2+55+Leaf Thickness", 950, 1150, "Inox", fine=True),
    ]
    sy = [srect("-Width/2-Overlap", "Width/2+Overlap", "Wall Thickness/2+25", "Wall Thickness/2+25+Leaf Thickness"),
          sl("Width/2+Overlap", "Wall Thickness/2+25+Leaf Thickness/2", "Width*1.5+Overlap", "Wall Thickness/2+25+Leaf Thickness/2"),
          sl("Width*1.5+Overlap", "Wall Thickness/2+25+Leaf Thickness/2", "Width*1.5+Overlap-120", "Wall Thickness/2+25+Leaf Thickness/2+50"),
          sl("Width*1.5+Overlap", "Wall Thickness/2+25+Leaf Thickness/2", "Width*1.5+Overlap-120", "Wall Thickness/2+25+Leaf Thickness/2-50"),
          srect("Width/2+Overlap", "Width*1.5+Overlap", "Wall Thickness/2+25", "Wall Thickness/2+25+Leaf Thickness")]
    t = {"Porta - Correr aparente 800x2100": {W: 800}, "Porta - Correr aparente 900x2100": {W: 900}}
    add(fam("Porta Correr Aparente", "door",
            [L(W, 800), L(H, 2100), L("Overlap", 50), L("Leaf Thickness", 40), M("Leaf Material", "Timber"), M("Frame Material", "Timber")],
            t, forms, sy, c3e="3E 20 02 02 02 00 00", operation="sliding"))


def portao_enrolar():
    N = 28
    zt = "(Height-Box Height)"
    def pt(y, k):
        return [y, f"{zt}*{k}/{N}"]
    front = []
    for k in range(N + 1):
        front.append(pt(0 if k % 2 == 0 else 22, k))
        front.append(pt(0 if k % 2 == 0 else 22, k + 1 if k < N else k)) if False else None
    zig = []
    for k in range(N):
        y = 0 if k % 2 == 0 else 22
        zig.append([y, f"{zt}*{k}/{N}"])
        zig.append([y, f"{zt}*{k+1}/{N}"])
    prof = zig + [[-12, zt], [-12, 0]]
    forms = [
        ext(prof, "-Width/2+Guide Width", "Width/2-Guide Width", "Metal", plane="yz", plan=True),
        box("-Width/2", "-Width/2+Guide Width", "-Guide Depth/2", "Guide Depth/2", 0, H, "Metal", plan=True),
        box("Width/2-Guide Width", "Width/2", "-Guide Depth/2", "Guide Depth/2", 0, H, "Metal", plan=True),
        box("-Width/2", "Width/2", "-(min(340,Wall Thickness-10))/2", "(min(340,Wall Thickness-10))/2", zt, H, "Metal", plan=False),
        box("-Width/2+Guide Width", "Width/2-Guide Width", "-12", "12", 0, 60, "Metal", fine=True),
    ]
    sy = [sl("-Width/2", 0, "Width/2", 0), srect("-Width/2", "Width/2", "-Guide Depth/2", "Guide Depth/2")]
    t = {"Portao - Enrolar 5500x2400": {W: 5500, H: 2400}, "Portao - Enrolar 3000x2400": {W: 3000, H: 2400}}
    add(fam("Portao Enrolar", "door",
            [L(W, 5500), L(H, 2400), L("Box Height", 350), L("Guide Width", 90), L("Guide Depth", 90)],
            t, forms, sy, c3e="3E 20 02 02 08 00 00", operation="roller"))


def portao_pedestre():
    n = 9
    bars = [R(f"-Width/2+Frame+({i})*(Width-2*Frame-16)/{n-1}", f"-Width/2+Frame+({i})*(Width-2*Frame-16)/{n-1}+16",
              -20, 20) for i in range(n)]
    frame = [R("-Width/2", "Width/2", -25, 25)]
    forms = [
        {"plane": "xz", "sketch": _loop(R("-Width/2", "Width/2", 80, "Height-20")) + _loop(R("-Width/2+Frame", "Width/2-Frame", 80+Frame_n if False else 80 + 40, "Height-60")),
         "from": -25, "to": 25, "material": "Metal", "visibility": {"plan": True}},
        {"plane": "xz", "sketch": sum([_loop(R(f"-Width/2+Frame+({i})*(Width-2*Frame-16)/{n-1}", f"-Width/2+Frame+({i})*(Width-2*Frame-16)/{n-1}+16",
                                                 120, "Height-60")) for i in range(n)], []),
         "from": -10, "to": 10, "material": "Metal", "visibility": {"plan": True}},
        {"plane": "xz", "profile": R("-Width/2+Frame", "Width/2-Frame", "Height*0.5-20", "Height*0.5+20"),
         "from": -10, "to": 10, "material": "Metal"},
        # pilar/batente lateral e dobradicas
        box("-Width/2-30", "-Width/2", -35, 35, 0, "Height", "Metal"),
        box("Width/2", "Width/2+30", -35, 35, 0, "Height", "Metal"),
        box("Width/2-130", "Width/2-60", 25, 45, "Height*0.5-120", "Height*0.5+120", "Metal", fine=True),
    ]
    sy = [sl("-Width/2", 0, "-Width/2", "Width-Frame*0") if False else sl("-Width/2+Frame", "25", "-Width/2+Frame", "25+Width-2*Frame"),
          {"arc": {"centre": ["-Width/2+Frame", 25], "radius": "Width-2*Frame", "from": 0, "to": 90}}]
    sy = [sl("-Width/2+40", 25, "-Width/2+40", "25+Width-80"), {"arc": {"centre": ["-Width/2+40", 25], "radius": "Width-80", "from": 0, "to": 90}}]
    forms = [dict(f) for f in forms]
    add(fam("Portao Pedestre", "door", [L(W, 1000), L(H, 1800), L("Frame", 40), M("Material", "Metal")],
            {"Portao - Pedestre 1000x1800": {}, "Portao - Pedestre 900x1800": {W: 900}},
            forms, sy, c3e="3E 20 02 02 04 00 00", operation="swing"))


Frame_n = 40
for fn in (cama, criado, guarda_roupa, sofa, poltrona, mesa_centro, rack_tv, mesa_jantar, bancada_pia, fogao,
           geladeira, armario_aereo, vaso, lavatorio, box_chuveiro, tanque, maquina_lavar, carro, condensadora,
           evaporadora, reservatorio, janela_maxim, porta_correr_aparente, portao_enrolar, portao_pedestre):
    fn()

# nome do arquivo = nome da familia sem espacos
if __name__ == "__main__":
    only = set(sys.argv[1:])
    for d in FAMS:
        if only and d["name"] not in only:
            continue
        fn = os.path.join(HERE, d["name"].replace(" ", "") + ".bimf")
        with open(fn, "w") as fh:
            json.dump(d, fh, ensure_ascii=False, indent=1)
        print(fn)
