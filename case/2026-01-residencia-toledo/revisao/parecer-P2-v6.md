# Parecer de revisão P2-v6 (conferência normativa prévia) — 2026-01-residencia-toledo — 2026-11-27

Revisor independente. Objeto: estudo preliminar arquitetônico P2 v6, **antes** da aprovação do cliente (portão P2 ★). Só leitura; nada foi alterado fora de `revisao/`.

## Escopo

| Fonte | Arquivos | Commit |
|---|---|---|
| Arquitetônico (branch `arquitetonico`) | `arq/memorial-descritivo.md` (P2-v6), `arq/esquadrias.csv`, `arq/quantitativos.csv`, `arq/plantas/planta-terreo-v6.png`, `implantacao-niveis-v6.png`, `3d-v6*.png`, `arq/modelo/arq.bimc` (aberto só para leitura: `inspect_model`, `schedule` de rooms/doors/windows/floors, `query_elements` de window/door/roof, `render` 3D), `arq/calculos/` (não reexecutado) | 45ca9c3 |
| Main | `decisoes.md` (#43, #72 a #88), `portoes.md`, `bep.md` (R01), `00-briefing/` (`diretrizes-projeto.md` R03, `legislacao.md` R01, `briefing.md`, `terreno.md`) | af421c7 |
| Checklist | `memoria/checklist-revisor.md`, `memoria/geral.md` (sem lições) | — |

Itens normativos lidos com `ler_item` nesta revisão: CODIGO DE OBRAS TOLEDO, Art. 41, Art. 44, Art. 76, Art. 90, Art. 96, Art. 215 (Anexos I, IV e VI); Zoneamento Toledo, Art. 65, Art. 69, Art. 70, Art. 71; NBR 15575-1:2025, itens 11.1, 11.3 e 16.1.1; NBR 15575-4/Em1-Em2:2021, item 14 (11.2.6, 11.2.7, Tabela 16 e Tabela 17); NBR 15965-5:2022, item 6.2.6.

## Contagem

| Severidade | Qtd. |
|---|---|
| IMPEDITIVA | 1 |
| NÃO IMPEDITIVA | 6 |
| OBSERVAÇÃO | 14 (inclui os 3 riscos aceitos) |

## Não conformidades

| ID | Gravidade | Documento/local | Exigência (norma:ano, item) | Encontrado (evidência) | Responsável | Correção sugerida | Status |
|---|---|---|---|---|---|---|---|
| NC-P2v6-01 | **IMPEDITIVA** | Modelo, window 100441 (**J02**, quarto 2, face S); memorial §5.1 e §0.2 item 4; esquadrias.csv | CODIGO DE OBRAS TOLEDO, Art. 90, caput: "Para o caso de aberturas em ângulos para as divisas laterais, observar-se-á a distância mínima de 1,50m perpendicular ao ponto mais próximo da abertura em relação à divisa"; parágrafo único: "Não serão permitidas, em qualquer caso, aberturas distando menos de 1,50m da divisa". Decisão #78 (1,50 m da divisa) | J02 centrada em x 1515, largura 1300 → vão de **x 865 a 2165**. A divisa leste é x = 0: o ponto mais próximo da abertura fica a **0,865 m** da divisa (faltam 0,635 m). A tabela de afastamentos do memorial (§5.1) verifica J01, J03, P01, P08, P09 e o clerestório, **mas não a J02**, e conclui "atende". A planta v6 confirma (J02 colada ao canto SE do quarto 2) | Arquitetônico | Afastar o ponto mais próximo da J02 a ≥ 1,50 m da divisa leste (x ≥ 1500), mantendo as aberturas ≥ 1/6 (ilum.) e 1/12 (vent. efetiva) e o Pt ≤ 20%, ou outra solução de projeto; acrescentar a J02 (e todas as aberturas) à tabela §5.1 | aberta |
| NC-P2v6-02 | NÃO IMPEDITIVA | Memorial §5.2, linha 01 Sala/Cozinha; §7 item 7; esquadrias.csv | NBR 15575-4/Em1-Em2:2021, item 14 (11.2.7 e Tabela 16): "Ap,APP ≤ 20,0 m2: Pt,APP ≤ 20 %; Ap,APP > 20,0 m2: At,APP ≤ 4,0 m2"; "Unidades habitacionais com APP que adotarem valores de Pt,APP ou At,APP que ultrapassem os limites desta Tabela devem ser avaliadas por meio do procedimen[to de simulação]". NBR 15575-1:2025, item 11.1 a): não atendido um critério do simplificado em um APP, toda a UH vai para simulação | A sala tem Ap = **25,87 m² (> 20 m²)**: o critério aplicável é **At,APP ≤ 4,0 m²**, não Pt ≤ 20%. O próprio memorial soma 4,88 m² de transparentes (J01 2,10 + vidro da P01 1,13 + J05 a J07 1,65): **At = 4,88 m² > 4,0 m²**. O memorial declara "atende" com Pt 18,9% (critério errado). Tabelas 17/18 (fator solar / sombreamento) não lidas pelo autor (L-R03-03) | Arquitetônico | Reenquadrar a sala pelo At,APP; ou reduzir a área transparente a ≤ 4,0 m², ou demonstrar pela Tabela 17/18 (fator solar, sombreamento), ou assumir a simulação computacional da UH (item 11.1 a) e registrar no memorial |
| NC-P2v6-03 | NÃO IMPEDITIVA | Memorial §5.1, linha "Recuo frontal" ("garagem e pórtico a 3,00 m"); §4.4; modelo: structuralcolumn 100309/100310, beam 100311 (viga) e 100312 (caixa do rolo) | Zoneamento Toledo, Art. 69, I (afastamento frontal = distância mínima entre a face externa da edificação e a testada, sem os beirais); Art. 70, § 3º (avanços sobre o afastamento frontal "conforme o estabelecido no Código de Obras"); CODIGO DE OBRAS TOLEDO, Art. 215, Anexo I ("Área de Recuo: espaço livre e desembaraçado em toda a altura da edificação"). Zoneamento Toledo, Art. 65, XI trata "abrigo de porta ou portão" só para TO e CA | O pórtico (pilares 190 x 400, viga 190 x 400 e caixa do rolo 300 x 300) ocupa **y 0 a 595, dentro do recuo frontal de 3,00 m**, e não "a 3,00 m" como diz o §5.1. Nenhum dispositivo do Código de Obras lido autoriza esse avanço (lacuna L-P1-03 aberta); não é o risco aceito "pórtico a 0,19 m da divisa", que é lateral | Arquitetônico (texto); Gerente de projeto (registro) | Corrigir o §5.1; registrar em `decisoes.md` o enquadramento do pórtico no recuo frontal (LACUNA L-P1-03 / interpretação pelo Art. 65, XI) e, se for o caso, aceite de risco do cliente antes do P2 |
| NC-P2v6-04 | NÃO IMPEDITIVA | Memorial §2 (sala "forro inclinado ... até ≈ 4,5 m; a verificar no P3"), §7 item 9 ("forro 2,70 m"), §9 ("Sem forro inclinado na sala"); modelo: sem elementos `ceiling`; rooms com Unbounded Height 2700; J05 a J07 com peitoril 3000 | NBR 15575-1:2025, item 16.1.1 (pé-direito ≥ 2,50 m; em teto inclinado, 2,50 m em ≥ 80% da superfície, restante ≥ 2,30 m); CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo IV, ilum. 1/6 e vent. 1/12 da sala) | O pé-direito/forro da sala não está definido e os três trechos do memorial se contradizem. Se valer o forro de 2,70 m do §7, o clerestório (3,00 a 3,55 m) fica acima do forro e **não ilumina nem ventila a sala**; sem ele a sala teria ilum. 3,23 m² < 3,95 m² e vent. 1,05 m² < 2,16 m² | Arquitetônico | Definir no memorial e no modelo o forro da sala (inclinado, sob a empena) e demonstrar o 16.1.1 e que o clerestório abre para o volume da sala |
| NC-P2v6-05 | NÃO IMPEDITIVA | Modelo: tipos `Janela - Correr 1400x1500` e `1300x1450` (J01, J02, J03); esquadrias.csv; memorial §6; quantitativos.csv linhas 31 a 33 | NBR 15965-5:2022, item 6.2.6: "3E 20 04 02 02 00 00 Janela de correr"; BEP R01 §6.1 (janela de correr = 3E 20 04 02 02 00 00) | J01, J02 e J03 passaram a correr no v6, mas mantêm **3E 20 04 02 08 00 00** (janela projetante, código do maxim-ar de origem) | Arquitetônico | Atribuir 3E 20 04 02 02 00 00 aos tipos de correr e regerar esquadrias.csv e quantitativos.csv |
| NC-P2v6-06 | NÃO IMPEDITIVA | Implantação v6 (calçada "faixa livre 2,30 m + serviço 0,70 m"); modelo floor 100269 (calçada, 30,0 m², pavimentada inteira); quantitativos.csv linha 17 | CODIGO DE OBRAS TOLEDO, Art. 41, III: "as faixas de permeabilização serão contínuas e abrangerão toda a extensão da calçada", interrompidas só por faixas transversais de pedestre (1,20 a 2,20 m) e de veículos (≤ 3,00 m / 30% da testada) | A calçada está modelada e quantificada como pavimento contínuo de 30,0 m², sem faixa de permeabilização; a faixa de serviço de 0,70 m não é dita permeável; as interrupções (passeio de 1,20 m e acesso de 3,00 m) não estão delimitadas | Arquitetônico | Indicar a faixa de permeabilização contínua e as faixas transversais de pedestre e de veículo na implantação e no modelo; corrigir o quantitativo |
| NC-P2v6-07 | NÃO IMPEDITIVA | Memorial §4 e §5 (não tratam) | CODIGO DE OBRAS TOLEDO, Art. 96, III: "sinalização visual de entrada e saída de veículos, junto ao logradouro" | Exigência listada nas diretrizes (§6) e não tratada no memorial nem na implantação | Arquitetônico | Prever e indicar a sinalização visual junto ao logradouro (pode ser detalhada no P3, mas registrada no P2) |

## Observações (não são NC; sem exigência normativa violada ou já aceitas)

| ID | Tema | Registro |
|---|---|---|
| OBS-01 | **Risco aceito**: Art. 41, § 4º (vão do portão) | Decisão #88: limite de 3,00 m lido como do rebaixo, não do vão de 5,50 m do pórtico. CODIGO DE OBRAS TOLEDO, Art. 41, § 4º (lido): "cada unidade residencial poderá dispor de um acesso de veículos com, no máximo, 3,00m de comprimento". O texto não distingue rebaixo de portão: o risco permanece e deve ser reavaliado pelo responsável técnico antes de protocolo (pós-P6) |
| OBS-02 | **Risco aceito**: ZEIS sem consulta prévia | Decisão #74. Nota: a **"Lei parcelamento Toledo" agora consta do acervo** (`listar_acervo`), o que permite reabrir a L-R01-07 (parâmetros de ocupação da ZEIS, Zoneamento Toledo, Art. 37, § 2º) sem custo de consulta |
| OBS-03 | **Risco aceito**: pórtico a 0,19 m da divisa oeste | Aceito pelo cliente. O mesmo enquadramento vale para a **cobertura externa** (beiral, calha e 2 pilares 150 x 150 em x 9810, a 0,19 m) e não está dito em `decisoes.md`; registrar junto com o pórtico (Zoneamento Toledo, Art. 71; CODIGO DE OBRAS TOLEDO, Art. 90) |
| OBS-04 | Incoerência: profundidade da garagem | Memorial §2, §4 e §10 e legenda da implantação: **5,50 x 6,94 m**; modelo room 100277 = 37,13 m² (= 5,50 x 6,75), cota da planta v6 **6750** e quantitativos.csv "5,50 x 6,75 m". As folgas de manobra não dependem disso (carros a y 4440, fundo y 9940), mas os documentos se contradizem |
| OBS-05 | Incoerência: quadro de áreas §2 | A linha "04 Banheiro" traz as colunas de iluminação/ventilação do §5.2 em vez de área mínima (Art. 87: 2,20 m², Ø 1,00; Anexo IV: 2,00 m²), recomendado e menor dimensão. Os valores reais atendem (3,54 m², 1,50 m) |
| OBS-06 | Incoerências de texto do memorial | (a) §3: trecho livre da P04 "x 2430 a 3330" (v5) contra §6.2 e modelo (vão x 3130 a 3930, trecho x 2230 a 3130); (b) §5.2: "o resto, 24,2 m², como estar/jantar" contra 17,27 m² da tabela; (c) §1: "hall de 1,70 m²" contra 1,91 m²; (d) §6.1: "Todas ≥ 0,80 m" e, no mesmo item, vão livre das portas de giro de 0,80 de ≈ 0,76 m com a folha a 90° (L-A19) |
| OBS-07 | Clerestório × telhado da garagem | Roof 100231 (monopitch 4,6°, ridge 3038 em y 10130) sobe para o sul; na jamba sul da J07 (y 9700) o telhado fica em ≈ 3,00 m, no nível do peitoril (3000). Conferir em corte a folga entre telhado, rufo e peitoril das J05 a J07 (estanqueidade e área efetiva) |
| OBS-08 | Pé-direito da garagem | Beiral da garagem a ≈ 2,40 m em y 2200 e piso −140; na frente da garagem (y 3000) o pé-direito sob a telha fica perto de 2,45 a 2,60 m conforme a espessura. Conferir em corte contra NBR 15575-1:2025, item 16.1.1 |
| OBS-09 | Nome do IFC | `modelo/arq.ifc` contra o BEP R01 §5 (`2026-01-residencia-toledo_arq_P2_R00.ifc`). O próprio memorial (§9) aponta |
| OBS-10 | Classificação de elementos sem código | Pilares/viga do pórtico e da cobertura externa sem 3E; o BEP §6.1 já lista pilar 3E 12 10 02 02 00 00 e viga 3E 12 06 02 00 00 00 (futuros, Estrutural). PG02 (enrolar) usa o código de porta de correr a confirmar (P-A6) |
| OBS-11 | Premissas de abertura efetiva | Maxim-ar 90%, correr 50%, P08 com veneziana 0,8 x 0,75 a 50% e P01 com 60% de vidro (L-A10). As margens de ventilação dos quartos ficaram em +13% a +15%: qualquer veneziana/persiana integrada no P3 obriga a reverificar (NBR 15575-4/Em1-Em2:2021, item 14, 11.2.6) |
| OBS-12 | Portas e NBR 9050 | Adoção de 0,80 x 2,10 m (NBR 9050:2020, item 6.11.2.4) é referência, não obrigação para unifamiliar (LACUNA L-A18 do autor, coerente com `legislacao.md` §6) |
| OBS-13 | Afastamento da P01 | P01 com jamba exatamente a 1,50 m da divisa leste (x 1500, modelo door 100249): atende o Art. 90 sem tolerância; qualquer ajuste de marco no P3 deve preservar os 1,50 m |
| OBS-14 | Desempenho térmico pendente | Upar, CTpar e Ucob não calculados (L-R02-03, #63); com a NC-P2v6-02 a UH tende a ir para simulação (NBR 15575-1:2025, item 11.1 a) |

## Decisões do cliente: verificação

| Decisão | Situação no v6 |
|---|---|
| #43 (2 vagas lado a lado; calçada padrão com transição no lote; acesso pelo mínimo do código) | cumprida; ver NC-06 e NC-07 (calçada e sinalização) |
| #72 sedãs 4,70 x 1,80 / #73 quarto 2 para 2 pessoas | cumpridas (2 camas, 0,60 m entre elas) |
| #74 ZR1, sem consulta / #75 zona urbana | cumpridas; risco OBS-02 |
| #76 portão com a largura da garagem, sem invadir calçada | cumprida (PG02 5,50 m, enrolar, tudo em y ≥ 0) |
| #77 lavanderia junto da cozinha | cumprida (P03) |
| #78 clerestório oeste a ≥ 1,50 m da divisa | cumprida (J05 a J07 a 5,26 m); a regra de 1,50 m **não** é cumprida pela J02 (NC-01) |
| #79 P04 no eixo, de correr; ajuste v6 (afastar da P03) | cumprida no modelo (x 3130 a 3930); fica 200 mm fora do eixo por decisão do cliente registrada só no memorial §0 |
| #80 P03 de correr; ajuste v6 (folha ao norte) | cumprida (door 100456, flip_hand) |
| #81 P07 invertida / v5 P07 0,80 | cumprida |
| #82 J03 a oeste, sem janela sobre a cama | cumprida (J03 a 2,29 m da divisa) |
| #83 quartos e banheiro mais largos | cumprida |
| #84 P02 removida; porta garagem → quintal (v5: P09 correr aparente) | cumprida |
| #85 cobertura externa com calçada | cumprida; ver OBS-03 |
| #86 circulação à frente dos carros (0,80 m) | cumprida no modelo; ver OBS-04 |
| #87 pórtico + portão de enrolar | cumprida; ver NC-03 (recuo frontal) |
| #88 risco do Art. 41, § 4º | registrado como OBS-01 |
| v6 item 1 (J01 a J03 de correr; 1/6, 1/12, Pt) | cumprida no modelo; classificação errada (NC-05); sala fora do critério At (NC-02) |
| v6 item 3 (P06, P05, P07 conferidas) | sem alteração geométrica; arcos coerentes na planta v6 |
| Ajustes v4 a v6 | não estão em `decisoes.md` (só no memorial §0): o Gerente de projeto deve transcrevê-los |

## Citações incorretas ou revogadas

- Memorial §5.2 e §7 item 7: "Pt,APP ≤ 20%" aplicado à sala de 25,87 m²; a NBR 15575-4/Em1-Em2:2021, item 14 (Tabela 16) manda At,APP ≤ 4,0 m² para Ap > 20 m² (NC-02).
- Memorial §5.1: "garagem e pórtico a 3,00 m" é afirmação de fato incorreta sob o Zoneamento Toledo, Art. 69, I (NC-03).
- Memorial §2: NBR 15575-1:2025, item 16.1.1 declarado "não relido nesta entrega"; lido nesta revisão (texto acima): o valor de 2,50 m está correto, mas a regra de teto inclinado (80%) não foi aplicada à sala (NC-04).
- Nenhuma citação de norma revogada encontrada no v6 (NBR 15575-1:2025, 15575-4/Em1-Em2:2021, 15575-5/Em1:2025, 15965-5:2022 são as vigentes no acervo).

## Lacunas normativas

- L-P1-03 (avanços sobre o recuo frontal no Código de Obras): continua aberta e agora afeta o pórtico (NC-03).
- L-R01-07 (parâmetros de ocupação da ZEIS): a Lei de Parcelamento de Toledo está no acervo; consultar antes do P3 (OBS-02).
- L-R03-03 (Tabelas 17/18 de Pt da NBR 15575-4/Em1-Em2:2021): passa a ser decisiva para a sala (NC-02).
- L-A17, L-A18, L-A19 do autor: sem mudança.

## Incoerências modelo × planta × memorial × quantitativo

Amostra conferida no modelo (schedule/query_elements): áreas dos 7 rooms (25,87; 10,93; 9,99; 3,54; 3,21; 37,13; 1,91) = memorial = quantitativos; 10 portas e 7 janelas com marca, tipo, largura, altura e peitoril = esquadrias.csv = memorial §6; posições de P03, P04, P09, J03 e J04 = memorial; pisos 100265 a 100270 e 100459 = quantitativos; classificação 4A dos rooms = BEP §6.2. Divergências: OBS-04 (garagem 6,94 x 6,75), OBS-05, OBS-06, NC-04 (forro), NC-05 (3E das janelas de correr), NC-06 (calçada).

## Conclusão

**Reprovado nesta conferência prévia: NÃO APTO à aprovação P2 pelo cliente** enquanto a NC-P2v6-01 (J02 a 0,865 m da divisa leste, CODIGO DE OBRAS TOLEDO, Art. 90) estiver aberta. É ajuste localizado. Depois de corrigida e reconferida, o P2 v6 fica **apto, com ressalvas**: as NC-02 a NC-07 não impedem a aprovação do estudo preliminar, mas o memorial tem de corrigir o critério e a afirmação de fato errados (NC-02 e NC-03) e registrar o tratamento do restante antes de o cliente aprovar. As NC-02 a NC-07 precisam estar resolvidas ou com plano aceito pelo Gerente de projeto até o P5. Os três riscos aceitos (OBS-01 a OBS-03) seguem como observação.
