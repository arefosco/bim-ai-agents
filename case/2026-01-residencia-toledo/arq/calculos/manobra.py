#!/usr/bin/env python3
"""Manobra dos carros A e B na garagem (P2 v4). mm, sistema do BEP: x oeste, y sul, origem NE.
Modelo cinematico de bicicleta (eixo traseiro de referencia). Busca 0-1 em grade (x,y 100 mm;
theta 5 graus; esterco -d/0/+d; passo 400 mm, colisao conferida a cada 100 mm); custo = inversoes de marcha (peso 100 na rua e
calcada, 1 no lote). Evolui o cusp3.py do v3 (scratchpad, descartado): agora autocontido, com
entrada E saida, margem de folga como parametro e medicao exata da folga no fim.

Uso: manobra.py --carro A|B --sentido entrada|saida [--rear 4440 --circ 800 --xa 7760 --xb 5210
      --margem 300 --tol -100 --steer 35 --out path.json]   (saida = entrada percorrida de re)
Premissas (L-A7): rua de 6 m (y -9000 a -3000), carro 4,70 x 1,80 m, entre-eixos 2,70 m,
balancos 1,00 m e 1,00 m, esterco maximo 35 graus (raio do eixo traseiro 3,86 m), roda externa a 0,88 m
do eixo do carro; rebaixo de 3,00 m no limite oeste (x 7000 a 10000, Art. 41, par. 2).
Premissa do v3 mantida: o carro parte do meio da rua (y=-6000) ja de frente para o lote (rumo 90 +-20 graus,
x de 6000 a 11000); a saida termina nessa mesma condicao (de re). A aproximacao ao longo da rua nao e simulada.
"""
import argparse, json, math, os, sys
from collections import deque

L, W, REAR, FRONT = 2700.0, 1800.0, 1000.0, 3700.0
GX = 200.0                        # tolerancia do eixo da vaga na pose final (mm)
RES, RT = 200.0, 5.0              # grade de busca: 200 mm e 5 graus (passo de 400 mm gira >= 5 graus no raio minimo)
WHEEL = 880.0                      # distancia do eixo do carro ao bordo externo do pneu
STREET = 9000.0                    # meio-fio oposto em y = -9000
REB0, REB1 = 7000.0, 10000.0       # rebaixo de guia (3,00 m no limite oeste da testada)
CAR_L = 4700.0


def obstacles(a):
    yb = a.yb                      # face interna da parede de fundo
    ob = [(-1e5, 4310, 0, 300),    # portico/muro leste do portao (alinhamento)
          (9810, 1e5, 0, 300),     # portico/muro oeste
          (-1e5, 0, 0, 1e5), (10000, 1e5, 0, 1e5),      # divisas
          (-1e5, 4335, 3000, 1e5),                      # casa (face da parede leste da garagem; P3 R01: 190 mm, x 4335)
          (9810, 10000, 3190, yb + 190),                # parede oeste da garagem
          (4170, 10000, yb, yb + 190),                  # parede de fundo
          (-1e5, 1e5, -1e5, -STREET)]
    return ob


def parked(a, who):
    x0 = a.xa if who == 'A' else a.xb
    return (x0, x0 + W, a.rear, a.rear + CAR_L)


def corners(x, y, t, m):
    c, s = math.cos(t), math.sin(t)
    pts = [(-REAR - m, -W / 2 - m), (FRONT + m, -W / 2 - m), (FRONT + m, W / 2 + m), (-REAR - m, W / 2 + m)]
    return [(x + px * c - py * s, y + px * s + py * c) for px, py in pts]


def hit(poly, r):
    x0, x1, y0, y1 = r
    if max(p[0] for p in poly) <= x0 or min(p[0] for p in poly) >= x1: return False
    if max(p[1] for p in poly) <= y0 or min(p[1] for p in poly) >= y1: return False
    rp = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for i in range(4):
        ex = poly[(i + 1) % 4][0] - poly[i][0]; ey = poly[(i + 1) % 4][1] - poly[i][1]
        ax, ay = -ey, ex
        pa = [px * ax + py * ay for px, py in poly]; pb = [px * ax + py * ay for px, py in rp]
        if max(pa) <= min(pb) or max(pb) <= min(pa): return False
    return True


def seg_dist(p, q, r, s):
    """distancia minima entre segmentos pq e rs (2D)."""
    def ps(a, b, c):
        dx, dy = c[0] - b[0], c[1] - b[1]; d = dx * dx + dy * dy
        u = 0 if d == 0 else max(0, min(1, ((a[0] - b[0]) * dx + (a[1] - b[1]) * dy) / d))
        return math.hypot(a[0] - b[0] - u * dx, a[1] - b[1] - u * dy)
    def cross(a, b, c, d):
        o = lambda u, v, w: (v[0] - u[0]) * (w[1] - u[1]) - (v[1] - u[1]) * (w[0] - u[0])
        return o(a, b, c) * o(a, b, d) < 0 and o(c, d, a) * o(c, d, b) < 0
    if cross(p, q, r, s): return 0.0
    return min(ps(p, r, s), ps(q, r, s), ps(r, p, q), ps(s, p, q))


def poly_rect_dist(poly, r):
    if hit(poly, r): return 0.0
    x0, x1, y0, y1 = r
    rp = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    return min(seg_dist(poly[i], poly[(i + 1) % 4], rp[j], rp[(j + 1) % 4]) for i in range(4) for j in range(4))


def make_ok(a, ob, margin, tol, free_in_slot):
    def ok(x, y, t):
        if x < -12000 or x > 24000 or y < -(STREET - 500) or y > a.yb: return False
        m = margin
        if free_in_slot and y - REAR > a.rear - 100 and y > 4000: m = min(margin, 100.0)  # dentro da vaga
        p = corners(x, y, t, m)
        for r in ob:
            if hit(p, r): return False
        c, s = math.cos(t), math.sin(t)
        for ax in (0.0, L):
            for sg in (-1, 1):
                wx = x + ax * c - sg * WHEEL * s; wy = y + ax * s + sg * WHEEL * c
                if -3000 < wy < 0 and not (REB0 - tol <= wx <= REB1 + tol): return False
        return True
    return ok


def search(a, who, mode):
    other = 'B' if who == 'A' else 'A'
    ob = obstacles(a) + [parked(a, other)]
    ok = make_ok(a, ob, a.margem, a.tol, True)
    DELTA = math.radians(a.steer); STEP = 400.0
    x_slot = (a.xa if who == 'A' else a.xb) + W / 2
    slot = (x_slot, a.rear + REAR, math.pi / 2)
    key = lambda x, y, t, d: (round(x / RES), round(y / RES), round(math.degrees(t) / RT) % round(360 / RT), d)
    # premissa do v3 mantida: o carro parte da rua (y=-6000) ja de frente para o lote (rumo 90 graus +-20),
    # em qualquer x entre 6000 e 11000; a aproximacao ao longo da rua nao e simulada (L-A7)
    street = [(x, -6000.0, math.radians(h)) for x in range(6000, 11001, 250) for h in (70, 80, 90, 100, 110, 120)]
    starts = street if mode == 'entrada' else [slot]
    best, par, dq = {}, {}, deque()
    for s in starts:
        for d in (1, -1):
            if mode == 'entrada' and d == -1: continue  # parte andando para frente
            if not ok(*s): continue
            k = key(*s, d); best[k] = 0; par[k] = None; dq.append((0, s, d, k))
    found = []
    while dq:
        c, (x, y, t), d, k = dq.popleft()
        if c > best[k]: continue
        if mode == 'entrada':
            if abs(x - x_slot) <= GX and abs(((math.degrees(t) - 90 + 180) % 360) - 180) <= 5 and \
               a.rear + REAR - 150 <= y <= a.rear + REAR + 150:
                found.append((c, k, (x, y, t, d))); break
        else:
            hd = math.degrees(t) % 360
            if y <= -5900 and 65 <= hd <= 115 and 6000 <= x <= 11000:
                found.append((c, k, (x, y, t, d))); break
        for nd in (1, -1):
            cc = c + ((1 if y >= -100 else 100) if nd != d else 0)
            for dl in (-DELTA, 0.0, DELTA):
                ok_all = True
                for q in (0.25, 0.5, 0.75, 1.0):
                    sp = nd * STEP * q
                    if dl == 0:
                        nx = x + sp * math.cos(t); ny = y + sp * math.sin(t); nt = t
                    else:
                        R = L / math.tan(dl); dd = sp / R
                        nx = x + R * (math.sin(t + dd) - math.sin(t)); ny = y - R * (math.cos(t + dd) - math.cos(t)); nt = t + dd
                    if not ok(nx, ny, nt): ok_all = False; break
                nk = key(nx, ny, nt, nd)
                if ok_all and cc < best.get(nk, 1e9):
                    best[nk] = cc; par[nk] = (k, (x, y, t, d))
                    (dq.appendleft if nd == d else dq.append)((cc, (nx, ny, nt), nd, nk))
    if not found: return None
    c, k, cur = found[0]; path = [cur]
    while par[k] is not None:
        k, cur = par[k]; path.append(cur)
    path.reverse()
    return path


def densify(path, step=25.0):
    """poses a cada ~25 mm ao longo dos arcos (mesmo modelo cinematico)."""
    out = [path[0][:3]]
    for (x0, y0, t0, d0), (x1, y1, t1, d1) in zip(path, path[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) / step))
        for i in range(1, n + 1):
            u = i / n; out.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, t0 + (t1 - t0) * u))
    return out


def medir(a, who, path):
    other = 'B' if who == 'A' else 'A'
    ob = obstacles(a) + [parked(a, other)]
    mc, ws, pt = 1e9, 1e9, None
    for x, y, t in densify(path):
        p = corners(x, y, t, 0)
        for i, r in enumerate(ob):
            if r[3] < -100 and r[2] < -1000: continue
            d = poly_rect_dist(p, r)
            if d < mc: mc, pt = d, (round(x), round(y), round(math.degrees(t)), i)
        c, s = math.cos(t), math.sin(t)
        for ax in (0.0, L):
            for sg in (-1, 1):
                wx = x + ax * c - sg * WHEEL * s; wy = y + ax * s + sg * WHEEL * c
                if -3000 < wy < 0: ws = min(ws, wx - REB0, REB1 - wx)
    cus = [path[i] for i in range(1, len(path)) if path[i][3] != path[i - 1][3]]
    return dict(folga_min_mm=round(mc), onde=pt, roda_na_faixa_mm=round(ws),
                inv_rua=sum(1 for p in cus if p[1] < -100), inv_lote=sum(1 for p in cus if p[1] >= -100))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--carro', default='B'); ap.add_argument('--sentido', default='entrada')
    ap.add_argument('--rear', type=float, default=4440); ap.add_argument('--circ', type=float, default=800)
    ap.add_argument('--xa', type=float, default=7760); ap.add_argument('--xb', type=float, default=5210)
    ap.add_argument('--margem', type=float, default=300); ap.add_argument('--tol', type=float, default=-100)  # tol<0: roda >= |tol| mm para dentro do rebaixo
    ap.add_argument('--steer', type=float, default=35); ap.add_argument('--out', default='')
    a = ap.parse_args()
    a.yb = a.rear + CAR_L + a.circ
    p = search(a, a.carro, 'entrada')
    if p is not None and a.sentido == 'saida':   # saida = trajetoria de entrada percorrida de re (reversibilidade cinematica)
        p = [(x, y, t, -d) for x, y, t, d in reversed(p)]
    res = dict(carro=a.carro, sentido=a.sentido, rear=a.rear, yb=a.yb, xa=a.xa, xb=a.xb, margem_busca=a.margem, tol=a.tol)
    if p is None: res['resultado'] = 'sem trajetoria'
    else:
        res.update(medir(a, a.carro, p)); res['poses_inversao'] = [(round(q[0]), round(q[1]), round(math.degrees(q[2])) % 360, q[3]) for q in
            [p[0]] + [p[i] for i in range(1, len(p)) if p[i][3] != p[i - 1][3]] + [p[-1]]]
        if a.out: json.dump([[round(q[0]), round(q[1]), round(math.degrees(q[2]), 1), q[3]] for q in p], open(a.out, 'w'))
    print(json.dumps(res))


if __name__ == '__main__':
    main()
