"""Auto-interferencias do modelo unico ARQ R03 (P4). Uso: python clash_p4.py <ifc> [tol_mm]
Requer ifcopenshell, trimesh, manifold3d (venv de trabalho; L-07 parcialmente resolvido).
Candidatos: AABB com penetracao >= tol em todos os eixos; volume de interseccao por boolean (manifold)."""
import sys, itertools, collections, json
import numpy as np, trimesh, ifcopenshell, ifcopenshell.geom as G
f = ifcopenshell.open(sys.argv[1]); tol = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
s = G.settings(); s.set("use-world-coords", True)
us = f.by_type("IfcProject")[0]
scale = 1000.0  # ifcopenshell devolve metros; IFC em mm
SKIP = {"IfcSpace", "IfcBuildingStorey", "IfcSite", "IfcBuilding", "IfcProject", "IfcAnnotation"}
els = {}
for p in f.by_type("IfcProduct"):
    if p.is_a() in SKIP or not p.Representation: continue
    try: sh = G.create_shape(s, p)
    except Exception as e: print("falha", p.GlobalId, p.is_a(), e, file=sys.stderr); continue
    v = np.array(sh.geometry.verts).reshape(-1, 3) * scale; t = np.array(sh.geometry.faces).reshape(-1, 3)
    m = trimesh.Trimesh(v, t, process=True)
    els[p.GlobalId] = (p, m)
print(len(els), "elementos com geometria; metros -> mm (x%g)" % scale, file=sys.stderr)
def cat(p):
    n = (p.Name or ""); t = p.is_a()
    if t == "IfcBeam":
        for k, c in (("Calha", "calha"), ("Rufo", "rufo"), ("Platibanda", "platibanda"), ("Portico", "portico-viga"), ("Caixa do rolo", "caixa-rolo")):
            if k.lower() in n.lower(): return c
        return "viga"
    if t == "IfcBuildingElementProxy":
        return "escada" if "scada" in n else ("reservatorio" if "eservat" in n else "proxy")
    if t == "IfcFurniture":
        return "condensadora" if "ondens" in n else ("reservatorio" if "eservat" in n else "mobiliario")
    return {"IfcWall": "parede", "IfcDoor": "porta", "IfcWindow": "janela", "IfcSlab": "piso", "IfcRoof": "cobertura", "IfcColumn": "pilar"}.get(t, t)
rows = []
ids = list(els)
for a, b in itertools.combinations(ids, 2):
    pa, ma = els[a]; pb, mb = els[b]
    lo = np.maximum(ma.bounds[0], mb.bounds[0]); hi = np.minimum(ma.bounds[1], mb.bounds[1])
    pen = hi - lo
    if (pen < tol).any(): continue
    vol = None; met = "boolean"
    try:
        if ma.is_volume and mb.is_volume:
            vol = trimesh.boolean.intersection([ma, mb], engine="manifold").volume
    except Exception: pass
    if vol is None:  # malha aberta: amostragem em grade 10 mm dentro da caixa de penetracao (paridade de raios)
        met = "amostragem"
        step = 10.0; ax = [np.arange(l + step / 2, h, step) for l, h in zip(lo, hi)]
        if np.prod([len(a_) for a_ in ax]) > 3e6: step = 25.0; ax = [np.arange(l + step / 2, h, step) for l, h in zip(lo, hi)]
        pts = np.stack(np.meshgrid(*ax, indexing="ij"), -1).reshape(-1, 3)
        try: vol = float((ma.contains(pts) & mb.contains(pts)).sum()) * step ** 3
        except Exception: vol = None
    rows.append(dict(a=a, b=b, ca=cat(pa), cb=cat(pb), na=pa.Name, nb=pb.Name, tag_a=pa.Tag, tag_b=pb.Tag, pen=[round(x) for x in pen], vol=None if vol is None else round(vol), met=met))
json.dump(rows, open(sys.argv[3] if len(sys.argv) > 3 else "/dev/stdout", "w"), ensure_ascii=False, indent=0)
