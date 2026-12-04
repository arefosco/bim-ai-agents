"""IFC (arq R05) -> GLB web. Uso: <python do venv com IfcOpenShell> ifc2glb.py <in.ifc> <out.glb>
Y-up, metros, origem no centro do lote (IfcSite footprint). Um nó por elemento: '<categoria>__<nome>__<id>'."""
import sys, math, numpy as np, trimesh, ifcopenshell, ifcopenshell.geom as G

PAL = {  # categoria: (RGB, alpha)
 "parede": ((215,215,212), 1), "cobertura": ((190,92,60), 1), "calha_rufo": ((150,158,166), 1),
 "vidro": ((120,170,215), .35), "caixilho": ((45,48,52), 1), "porta": ((150,105,65), 1),
 "portao": ((70,72,76), 1), "piso": ((218,200,165), 1), "piso_externo": ((190,188,182), 1),
 "mobiliario": ((165,155,145), 1), "loucas": ((250,250,250), 1), "veiculo": ((95,98,104), 1),
 "concreto": ((170,170,168), 1), "reservatorio": ((60,120,190), 1), "equipamento": ((130,135,140), 1),
 "lote": ((150,175,130), 1),
}
def cat(e):
    t, n = e.is_a(), (e.Name or "")
    if t in ("IfcWall",): return "parede"
    if t == "IfcRoof": return "cobertura"
    if t == "IfcBeam": return "calha_rufo" if n.startswith(("Calha", "Rufo")) else "concreto"
    if t == "IfcColumn": return "concreto"
    if t == "IfcSlab": return "piso" if n.startswith("Piso - ") else "piso_externo"
    if t == "IfcDoor": return "portao" if n.startswith(("Portão", "Portao", "Sliding Door")) else "porta"
    if t == "IfcSanitaryTerminal": return "loucas"
    if t in ("IfcElectricAppliance", "IfcUnitaryEquipment"): return "equipamento"
    if t == "IfcTank": return "reservatorio"
    if t == "IfcRailing": return "equipamento"
    if t == "IfcWindow": return "esquadria"
    if t == "IfcFurniture":
        if "Carro" in n: return "veiculo"
        if any(k in n for k in ("Lavatorio", "Vaso", "Box", "Pia", "Tanque")): return "loucas"
        return "mobiliario"
    if t == "IfcBuildingElementProxy":
        if "Carro" in n: return "veiculo"
        return "reservatorio" if n.startswith("Reservatorio") else "equipamento"
    return None

def main(src, dst):
    f = ifcopenshell.open(src)
    ls = f.by_type("IfcSite")[0]
    poly = ls.Representation.Representations[0].Items[0].Points
    xy = np.array([p.Coordinates for p in poly]) / 1000.0  # ponytail: assume mm no IFC
    cx, cy = (xy.min(0) + xy.max(0)) / 2
    s = G.settings(); s.set("use-world-coords", True)
    sc = trimesh.Scene()
    # IFC (x,y,z)-> glTF (x, z, -y), origem no centro do lote
    R = np.array([[1,0,0,-cx],[0,0,1,0],[0,-1,0,cy],[0,0,0,1]], float)
    def add(name, c, v, fa, alpha=None):
        m = trimesh.Trimesh(v, fa, process=False); m.apply_transform(R)
        rgb, a = PAL[c]; a = a if alpha is None else alpha
        m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
            name=c, baseColorFactor=[*rgb, int(255*a)], metallicFactor=.6 if c in ("calha_rufo","portao","equipamento") else 0.,
            roughnessFactor=.7, alphaMode="BLEND" if a < 1 else "OPAQUE", doubleSided=True))
        sc.add_geometry(m, node_name=name, geom_name=name)
    for e in f.by_type("IfcProduct"):
        c = cat(e)
        if not c or not e.Representation: continue
        g = G.create_shape(s, e).geometry
        v = np.array(g.verts).reshape(-1, 3); fa = np.array(g.faces).reshape(-1, 3)
        mid = np.array(g.material_ids); nm = (e.Name or e.is_a()).replace("__", "_")
        for k in sorted(set(mid)):
            c2 = c
            if c == "esquadria":
                c2 = "vidro" if not math.isnan(g.materials[k].transparency) else "caixilho"
            sub = fa[mid == k]
            used, inv = np.unique(sub, return_inverse=True)
            add(f"{c2}__{nm}__{e.id()}", c2, v[used], inv.reshape(-1, 3))
    w, d = (xy.max(0) - xy.min(0))
    lot = trimesh.creation.box([w, d, 0.02]); lot.apply_translation([cx, cy, -0.011])  # em coords IFC; add() rotaciona
    add("lote__Lote 10x25 m__0", "lote", lot.vertices, lot.faces)
    sc.export(dst)
    print("ok", dst)

main(sys.argv[1], sys.argv[2])
