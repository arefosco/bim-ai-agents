"""Folgas P4 (ARQ R03): mobiliario x portas (zona de giro/passagem), folgas minimas de reservatorio, escada, condensadora,
platibanda e calhas contra o resto do modelo (distancia entre caixas AABB, mm). Uso: python folgas_p4.py <ifc>"""
import sys, numpy as np, ifcopenshell, ifcopenshell.geom as G
f = ifcopenshell.open(sys.argv[1]); s = G.settings(); s.set("use-world-coords", True)
B = {}
for p in f.by_type("IfcProduct"):
    if p.is_a() in ("IfcSpace", "IfcBuildingStorey", "IfcSite", "IfcBuilding", "IfcOpeningElement", "IfcVirtualElement") or not p.Representation: continue
    v = np.array(G.create_shape(s, p).geometry.verts).reshape(-1, 3) * 1000
    B[p] = (v.min(0), v.max(0))
def gap(a, b): return np.maximum(0, np.maximum(a[0] - b[1], b[0] - a[1]))
def lab(p): return "%s %s (%s)" % (p.is_a()[3:], (p.Name or "")[:30], p.Tag)
print("== mobiliario x zona de giro/passagem das portas (retangulo W x W de cada lado, z 0..2100) ==")
for d in [p for p in B if p.is_a() == "IfcDoor"]:
    lo, hi = B[d]; ext = hi - lo; t = int(np.argmin(ext[:2])); w = ext[1 - t]
    for side in (-1, 1):
        z0, z1 = lo.copy(), hi.copy()
        if side < 0: z0[t] = lo[t] - w; z1[t] = lo[t]
        else: z0[t] = hi[t]; z1[t] = hi[t] + w
        z0[2], z1[2] = 0, 2100
        for m in [p for p in B if p.is_a() == "IfcFurniture"]:
            g = gap((z0, z1), B[m]); mlo, mhi = B[m]
            pen = np.minimum(z1, mhi) - np.maximum(z0, mlo)
            if (pen[:2] > 0).all() and pen[2] > 0 and not ("Carro" in m.Name or "arro" in m.Name):
                print("  %s lado %+d x %s: penetra %d x %d mm em planta, z %d mm" % (d.Name[:28] + "/" + str(d.Tag), side, lab(m), pen[0], pen[1], pen[2]))
print("== folgas (<=150 mm) de elementos especiais ==")
esp = [p for p in B if any(k in (p.Name or "") for k in ("eservat", "scada", "ondens", "Platibanda", "Calha", "Rufo"))]
for e in esp:
    out = []
    for o in B:
        if o is e: continue
        g = gap(B[e], B[o]); d = float(np.linalg.norm(g))
        if d <= 150: out.append((d, lab(o), g.round().tolist()))
    for d, l, g in sorted(out)[:8]: print("  %s -> %s: folga %.0f mm (gap xyz %s)" % (lab(e), l, d, g))
