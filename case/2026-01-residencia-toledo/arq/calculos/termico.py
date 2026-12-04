"""Upar, CTpar e Ucob do anteprojeto (P3) - NBR 15220-2:2022 (Eq. 1 a 4, Tabelas 7 e 9, Anexo NA).

Rodar: python3 -I termico.py
Dados de material: PREMISSAS A VALIDAR com o fabricante (L-R02-03; ISO 10456 fora do acervo).
Cada camada: (nome, espessura m, lambda W/mK ou R m2K/W fixo, c kJ/kgK, rho kg/m3)
"""
RSE = 0.04                                   # Tabela 7 (todas as direções)
RSI = {"h": 0.13, "d": 0.17}                 # Tabela 7: horizontal, descendente
RU_ATICO_DESC = 0.21                         # Tabela 9: alta emissividade, fluxo descendente
R_AR100_DESC = 0.19                          # camada de ar 100 mm (diretrizes R03, Tabela 8, descendente)

ARG = ("argamassa", 0.025, 1.15, 1.00, 2000)
BLOCO_R, BLOCO_RHO, BLOCO_C = 0.14, 600, 0.92  # bloco cerâmico 14 cm: R declarado (conservador) e densidade aparente
TELHA = ("telha cerâmica", 0.012, 1.05, 0.92, 1800)
LA = ("lã mineral 50", 0.050, 0.045, 0.75, 40)
GESSO = ("gesso acartonado", 0.0125, 0.35, 0.84, 700)
PIR = ("núcleo PIR/EPS 30", 0.030, 0.035, 1.40, 30)

def R(l):  # Eq. 3
    return l[1] / l[2]

def ct(layers):  # Eq. NA.1
    return sum(l[1] * l[3] * l[4] for l in layers)

def parede(r_bloco=BLOCO_R, rho=BLOCO_RHO):
    r = RSE + R(ARG) + r_bloco + R(ARG) + RSI["h"]          # Eq. 4
    c = 2 * ct([ARG]) + 0.14 * BLOCO_C * rho
    return 1 / r, c, r                                       # Eq. 1

def cob(extra, fluxo_ar):
    r = RSE + sum(R(l) for l in extra if l is not None) + fluxo_ar + RSI["d"]
    return 1 / r, r

CASOS = {
 "Sala (22,8/30 graus), telha cerâmica + câmara 100 mm + lã 50 + gesso": cob([TELHA, LA, GESSO], R_AR100_DESC),
 "Sala sem lã (sensibilidade)": cob([TELHA, GESSO], R_AR100_DESC),
 "Quartos (16,7 graus), telha + ático > 0,30 m (Ru) + lã 50 + gesso": cob([TELHA, LA, GESSO], RU_ATICO_DESC),
 "Quartos sem lã (sensibilidade)": cob([TELHA, GESSO], RU_ATICO_DESC),
 "P3 R01 Garagem (16,7 graus) e cob. externa/lavanderia: só telha cerâmica, sem forro (não são APP; informativo, sem limite aplicável)": cob([TELHA], 0.0),
 "P3 R01 Lavanderia com forro de gesso + lã 50 (opção, se a lavanderia for tratada como APP)": cob([TELHA, LA, GESSO], R_AR100_DESC),
}

if __name__ == "__main__":
    u, c, r = parede()
    print(f"Parede externa 190: Rtot {r:.3f}  Upar {u:.2f}  CTpar {c:.0f}  (limites 3,7 e 130)")
    assert u <= 3.7 and c >= 130
    rb = 1 / 3.7 - RSE - 2 * R(ARG) - RSI["h"]
    rho_min = (130 - 2 * ct([ARG])) / (0.14 * BLOCO_C)
    print(f"  ponto de virada: R do bloco >= {rb:.3f} m2K/W; rho aparente do bloco >= {rho_min:.0f} kg/m3")
    for k, (u, r) in CASOS.items():
        print(f"{k}: Rtot {r:.3f}  Ucob {u:.2f}  (limite 2,3 com alfa <= 0,6)")
    assert CASOS["Sala (22,8/30 graus), telha cerâmica + câmara 100 mm + lã 50 + gesso"][0] <= 2.3
    assert CASOS["Quartos (16,7 graus), telha + ático > 0,30 m (Ru) + lã 50 + gesso"][0] <= 2.3
