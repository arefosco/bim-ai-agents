# BEP — Plano de execução BIM — 2026-01-residencia-toledo

Versão: R03 (supera R02) · Data: 2026-12-01 · Autor: Gerente BIM · Aprovador: Gerente de projeto

Histórico de revisões:

| Rev | Data | Mudanças |
|---|---|---|
| 0.1 | 2026-11-25 | BEP inicial (P0), aprovado em P0 |
| R01 | 2026-11-26 | Tabela de classificação NBR 15965 (L-04) na seção 6; parâmetros de classificação exportáveis ao IFC (L-08, testado); nível de referência `Alinhamento (referência)` −275 e ambiente `07 Circulação` (pedido P-A1 do Arquitetônico); layout de mobiliário LOD 200 em P2; releitura das lacunas (seção 11: resolvidas L-04, L-05, L-08; parcial L-06 e L-12) |
| R02 | 2026-11-30 | Verificação do P3 do Arquitetônico (`federado/verificacao-P3-arq.md`): códigos 3E adicionais aceitos/corrigidos (seção 6.1: portão de enrolar 3E 20 02 02 08, calha 3E 40 02, escada, reservatório, condensadora, pilar/viga de cobertura, faixa permeável); regra de níveis de referência no IFC e ratificação do nível Cobertura 3000 (seção 4, L-09); fase `P3A` confirmada como conforme e regra de nome de família sem revisão (seção 5); famílias novas aceitas e requisitos de IFC (seção 7); pendências por disciplina futura (seção 8); seção 11 atualizada |
| R03 | 2026-12-01 | Biblioteca de famílias do time (`federado/familias/`, seção 6.3): 27 famílias `.bimf` com geometria representativa, símbolo de planta e 3E; regra "elementos de projeto usam famílias da biblioteca; volume genérico só como placeholder declarado" |

Conceito de BEP: NBR ISO 19650-2 Parte 2:2022, item 3.1.3.1 ("plano que explana como os aspectos da gestão da informação do contrato serão conduzidos pela equipe de entrega"). Estrutura de seções segue `templates/bep.md`; o conteúdo é proporcional a uma residência unifamiliar térrea.

## 1. Objetivos e usos BIM

Projeto: residência unifamiliar térrea, Toledo-PR, padrão R1-N. Terreno plano 10 x 25 m (frente 10 m, meio de quadra). Programa: 2 quartos, 1 banheiro, sala/cozinha conjugadas, lavanderia, garagem coberta para 2 carros.

Usos BIM do piloto:
1. Modelagem arquitetônica autoral (planta, cortes, fachadas, cobertura) no BIMCraft.
2. Quantitativos extraídos do modelo (`schedule` -> `quantitativos.csv`), nunca digitados.
3. Pranchas geradas do modelo (`render`/`save`).
4. Verificação normativa do Revisor sobre o modelo (P5).
5. Layout de mobiliário no modelo arquitetônico (LOD 200, desde o P2) para verificar o uso do espaço: circulações, folgas e posição de esquadrias (ver seção 7).
6. Coordenação e federação: **previstas, não executadas no piloto atual** (só uma disciplina modela). O fluxo fica definido para a fase futura (seções 8 e 9).

Escopo ativo agora: **Arquitetônico**. Estrutural, MEP, HVAC e Incêndio: **fora do escopo do piloto**, previstos neste BEP como fase futura (nenhuma entrega de modelo exigida até decisão do Gerente de projeto).

## 2. Papéis e responsabilidades

| Papel | Agente/humano | Responsabilidade BIM | Estado |
|---|---|---|---|
| Gerente de projeto | agente + humano aprovador | aprova este BEP (P0), P4, merges | ativo |
| Gerente BIM | agente | dono do BEP, padrões, federação, interferências, parecer de LOD/BEP em P3 | ativo |
| Arquitetônico | agente | modelo `arq`, exporta IFC4 a cada entrega | ativo |
| Documentação inicial | agente | briefing, terreno, legislação (insumo de dados) | ativo |
| Revisor | agente (só leitura) | pareceres em `revisao/` | ativo (P5) |
| Estrutural + fundações | agente | modelo `est` | fase futura |
| MEP | agente | modelo `mep` | fase futura |
| HVAC | agente | modelo `hvac` | fase futura |
| Incêndio | agente | modelo `incendio` | fase futura |
| Responsável técnico | humano habilitado | ART/RRT, aprovação P6 | a designar |

Cada agente escreve só na sua pasta; mudança em outra disciplina vira pedido em `decisoes.md` ao dono.

## 3. Software e formatos

- BIMCraft **0.12.0** (confirmado por `bimcraft-cli --version` em 2026-11-26; o MCP `list_commands` não expõe número de versão), via MCP `bimcraft-cli mcp` headless. Comandos confirmados para este BEP: `level`, `link` (vínculo de .bimc/.ifc como referência não editável, com `at`, `angle`, `by: base|shared`), `reload`, além dos de modelagem.
- Nativo: `modelo/<disciplina>.bimc` (fonte). Troca: **IFC4** `modelo/<disciplina>.ifc` (NBR ISO 16739-1:2023, item 1: esquema de dados e formato de arquivo de troca), versionados juntos.
- Federação: `federado/federado.bimc` com os IFC vinculados por `link`. O `link` do BIMCraft não seleciona, não quantifica nem verifica o vínculo; a detecção de interferências usa IfcOpenShell/IfcClash (versão a registrar no relatório). Disponibilidade do IfcOpenShell neste ambiente: **não verificada** (ver pendências).
- Ambiente comum de dados (CDE): repositório git do time (branch por agente, merge só do Gerente de projeto). Estados WIP/compartilhado/publicado/arquivado mapeados em git: branch do agente = em andamento; merge na `main` após portão = publicado; histórico = arquivado (ver NBR ISO 19650-1:2022, item 12.7, sobre o estado arquivado).

## 4. Coordenadas e níveis

| Item | Definição |
|---|---|
| Unidade | milímetro (comandos e modelo) |
| Origem do projeto (0,0) | vértice frontal-esquerdo do lote, visto da rua olhando para o lote; com a frente voltada para o norte (decisão #18), é o vértice **NE** do lote |
| Eixo x | ao longo da frente, 0 a 10000 mm; aponta para **oeste** (leste verdadeiro = −x) |
| Eixo y | da frente para o fundo, 0 a 25000 mm; aponta para **sul** (norte verdadeiro = −y) |
| Eixo z | cota 0 = piso acabado do Térreo |
| Ponto de levantamento / coordenadas compartilhadas | **LACUNA**: sem coordenadas georreferenciadas (SIRGAS 2000 / UTM) nem marco topográfico fornecidos. Enquanto não houver, usar o sistema local acima, `link` com `by: manual`, `at: [0,0]`, `angle: 0` |
| Norte verdadeiro | Aponta para **−y**, a 180° do norte de projeto (+y): a frente do lote (y=0) está voltada para o norte (cliente, 2026-11-25, decisão #18). Modelos mantêm o norte de projeto em +y (sem `rotate_project_north`); o norte verdadeiro vai no site ativo do BIMCraft: `location {name, angle: 180, activate: true}` (`angle` = de norte de projeto a norte verdadeiro, graus, positivo a leste). Georreferência (`georeference`) segue LACUNA (L-02); a rotação do mapa será derivada desse mesmo ângulo quando houver CRS |
| Todas as disciplinas | mesma origem, `at: [0,0]`, `angle: 0`; modelo com origem deslocada é devolvido |

Níveis (nomes exatos, usar em todos os modelos):

| Nível | Cota (mm) | Definição |
|---|---|---|
| Térreo | 0 | piso acabado interno |
| Terreno (referência) | −150 | terreno plano (decisão #20); nível/referência, não é pavimento |
| Meio-fio (referência) | −350 | 200 mm abaixo do terreno (declaração do cliente, decisão #20) |
| Alinhamento (referência) | −275 | alinhamento/testada do lote: calçada de 3,00 m a 2,5% sobe 75 mm sobre o meio-fio (−350 + 75); pedido P-A1 do Arquitetônico (memorial, seções 4.4 e 8), de acordo; nível de referência, não é pavimento |
| Cobertura | 3000 | **ratificado em R02** (L-09 resolvida): nível-base dos telhados, calhas, rufos e da platibanda; paredes e telhados têm topo próprio (platibanda +3600, cumeeiras até +4730), sem novo nível |

Decisão #20: terreno plano, **200 mm acima do meio-fio** (declaração do cliente, sem levantamento topográfico). Térreo = piso acabado a **0 mm**, terreno a **−150 mm** (piso +150 mm sobre o terreno) e meio-fio a **−350 mm**. A cota de 150 mm é decisão de projeto sem norma citada aqui; o Arquitetônico ratifica (L-09). Garagem: se precisar de rampa/soleira diferente, o Arquitetônico propõe em `decisoes.md`.

**Regra de níveis no IFC (R02).** O BIMCraft exporta todos os níveis, inclusive os de referência, como `IfcBuildingStorey` (limitação da ferramenta, conferida no IFC `P3A_R02`: 5 storeys). Regra: o edifício (paredes, pisos internos, esquadrias, ambientes, mobiliário, equipamentos) é hospedado em `Térreo`; telhados, calhas, rufos e platibanda em `Cobertura`; elementos de implantação externos (muro, portões de rua, pórtico, rampa, passeios, faixa permeável) em `Alinhamento (referência)`. `Terreno (referência)` e `Meio-fio (referência)` não hospedam elementos. Nenhuma outra disciplina cria storey novo sem registrar aqui; consumidores devem ler a cota (`Elevation`) e não assumir que todo storey é pavimento. Norte: `IfcGeometricRepresentationContext.TrueNorth` = (0,−1) e site ativo com `angle` 180, conferidos no `P3A_R02`; origem (0,0,0) no site, no edifício e no Térreo.

Os níveis são criados com `level {elevation, name}`; fundações/estrutura abaixo de 0 usarão níveis negativos adicionais criados pelo Estrutural quando entrar (nome `Fundação`, a definir).

## 5. Nomenclatura

Princípio: o nome do contêiner de informação segue convenção previamente acordada (NBR ISO 19650-1:2022, item 3.3.12, Nota 3).

- Arquivos IFC: `<id>_<disciplina>_<fase>_<rev>.ifc`. Ex.: `2026-01-residencia-toledo_arq_P3A_R00.ifc`.
  - disciplina: `arq`, `est`, `mep`, `hvac`, `incendio`; federado: `fed`.
  - fase: `P2`, `P3A` (anteprojeto), `P3E` (executivo), `P4`. **`P3A` é a fase do anteprojeto e já constava nesta seção: o IFC `..._arq_P3A_R02.ifc` é conforme; o portão P3 não entra no nome.**
  - rev: `R00`, `R01`, ... A revisão vale só no nome do arquivo e do carimbo; **nomes de família e de tipo não levam revisão** (ex.: `Reservatorio Elevado`, não `Reservatorio Elevado R02`).
  - Arquivo de trabalho sem revisão (`modelo/arq.ifc`) não é entrega: não versionar junto das revisões nomeadas.
- Arquivos nativos: `modelo/<disciplina>.bimc` (sem revisão no nome; revisão pelo git/tag).
- Níveis: `Térreo`, `Cobertura` e os de referência `Terreno (referência)`, `Alinhamento (referência)`, `Meio-fio (referência)` (acentuados, exatamente assim).
- Ambientes (room): `<NN> <Nome>` com nomes do programa: `01 Sala/Cozinha`, `02 Quarto 1`, `03 Quarto 2`, `04 Banheiro`, `05 Lavanderia`, `06 Garagem`, `07 Circulação` (incluído em R01, pedido P-A1; o programa original não a listava).
- Tipos de elemento: `<Categoria> - <descrição> - <dimensão>` (ex.: `Parede - Alvenaria bloco 140 - 190mm`, `Porta - Madeira 800x2100`). O prefixo/código por elemento segue a seção 6.
- Marcas (Mark) de portas/janelas: `P01...`, `J01...`, únicas por projeto.

## 6. Classificação

Sistema: NBR 15965. Tabelas usadas: 3E elementos (NBR 15965-5:2022, item 6.2.6, que no acervo contém o Anexo A, tabela da classe 3E), 4A espaços (NBR 15965-6:2022, item 01, Anexo B, tabela da classe 4A, "Espaços residenciais" 4A 19), 0M materiais (NBR 15965-2:2012, item 4, Tabela 1). A 3E especializa por "função" e "forma" (NBR 15965-5:2022, item 5.1.1). Os códigos abaixo foram lidos com `ler_item` nesta revisão; formato de 7 pares (níveis 5 e 6 preenchidos com 00 quando não usados: NBR 15965-5:2022, item 6.2.6).

### 6.1 Tabela 3E por tipo de elemento (parâmetro de tipo `Classificacao 3E`)

| Elemento do modelo | Código 3E | Termo |
|---|---|---|
| Parede externa e interna (tipo composto, camadas no mesmo tipo) | 3E 14 02 00 00 00 00 | Parede |
| Núcleo / acabamento da parede, se modelados como camadas separadas | 3E 14 02 02 00 00 00 / 3E 14 02 04 00 00 00 | Núcleo de parede / Acabamento de parede |
| Porta interna e externa de giro | 3E 20 02 02 04 00 00 | Porta de girar |
| Portão de correr da garagem (o acervo não traz classe "portão") | 3E 20 02 02 02 00 00 | Porta de correr |
| Portão de enrolar e sua caixa do rolo (R02, corrige o uso de `…02 02` pelo Arquitetônico) | 3E 20 02 02 08 00 00 | Porta de enrolar (NBR 15965-5:2022, item 6.2.6) |
| Porta de correr aparente (folha por fora da parede) | 3E 20 02 02 02 00 00 | Porta de correr |
| Janela de correr | 3E 20 04 02 02 00 00 | Janela de correr |
| Janela basculante / projetante / pivotante | 3E 20 04 02 06 00 00 / 3E 20 04 02 08 00 00 / 3E 20 04 02 04 00 00 | Janela basculante / projetante / pivotante |
| Piso (floor de acabamento) | 3E 16 02 00 00 00 00 | Pisos (contrapiso 3E 16 02 02; revestimento de piso 3E 16 02 04; soleira 3E 16 02 06) |
| Cobertura (roof) | 3E 14 04 00 00 00 00 | Cobertura (telhado 3E 14 04 02; telhamento 3E 14 04 02 10; beiral 3E 14 04 02 08) |
| Forro | 3E 16 04 00 00 00 00 | Forros |
| Rodapé | 3E 16 06 04 00 00 00 | Rodapé |
| Muro de divisa | 3E 02 10 04 00 00 00 | Muro para delimitação de implantação |
| Rampa de acesso da garagem | 3E 08 06 02 00 00 00 | Rampa |
| Escada marinheiro de acesso ao reservatório (R02, aceito) | 3E 08 06 04 00 00 00 | Escada (não há termo para escada de marinheiro; nível mais específico) |
| Reservatório elevado de água potável (R02, aceito) | 3E 36 12 00 00 00 00 | Elementos para reservação de água potável |
| Condensadora do split (R02, aceito; HVAC confirma ao entrar) | 3E 50 06 04 00 00 00 | Condensador para troca de calor de sistemas de refrigeração |
| Calha (R02, corrige o 3E 14 04 02 08 do Arquitetônico) | 3E 40 02 00 00 00 00 | Elementos para captação de águas pluviais (a norma não detalha abaixo do nível 3; "Beiral" 3E 14 04 02 08 é o beiral do telhado, não a calha) |
| Rufo (R02) | 3E 14 04 02 00 00 00 | Telhado (a norma não traz termo para rufo: LACUNA L-A31 mantida; usar o nível mais próximo) |
| Pilar da cobertura externa; viga-platibanda; viga e pilares do pórtico | 3E 12 10 02 02 00 00; 3E 12 06 02 00 00 00 | Pilar; Viga (R02, aceitos; o Estrutural reclassifica ao assumir) |
| Faixa permeável da calçada | 3E 16 02 00 00 00 00 | Pisos (R02, aceito; a faixa é piso permeável) |
| Mobiliário (layout, LOD 200) | 3E 56 04 00 00 00 00 | Elementos de mobiliário |
| Laje / viga / pilar (futuros, Estrutural) | 3E 12 06 08 00 00 00 / 3E 12 06 02 00 00 00 / 3E 12 10 02 02 00 00 | Laje / Viga / Pilar |

A 3E não distingue parede externa de interna: a função vai no nome do tipo (seção 5) e na propriedade `IsExternal` do IFC (Pset_WallCommon), não no código.

### 6.2 Tabela 4A por ambiente (parâmetro de instância `Classificacao 4A` no room)

| Ambiente | Código 4A | Termo |
|---|---|---|
| 01 Sala/Cozinha | 4A 19 01 07 00 00 00 | Sala de estar (função predominante; a cozinha é 4A 19 01 25 00 00 00, Cozinha; o room é único, então registra-se só o primeiro código e a cozinha vai no nome) |
| 02 Quarto 1 | 4A 19 01 01 00 00 00 | Dormitório |
| 03 Quarto 2 | 4A 19 01 01 00 00 00 | Dormitório |
| 04 Banheiro | 4A 19 04 07 00 00 00 | Banheiro residencial |
| 05 Lavanderia | 4A 19 04 04 00 00 00 | Lavanderia |
| 06 Garagem | 4A 19 04 13 00 00 00 | Garagem |
| 07 Circulação | 4A 19 04 10 00 00 00 | Circulação |

### 6.3 Tabela 0M por material (opcional; parâmetro de tipo `Material 0M`)

Uma porta pode receber código 0M além do 2C (NBR 15965-4:2021, item 5.1.2, exemplo com Pinus). Códigos lidos em NBR 15965-2:2012, item 4 (Tabela 1), no formato impresso na norma:

| Material | Código 0M |
|---|---|
| Cerâmica (bloco, piso, telha cerâmicos) | 0M.20.10.03.09 |
| Madeira (porta de madeira) | 0M.20.30.03.01 |
| Vidro | 0M.20.10.11.01.01 |
| Alumínio (esquadria) | 0M.10.10.17 |
| Aços carbono | 0M.20.20.01.01 |
| Cimento comum | 0M.20.10.05.03.01 |
| Gesso | 0M.20.10.05.07 |
| PVC | 0M.20.60.07.16 |

Concreto e argamassa não têm código 0M na Tabela 1 da NBR 15965-2:2012 (busca no texto lido não os retorna): usar só a 3E/nome do tipo, sem inventar código.

### 6.4 Gravação no BIMCraft e no IFC (testado)

Testado em modelo novo (`new_model`, não o do Arquitetônico) com `bimcraft-cli 0.12.0`: o comando `parameter {name, kind: text, categories, scope: type, classification: {system, edition}}` transforma um parâmetro de texto em código de classificação; o valor vai por `type_parameter {category, type, values}` (tipos) ou `modify {id, params}` (instância, room). A exportação `save .ifc` gerou `IFCCLASSIFICATION` e `IFCCLASSIFICATIONREFERENCE` ligados por `IFCRELASSOCIATESCLASSIFICATION`. Receita exigida a todas as disciplinas:

```
parameter {"name":"Classificacao 3E","kind":"text","categories":["wall","door","window","floor","roof","component"],"scope":"type","classification":{"system":"NBR 15965-5","edition":"2022"}}
parameter {"name":"Classificacao 4A","kind":"text","categories":["room"],"classification":{"system":"NBR 15965-6","edition":"2022"}}
```

Um parâmetro de classificação cobre os tipos de todas as categorias listadas. Para materiais 0M, criar `Material 0M` com `classification {"system":"NBR 15965-2","edition":"2012"}`. Classificação passa a ser **exigida** no P3 (LOD 300); em P2 é desejável.

### 6.3 Biblioteca de famílias do time (R03)

Local: `federado/familias/` (catálogo em `catalogo.md`, prancha `prancha-catalogo.png`, conferência por grupo em `previews/vitrine_*`). Formato `.bimf` do BIMCraft 0.12.0 (o BIMCraft não carrega `.rfa`); regenerável por `gerar_familias.py` e `exportar_nativas.py`. Antes de carregar, rodar `materiais.script` (as famílias exigem esses materiais na biblioteca do projeto).

**Regra:** elementos de projeto (mobiliário, louças, esquadrias, equipamentos, portões, reservatório, veículo) usam famílias desta biblioteca. Volume genérico (caixa) só é aceito como placeholder **declarado** (família/tipo com sufixo `PLACEHOLDER` e pendência registrada), e é devolvido na verificação do LOD. Família nova ou alterada entra na biblioteca por pedido ao Gerente BIM, que a valida (`render family` em 3D e planta) e a registra no catálogo.

Famílias aceitas: Cama, Criado-mudo, Guarda-roupa, Sofa, Poltrona, Mesa de Centro, Rack TV, Mesa de Jantar, Bancada Pia, Fogao, Geladeira, Armario Aereo, Vaso Sanitario, Lavatorio, Box Chuveiro, Tanque, Maquina de Lavar, Carro Sedan, Condensadora Split, Evaporadora Hi-Wall, Reservatorio Polietileno, Janela Maxim-ar, Porta Correr Aparente, Portao Enrolar, Portao Pedestre, Single Door (porta de giro) e Sliding Window (janela de correr), com os tipos listados no catálogo; nome de tipo no padrão da seção 5. Cada família traz `Width`/`Depth`/`Height`, material, parâmetro de tipo `Classificacao 3E`, `operation` nas esquadrias, `kind` nas louças, conectores de tubulação nas louças e eletrodomésticos hidráulicos, e símbolo de planta (NBR 6492). Classificação 3E usada (NBR 15965-5:2022, item 6.2.6): mobiliário 3E 56 04 00 00 00 00; eletrodomésticos 3E 56 06 00 00 00 00; louças 3E 38 16 00 00 00 00; veículo 3E 56 00 00 00 00 00 (elemento móvel; não é elemento da construção); evaporadora 3E 50 06 02 00 00 00 (condensadora e demais códigos: seção 6.1); portão de pedestre 3E 20 02 02 04 00 00 (porta de girar). Esses códigos se somam à tabela 6.1.

**Limitações:** medidas de mobiliário vêm das pegadas do modelo P3A e do padrão comercial brasileiro, não de catálogo de fabricante (a biblioteca Revit do cliente não traz medidas nos nomes de arquivo e os `.csv` são de conexões hidráulicas); reservatório, split e vaso: conferir no fabricante antes do executivo; o catálogo marca cada fonte. `Classificacao 3E` na família é valor padrão: o parâmetro de projeto do tipo prevalece no modelo. Para trocar um cubo `Mobiliario - ...` do arq por família, o Arquitetônico substitui o componente (mesmos centros e dimensões de pegada; `Vaso Sanitario` tem 360x700, sem a folga do cubo de 600x700).

## 7. LOD por fase e disciplina

O nível de informação necessária é determinado pelo propósito de cada entregável, com qualidade, quantidade e granularidade, e a granularidade dos dados alfanuméricos é no mínimo tão importante quanto a geometria (NBR ISO 19650-1:2022, item 11.2; definição em 3.3.16). Neste BEP a escala LOD 100-400 abaixo é **convenção do time**, não valor de norma. Escala adotada: LOD 100 conceitual, 200 genérico, 300 específico/quantificável, 350 com interfaces, 400 fabricação (não usado).

| Disciplina | P2 estudo preliminar | P3 anteprojeto | P3 executivo | Estado |
|---|---|---|---|---|
| Arquitetônico | LOD 200 (volumes, paredes, ambientes, cobertura genérica, níveis, **layout de mobiliário** em componentes genéricos com dimensões reais) | LOD 300 (paredes com camadas, esquadrias, pisos, escada se houver, cobertura, rooms com área, quantificável) | LOD 300 + marcas e tipos finais; 350 nas interfaces com futuras disciplinas (shafts, furos, caixas) | ativo |
| Estrutural + fundações | n/a | LOD 200 | LOD 300 | fase futura |
| MEP | n/a | LOD 200 (pontos e shafts) | LOD 300 (rotas, equipamentos) | fase futura |
| HVAC | n/a | LOD 200 | LOD 300 | fase futura |
| Incêndio | n/a | LOD 200 (extintores, sinalização, rotas) | LOD 300 | fase futura |

Mobiliário (pedido R01): no P2, layout em LOD 200 no modelo `arq`, categoria `component`, nível Térreo, classificação 3E 56 04 00 00 00 00 (seção 6.1), nome `Mobiliario - <descrição> - <LxPxA mm>`, usado para verificar uso do espaço (circulações, folgas, abertura das portas, posição de esquadrias e pontos). Mobiliário é informação de verificação, não de quantitativo: fica fora de `quantitativos.csv` salvo pedido do Gerente de projeto. Mantém-se no P3 e é atualizado, conforme o princípio de entregar só a informação necessária (NBR ISO 19650-1:2022, item 11.2).

**Famílias aceitas em R02 (verificação do P3):** `Porta Correr Aparente`, `Condensadora Split`, `Reservatorio Elevado`, `Escada Marinheiro` e `Sliding Window` (tipo `Janela - Correr 1525x2350`): nome de tipo no padrão `<Categoria> - <descrição> <dimensão>` da seção 5 (o BIMCraft exporta o nome como `Família:Tipo`), classificação 3E por tipo, marca única, no IFC como `IfcDoor`/`IfcWindow` ou `IfcBuildingElementProxy`. Aceitos como volumes LOD 300 de anteprojeto; no executivo, usar classe IFC específica (ex.: `IfcTank`, `IfcStair`, `IfcUnitaryEquipment`, `IfcPipeSegment`) se o BIMCraft 0.12.0 permitir, senão registrar a limitação. Calhas, rufos e caixa do rolo saem como `IfcBeam` (limitação da ferramenta): aceito em P3A, com o 3E correto como identificador. `IsExternal` (Pset_WallCommon) **não é exportado** (L-A34): a regra do BEP passa a ser o parâmetro de tipo/instância `Parede externa` (sim/não, texto limpo, sem observações); o consumidor não deve depender de `IsExternal` até haver versão do BIMCraft que o exporte.

Itens **declarados em vez de modelados** no anteprojeto (aceitos em LOD 300 de P3A, a modelar ou transferir no executivo): estrutura de telhado (tesouras, terças), vergas e pilaretes, lã mineral do forro dos quartos, tampa/boia/extravasor do reservatório, linha de vida, condutores de calha (C1 a C7), evaporadora do split, pontos de dreno e elétricos.

Informação mínima por objeto (Arquitetônico, LOD 300): nível, tipo, material/camadas, classificação (seção 6), marca (portas/janelas), ambiente (rooms com nome e área). Quantitativos devem sair sem pós-edição manual.

## 8. Matriz de interferências e tolerâncias

Método: IfcOpenShell/IfcClash sobre os IFC4 das disciplinas, por pares; registrar versão e método em `federado/interferencias-<data>.md`. Detecção por pares só após os modelos passarem pela verificação de BEP (origem, nomenclatura, classificação, LOD); modelo fora do BEP é devolvido antes da federação.

Estado: **inativa no piloto atual** (só `arq`). Ativa quando a segunda disciplina entrar.

| Par | Tolerância | Crítica se |
|---|---|---|
| Estrutural x Arquitetônico | 0 mm (colisão sólida); folga 10 mm | pilar/viga/fundação ocupa vão de porta/janela, atravessa ambiente fora do previsto, reduz passagem útil de circulação ou garagem |
| MEP x Estrutural | 0 mm; folga 20 mm | tubulação/eletroduto atravessa pilar, viga ou fundação sem furo/passagem previstos |
| MEP x Arquitetônico | 0 mm; folga 10 mm | rota atravessa esquadria ou parede fora de shaft/furo, equipamento invade passagem |
| HVAC x Estrutural | 0 mm; folga 20 mm | duto/equipamento atravessa elemento estrutural |
| HVAC x MEP | 0 mm; folga 25 mm | colisão sólida entre dutos e tubulações |
| HVAC x Arquitetônico | 0 mm | equipamento/duto invade ambiente fora do previsto |
| Incêndio x todas | 0 mm | extintor/sinalização/rota obstruídos; elemento no caminho de saída |

Gravidade: crítica (colisão física que impede execução ou invalida função, bloqueia P4), moderada (folga abaixo da tolerância ou ajuste necessário, exige plano com dono e prazo), leve (sem impacto de execução). P4 fecha com **zero críticas** e moderadas com plano. Os valores de tolerância são propostas do Gerente BIM, **sem fonte normativa citada**; confirmar com os agentes de cada disciplina antes de ativar.

## 9. Calendário de entregas de modelos

Datas são marcos relativos (o cronograma de P0 é do Gerente de projeto; datas absolutas a preencher por ele). Referência de abertura: 2026-11-25.

| Marco | Entrega de modelo | Responsável | Verificação Gerente BIM |
|---|---|---|---|
| P0 | BEP 0.1 | Gerente BIM | aprovação do Gerente de projeto |
| P1 | nenhuma (dados de terreno e programa) | Documentação inicial | confirma origem/norte/cota do terreno (resolve lacunas da seção 4) |
| P2 | `arq.bimc` + `arq_P2_R00.ifc` (LOD 200) | Arquitetônico | checagem leve de origem, níveis, nomes |
| P3 | `arq.bimc` + `arq_P3A/P3E_Rnn.ifc` (LOD 300) | Arquitetônico | parecer de LOD/BEP (portão P3) |
| P3 (futuro) | `est`, `mep`, `hvac`, `incendio` em IFC4 (LOD 200 no anteprojeto; pendências recebidas do Arquitetônico na verificação P3: ver `federado/verificacao-P3-arq.md`, seção 7) | respectivas disciplinas | parecer de LOD/BEP por disciplina |
| P4 | `federado/federado.bimc` + `interferencias-<data>.md` | Gerente BIM | relatório final; no piloto atual P4 é trivial (uma disciplina), registrar a dispensa de interferências inter-disciplinas em `portoes.md` |
| P5 | IFC final congelado | Arquitetônico | entrega ao Revisor |

## 10. Segurança da informação (ISO 19650-5)

Triagem de segurança: o projeto é residência unifamiliar privada, sem indicação de ativo sensível. Contém **informação pessoal e comercial do cliente** (endereço, planta da residência). Pela NBR ISO 19650-5:2025, item 4.9, uma abordagem voltada à segurança é requerida quando o empreendimento ou informações de terceiros forem considerados sensíveis; aqui adota-se abordagem proporcional mínima. O processo de triagem de segurança (NBR ISO 19650-5:2025, item 4.7, Figura 3) deve ser aplicado; o desfecho ST4 ("proteger quaisquer informações comerciais e pessoais sensíveis") é o que se presume aqui, mas o encaminhamento da Figura 3 (respostas A/B) não veio legível no texto e fica a confirmar pelo humano responsável:
- repositório git privado durante o projeto; sem publicação do modelo, IFC ou pranchas fora do time antes do P6. Após o fechamento do P6, o case foi publicado como portfólio com autorização do proprietário (sem endereço, matrícula nem dados pessoais);
- sem dados pessoais do cliente dentro do IFC (nome, CPF) além do necessário nos carimbos de prancha;
- nada sai para cliente, prefeitura ou Corpo de Bombeiros antes do P6.
A classificação formal de sensibilidade é decisão do humano responsável (ver pendências).

## 11. Pendências e lacunas (para o Gerente de projeto transcrever em `decisoes.md`)

Releitura em R01 (2026-11-26, acervo atualizado).

| ID | Tipo | Descrição | Dono sugerido | Estado R01 |
|---|---|---|---|---|
| L-02 | LACUNA de dado | Coordenadas compartilhadas (SIRGAS 2000/UTM) e ponto de levantamento ausentes | Documentação inicial | aberta (dado do cliente; acervo não ajuda) |
| L-04 | LACUNA de norma | Códigos 3E/0M/4A | Gerente BIM | **resolvida**: NBR 15965-5:2022, item 6.2.6 (Anexo A, 3E); NBR 15965-6:2022, item 01 (Anexo B, 4A); NBR 15965-2:2012, item 4 (Tabela 1, 0M). Tabelas na seção 6. Resíduo: concreto e argamassa sem código 0M |
| L-05 | LACUNA de norma | LOD/LOIN | Gerente BIM | **resolvida no conceito**: NBR ISO 19650-1:2022, itens 11.2 e 3.3.16. Valores LOD 100-400 permanecem convenção do time (declarada na seção 7), a norma não os fixa |
| L-06 | LACUNA de norma | ISO 29481-1, ISO 23386, ISO 19650-6 | Gerente BIM | **parcial**: ISO 29481-1:2025, p.7 (escopo: IDM documenta caso de uso e requisitos de troca) lida; ISO 23386 só existe como DIN EN ISO 23386:2020 (alemão, item 3.9 lido), sem texto em PT/EN; ISO 19650-6 não localizada no acervo (a busca retorna só 19650-5). Aberta para 23386 (edição EN/PT) e 19650-6 |
| L-07 | Ferramenta | IfcOpenShell/IfcClash | Gerente BIM | aberta, **verificada**: `import ifcopenshell` e `import ifcclash` falham no python3 do ambiente (2026-11-26). Instalar só quando houver 2+ disciplinas |
| L-08 | Ferramenta | Versão do BIMCraft e parâmetro de classificação no IFC | Gerente BIM | **resolvida**: `bimcraft-cli --version` = 0.12.0; classificação exporta como `IFCCLASSIFICATIONREFERENCE` (seção 6.4, teste em modelo novo) |
| L-09 | Decisão | Ratificar nível Térreo = piso acabado 0 mm e cota Cobertura 3000 mm | Arquitetônico | **resolvida (R02)**: o modelo `P3A_R02` usa Térreo 0 e Cobertura 3000 e o Gerente BIM ratifica na seção 4 |
| L-10 | Decisão | Tolerâncias de interferência (seção 8) sem fonte normativa; validar antes de ativar | Gerente de projeto | aberta (busca de norma de tolerância não retornou fonte; só diretrizes_bim, item 7.2.4, e ASBEA sobre federação, sem valores) |
| L-11 | Decisão | Escopo do piloto | Gerente de projeto | resolvida (decisão #2) |
| L-12 | Normas | NBR 6120, 6123, 8036, 6484, 5419 e 15220 fora do acervo | Gerente de projeto | **parcial**: NBR 6120:2019 agora no acervo (item 5.4 lido); NBR 6123, 6484, 8036, 5419 e 15220 seguem ausentes (aparecem só como referência em outras normas). NBR 6122:2010 existe, mas não estava na lista. Não afetam este BEP |
| L-A31 | LACUNA de norma | Código 3E de calha e rufo | Gerente BIM | **parcial (R02)**: calha = 3E 40 02 (captação de águas pluviais, NBR 15965-5:2022, item 6.2.6); rufo sem termo (3E 14 04 02 usado); levar à ABNT se o executivo exigir mais detalhe |
| L-A34 | Ferramenta | `IsExternal` não exportado no IFC pelo BIMCraft 0.12.0 | Gerente BIM / Arquitetônico | aberta; contorno na seção 7 |

Nota de geometria (L-P1-06): os eixos x (oeste) e y (sul) são os eixos leste/norte verdadeiros girados 180° no plano, ou seja, rotação pura sem espelhamento; isso é o `angle: 180` da seção 4.
