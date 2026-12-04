# Legislação urbanística e edilícia — 2026-01-residencia-toledo

Versão P1 rev. R01 · 2026-11-26 · Autor: Documentação inicial. Mudanças da R01: seção 6 (achados novos), linha da cisterna na seção 3 e seção 5.

**Zona do lote: ZR1, DECLARADA PELO CLIENTE** (`decisoes.md` #23, 2026-11-25). Não há documento que a comprove: endereço e mapa de zoneamento não foram fornecidos e os mapas (Anexos I a XXI de zoneamento-Toledo) não são legíveis no acervo. **Recomenda-se confirmação documental (consulta prévia / certidão de zoneamento da prefeitura) antes do P6** (CODIGO DE OBRAS TOLEDO, Art. 5: consulta prévia é procedimento opcional que orienta quanto à zona, índices e parâmetros; Art. 9, II: "consulta prévia deferida, quando solicitada", entra entre os documentos do projeto). A ZR1 é coerente com o lote (250 m², testada 10 m; lote mínimo 200 m², testada 8 m). Os parâmetros da seção 2 são os da ZR1; as demais zonas ficam na seção 1 apenas como referência, caso a confirmação documental indique outra. L-P1-01 passa a "zona declarada, confirmação documental pendente".

Convenção de citação: o MCP não retorna o ano da lei; zoneamento-Toledo e CODIGO DE OBRAS TOLEDO têm sanção de 23/12/2021 e emendas posteriores (zoneamento: até a Lei 3.154, de 18/08/2026; número da lei-base não retornado). Os parâmetros por zona vêm dos Anexos XXII a XXXIII, retornados por `ler_item` sob "Art. 93".

## 1. Parâmetros por zona candidata (lote 250 m², testada 10 m)

Fonte: zoneamento-Toledo, Art. 93 (conteúdo: Anexos XXII a XXVIII); regras gerais: Art. 59, 60, 63, 64, 68, 70, 71. Zonas listadas em zoneamento-Toledo, Art. 22.

| Parâmetro | ZR1 (Anexo XXIII) | ZR2 (XXIV) | ZR3 (XXV) | ZR4 (XXVI) | ZC (XXII) | ZL1 (XXVII) | ZL2 (XXVIII) |
|---|---|---|---|---|---|---|---|
| Uso H1 (habitação familiar) | permitido | permitido | permitido | permitido | permitido | permitido | permitido |
| Lote mínimo (m²) | 200 | 360 | 360 | 600 | 360 | 490 | 600 |
| Testada mínima, meio de quadra (m) | 8 | 12 | 12 | 15 | 10 | 14 | 15 |
| Atende 250 m² / 10 m? | **sim** | não (lote) | não | não | não (lote) | não | não |
| CA mínimo / básico / máximo | 0,1 / 1,0 / 3,0 | 0,1 / 3,0 / 4,0 | 0,2 / 4,0 / 5,0 | 0,2 / 1,5 / 2,0 | 0,2 / 6,0 / 8,0 | 0,2 / 2,0 / 3,0 | 0,3 / 3,0 / 4,0 |
| Taxa de ocupação, habitacional (%) | 70 | 70 | 70 | 70 | 70 | 70 | 70 |
| Taxa de permeabilidade (%) | 15 | 20 | 15 | 25 | 15 | 25 | 25 |
| Gabarito máx. (pavimentos) | 4 | 7 | 10 | 2 | 30 | 4 | 7 |
| Recuo frontal habitacional (m) | 3,00 | 3,00 | 2,00 | 3,00 | 2,00 | 4,00 | 4,00 |
| Recuo lateral e fundos, sem aberturas | facultativo | facultativo | facultativo | facultativo | facultativo | facultativo | facultativo |
| Recuo lateral e fundos, com aberturas (m) | 1,50 | 1,50 | 1,50 | 1,50 | 1,50 | 1,50 | 1,50 |

Observações:
- A coluna "Atende" compara só lote mínimo e testada mínima com os dados do cliente (250 m², 10 m). **Não** determina a zona: lote já existente pode não estar sujeito ao lote mínimo, e isso não foi verificado no acervo (zoneamento-Toledo, regra sobre lotes existentes não lida). Sugestão: **ZR1 é a única zona candidata cujo lote mínimo e testada são atendidos por 250 m² / 10 m**; trabalhar com ZR1 como hipótese de partida, a confirmar.
- ZEIS, ZCS1/ZCS2 (H1 só permissível em ZCS1), ZOE e demais zonas existem (Art. 22) e não foram tabuladas por improbabilidade; não podem ser descartadas sem o mapa.
- Altura máxima em metros: não há valor; o parâmetro é gabarito em pavimentos (Anexos XXII a XXVIII). Residência térrea = 1 pavimento, abaixo do gabarito em todas as zonas candidatas.

## 2. Cálculo para o lote de 250 m² sob ZR1 (zona declarada pelo cliente)

| Parâmetro | Regra | Valor para 250 m² |
|---|---|---|
| Área máxima de projeção (TO 70%) | zoneamento-Toledo, Anexo XXIII; Art. 64 | 175,00 m² |
| Área construída máxima sem outorga (CA básico 1,0) | zoneamento-Toledo, Anexo XXIII; Art. 63, par. único, II | 250,00 m² |
| Área construída máxima com outorga onerosa (CA 3,0) | zoneamento-Toledo, Art. 63, par. único, III | 750,00 m² (irrelevante para casa térrea limitada pela TO) |
| Área permeável mínima (TP 15%) | zoneamento-Toledo, Anexo XXIII; Art. 68, § 1º | 37,50 m² |
| TP com cisterna (redução de 5%) | zoneamento-Toledo, Art. 68, §§ 2º e 3º | redução de "5% na taxa": se 5 pontos percentuais, TP 10% = 25,00 m²; se 5% do valor, 14,25% = 35,63 m². Ambiguidade, ver L-P1-08 |
| Recuo frontal | Anexo XXIII (3,00 m) | profundidade edificável 22,00 m (frente aberta do recuo) |
| Recuos laterais | Anexo XXIII; Art. 71 | sem abertura: facultativo; com aberturas: 1,50 m cada lado. Largura edificável 10,00 m (sem aberturas laterais), 8,50 m (aberturas em um lado), 7,00 m (nos dois) |
| Recuo de fundos | Anexo XXIII; Art. 71 | facultativo sem aberturas; 1,50 m com aberturas |

Regras auxiliares lidas:
- Não entram na TO nem no CA: beiral até 1,00 m, pergolado descoberto, abrigo de porta/portão, abrigo de lixeira, medidores, cabine de gás, churrasqueira em área descoberta, reservatório isolado, entre outros. zoneamento-Toledo, Art. 65, I a XVI; Art. 64, § 1º (pergolados, beirais até 1,00 m, marquises até 2,00 m).
- Garagem coberta **conta** na TO (projeção) e no CA; o Art. 82 só isenta vagas não cobertas e sem impermeabilização, e aplica-se a edificações de uso misto. zoneamento-Toledo, Art. 82, II (aplicabilidade a residência pura: a confirmar).
- Edícula na divisa de fundo é permitida e sua projeção entra na TO. zoneamento-Toledo, Art. 66.
- Recuo mínimo = menor distância entre a face externa da edificação e o limite do lote, sem considerar beirais. zoneamento-Toledo, Art. 69, I a III.
- Avanços sobre o recuo frontal: "conforme o Código de Obras". zoneamento-Toledo, Art. 70, § 3º. Não localizei no acervo o dispositivo do Código de Obras que fixa esses avanços (garagem/cobertura no recuo frontal): LACUNA L-P1-03. Glossário: "Área de Recuo: espaço livre e desembaraçado em toda a altura da edificação" (CODIGO DE OBRAS TOLEDO, Art. 215, Anexo I). Até confirmar, tratar a garagem coberta como fora do recuo frontal.
- Casa de gás e equipamentos podem ficar no recuo frontal como "removível, sem ônus para o Município". CODIGO DE OBRAS TOLEDO, Art. 205.
- Balanço sobre logradouro público é proibido, salvo marquise. zoneamento-Toledo, Art. 67.

## 3. Código de obras: exigências para esta residência

| Tema | Exigência | Citação |
|---|---|---|
| Áreas, círculos inscritos, iluminação e ventilação por compartimento | ver tabela do `briefing.md` | CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo IV); Art. 49, par. único; Art. 86 |
| Sanitário | 2,20 m² e Ø 1,00 m; mínimo reduzido 1,50 m² / 0,90 m com só dois aparelhos | CODIGO DE OBRAS TOLEDO, Art. 87 e par. único |
| Lavanderia | cobertura sobre o tanque, no mínimo quadrado de 1,20 m | CODIGO DE OBRAS TOLEDO, Art. 50, § 2º |
| Iluminação/ventilação de lavanderia, cozinha, sanitário por áreas abertas | permitida; sanitário também por duto ou meio mecânico | CODIGO DE OBRAS TOLEDO, Art. 50, caput e § 1º |
| Aberturas nas divisas | nunca a menos de 1,50 m da divisa | CODIGO DE OBRAS TOLEDO, Art. 90, par. único |
| Vagas | dimensão mínima 2,40 x 4,50 m livre de obstáculo; sinalização visual de entrada/saída junto ao logradouro; ventilação permanente; rampas só em subsolo/pavimentos superiores (não se aplicam a casa térrea) | CODIGO DE OBRAS TOLEDO, Art. 96, II a VII |
| Número de vagas | Anexo VI, linha "Habitação Unifamiliar": proporção 1:1 (vaga por unidade habitacional); o texto do anexo vem desalinhado na extração, **conferir a linha**. O cliente pede 2 vagas, acima do mínimo | CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo VI, redação da Lei 2.613/2023) |
| Calçada | obrigatória, a cargo do proprietário, em lotes com frente para via com guia, sarjeta e pavimentação; piso plano e contínuo; largura mínima 3 m conforme hierarquia viária; inclinação do alinhamento ao meio-fio de 2% a 5%; faixa livre mínima 1,20 m (glossário) | CODIGO DE OBRAS TOLEDO, Art. 40, § 1º; Art. 41, I e II; Art. 215 (Anexo I, "Calçada") |
| Acesso de veículos | testada ≤ 10 m: um acesso de até 3,00 m, em um dos limites da testada; soma ≤ 30% da testada; sem rampa ou degrau sobre o passeio; portão basculante não abre sobre a calçada. Ver `terreno.md` | CODIGO DE OBRAS TOLEDO, Art. 41, § 2º a § 4º; Art. 44 e § 2º |
| Escoamento de terra | conter terra e detritos na via pública | CODIGO DE OBRAS TOLEDO, Art. 45 |
| Águas pluviais | vedado lançar sobre terreno vizinho ou calçada; vedada ligação à rede de esgoto | CODIGO DE OBRAS TOLEDO, Art. 76 e 77 |
| Cisterna | Art. 110 (15 m³ mínimos) fica na subseção das edificações corporativas e comerciais, antes da Subseção IX (estacionamentos rotativos). A cisterna de edificação residencial vem do Art. 80, que só a exige na ZC, ZCS1, ZCS2 (acima de 60% da TO) e ZL1/ZL2. **A ZR1 não está nesse rol: sem cisterna obrigatória** para esta residência (interpretação, L-P1-09 resolvida; confirmar na pré-análise se o município entender diferente) | CODIGO DE OBRAS TOLEDO, Art. 80, I e II; Art. 110 |
| Parâmetros analisados na aprovação | uso, CA, TO, TP, recuo frontal, afastamento das divisas, altura, nº de pavimentos, calçada, nível do terreno em relação à calçada, estacionamento, confrontações | CODIGO DE OBRAS TOLEDO, Art. 13, § 1º, I a V, VII, IX, X, XIII a XV, XX |
| Escalas de apresentação | planta de situação 1:500; plantas, fachadas e cortes 1:50; cobertura e implantação 1:100; cotas sempre | CODIGO DE OBRAS TOLEDO, Art. 13, § 2º e § 3º |
| Pré-análise e consulta prévia | opcionais | CODIGO DE OBRAS TOLEDO, Art. 5 e 6 |
| Pé-direito | não retornou no código de Toledo para habitação; ver NBR 15575-1:2013, item 16.1.1 (2,50 m; 2,30 m em halls, corredores, sanitários, despensas); LACUNA L-P1-02 | NBR 15575-1:2013, item 16.1.1 |

## 4. Lacunas desta legislação
L-P1-01 a L-P1-03 e L-P1-08: ver `pendencias.md`, seção "Lacunas e pedidos para decisoes.md". L-P1-09 foi resolvida na R01 (seção 3, cisterna). Novas: L-R01-01 a L-R01-07, em `pendencias.md`, seção "Lacunas e pedidos para decisoes.md (R01)". **Atenção à L-R01-07** (ZR1 é ZEIS, seção 6): se os parâmetros de ocupação da ZEIS vierem da Lei de Parcelamento e da PMHIS, os valores da seção 2 precisam de confirmação.

## 5. Não consultado
Código de Posturas, Plano Diretor (além do instrumento de CA), normas de concessionárias, Código Sanitário, taxa de ocupação de edícula/anexos, Lei do Sistema Viário, Lei de Parcelamento do Solo, Lei PMHIS (as três últimas não estão no acervo, ver seção 6). Registrado como fora do que foi pesquisado nesta etapa. A NBR 9050 passou a ser consultada na R01 (seção 6).

## 6. Revisão R01 (2026-11-26): achados novos

| Tema | Achado | Citação | Efeito |
|---|---|---|---|
| ZR1 é ZEIS | "As ZEIS são constituídas por todas as áreas estabelecidas como ZR1 e ZR2". Os parâmetros de ocupação das ZEIS "são os estabelecidos na legislação municipal de parcelamento do solo urbano e da PMHIS" (redação da Lei 3.154/2026) | zoneamento-Toledo, Art. 37, § 1º e § 2º | **Conflito possível** com os parâmetros do Anexo XXIII usados na seção 2. A Lei de Parcelamento e a PMHIS não estão no acervo: L-R01-07 |
| Vaga descoberta no recuo frontal em ZEIS | "admite-se a utilização da área de recuo frontal para implantação de uma vaga de estacionamento descoberta, observados os parâmetros e salvaguardas" da PMHIS (Lei 3.151/2026) | CODIGO DE OBRAS TOLEDO, Art. 207-A | Não altera a decisão #43 (vagas **cobertas**). L-P1-03 segue sem dispositivo sobre garagem **coberta** no recuo. L-R01-04 (PMHIS fora do acervo) |
| Pergolado coberto no acesso/estacionamento | conta na TO, TP e CA | CODIGO DE OBRAS TOLEDO, Art. 71 | Reforça a seção 2: toda cobertura de garagem ou acesso conta |
| Cisterna da TP | para a redução da TP, a cisterna deve comportar 50% da área de cobertura x o maior índice pluviométrico histórico registrado, com estudo técnico e ART. A ambiguidade "5% na taxa" (5 pontos ou 5% do valor) **não mudou** | zoneamento-Toledo, Art. 68, § 2º e § 3º | L-P1-08 segue aberta e não bloqueante: o projeto não usa a redução (TP 15%). O índice pluviométrico de Toledo não está no acervo (L-R01-06) |
| Vagas, regra de proporção | Art. 96, I fala de "unidade habitacional de apartamento residencial". O Anexo VI, relido, lista "Habitação Unifamiliar" junto com condomínios e multifamiliares sob a proporção 1:1. A linha segue desalinhada na extração; `ler_item` não acha o sub-item "Anexo VI" | CODIGO DE OBRAS TOLEDO, Art. 96, I; Art. 215 (Anexo VI) | L-P1-12 segue aberta, de baixa prioridade: o programa tem 2 vagas |
| Acessibilidade | NBR 9050 exige acessibilidade nas áreas de uso comum de edificações multifamiliares, condomínios e conjuntos; a unidade unifamiliar não consta do escopo | NBR 9050:2020, item 1 | Sem exigência para a casa; opcional conforme P-03 (`diretrizes-projeto.md` §7) |
| Águas pluviais | NBR 10844 existe no acervo (edição 1989). A instalação pluvial só recolhe e conduz águas pluviais, sem interligar outras instalações. Os itens de cálculo (5.1, intensidade de chuva, calhas) não são recuperáveis por `ler_item`; só trechos soltos de busca | NBR 10844:1989, item 4.2.3 | L-P1-15 avança em parte; cálculo de calhas e condutores segue sem os dados (L-R01-03, L-R01-06) |
| Desempenho térmico | NBR 15575-4:2013, item 11.2.1 e 11.2.2 (paredes) e NBR 15575-5:2013, item 11.2.1 (cobertura) trazem U e CT por zona; sem a NBR 15220-3 no acervo a zona de Toledo não é determinável | ver `diretrizes-projeto.md` §4 | L-R01-01 |
| Calçada padrão, rebaixo de guia | Nenhum texto novo. Art. 40 a 44 e Art. 41 (largura mínima 3 m, 2% a 5%, acesso de veículos até 3,00 m) como já registrado. O Anexo III (desenho da calçada padrão) não é legível | CODIGO DE OBRAS TOLEDO, Art. 40 a 44 | L-P1-13 e L-P1-14 seguem abertas; L-P1-13 tem a solução da decisão #43 |
| Lista de normas fora do acervo (CLAUDE.md) | A busca devolveu NBR 6120:2019, NBR 9050:2020, NBR 10844:1989 e NBR 5413 (iluminância). Nenhum valor delas é usado aqui, exceto NBR 9050 e NBR 10844 conforme acima. A lista de `CLAUDE.md` ("ainda fora do acervo") está desatualizada para a NBR 6120; a NBR 15220 segue fora | NBR 6120:2019 (só existência confirmada) | informar o Gerente de projeto |
