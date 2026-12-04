# Parecer de revisão P5 (revisão normativa) — anteprojeto arquitetônico P3A R04 — 2026-01-residencia-toledo — 2026-12-01

Revisor independente. Fiz só leitura e não escrevi nada fora de `revisao/`. O escopo do piloto é só arquitetura (#2, #106). Estrutural, MEP, HVAC e Incêndio estão fora: o que depende dessas disciplinas aparece como **pendência**, não como NC.

## Escopo

| Fonte | Arquivos | Commit |
|---|---|---|
| Arquitetônico (branch `arquitetonico`) | `arq/memorial-descritivo.md` (cabeçalho, seções P3 R04, R03, R02.1, R02 e R01, §1 a §11); `arq/quantitativos.csv`; `arq/esquadrias.csv`; `arq/calculos/termico.py` (constantes, equações e asserts refeitos à mão), `quantitativos.py` (tratamento de room), `manobra.py` e `esquadrias.py` (só pelo memorial); `arq/plantas/ARQ-01` a `ARQ-04_*_P3A_R04.png` abertas; `ARQ-05` e o PDF de 5 folhas não foram abertos um a um; `arq/modelo/arq.bimc`, aberto só para leitura (`open`, `inspect_model`, `query_elements` de windows, doors, walls, roofs, beams, structuralcolumns, `schedule` de rooms, doors, windows e floors, `render` do Corte AA); `arq/modelo/2026-01-residencia-toledo_arq_P3A_R04.ifc` (IFCCLASSIFICATION, IFCRELASSOCIATESCLASSIFICATION, IFCSPACE e Qto) | 57abf1e |
| Gerência (`main`) | `decisoes.md` (#1 a #133), `portoes.md`, `bep.md` R02 (§6, tabela 3E/4A), `federado/verificacao-P3-arq.md`, `federado/relatorio-interferencias-P4.md`, `00-briefing/legislacao.md`, `diretrizes-projeto.md` | 91bf46f |
| Pareceres anteriores | `revisao/parecer-P2-v6.md`, `-v7.md`, `-v9.md` | — |
| Checklist | `memoria/checklist-revisor.md` | — |

**Itens lidos com `ler_item` nesta revisão:** CODIGO DE OBRAS TOLEDO, Art. 41, Art. 44, Art. 76, Art. 77, Art. 90 e Art. 215 (Anexos I, II, IV e VI); Zoneamento Toledo, Art. 71; NBR 15575-1:2025, item 16.1.1; NBR 15575-4/Em1-Em2:2021, item 14 (Tabelas 13 e 14); NBR 15575-5/Em1:2025, p.7 (Tabela 5); NBR 5626:1998, item 18 (5.6.7.1 a 5.6.7.5); NBR 6492:2021, itens 4.5 e 5.5.1 (com 5.5.2); NBR 16752:2020, item 4.2 (Tabela 4). **Por busca:** NBR 5626:1998, item 10 (5.2.5.1); NBR 15965-5:2022, item 6.2.6 (3E 40 02). Os itens dos pareceres P2 (Art. 49, 96, Zoneamento Art. 73, NBR 15575-1:2025, item 11.4) não mudaram.

## Contagem

| Severidade | Qtd. |
|---|---|
| IMPEDITIVA | **0** |
| MAIOR | 1 |
| MENOR | 2 |
| OBSERVAÇÃO | 18 (inclui os riscos aceitos) |

## Verificações refeitas a partir do modelo

| Tema | Exigência | Modelo R04 | Resultado |
|---|---|---|---|
| TO / CA / TP (ZR1, #74) | TO ≤ 70%, CA ≤ 1,0, TP ≥ 15% (`legislacao.md`, Anexo XXIII) | ARQ-01: projeção ≈ 106,9 m² (TO 42,8%), CA 0,43, permeável 118,37 m² (47,3%). No pior caso conferido pelo revisor, descontando também passeio e rampa: ≈ 36% | atende, com folga |
| Recuo frontal 3,00 m | Anexo XXIII | garagem: paredes e viga-platibanda a partir de y 3000 (margem 0); sala a 4,75 m; beiral da sala em y 3950 | atende; pórtico no recuo: risco aceito (OBS-01) |
| Afastamentos com abertura (Zoneamento Toledo, Art. 71, II; CODIGO DE OBRAS TOLEDO, Art. 90, par. único) | ≥ 1,50 m | P01 x 1520 a 2420: **1,52 m**; J01 x 2520 a 4045: 2,52 m; J02 x 1550 a 2800: 1,55 m; J04: 3,23 m; J03: 2,29 m (O); J05/J06: 5,67 m (O); P08: 3,05 m (O); **P09 x 7590 a 8490: 1,51 m (O)** | atende; margens pequenas (OBS-12) |
| Áreas, círculo inscrito, iluminação e ventilação (Art. 215, Anexo IV; abertura = vão, #111) | sala 1/6 e 1/12; 1º quarto 9,00 m² e Ø 2,40; demais quartos 6,00 m² e Ø 2,00; banheiro 2,00 m², Ø 1,00, 1/8 e 1/16; lavanderia 2,00 m², Ø 1,20, 1/8 e 1/14 | Sala 25,71 m² (6,50 x 3,955): J01 1,525 x 2,35 = 3,584 m² + J05/J06 1,20 m² = **4,784 ≥ 4,285 (+11,6%)**; ventilação 1,792 + 1,08 = 2,872 ≥ 2,143. Quarto 1 10,93 m² (3,77 x 2,90): J03 2,10 ≥ 1,822; 1,05 ≥ 0,911. Quarto 2 9,99 m² (3,77 x 2,65): J02 1,875 ≥ 1,665; 0,94 ≥ 0,833. Banheiro 3,54 m² (2,36 x 1,50): J04 0,60 ≥ 0,443; 0,54 ≥ 0,221. Lavanderia 3,18 m² (2,42 x 1,31): P08 0,55 ≥ 0,398; 0,30 ≥ 0,227. Circulação 1,91 m², menor que 12 m (nota 6) | atende |
| Acesso de veículos (Art. 41, I, II, III b, § 2º, § 4º; Art. 44, § 2º) | calçada ≥ 3 m e de 2% a 5%; rebaixo ≤ 3,00 m num limite da testada; portão sem abrir sobre a calçada | calçada de 3,00 m a 2,5% (−0,275 a −0,35); rebaixo x 7000 a 10000 (limite oeste); PG02 de enrolar, por dentro; PG01 abre para dentro | atende; vão do portão de 5,50 m: risco aceito #88 (OBS-02) |
| Águas pluviais (Art. 76, Art. 77) | nada sobre o vizinho nem sobre a calçada; nada na rede de esgoto | empenas (sem beiral) nas divisas leste (roofs 100232, 100233) e oeste (100234); calhas internas na garagem; ladrão para dentro do lote; condutores e caixa de infiltração são premissa do MEP | atende em anteprojeto; detalhes em OBS-13 e pendência MEP |
| Pé-direito (NBR 15575-1:2025, item 16.1.1) | 2,50 m; ≥ 80% do teto inclinado ou com saliências no mínimo; o restante ≥ 2,30 m | sala: 2,73 m junto à parede sul; quartos e banheiro: forro a 2,70 m; garagem: 2,54 m; lavanderia: face inferior da telha a +2,51 nos beirais, **mas as calhas 100582 e 100677 ficam dentro do ambiente com fundo a +2,33/+2,35, sobre 0,718 m² de 3,18 m² (22,6%)** | **NC-P5-01** (lavanderia) |
| Upar / CTpar, zona 3A (NBR 15575-4/Em1-Em2:2021, item 14, Tabelas 13 e 14) | Upar ≤ 3,7 (α ≤ 0,6, zonas 3 a 8); CT ≥ 130 | conta refeita: Rt = 0,04 + 2 x 0,0217 + 0,14 + 0,13 = 0,353 → **2,83**; CT = 100 + 77 = **177** | atende (premissas de λ, R e α: OBS-05) |
| Ucob (NBR 15575-5/Em1:2025, p.7, Tabela 5) | ≤ 2,3 (zonas 3 e 4, com subdivisões, α ≤ 0,6) | sala: Rt = 0,04 + 0,011 + 0,19 + 1,111 + 0,036 + 0,17 = 1,558 → **0,64**; quartos **0,63**; sem a lã: 2,24 e 2,14 | atende |
| At da sala (Tabela 16) | ≤ 4,0 m² no simplificado | **4,784 m²** | risco aceito (#98), OBS-04 |
| Reservatório (NBR 5626:1998, 5.6.7.2 a 5.6.7.4; 5.2.5.1) | abertura de 600 mm; espaço para manutenção; recomenda-se 450 mm (≤ 1 000 L) até obstáculos permanentes; 24 h de consumo | caixa x 4785 a 7135, y 10580 a 11430, topo +3,57: 0,45 m da parede 100452 (x 4335) e da platibanda 100241 (y 10130); 0,615 m da escada (x 7750); tampa de Ø 0,60 declarada; 1 000 L ≥ 600 L/dia (premissa) | atende (o 5.6.7.4 é recomendação); OBS-14 |
| Classificação NBR 15965 × BEP R02 §6 (IFC R04) | códigos da tabela do BEP | `IFCCLASSIFICATION` 'NBR 15965-5' 2022 e 'NBR 15965-6' 2022; 18 referências 3E e 6 referências 4A; 14 paredes 3E 14 02, 2 muros 3E 02 10 04, 4 coberturas 3E 14 04 02 10, 10 calhas 3E 40 02, 2 rufos 3E 14 04 02, 4 pilares 3E 12 10 02 02, viga e platibanda 3E 12 06 02, caixa do rolo e PG02 3E 20 02 02 08, 6 portas de giro 3E 20 02 02 04, 3 de correr 3E 20 02 02 02, 6 janelas, 10 pisos 3E 16 02, rampa 3E 08 06 02, escada 3E 08 06 04, reservatório 3E 36 12, condensadora 3E 50 06 04, 30 móveis 3E 56 04, 7 IFCSPACE com 4A conforme o BEP | atende (3E 40 02 conferido no texto da norma) |

## Não conformidades

| ID | Gravidade | Documento/local | Exigência (norma:ano, item) | Encontrado | Responsável | Status |
|---|---|---|---|---|---|---|
| NC-P5-01 | **MAIOR** | `arq.bimc` / IFC R04: room 05 Lavanderia (x 4335 a 6760, y 10130 a 11440); calhas 100582 (x 4400 a 6760, y 10130 a 10280, topo +2,440 a +2,428) e 100677 (x 4335 a 6760, y 11290 a 11440, topo +2,450 a +2,438), altura de 100 mm; cortes CC e DD | NBR 15575-1:2025, item 16.1.1: pé-direito ≥ 2,50 m; em tetos "contendo superfícies salientes", "devem ser mantidos pelo menos 80 % da superfície do teto" no mínimo, e o restante desce até 2,30 m | Ao mover as calhas no R04 (NC-1 do P4), elas saíram da linha das paredes e foram para **dentro** da lavanderia, abaixo da telha aparente (face inferior a +2,51). A altura livre sob elas é de **2,33 a 2,35 m**, numa faixa de 0,718 m², isto é, **22,6% do teto (mais que os 20% admitidos): só 77,4% ficam com 2,50 m ou mais**. O memorial (P3 R04, NC-1) diz que as calhas ficam "sob a telha da cobertura externa" e não avalia o pé-direito. A lavanderia não está entre as exceções do item (vestíbulos, halls, corredores, sanitários, despensas). Não é impeditiva: o déficit é pequeno (2,6 pontos percentuais), não muda partido, área nem índice, e vem da posição de um elemento que o próprio memorial chama de detalhe a resolver no executivo. É maior porque é desvio de requisito obrigatório visível no modelo e nos cortes. O mesmo deslocamento leva a calha 100581 para dentro da sala, abaixo do forro (ver OBS-07) | arquitetonico | aberta: plano a aceitar pelo Gerente de projeto |
| NC-P5-02 | MENOR | Pranchas ARQ-01 a ARQ-04 R04 | NBR 6492:2021, item 5.5.1 (5.5.2): no anteprojeto, a) implantação com "eixos do projeto com respectivo ponto de referência"; c) planta dos pavimentos com "cotas gerais e cotas de nível principais"; d) planta de cobertura com "sentido de escoamento das águas pluviais e inclinação, cotas gerais e cotas de nível principais"; e) cortes com "cotas gerais e cotas de nível principais, eixos do projeto" e a inclinação da cobertura | (a) o modelo não tem eixos (`inspect_model` sem grid) e nenhuma prancha os mostra; (c) a ARQ-02 não tem cotas de nível (as cotas de nível estão só na ARQ-01); (d) a ARQ-03 não tem setas de escoamento nem cotas (gerais ou de nível): o escoamento e as cotas estão só em texto, afastado dos elementos; (e) os cortes da ARQ-04 só trazem chamadas de nível: não há cotas gerais (linhas de cota), eixos nem a indicação gráfica da inclinação | arquitetonico | aberta |
| NC-P5-03 | MENOR | Carimbo das 5 pranchas R04 | NBR 6492:2021, item 4.5: 4.5.1 g) "autoria do desenho e do projeto"; 4.5.2 "próximos do carimbo, localizados acima deste, devem constar": b) escala gráfica, d) descrição da revisão | O carimbo não tem campo de autoria. Não há escala gráfica e não há descrição da revisão (só "REV R04"). Os demais campos de 4.5.1 estão presentes (empresa, cliente/obra, título, número, escala, data e local, revisão). O responsável técnico está em branco por decisão do fluxo (até o P6), ver OBS-16. Margens da folha A2 conferidas na imagem: ≈ 20 mm à esquerda e ≈ 10 mm nos outros lados (NBR 16752:2020, item 4.2, Tabela 4): atende | arquitetonico | aberta (fecha também parte da L-A29) |

## Correções do P4 (NC-1 a NC-8, #131) e transpasse do muro 100676

| NC P4 | Status | Evidência no modelo R04 |
|---|---|---|
| NC-1 (calhas × paredes/telha) | **fechada como interferência, com efeito colateral** | 100581 (y 11365, x 190 a 4145), 100677 (4335 a 6760), 100678 (6950 a 9660), 100582 (y 10205, 4400 a 6760) e 100679 (6950 a 9660); interrompidas nas paredes 100452 e 100243; 10 trechos somam 44,62 m (Σ dos `length` = 44,605 m, inclinados). Como ficaram fora das paredes, passaram a ficar **sob as coberturas e dentro dos ambientes**: NC-P5-01 e OBS-07 |
| NC-2 (topos de parede) | **parcial** | `attach_top` no roof 100233 em 100237, 100238, 100239, 100244, 100245, 100246 e 100522 (alturas de 2,79 a 3,46 m); 100236 termina em y 11440. **O par telha 100232 × parede 100451 (0,026 m³ no P4) não foi tratado**: o memorial diz "100451 não alterada"; a parede tem 3 600 mm e o roof 100232 cobre x 0 a 4310, y 3950 a 11440, ou seja, passa por cima da parede 100451 (x 4145 a 4335, y 3000 a 4845) no trecho x 4145 a 4310, y 3950 a 4845. A 100451 e a 100243 têm `attach_top` com altura nominal (3 600 e 3 000), e o revisor não consegue dizer se o recorte acontece: o Gerente BIM deve reconferir no R04 (OBS-08) |
| NC-3 (escada × telha) | fechada | `shaft` 100680 de 100 x 500 mm na telha 100234 (x 7750 a 7850, y 10650 a 11150); colarinho declarado, Estrutural |
| NC-4 (caixa do rolo) | fechada | beam 100312 de x 4310 a 9810, igual ao vão livre entre os pilares 100309 (x 4120 a 4310) e 100310 (x 9810 a 10000) |
| NC-5 (muro × pilares) | fechada | muro 100248 de x 0 a 4120 (encosta na face do pilar 100309); novo trecho 100676 de x 4305 a 9815 |
| NC-6 (calha × pilar) | fechada | calhas 100678 e 100679 terminam em x 9660 = face dos pilares 100313 e 100314 (x 9660 a 9810) |
| NC-7 (estante × parede) | fechada pelo memorial | estante 100281 em x 3890 (folga de 5 mm); não reconferida pelo revisor no modelo (OBS-17) |
| NC-8 (cama × giro da P05) | fechada pelo memorial | cama 100298 em y 13080 (folga de 55 mm); não reconferida (OBS-17) |
| R-1 (plataforma × telha) | fechada | roof 100234 com offset de −490; cumeeira de face inferior a +2,707; face superior ≈ +2,863 contra a base da plataforma a +2,92: **folga de 57 mm**, como no memorial |

**Transpasse de 5 mm do muro 100676 (pedido de avaliação).** Modelo: muro de 140 mm em y 0 a 140, de x 4305 a 9815, entre os pilares 100309 (face em x 4310) e 100310 (face em x 9810). **O transpasse é de 5 mm em cada pilar, não "3 mm a 5 mm"** como diz o memorial. Volume dentro de cada pilar: 0,005 x 0,14 x 1,80 = 0,0013 m³. O PG02 (5 500 x 2 400) está hospedado num muro de 1,80 m de altura, então a área líquida do trecho é de 5,51 x 1,80 − 5,50 x 1,80 = **0,018 m²**, toda dentro dos pilares. Isso confere com o `quantitativos.csv` (muro 5,63 m² = 100248, com 4,12 x 1,80 − PG01 1,80 = 5,616, mais 0,018). **Avaliação:** não há exigência normativa envolvida. O valor fica abaixo da tolerância de 10 mm do BEP §8 (que é convenção do time sem fonte, L-10/#132), o efeito no quantitativo é desprezível (0,3% do muro) e o trecho só existe para hospedar o portão. **Aceitável em P3A, como observação** (OBS-09). No executivo, o Gerente BIM decide se o hospedeiro fica como `IfcWall` de área quase nula ou se troca por outro recurso.

## Atendimento às decisões do cliente

| Decisão | Situação no R04 |
|---|---|
| #74 ZR1, sem consulta prévia (ZEIS/PMHIS: risco aceito) | parâmetros da ZR1 atendidos; OBS-03 |
| #76, #87 portão no alinhamento, de enrolar, sem invadir a calçada | atende (Art. 44, § 2º) |
| #88 Art. 41, § 4º (rebaixo de 3,00 m × vão de 5,50 m) | risco aceito; OBS-02 |
| #93 (NC-03) pórtico e caixa do rolo no recuo; cobertura a 0,19 m da divisa | risco aceito em vigor; OBS-01 |
| #98 split hi-wall; At > 4,0 m² | At = 4,784 m²; condensadora modelada (100531); OBS-04 |
| #99, #100 sinalização (Art. 96, Subseção II) | removida; resta citação do Art. 96, § 3º como limite na ARQ-01 (OBS-11) |
| #107 J01 de 1,525 x 2,35 m, 100 mm de parede de cada lado, P01 a 1,52 m | **cumprida no modelo** (J01 x 2520 a 4045; P01 x 1520 a 2420; paredes de 100 mm), no `esquadrias.csv` e na ARQ-02; **o corpo do memorial (§4) ainda traz 1570 x 2300 / 3,611 m² e paredes de 80 e 75 mm** (OBS-10) |
| #108 telha cerâmica em toda a casa, 30% como premissa | cumprida (4 coberturas cerâmicas); premissa L-A32, OBS-05 |
| #109 platibanda nos 4 lados (+3,60) com calhas internas | cumprida (100240, 100241, 100451, viga 100586; calhas 100587/100588); L-A37, OBS-13 |
| #110 portas de giro de 0,80 m | cumprida (P05 a P08, 800 mm) |
| #111 iluminação contada pelo vão | aplicada nas contas acima |
| #112 nível 0 = piso da casa; níveis em metros com sinal | cumprida nas pranchas (L-A38) |
| #113 reservatório de 1 000 L sobre a lavanderia, escada marinheiro, linha de vida | cumprida (100591/escada 100665/`shaft` 100680); linha de vida como premissa (L-A41), OBS-05 e OBS-14 |
| #114 BEP R02 | classificação conforme (tabela acima) |
| #131 NC-1 a NC-8 | ver quadro acima: NC-2 parcial; NC-1 gera a NC-P5-01 |

## Observações (não são NC)

| ID | Tema | Registro |
|---|---|---|
| OBS-01 | **Risco aceito (#93)**: pórtico e caixa do rolo no recuo frontal (y 0 a 595) e cobertura externa a 0,19 m da divisa oeste | sem mudança; a empena oeste (sem beiral) melhora o risco da cobertura; reavaliação do responsável técnico antes de protocolar |
| OBS-02 | **Risco aceito (#88)**: Art. 41, § 4º | rebaixo de 3,00 m (x 7000 a 10000) contra um vão de portão de 5,50 m |
| OBS-03 | **Risco aceito (#74)**: ZEIS/PMHIS (L-A21) | sem mudança |
| OBS-04 | **Risco aceito (#98)**: At da sala = **4,784 m² > 4,0 m²** (NBR 15575-4/Em1-Em2:2021, item 14, Tabela 16), coberto pela premissa do split | Upar, CTpar e Ucob atendem sem acionar a premissa; Pt dos quartos de 19,2% e 18,8% |
| OBS-05 | **Premissas aceitas**: telha cerâmica a 30% (#108, L-A32), λ, R e ρ de fabricante e α ≤ 0,6 sem laudo (L-A35), linha de vida no lugar de guarda-corpo (#113, L-A41) | sensibilidades: Upar vale enquanto R do bloco ≥ 0,057 m²K/W; CTpar, enquanto ρ ≥ 233 kg/m³; Ucob sem a lã chega a 2,24 (3% abaixo do limite); se a inclinação passar de 30%, a folga de 57 mm entre plataforma e telha desaparece (R-1) |
| OBS-06 | **Área da sala ausente no IFC e no CSV** | O `IFCSPACE` '01 Sala/Cozinha' (#1328) do IFC R04 **não tem `NetFloorArea`** (os outros 6 têm, inclusive a garagem). Por isso o `quantitativos.csv`, linha 10, traz "01 Sala/Cozinha; m2; **0.00**" (`quantitativos.py` grava 0 sem aviso). Isso contradiz o memorial §11 ("Áreas do quadro, do `quantitativos.csv` (do IFC) e deste memorial: 25,71 ...") e o quadro da ARQ-02 (25,71). É o maior ambiente da casa. Corrigir antes do P6 |
| OBS-07 | **Calhas sob as coberturas, dentro dos ambientes** | A calha 100581 (y 11290 a 11440, x 190 a 4145, topo +2,66) fica **dentro da sala, abaixo do forro** (+2,73 junto à parede sul; ver o Corte AA renderizado pelo revisor). As calhas 100582, 100677, 100678 e 100679 ficam sob a telha 100234 e não no beiral. Com o topo abaixo da face inferior da telha, a captação depende de detalhe não modelado. O memorial declara "passagem/trespasse a prever no executivo", mas não diz que a calha de encontro fica dentro da sala. Coerência funcional para o executivo e o MEP |
| OBS-08 | NC-2 do P4 parcial | par 100232 × 100451 sem tratamento nem justificativa no memorial; reconferir 100451 e 100243 (`attach_top` com altura nominal) no clash do R04 |
| OBS-09 | Muro 100676 | transpasse de 5 mm em cada pilar, aceitável (ver acima); corrigir "3 mm a 5 mm" no memorial |
| OBS-10 | **Corpo do memorial desatualizado** | §4: J01 "3,611" / total "4,811" / "+12,3%", "Janela - Correr 1570x2300" (OBS-13) e paredes de "80 mm" e "75 mm" (OBS-09), contra 1525 x 2350, 3,584, 4,784, +11,6% e 100 mm no modelo, no R01 e na #107. §1: "TO 44,6%, projeção 111,49 m²", contra 42,8% e 106,9 m² no R02 e na ARQ-01. §2: "3° (5,2%) da cobertura externa" e "telha metálica: emitância" (não há mais telha metálica). §3: "condutor C1 em x 4250", "Rufo ... 7,06 m" (o modelo e o CSV têm 13,10 m) e "folga de 0,19 m entre a telha da garagem e a jamba sul da J06" (R02: 0,74 m). §6: lavanderia "com telha termoacústica". §9: "C1 a C6" (R04: C1 a C8; ARQ-01: C1 a C7). O cabeçalho diz que as seções R prevalecem, mas §1 a §11 são o corpo vigente e se contradizem |
| OBS-11 | Pranchas: textos | ARQ-01: "PISTA DE ACESSO i = 4,5% (máx. 5%, **Art. 96, § 3º**)" aplica como limite um dispositivo da Subseção II (multifamiliares), que o próprio projeto declarou não aplicável (#100); deve ser citado só como referência. ARQ-03: "CALHA 1 ... condutor C1 (x 4250)", contra o R04 |
| OBS-12 | Margens nulas ou pequenas | Art. 90: P01 a 1,52 m (+20 mm), **P09 a 1,51 m (+10 mm, porta cega de correr na parede 100241)**, J02 a 1,55 m; recuo frontal da garagem com margem 0 (y 3000); pé-direito da lavanderia a +2,51 nos beirais (+10 mm). Qualquer ajuste de vão, marco ou cota no executivo tira a conformidade |
| OBS-13 | Divisas | (a) Platibanda e parede da garagem de 3,60 m na divisa oeste (face externa em x 10000, L-A37): a busca no Código e no Zoneamento só devolveu altura de muro para oficinas (CODIGO DE OBRAS TOLEDO, Art. 121, V); confirmar na prefeitura. (b) Art. 76: o chapim da platibanda na divisa e os arremates das empenas das coberturas 100232 e 100233 na divisa leste (x 0) precisam de caimento para dentro e não podem passar da divisa: detalhe do executivo. (c) O trecho de 95 mm do beiral norte da sala e do beiral sul dos quartos junto à divisa leste (x 0 a 95) fica sem calha; a água cai dentro do lote, junto à divisa |
| OBS-14 | Reservatório | 0,45 m da parede 100452 e da platibanda 100241 (mínimo recomendado para ≤ 1 000 L, NBR 5626:1998, 5.6.7.4, que é recomendação: "Recomenda-se"). Na face sul, a borda da caixa (y 11430) fica a 10 mm da borda da cobertura dos quartos, cuja telha está ≈ 0,14 m abaixo do fundo da caixa: a manutenção por esse lado exige pisar na telha. Faixa útil só a oeste (0,61 m). Capacidade de 1 000 L ≥ 600 L/dia (premissa de 150 L/pessoa/dia, L-A40) |
| OBS-15 | Legibilidade | textos sobrepostos: ARQ-01 ("GARAGEM coberta ... 2 sedãs" sobre "FACHADA OESTE (DIVISA)"; "Lote 10 x 25 m" sobre "FACHADA LESTE (DIVISA)"); ARQ-02 ("05 Lavanderia" sobre a etiqueta P08; "CALÇADA COBERTA" sobre a parede) |
| OBS-16 | Responsável técnico e CREA/CAU em branco | aceito até o P6 (NBR 6492:2021, 4.5.1 h); preencher antes de qualquer emissão |
| OBS-17 | NC-7 e NC-8 do P4 | o revisor não as reconferiu no modelo; recomenda-se rodar de novo `federado/folgas_p4.py` e `clash_p4.py` sobre o IFC R04 (Gerente BIM) |
| OBS-18 | Sensibilidade ao caixilho (#111) | pelo vidro líquido, a sala ficaria −3,5% abaixo do 1/6; a conformidade depende de a prefeitura medir pelo vão (decisão do cliente registrada) |

## Citações incorretas ou revogadas

- **Conferidas, corretas:** CODIGO DE OBRAS TOLEDO, Art. 41, 44, 76, 77, 90 e 215 (Anexo IV); Zoneamento Toledo, Art. 71; NBR 15575-1:2025, item 16.1.1; NBR 15575-4/Em1-Em2:2021, item 14 (11.2.1, Tabela 13: 3,7 para α ≤ 0,6 nas zonas 3 a 8; Tabela 14: ≥ 130); NBR 15575-5/Em1:2025, p.7, Tabela 5 (2,3 nas zonas 3 e 4, com subdivisões); NBR 5626:1998, 5.6.7.2, 5.6.7.3 e 5.6.7.4; NBR 15965-5:2022, item 6.2.6 (3E 40 02); NBR 6492:2021, itens 4.5 e 5.5.1.
- **Aplicação incorreta (sem NC):** Art. 96, § 3º usado como limite na ARQ-01 (OBS-11). NBR 5626:1998, 5.6.7.4 tratado como "distância mínima" quando o texto diz "Recomenda-se" (o projeto atende de qualquer forma).
- **Edição:** a NBR 5626:1998 é a única no acervo, e o memorial registra que a de 2020 está fora (L-A39). Como o MCP não indica vigência, o revisor não consegue confirmar se a edição de 1998 é a vigente. O reservatório fica em anteprojeto e é de dimensionamento do MEP (fora do escopo): sem NC; reconferir quando a NBR 5626:2020 entrar no acervo.
- NBR 10844 [1989], item 6: citada por busca, sem `ler_item` (o memorial declara isso); não sustenta exigência neste parecer.
- NBR 15575-1:2025, item 3.1 (definição de "abertura"): não reconferido nesta rodada; usado pelo memorial só como referência, sem efeito na conformidade.
- Nenhuma citação de norma revogada pelo acervo (NBR 15575-1:2013 e 15575-5:2013 não aparecem).

## Lacunas normativas

- **NBR 16752:2020, item 5.3 (legenda):** o texto do acervo não é legível (5.3.1 e 5.3.2 vazios). Os campos foram conferidos pela NBR 6492:2021, item 4.5. **L-A29 passa a parcial:** 4.5 e 4.2 lidos neste parecer; falta o conteúdo da legenda da 16752.
- Altura de muro ou parede cega na divisa (residencial): nada no acervo municipal (L-A37).
- Definição de "abertura" no Código de Toledo (L-A26); NBR 5626:2020 (L-A39); NBR 14718 e NR-35 (L-A33, L-A41); ISO 10456 (L-A35); NBR 15575-4:2025 (L-R03-02); Código Civil (#103); tolerância de interferência (L-10, #132): sem mudança.

## Incoerências modelo × planta × memorial × quantitativo

| Item | Modelo R04 | IFC / CSV | Prancha | Memorial |
|---|---|---|---|---|
| Área da sala | 25,71 m² | **sem Qto / 0,00** | 25,71 | 25,71 (§11 afirma que o CSV confere) |
| J01 | 1525 x 2350, peitoril 550 | 1525 x 2350 | 1525 x 2350 | R01 correto; **§4: 1570 x 2300 / 3,611** |
| Paredes ao lado da J01 | 100 mm | — | nota do corte AA: 100 mm | R01: 100 mm; **§4 e §9: 80 e 75 mm** |
| TO | — | — | 42,8% | R02 42,8%; **§1: 44,6%** |
| Rufo | 2 un, 13,10 m | 13,10 m | — | **§3: 7,06 m** |
| Transpasse do muro 100676 | 5 mm em cada pilar | — | — | "3 mm a 5 mm" |
| Calha 1 / C1 | ponta em x 4145 | — | **ARQ-03: C1 em x 4250** | R04: rente à parede; **§3: x 4250** |
| Cobertura cerâmica 150 mm | 3 un | 90,00 m² | — | R02/R03: 90,09 m² (R04: −0,04 na 100234; diferença residual de 0,05 m² não explicada) |
| Amostra que confere | rooms (7), portas (10), janelas (6) com marca, tipo, dimensões e 3E; paredes 190 (11 un) e 140 (3 un) 165,94 e 23,70 m²; muro 5,63 m²; calhas 10 un, 44,62 m; mobiliário 30 un; posições de P01, J01, J02, J03 e P09 | = | = | = |

## Pendências fora do escopo (para o P6 ou para a fase em que a disciplina entrar)

- **Estrutural:** vergas e contravergas (J01 com 0,25/0,17 m sob o telhado); trechos de 100 mm entre P01, J01 e a parede oeste; estrutura do telhado (tesouras, terças); pórtico (pilares 190 x 400, viga) e viga-platibanda de 190 x 1200 com vão de 5,475 m; plataforma do reservatório (≈ 21 kN, ≈ 4,9 kN/m²) apoiada nas paredes 100452, 100241, 100243 e 100239 (topo a +2,79, abaixo da base da plataforma a +2,92: chapim ou pilarete) e pilaretes no balanço oeste; colarinho e rufo da abertura da escada (`shaft` 100680); parede 100452 sob a empena de 4,5 m; fundações (sem sondagem; NBR 6122, NBR 6484 e NBR 8036 fora do acervo).
- **MEP:** condutores C1 a C8, ladrão, caixa de infiltração e destino final (Art. 76 e Art. 77); dimensionamento das calhas (NBR 10844) e posição delas (OBS-07); reservatório (consumo per capita da concessionária, pressão mínima, extravasão, aviso, limpeza, NBR 5626:2020, L-A39, L-A40); dreno e circuito do split; drenagem da garagem; SPDA (NBR 5419 fora do acervo).
- **HVAC:** evaporadora e condensadora (premissa #98: capacidade, descarga de ar sobre o carro B, manutenção); confirmar 3E 50 06 04.
- **Incêndio:** confirmar o enquadramento do P1 (A-1, isento do CSCIP).
- **SST / cliente:** linha de vida ou guarda-corpo na plataforma (L-A41; NBR 14718 e NR-35 fora do acervo).
- **P6 (responsável técnico):** ART/RRT; responsável técnico e CREA/CAU nos carimbos; evidência da zona 3A (L-R03-01, #67); consultas à prefeitura antes de protocolar: porta cega como abertura (L-A26), platibanda de 3,60 m na divisa (L-A37), pórtico no recuo (L-P1-03, #93), Art. 41, § 4º (#88), ZEIS/PMHIS (#74); carimbo da prefeitura (CODIGO DE OBRAS TOLEDO, Art. 215, Anexo II) para a fase de aprovação; levantamento planialtimétrico (L-A36).

## Conclusão

**APROVADO COM RESSALVAS** (zero NC impeditiva; critério do P5 atendido).

O anteprojeto R04 atende aos índices da ZR1, ao recuo frontal, aos afastamentos de aberturas (Art. 90, na leitura restritiva), às áreas, dimensões, iluminação e ventilação mínimas do Anexo IV, ao acesso de veículos, às águas pluviais em anteprojeto e aos limites de Upar, CTpar e Ucob da zona 3A. A classificação NBR 15965 do IFC está conforme o BEP R02, e as decisões #107 a #113 estão no modelo. Ressalvas:
1. **NC-P5-01 (maior):** pé-direito da lavanderia, porque as calhas 100582 e 100677 ficaram dentro do ambiente (77,4% do teto com 2,50 m ou mais, contra 80% exigidos). O Gerente de projeto precisa aceitar um plano com dono (arquitetonico) e prazo (R05) antes do P6.
2. **NC-P5-02 e NC-P5-03 (menores):** cotas, eixos, escoamento e inclinação nas pranchas; autoria, escala gráfica e descrição da revisão no carimbo (NBR 6492:2021).
3. Correções de modelo e de documento antes do P6: área da sala no IFC e no CSV (OBS-06), calhas sob as coberturas (OBS-07), NC-2 do P4 parcial (OBS-08) e corpo do memorial desatualizado (OBS-10, OBS-11).
4. Riscos e premissas aceitos pelo cliente, mantidos como observação: OBS-01 a OBS-05.
