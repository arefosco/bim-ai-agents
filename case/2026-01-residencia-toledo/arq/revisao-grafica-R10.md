# Revisão gráfica P3 R10 — auditoria das pranchas R09 e verificação das R10

Data: 2026-12-03. Pedido do cliente antes do P6. O projeto não muda (geometria, áreas, esquadrias, índices). O IFC fica o R09 (`modelo/2026-01-residencia-toledo_arq_P3A_R09.ifc`, sha256 00272e4d1e3c...). Fonte: `modelo/arq.bimc`.

## 1. Auditoria das pranchas R09 (itens encontrados)

Códigos: S = sobreposição, T = tamanho/proporção de texto, C = informação confusa/solta/redundante, D = disposição, K = cotas.

**ARQ-01 Implantação**
- S1 Nota "Lote 10 x 25 m..." sobre o rótulo "FACHADA LESTE (DIVISA)"; nota "GARAGEM coberta..." sobre "FACHADA OESTE (DIVISA)".
- S2 Cotas de nível em mm ("-275", "-125", "+0") do BIMCraft, sem padrão ±0,00; "-350" sobre os rótulos da faixa de calçada.
- T1 Rótulos da faixa de calçada em 1,2 mm; 14 notas em 2,5 mm mas espalhadas, com tamanho aparente maior que o da legenda.
- C1 14 notas soltas: 9 com chamada longa e cruzada, 4 sem chamada ("Lote", "Drenagem", "Quadro de índices", "Varredura"); "Lote..." repetia TO/CA/TP do quadro de índices e a platibanda do ARQ-04.
- D1 Notas dentro do enquadramento da planta, vistas apertadas à esquerda e à direita e vazio abaixo.

**ARQ-02 Planta baixa**
- S1 Rótulos de ambiente sobre o mobiliário (01 sobre MESA/APOIO; 05 sobre TQ/MQ/P08; 02 sobre 07 e sobre "±0"; "CALÇADA COBERTA" sobre "CORTE DD" e P09).
- S2 Cota de nível "±0"/"-140" repetida em 8 pontos, sobre rótulos e sobre a cota 3955.
- S3 Quadro de esquadrias - janelas sobre o carimbo; tabelas encostadas na borda direita.
- T1 Ambientes 04 e 07 sem rótulo na planta; nomes de ambiente em 2,5 mm (igual às notas).
- C1 Notas "Split" e "Áreas úteis" sem chamada; "AC" solto; legenda com linha de 90 caracteres.
- D1 Tabelas desalinhadas entre si (larguras e recuos diferentes).

**ARQ-03 Cobertura**
- T1 14 notas em 1,2 mm (ilegíveis), sem chamada nem alvo; textos de água sobrepostos às setas de inclinação.
- S1 Cota vertical (1845/5190/1500/3960) sobre as bolhas dos eixos; texto da sala sobre "57,7%".
- C1 3 cotas de nível em mm sobre a telha ("+3056", "+4340", "+3625"), sem referência; legenda "Calhas (1 a 3)" com 4 calhas.

**ARQ-04 Cortes**
- K1 "total 12495" e "total 9810" como texto solto, sobre as bolhas dos eixos (todos os 4 cortes).
- S1 Notas de 1,2 mm sobre os cortes (CC e DD sobre o reservatório e a cota de laje); "i = 30%" sobreposto na garagem do CC; "Laje: i = 1%..." sobre a platibanda do DD.
- T1 Rótulos de nível em 1,2 mm, empilhados a 3,3 mm de passo.
- C1 Notas BB e CC repetiam o texto do clerestório e da garagem; rótulos de revisão ("P3 R02, R08.1") sem utilidade na prancha.
- D1 Vazio central grande; legenda no canto superior esquerdo longe dos cortes.

**ARQ-05 Fachadas**
- S1 Chamadas longas (8) cruzando a fachada e umas às outras; rótulos de nível da fachada Oeste sobre as setas.
- T1 Todos os textos em 1,2 mm.
- D1 Vista Oeste sobre o carimbo (após o carimbo de R10 crescer); vistas L/O muito afastadas dos títulos.

**ARQ-06 Perspectivas**
- S1 Título "Perspectiva da fachada norte" cortado pela vista de baixo; legenda e nota de rodapé sobrepostas.
- C1 "1 : 100" sob perspectivas sem escala; legenda sem relação com a posição das vistas.

**Carimbo (as 6)**
- T1 Alturas 1,7 / 1,8 / 1,9 / 2,0 / 2,2 / 2,5 / 3,0 / 5,0 sem critério; linha de revisão R09 encostada na linha de autoria; escalas gráficas 1:75, 1:100 e 1:125 em todas as folhas (redundante).

## 2. Padrão de texto adotado (nas 6 pranchas, Arial, caixa mista, sem itálico)

NBR 6492:2021, Anexo A, A.2.1 (fonte sem serifa, traço uniforme) e A.2.2, Tabela A.3 (alturas de letras e algarismos: 7,0 título da prancha; 5,0 denominação/título do desenho; 3,5 denominação dos ambientes e marcação dos eixos; 2,5 cotas, informações em geral, cotas de nível; 1,8 só quando não houver espaço para 2,5).

| Uso | Altura | Onde |
|---|---|---|
| Número/título da prancha | 7,0 mm | ARQ-0x no carimbo |
| Nome da prancha | 5,0 mm | carimbo (7,0 não cabe: "Fachadas Norte, Sul, Leste e Oeste" tem ≈ 145 mm; a cela tem 135 mm) |
| Título da vista | padrão do BIMCraft (≈ 4-5 mm, traço único), não configurável | todas |
| Nome de ambiente, título da legenda, bolhas de eixo | 3,5 mm | ARQ-02; legendas (bold); bolhas do BIMCraft |
| Área, cotas, cotas de nível, notas, chamadas, legendas, carimbo (campos e revisões), quadros | 2,5 mm | todas |
| Exceção justificada | 1,8 mm | 4 rótulos da faixa de calçada da ARQ-01 (células de 12 a 33 mm) |
| Exceção justificada | 2,5 mm (número 3,5) | ambientes 04, 05 e 07 (largura < 1,6 m): só o número na planta, nome e área na nota "AMBIENTES IDENTIFICADOS PELO NÚMERO" e no Quadro de áreas |

NBR 16752:2020: a busca no acervo devolveu só o item 2 (referência normativa) e os termos (3.x); alturas de caracteres e campos do carimbo da 16752 **não foram lidos** (permanece a LACUNA L-A29 do memorial). Textos de 1,2 mm: removidos (0 restante). Notas passam a ficar na folha (fora do enquadramento), numeradas, com chamada (caixa + linha a 45°) na vista (NBR 6492:2021, A.4.2: chamadas em 45°).

Limites do BIMCraft (v0.12.0): título de viewport, rótulos de elevação/corte, bolhas de eixo, tags de porta/janela, nome do mobiliário, rótulos de inclinação (spot slope) e os quadros (schedules) têm fonte e altura próprias, sem comando para alterar. O carimbo foi refeito (alturas acima).

## 3. Cotas

- **Cota total = cadeia única** (NBR 6492:2021, A.5.1 g: evitar a duplicação; a cadeia total vem logo abaixo da segmentada, mesma linha fina, marcas diagonais e testemunhas, texto 2,5 mm centrado). Nos cortes AA, BB, CC e DD (12495 e 9810) o texto "total ..." foi apagado e a cadeia total desenhada abaixo. Nas demais pranchas não havia texto "TOTAL" de cota: a linha TOTAL do Quadro de áreas (92,22 m²) é soma de tabela e foi mantida.
- Cadeias dos cortes: o BIMCraft não cota em corte (comando `dimension` só em planta), então são linhas de detalhe e texto, desenhadas pela mesma rotina nos 4 cortes (segmentos a 7 cm abaixo do piso, total a 450 mm do segmento, mesma altura nos 4 cortes), alinhadas aos eixos. A norma pede só cotas verticais em corte (A.5.1 f); as cadeias horizontais entre eixos foram mantidas por pedido do cliente de cadeia total.
- ARQ-03: cadeia vertical afastada das bolhas (x de -1500 para -2300).
- Cotas de nível: padrão ±0,00 / +x,xx / −x,xx em m em todos os rótulos (cortes, fachadas e plantas). Valores de 3 casas só onde o projeto tem 3 (−0,275 alinhamento; −0,125 passeio). Rótulos com passo ≥ 4 mm de papel; no Oeste, alinhados à direita para a seta não cruzar o texto.
- Plantas: cotas de nível em mm do BIMCraft (spots) trocadas por texto "▼ ±0,00" etc.; 5 rótulos "±0,00" repetidos da ARQ-02 reduzidos a 1 mais a nota NÍVEIS; 3 cotas de telha sem referência (ARQ-03) apagadas.

## 4. Verificação das R10 (PNG final aberta e conferida contra a auditoria)

| Item | Estado |
|---|---|
| ARQ-01 S1, S2, T1, C1, D1 | resolvido: notas na folha, 10 chamadas numeradas, quadro de índices único (sem a repetição), níveis em m, rótulos da faixa a 1,8 mm |
| ARQ-02 S1 | resolvido; "01 SALA/COZINHA" cruza só a linha do eixo 3; rótulo "02 QUARTO 1" a 1 mm da parede (sem sobreposição de texto) |
| ARQ-02 S2, S3, T1, C1, D1 | resolvido (níveis 3 marcas; tabelas à direita, alinhadas à esquerda, janelas abaixo do rótulo "FACHADA LESTE"; 04/05/07 por número, justificado) |
| ARQ-03 T1, S1, C1 | resolvido (12 notas + conduto geral; cota vertical afastada; spots de telha apagados; legenda "Calhas") |
| ARQ-04 K1 | resolvido: texto "total" removido, cadeia total única nos 4 cortes |
| ARQ-04 S1, T1, C1, D1 | resolvido (notas na folha; rótulos 2,5 mm a 4 mm de passo; "i = 30%" sobrepostos apagados; "Laje:..." deslocado) |
| ARQ-05 S1, T1, D1 | resolvido (8 chamadas; rótulos 2,5 mm; vistas acima do carimbo) |
| ARQ-06 S1, C1 | resolvido (vistas em 2 colunas; título inteiro; nota de que o 1:100 não é escala) |
| Carimbo T1 | resolvido (alturas 7,0 / 5,0 / 3,5 / 2,5; R01-R04 agrupadas; linha R10; uma escala gráfica por folha; ARQ-06 sem) |
| Cruzamento de seta de rótulo de nível (ARQ-04 e ARQ-05) | resolvido na R10.1: rótulos reordenados pela cota real, de cima para baixo, em coluna, com passo de 4 mm de papel (5,2 mm nas fachadas L/O, 1:125); setas sem cruzamento |
| Linha tracejada de câmera (OBS-R08-07, ARQ-02) | resolvido por encurtar o alvo da câmera da perspectiva norte (mesma direção, vista ARQ-06 inalterada) |
| "10000" da ARQ-02 cortado pela linha do corte CC | resolvido na R10.1: texto da cota deslocado 0,4 m para fora da linha de corte (texto da cota 100418 substituído por nota 101204 "10000"; o valor da cota não é mais recalculado, 10000 = largura da casa) |
| Viewport title e quadros em fonte mono do BIMCraft | **não resolvido** (sem comando); registrado |
| IFC | não regerado, mantém o R09 (gráfica apenas) |

## 5. R10.1 (correções gráficas após conferência do orquestrador; projeto não muda)

1. ARQ-02, quadro de esquadrias: a coluna ABERTURA vinha do parâmetro de tipo `Abertura`, vazio nos tipos do portão de pedestre, do portão de enrolar e da janela maxim-ar 1000x600. Preenchido no modelo (PG01 giro, PG02 enrolar, J04 a J06 maxim-ar); 16 linhas conferidas no PNG. `esquadrias.csv` já trazia o tipo das 16 linhas (coluna `tipo`), sem alteração.
2. ARQ-02, quadro de áreas: removida a coluna NÚMERO redundante; a coluna Ambiente ("01 SALA/COZINHA") mantém o número do rótulo da planta.
3. ARQ-04 e ARQ-05: todos os rótulos de nível (4 cortes, 4 fachadas) reordenados pela cota real; setas sem cruzamento.
4. ARQ-02: ver "10000" acima.
5. Cota total: ARQ-03 tinha as cadeias segmentadas sem total; incluídas as cadeias únicas 9810 (horizontal) e 12495 (vertical), fora da segmentada, mesmo estilo, sem texto "TOTAL". ARQ-04: cadeias totais já em cadeia única. ARQ-02: totais 10000 (largura) mantido; as cadeias parciais do lado sul (2900/1500/2650) e dos eixos leste/oeste (6500/3770, 6940) não são cadeias de uma dimensão completa e ficaram sem total (sem espaço entre a cadeia e as bolhas dos eixos). ARQ-01 sem cadeia segmentada.
PDF e PNG das ARQ-02 a ARQ-05 regerados (R10, sobrescritos); IFC mantém o R09.
