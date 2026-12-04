# Parecer de revisão — reconferência R08 (pedido #152) — 2026-01-residencia-toledo — 2026-12-02

## Escopo
- Worktree do revisor em `9f1c58d` (main; arq R08.1 em `3f17056`). O objeto é a reconferência do anteprojeto arquitetônico depois do parecer P5 (`revisao/parecer-P5-arq-R04.md`), com foco em #140 a #148.
- Arquivos lidos: `arq/memorial-descritivo.md` (seções P3 R05 a P3 R08/R08.1); `arq/modelo/arq.bimc`, aberto só para leitura (`inspect_model`, `query_elements`, `schedule`, render 3D e do Corte DD); `arq/plantas/ARQ-01` a `ARQ-05_*_P3A_R08.png` (a ARQ-06 não foi revisada); `arq/quantitativos.csv`; `arq/esquadrias.csv`; `decisoes.md` #135 e #138 a #152; `bep.md` R03 §6.3.
- Não abri o IFC R08 diretamente. A classificação 3E do IFC foi conferida pelo `quantitativos.csv`, que é gerado do IFC R08, e pelos parâmetros do `.bimc`.
- Normas lidas com `ler_item`: NBR 15575-1:2025, item 16.1.1; NBR 15575-5:2021, itens 9 (9.2.1 a 9.2.4) e 10.4; NBR 10844 (1989), p. 6 (5.4.1 a 5.4.6, 5.5.2); NBR 5626:1998, p. 12 (5.3.5.1 a 5.3.5.3, Tabela 1) e p. 18 (5.6.7.1 a 5.6.7.4); NBR 6492:2021, itens 4.5 e 5.5.1/5.5.2; CODIGO DE OBRAS TOLEDO, Art. 76, 77 e 90; Zoneamento Toledo, Art. 65 e 71.

## Contagem
| Gravidade | Abertas |
|---|---|
| Impeditiva | 0 |
| Maior | 0 |
| Menor | 3 (NC-R08-01 a 03) |
| Observações | 10 |
| Incoerências | 8 |

## 1. Fechamento das NC do P5
| NC | Situação no R08 | Evidência |
|---|---|---|
| NC-P5-01 (maior): pé-direito da lavanderia, NBR 15575-1:2025, item 16.1.1 | **fechada** | As calhas 100582 e 100677 foram removidas no R07; restam 3 calhas (100581, 100587 e 100588; 17,06 m, igual ao CSV). A lavanderia (x 4335 a 6760) fica sob a laje 100967, com topo de +2,67 em x 4335 a +2,646 em x 6760 e 120 mm de espessura. A face inferior vai de **+2,55 a +2,526** sobre o piso ±0,00, ou seja, **100% do teto com 2,50 m ou mais**. A parede 100243 (2,50 m) fica abaixo da laje. O Corte DD (render) confirma. |
| NC-P5-02 (menor): NBR 6492:2021, item 5.5.2 a), c), d), e) | **fechada** | Eixos A a D e 1 a 5 aparecem em ARQ-01 a ARQ-04. ARQ-02 tem cotas de nível (±0, −125, −140) e cotas gerais. ARQ-03 tem setas e % por água, além de cumeeiras. ARQ-04 tem cotas gerais (12 495 e 9 810), níveis e "i = %". Ressalva: o texto sobre o escoamento da laje contradiz o modelo (NC-R08-02). |
| NC-P5-03 (menor): NBR 6492:2021, item 4.5.1 g) e 4.5.2 b), d) | **fechada** | Autoria ("agente arquitetonico / Hornsten"), escalas gráficas 1:75, 1:100 e 1:125 e quadro de revisões R01 a R08 com descrição, acima do carimbo, nas 5 folhas vistas. O responsável técnico fica em branco até o P6 (fluxo). A data do carimbo está desatualizada (INC-06). |

## 2. Verificações do que mudou depois do P5
| Tema | Exigência (lida) | Encontrado no modelo / documentos | Resultado |
|---|---|---|---|
| Calhas só onde é necessário; beiral livre | CODIGO DE OBRAS TOLEDO, Art. 76 (vedado lançar águas pluviais sobre terreno adjacente ou calçada pública); Art. 77 (proibida a ligação de condutores pluviais à rede de esgoto) | Sala (100232): oitões em x 0 e x 4310; águas para y 3950 (beiral no jardim, a 3,95 m do alinhamento) e y 11440 (calha 100581). Quartos (100233): oitão em x 0; beirais em y 16390 e x 8510 (a 1,49 m da divisa). Garagem: calhas 100587/100588 atrás da platibanda, i = 0,61% (≥ 0,5%, NBR 10844, 5.5.2); 100581 com i = 0,5%. Nada passa da divisa nem cai na calçada. O Art. 77 é citado corretamente no memorial (R07). | atende. Condutores, ralo da garagem e destino final ficam com o MEP (#150) |
| Laje plana: caimento e ralos | NBR 10844, 5.4.1 (sem empoçamento), 5.4.2 (≥ 0,5% até os pontos de drenagem), 5.4.3 (mais de uma saída), 5.4.5 (platibanda ou calha no perímetro que recebe água), 5.4.6 (ralo hemisférico) | Laje 100967: seta x 4335 → 9335, slope −0,57° (**1%**). Cai para **x 9335 (eixo D, oeste)**, onde estão os ralos R1 e R2 (x 9050). A convenção de sinal foi conferida na rampa 100267 e na calçada 100489. Perímetro: platibanda 100968 (x 9265) e 100969 (y 11370) de 250 mm; paredes da garagem (+4,35) e da sala nos outros lados; rufos 100981 a 100983. Dois ralos hemisféricos 150 x 150. | atende no modelo. Texto das pranchas e do memorial invertido (NC-R08-02) |
| Laje: guarda-corpo e acesso | NBR 15575-5:2021, 9.2.1 (guarda-corpo conforme NBR 14718 só em lajes de **uso corrente**: solário, terraço) | A laje é só de manutenção. Guarda-corpo 100971 de 1,05 m em y 11330 (x 7710 a 9335) e x 9335 (y 11330 a 10780), com abertura de 0,65 m para a escada A. | 9.2.1 não se aplica. Proteção de manutenção como premissa (L-A41; OBS-R08-03) |
| Pé-direito | NBR 15575-1:2025, 16.1.1 | Lavanderia 2,526 a 2,55 m (100%). Calçada coberta 2,65 m. A calha 100581 continua com 75 mm sob o forro da sala, sobre ≈ 0,30 m² de 25,71 m², com fundo +2,54 (≥ 2,30) | atende |
| Reservatório: cota pela pressão | NBR 5626:1998, 5.3.5.1 (≥ 10 kPa dinâmico; caixa de descarga ≥ 5 kPa; válvula ≥ 15 kPa); 5.3.5.3 (≤ 400 kPa estático); Tabela 1 (chuveiro misturador 0,20 L/s; lavatório 0,15 L/s) | Refiz a conta. Fair-Whipple-Hsiao com DN 32 (27,8 mm) e 0,35 L/s dá 0,019 m/m; em 25 m, 0,47 m. DN 25, 4 m a 0,20 L/s, dá 0,09 m. Perda adotada 0,60 m. +2,10 + 1,02 + 0,60 = **+3,72**; adotado fundo **+3,75** (modelo: offset 3750). Estática ≈ 44 kPa. Os valores citados conferem com o texto da norma. A saída da caixa (conector) está a +3,85: a conta pelo fundo é conservadora. | atende como premissa. Validação de perdas, DN e altura do chuveiro com o MEP (#142, #150) |
| Reservatório: afastamentos | NBR 5626:1998, 5.6.7.4 (**recomenda-se** 600 mm, reduzível a 450 mm até 1 000 L: a) reservatório × eixo de tubulação próxima; b) reservatório × obstáculo permanente; c) eixo de tubulação ligada × obstáculo) | Caixa x 4785 a 7135, y 10580 a 11430, de +3,75 a +4,30. Norte: parede 100241 (face y 10130) a **450**. Leste: painel 101022 (face x 4310) a **475**; parede da sala (x 4335) a 450. Sul: painel 101023 (face y 11880) a **450**. Oeste: escada B (x 7890, centro) a ≈ 0,53 a 0,76 m. Conectores Entrada/Limpeza (face x 4785) a 475 do painel; Saída/Extravasor (face x 7135) a ≥ 0,53 m da escada B. | atende |
| Reservatório: acesso | NBR 5626:1998, 5.6.7.2 (abertura de 600 mm); 5.6.7.3 (espaço para manutenção e movimentação segura) | Tampa Ø 0,60 (parâmetro `LidX`), céu aberto. Plataforma 3,40 x 1,31 com 450 mm livres ao norte e 610 mm a oeste da caixa. Ao sul, os 450 mm até o painel ficam **sem piso** (a plataforma termina em y 11440). Escada A (−0,05 a +3,67, fora da laje), escada B (laje → plataforma, +0,61 acima). Linha de vida declarada. | atende 5.6.7.2. 5.6.7.3: OBS-R08-03 |
| Platibanda/painéis a +4,35: afastamentos | Zoneamento Toledo, Art. 71, I (sem aberturas, afastamento facultativo) e II (com aberturas, 1,50 m); CODIGO DE OBRAS TOLEDO, Art. 90 (só aberturas) | 101021 (x 9905, y 10035 a 11535, 4,35 m) e 100241 (+4,35): sem aberturas. Painéis 101022/101023 longe das divisas. Esquadrias sem mudança (CSV = modelo). | atende. Risco de vizinhança aceito (#145, L-A37): OBS-R08-01 |
| Altura, TO e CA | Zoneamento Toledo, Art. 65, III (beiral até 1,00 m fora da TO e do CA); quadro de índices da ARQ-01 (TO máx. 70%, CA máx. 1,0) | O quadro continua com 106,9 m² (42,8%; CA 0,43) e não foi refeito depois da troca do telhado 100234 pela laje (até x 9335) e do trecho 101021. Minha estimativa pela projeção do modelo, sem beirais de 0,80 m: ≈ 108 m², o que dá **≈ 43% e CA ≈ 0,43**. Não achei no acervo limite de altura de parede na divisa além do gabarito em pavimentos (térreo). | atende com folga; quadro desatualizado (INC-08) |
| Pisos | #144 (nenhum elemento enterrado) | 20 pisos sem sobreposição vertical na amostra. Interno ±0; garagem −0,14; rampa −0,275 → −0,14; passeio −0,275 → −0,125; calçada coberta −0,15; calçada pública −0,275 → −0,35; terreno permeável 42,39 m² (CSV); pista −0,50 (premissa); laje +2,62/+2,67; plataforma +3,75. Coerentes com ARQ-01, ARQ-02 e o memorial R07 §5. | atende |
| Famílias reais (BEP R03 §6.3) | Regra do BEP: famílias da biblioteca; volume genérico só como placeholder declarado (sufixo `PLACEHOLDER` e pendência) | 32 componentes: 25 de família real, mais 3 bancadas `... PLACEHOLDER` declaradas (pendência #151), 2 escadas e 2 ralos. Esquadrias: 10 portas e 6 janelas com famílias da biblioteca. | atende ao BEP (OBS-R08-05) |
| Classificação 3E | BEP §6 (exigida em P3) | Todos os componentes e esquadrias têm 3E no modelo, e o CSV (gerado do IFC R08) traz os códigos, **exceto** a escada B (`Escada marinheiro 450 x 1730`) e os 2 ralos `Floor Drain 150 x 150`. Laje `3E 14 04` proposta (#151, Gerente BIM). | OBS-R08-06 (requisito do BEP, não de norma) |
| `esquadrias.csv` | Medidas inalteradas | P01 a P09, PG01, PG02 e J01 a J06: largura, altura, peitoril e 3E do CSV iguais ao schedule do modelo R08. | atende |
| Pranchas R08 | NBR 6492:2021, 4.5.1, 4.5.2 e 5.5.2 | Carimbo no canto inferior direito com todos os campos de 4.5.1 (h em branco até o P6). Acima do carimbo: escalas gráficas, quadro de revisões e legendas de cores em cada folha. Cores coerentes com a paleta do memorial R06. | atende, exceto NC-R08-02 e INC-06 |

## Não conformidades
| ID | Gravidade | Documento/local | Exigência (norma:ano, item) | Encontrado | Responsável | Status |
|---|---|---|---|---|---|---|
| NC-R08-01 | MENOR | `arq.bimc`/IFC R08: painel sul 101023 (y 11950, x 4600 a 7320, 140 mm, de +3,07 a +4,35) sobre o pano norte do telhado dos quartos (100233); memorial P3 R08.1, item 4 | NBR 15575-5:2021, item 10.4: o sistema de cobertura deve drenar "não permitindo empoçamentos ou extravasamentos para o interior". 10.4.2 c): o projeto deve "especificar os caimentos dos panos, encontros entre panos..."; f): "detalhar os elementos que promovem a dissipação ou afastamento do fluxo de água". | O painel corta o pano no sentido transversal ao escoamento. Ele fica a 0,51 m do beiral (y 11440), e o pano escoa da cumeeira (y ≈ 13915) para o norte. A água de ≈ 2,72 x 1,9 m de telhado bate na face sul do painel, sem rufo, calha ou desvio especificado. O memorial só diz que o painel está "apoiado na cobertura... MEP/Cobertura a vedação do telhado". A regra do próprio R07 ("calha em encontro de água com parede") não foi aplicada nem avaliada. O painel leste 101022 corre paralelo ao escoamento e não forma barreira (ver INC-04). | arquitetonico | aberta |
| NC-R08-02 | MENOR | ARQ-03 R08 (nota da laje: "i = 1% para leste... platibanda 140 x 250 (leste, norte); guarda-corpo 1,05 m a leste"); ARQ-04 R08, Corte DD ("i = 1% para leste (no sentido do corte)", "guarda-corpo 1,05 m na borda leste"); memorial P3 R07 §2 ("topo +2,67 (oeste) a +2,62 (leste)", "platibanda nos lados leste e norte; lado sul é a parede da garagem") | NBR 6492:2021, item 5.5.2 d): a planta de cobertura deve indicar o "sentido de escoamento das águas pluviais e inclinação"; e): cortes com a "cobertura com indicação da respectiva inclinação" | Pela orientação das próprias pranchas R08 (eixo D / x 9905 = divisa **oeste**; rua ao norte, em y < 0), a laje **cai para oeste** (x 9335, ralos em x 9050). A platibanda e o guarda-corpo ficam nas bordas **oeste e sul** (x 9265 e y 11370), e a garagem fica ao **norte** da laje. O texto escrito nas pranchas e no memorial inverte as duas direções. A informação gráfica (seta 1%) e o modelo estão certos; o texto que a acompanha indica o sentido contrário. | arquitetonico | aberta |
| NC-R08-03 | MENOR | Cobertura da sala 100232 (águas de 42,04% e 57,74%; ARQ-03); memorial (não trata) | NBR 15575-5:2021, item 9.2.3: "Os SC inclinados com declividade superior a 30 % devem ser providos de dispositivos de segurança suportados pela estrutura principal". 9.2.3.2: o projeto deve estabelecer a) dispositivos ancorados na estrutura principal e b) os meios de acesso para a manutenção. | As duas águas da sala passam de 30%. O memorial só prevê linha de vida e ancoragem na plataforma do reservatório (L-A41), não na cobertura da sala, e não define o acesso de manutenção a ela. A cobertura não mudou depois do P5: é uma exigência **não citada** e não verificada no P5, achada agora pela busca por tema. Garagem e quartos (30%) não passam do limite. | arquitetonico | aberta |

## Observações (não são NC)
| ID | Observação |
|---|---|
| OBS-R08-01 | **Risco aceito pelo cliente (#145):** parede cega de 4,35 m na divisa oeste (101021 + 100241; L-A37, agravada). Atende ao Zoneamento Toledo, Art. 71, I, e o Art. 90 não se aplica (sem aberturas). O chapim não está modelado: no executivo, o caimento do topo das paredes de divisa precisa ir para dentro do lote (CODIGO DE OBRAS TOLEDO, Art. 76). |
| OBS-R08-02 | **Decisão do cliente (#145):** a caixa fica escondida nas 4 elevações ortogonais (ARQ-05 conferida: não aparece a cor do reservatório), mas aparece por cima dos painéis em vista oblíqua (render 3D a 200°, 15° de elevação). Isso é coerente com o memorial, que só promete as elevações. |
| OBS-R08-03 | NBR 5626:1998, 5.6.7.3 ("movimentação segura da pessoa"): a faixa de 450 mm ao sul da caixa fica sobre o vazio do telhado dos quartos, sem piso. A plataforma (+3,75) não tem proteção nas bordas, com queda para a laje (≈ 1,1 m) e para o telhado. O acesso pelas faces norte (450) e oeste (610) atende à operação. A proteção contra queda é premissa (linha de vida, L-A41); NBR 14718 e NR-35 estão fora do acervo (lacuna). |
| OBS-R08-04 | A calha 100581 continua embutida 75 mm na parede 100239 (y 11440, x 190 a 4145). Este é o "o que resta" da #135, que não é mais dito no memorial R07/R08 nem no relatório de interferências R08. No R05 esse par era moderado se o rasgo não fosse aceito. O "0 moderadas" do R08 depende de o rasgo de 75 x 100 continuar aceito (#135, Estrutural/MEP). |
| OBS-R08-05 | Restam 3 placeholders declarados (bancadas de 300, 450 e 600, com sufixo `PLACEHOLDER`), com pendência #151 ao Gerente BIM. Seguem a regra do BEP R03 §6.3; o BEP prevê que voltem na verificação de LOD. |
| OBS-R08-06 | Sem `Classificacao 3E`: escada B (100974) e ralos 100972/100973. A linha do CSV da escada B sai com o código vazio. O BEP §6 exige classificação no P3. |
| OBS-R08-07 | ARQ-02 R08: uma linha tracejada diagonal (visada de câmera 3D) atravessa a planta e sai pela margem superior da folha. O R07 removeu esse tipo de linha só da ARQ-03. |
| OBS-R08-08 | O nível auxiliar `Referência alta (câmeras 3D)` (+5,00) continua no modelo e no IFC (pedido #151 ao Gerente BIM). |
| OBS-R08-09 | Fachadas Norte e Leste (ARQ-05): a cota +4,35 do fundo e dos painéis não está anotada, embora os elementos apareçam. Nas fachadas, a NBR 6492:2021, 5.5.2 f) não detalha conteúdo; por isso fica como observação. |
| OBS-R08-10 | Premissas mantidas: dimensões da caixa de 2,35 x 0,85 x 0,55 m sem catálogo; ponto do chuveiro a +2,10 m sem fonte no acervo; família `ReservatorioRetangular1000L` ainda proposta (não validada pelo Gerente BIM, #151). |

## Citações incorretas ou revogadas
- Nenhuma norma revogada. Conferem com o texto lido: Art. 76 e 77 (o R07 corrige que o lançamento no vizinho é o Art. 76); NBR 10844, 5.4.2, 5.4.3, 5.4.5, 5.4.6 e 5.5.2; NBR 5626:1998, 5.3.5.1 a 5.3.5.3, Tabela 1, 5.6.7.2 e 5.6.7.4; Zoneamento Toledo, Art. 65, III, e Art. 71; NBR 15575-1:2025, 16.1.1.
- Ressalva de redação: o NBR 5626:1998, 5.6.7.4 é **recomendação** ("Recomenda-se observar..."), e o memorial o trata como limite. O resultado não muda (atende).

## Lacunas normativas
- NBR 14718 (guarda-corpos) e NR-35 (trabalho em altura) estão fora do acervo (L-A41). Elas são necessárias para a proteção da plataforma, da laje e da cobertura da sala (NC-R08-03, OBS-R08-03).
- Não achei no acervo limite de altura para parede cega na divisa em ZR1, além do gabarito em pavimentos. Fica como risco aceito (#145).

## Incoerências modelo × planta × memorial × quantitativo
| ID | Incoerência |
|---|---|
| INC-01 | Orientação: o memorial R07 §2 (laje) e o R07 §1 ("leste x 8510... 1,49 m da divisa leste") usam leste/oeste ao contrário do R08, da ARQ-01/ARQ-03 (x 9905 = oeste) e do `esquadrias.csv` (P01 "a 1,52 m da divisa leste", x 0 = leste). As pranchas da laje entram na NC-R08-02. |
| INC-02 | Memorial R08.1: "escada B a 1,89 m da caixa". No modelo, o centro da escada fica em x 7890 e a face da caixa em x 7135: **≈ 0,76 m** (0,53 m até a face da escada). O R07 dizia 0,76. |
| INC-03 | Memorial R08: "Total: 30 componentes" trocados. No modelo, 25 componentes de família real foram trocados; o total de 32 inclui 3 placeholders, 2 escadas e 2 ralos. |
| INC-04 | Memorial R08.1, item 3 e "Interferências": o painel leste 101022 estaria "sobre a cobertura e a parede da sala", começando a +3,69. A base é constante (+3,69), mas o topo da parede 100452 (`attach_top` na cobertura da sala) desce de ≈ +3,69 (y 10130) a ≈ +2,9/3,0 (y 11440). O painel fica **solto acima da parede** em quase todo o comprimento, e o Corte DD (render, y 10900) mostra o vão. É apoio a resolver pelo Estrutural (#149). |
| INC-05 | `quantitativos.csv` sem o guarda-corpo 100971 (≈ 2,18 m) e sem os 2 ralos (100972, 100973), que estão no modelo. O checklist exige que os quantitativos sejam extraídos do modelo. |
| INC-06 | Carimbo das folhas R08: "DATA 2026-12-01", contra R08 = 2026-12-02 no quadro de revisões e no memorial (NBR 6492:2021, 4.5.1 f) e i)). |
| INC-07 | Cabeçalho do memorial (linhas 3 e 5): data, entregas e nome do IFC/PDF ainda em R05; o título diz R08. |
| INC-08 | Quadro de índices (ARQ-01) e memorial §1: TO e CA não foram refeitos depois da laje, que substituiu o telhado 100234, e do trecho 101021. A estimativa do revisor (≈ 108 m², ≈ 43%) fica longe dos limites (70%; 1,0). |

## Interferências (relatório do arquitetônico no memorial R08.1: 113 pares, 0 críticas, 0 moderadas)
- Na amostra do revisor, a afirmação se confirma: folgas da caixa de 450/475/450/≥ 530 mm; caixa sem contato; painel sul sobre o telhado sem penetração (+3,07 contra +3,061); guarda-corpo até +3,67; abertura de 0,65 m.
- Duas ressalvas: a calha 100581 × parede 100239 continua com 75 mm de penetração, e o "0 moderadas" vale só com o rasgo aceito (OBS-R08-04). O painel leste não colide, mas fica sem apoio (INC-04).

## Pendências fora do escopo (não são NC)
- **Estrutural (#149):** apoio dos painéis leste e sul; laje de 120 mm com i = 1%; 6 pilaretes e plataforma (≈ 21 kN); parede de 4,35 m na divisa; verga/cinta do rasgo da 100581 (#135).
- **MEP (#150):** ralo no piso da garagem (extravasor das calhas 2 e 7); condutores C2, C3, C6, C7 e C8 e destino final; perdas de carga, DN e altura do chuveiro na premissa de 10 kPa; vedação do telhado nos painéis.
- **Gerente BIM (#151):** família do reservatório; módulos de bancada; `ifc2glb.py`; nível auxiliar; código 3E da laje e da plataforma.

## Conclusão
**APTO COM RESSALVAS** para o P6 (equivale a "aprovado com ressalvas" no template).

Não há NC impeditiva nem maior. As três NC do P5 estão fechadas no R08. As mudanças R07/R08 atendem, no modelo, ao Art. 76/77, à NBR 10844 (laje), à NBR 15575-1:2025, 16.1.1 (lavanderia com 100% ≥ 2,50 m), à NBR 5626:1998 (cota +3,75, abertura de 600 mm e afastamentos de 450 mm) e aos Art. 71 e 90 (divisa sem aberturas).

Ressalvas a tratar pelo arquitetonico, com plano aceito pelo Gerente de projeto:
1. NC-R08-01: encontro do painel sul com o pano do telhado.
2. NC-R08-02: texto do sentido de escoamento e da orientação da laje nas ARQ-03 e ARQ-04 e no memorial.
3. NC-R08-03: dispositivos de segurança e acesso à cobertura da sala (> 30%).
4. Incoerências INC-01 a INC-08, que são de documento e não mudam projeto.
