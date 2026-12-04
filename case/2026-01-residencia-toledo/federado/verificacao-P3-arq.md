# Verificação P3 (LOD/BEP) — Arquitetônico — 2026-01-residencia-toledo

Data: 2026-11-30 · Autor: Gerente BIM · Objeto: commit `f7d7f9f` (branch `arquitetonico`), IFC `2026-01-residencia-toledo_arq_P3A_R02.ifc` · Referência: `bep.md` R01 (atualizado para R02 nesta verificação)
Método: leitura do `arq.bimc` (`open`, `query_elements`, `schedule`, sem salvar) e análise textual do IFC4 (IfcOpenShell não instalado, L-07; contagem de entidades, classificação, storeys e norte por script próprio sobre o texto do IFC); amostragem das pranchas (ARQ-02 conferida visualmente; PDF com 5 páginas); códigos 3E lidos em NBR 15965-5:2022, item 6.2.6 (`ler_item`).

## Conclusão: APROVADO COM RESSALVAS

O P3 pode ser aprovado em LOD/BEP. As ressalvas abaixo não impedem o anteprojeto, mas as de dono Arquitetônico (A1 a A5) devem ser corrigidas na próxima revisão (R03) e antes do executivo/P4.

## 1. LOD 300 por categoria (BEP §7)

| Categoria | Evidência | Resultado |
|---|---|---|
| Paredes compostas | 15 `IfcWall`; 3 tipos com `IfcMaterialLayerSet` (argamassa 25 + bloco + argamassa 25); `Qto_WallBaseQuantities` em todas | conforme |
| Pisos | 11 `IfcSlab` com camadas (contrapiso 3 camadas, passeio 2, rampa 1, faixa 1) | conforme |
| Cobertura | 4 `IfcRoof` (3 tipos, telha + madeira; sala com lã e forro de gesso) | conforme; estrutura do telhado, vergas e lã do forro dos quartos **declarados**, não modelados (aceito, ver bep §7) |
| Esquadrias | 10 `IfcDoor`, 6 `IfcWindow`, marca única, `Abertura`, `Caixilho`, `Vidro`, 3E | conforme (sem camadas de caixilho/vidro: aceito em P3A) |
| Reservatório e escada | volumes em `IfcBuildingElementProxy` com 3E | aceito como LOD 300 de volume; tampa, boia, extravasor e linha de vida declarados |
| Mobiliário | 30 `IfcFurniture` (LOD 200 do BEP §7), contagem no CSV, fora do orçamento | conforme |
| Ambientes | 7 `IfcSpace` com 4A e Qto; agregados ao Térreo | conforme |
| Pset comum | só `BIMCraft_*`, `Pset_BeamCommon`, `Pset_ColumnCommon`; sem `Pset_WallCommon`/`Pset_DoorCommon` (limitação do BIMCraft) | ressalva R1 |

## 2. Nomenclatura (BEP §5)
`P3A` é **conforme**: o BEP R01 §5 já lista `P3A` (anteprojeto) como fase; o P3 é o portão, não a fase. Nenhum ajuste de regra; R02 apenas explicita. Tipos de elemento no padrão. Não conformidades: família `Reservatorio Elevado R02` leva revisão no nome (A5); `modelo/arq.ifc` (sem revisão, de 11:23, anterior ao R00 nomeado) é arquivo de trabalho obsoleto no repositório (A4).

## 3. Classificação NBR 15965 (IFC: `IFCCLASSIFICATIONREFERENCE`)
- Exportada: 22 referências; 4A em 7 de 7 `IfcSpace`; 3E em todos os elementos de construção, **exceto 1 mobiliário** (Poltrona 800x700x800, `IfcFurniture` #1244 do IFC) sem 3E (A3).
- Códigos propostos pelo Arquitetônico:

| Código proposto | Elemento | Decisão | Base |
|---|---|---|---|
| 3E 14 04 02 08 | calha e rufo (7 + 2 `IfcBeam`) | **CORRIGIR**: calha → 3E 40 02 00 00 00 00; rufo → 3E 14 04 02 00 00 00 (Telhado; sem termo próprio, L-A31 parcial) | item 6.2.6: 3E 14 04 02 08 = "Beiral" (beiral do telhado, não calha); 3E 40 02 = "Elementos para captação de águas pluviais" |
| 3E 36 12 | reservatório | **ACEITO** | 3E 36 12 00 00 00 00 "Elementos para reservação de água potável" |
| 3E 08 06 04 | escada marinheiro | **ACEITO** | 3E 08 06 04 00 00 00 "Escada" (sem termo para escada de marinheiro) |
| 3E 50 06 04 | condensadora | **ACEITO** | 3E 50 06 04 00 00 00 "Condensador para troca de calor de sistemas de refrigeração" |
| 3E 20 02 02 02 | portão de enrolar PG02 e caixa do rolo | **CORRIGIR** → 3E 20 02 02 08 (Porta de enrolar); o BEP R01 dizia que não havia classe de portão e só previa "correr" | 3E 20 02 02 08 "Porta de enrolar" existe no item 6.2.6; erro também no quadro da ARQ-02 (PG02) e em `esquadrias.csv` |
| 3E 12 06 02 / 3E 12 10 02 02 (viga-platibanda, pórtico, pilares) | | ACEITO (já na tabela do BEP) | 3E 12 06 02 "Viga", 3E 12 10 02 02 "Pilar" |
| 3E 16 02 (faixa permeável) | | ACEITO | "Pisos" |

Não há classificação de material 0M no IFC (opcional no BEP §6.3; não exigida).

## 4. Coordenadas, norte, níveis, storeys
- Origem (0,0,0) em site, edifício e Térreo: conforme (BEP §4). `TrueNorth` = (0,−1) e site `Lote Toledo` com `angle` 180: **conforme**.
- Storeys no IFC: Térreo 0, Cobertura 3000, Terreno −150, Alinhamento −275, Meio-fio −350: cotas conforme. Níveis de referência saem como `IfcBuildingStorey` (limitação do BIMCraft); hospedagem: edifício no Térreo, telhados/calhas/platibanda na Cobertura, muro, portões, pórtico, rampa e passeios em Alinhamento. **Regra de níveis incluída no BEP R02 §4.** Meio-fio e Terreno sem elementos: conforme.
- **Parede 100522: no Térreo** (nível 100000, conferido no `.bimc`; no IFC 14 de 15 paredes no Térreo, só o muro 100248 em Alinhamento): conforme.
- Georreferência: ausente (L-02 aberta, não é do Arquitetônico). Nome do site no IFC é `Site` (leve).

## 5. Coerência IFC × quantitativos × pranchas
- Contagens `.bimc` = IFC: wall 15, floor/slab 11, roof 4, beam 12, column 4, door 10, window 6, room/space 7, component 33 (30 mobiliário + 3 proxy): coincidem.
- Ambientes: schedule do modelo = IFC = CSV = ARQ-02 (25,71 / 10,93 / 9,99 / 3,54 / 3,18 / 36,96 / 1,91; total 92,22). Paredes por tipo: 11 de 190 mm, 3 de 140 mm, 1 muro (schedule = CSV). Esquadrias: 16 em `esquadrias.csv`, CSV de quantitativos (10 portas, 6 janelas) e quadros da ARQ-02, idênticos (com o erro do 3E do PG02, item 3).
- `quantitativos.csv` é gerado do IFC por `calculos/quantitativos.py` (não digitado). Exceção declarada e aceita: garagem 36,96 m² injetada do schedule do modelo (`Quadro de áreas`) porque o IFC não traz Qto desse ambiente; coincide com o schedule.
- **Incoerência de texto (A2):** memorial §2 (tabela de coberturas: garagem em telha metálica, cobertura externa termoacústica, "100231 4,6°") e §11 (alvenaria 157,32 m²) estão desatualizados frente ao modelo R02 (todas as coberturas em telha cerâmica; 168,68 m²). Cabeçalho do memorial ainda cita `P3A_R00.ifc`.

## 6. Famílias novas
`Porta Correr Aparente` (3 un.), `Condensadora Split`, `Reservatorio Elevado`, `Escada Marinheiro` e `Sliding Window` J01: **aceitas** no padrão (BEP R02 §7), com a correção do nome da família do reservatório (A5) e, no executivo, classe IFC específica quando possível (hoje `IfcBuildingElementProxy`/`IfcBeam`).

## 7. Prontidão para disciplinas futuras (matriz do BEP §8, ainda inativa)
Pendências do memorial §9 e R02/R02.1, para quando cada disciplina entrar (todas como premissa a validar, não bloqueiam o P3):
- **Estrutural:** laje/plataforma do reservatório (~2,2 t ≈ 21 kN, apoio em 100452, 100241, 100243, 100239 e pilaretes no balanço oeste); abertura da escada na cobertura externa; vergas e pilaretes; estrutura do telhado; pórtico e pilares da cobertura externa (classificados como Pilar/Viga pelo Arquitetônico); platibanda de 3,60 m na divisa oeste. Par crítico previsto: Estrutural × Arquitetônico (folga 10 mm).
- **MEP:** condutores C1 a C7, ladrão e aviso do reservatório sobre a cobertura externa, dimensionamento de 1 000 L (L-A39, L-A40), pressão mínima, dreno do split, pontos elétricos.
- **HVAC:** evaporadora e condensadora (0,575 m do carro B), código 3E 50 06 04.
- **Incêndio:** nenhuma.
- Matriz do BEP: tolerâncias ainda sem fonte (L-10); IfcClash não instalado (L-07). Pares relevantes quando ativar: Estrutural × Arq (reservatório, pórtico), MEP × Arq (condutores nas paredes), HVAC × Arq (condensadora). Sem interferências a registrar agora (só uma disciplina).

## Não conformidades e dono

| ID | Gravidade | Item | Correção | Dono |
|---|---|---|---|---|
| A1 | moderada | 3E de calha/rufo (3E 14 04 02 08 = Beiral) e de PG02/caixa do rolo (3E 20 02 02 02 em vez de 08) | calha 3E 40 02 00 00 00 00; rufo 3E 14 04 02 00 00 00; PG02 e caixa do rolo 3E 20 02 02 08 00 00; reemitir IFC, CSV e quadro ARQ-02 | arquitetonico |
| A2 | moderada | memorial §2 e §11 e cabeçalho desatualizados (coberturas, 157,32 m², R00) | alinhar ao R02 (memorial, planta e quantitativo não podem se contradizer, CLAUDE.md) | arquitetonico |
| A3 | leve | Poltrona sem 3E 56 04 00 00 00 00 | classificar | arquitetonico |
| A4 | leve | `modelo/arq.ifc` obsoleto sem revisão no nome | remover ou regenerar; só IFC nomeados | arquitetonico |
| A5 | leve | família `Reservatorio Elevado R02` com revisão no nome; `Parede externa` com texto de observação ("ver memorial"); site `Site` | renomear; usar sim/não | arquitetonico |
| R1 | ressalva de ferramenta | sem `IsExternal` e sem `Pset_*Common` de parede/porta/janela (L-A34); calhas/rufos como `IfcBeam`, reservatório/escada/condensadora como proxy | aceitos em P3A; contorno no BEP R02 §7; reavaliar no executivo | gerente-bim |

## Mudanças no BEP (R01 → R02)
Seção 4: Cobertura 3000 ratificada (L-09 resolvida) e regra de hospedagem dos níveis de referência no IFC, norte e origem conferidos. Seção 5: `P3A` confirmado conforme; família/tipo sem revisão; arquivo de trabalho não é entrega. Seção 6.1: códigos novos (portão de enrolar, calha, rufo, escada, reservatório, condensadora, cobertura, faixa permeável). Seção 7: famílias aceitas, itens declarados em vez de modelados, regra `Parede externa`. Seção 9: nota de pendências. Seção 11: L-09 resolvida; L-A31 parcial; L-A34 nova.

## Para o gerente-projeto (não editei `decisoes.md` nem `portoes.md`)
1. Registrar em `decisoes.md`: parecer P3 (LOD/BEP) APROVADO COM RESSALVAS; BEP R02; ratificação de Cobertura 3000 (L-09); `P3A` conforme.
2. Registrar em `portoes.md`: P3 aprovado por LOD/BEP com ressalvas A1 a A5, a corrigir pelo Arquitetônico em R03 (prazo antes do P4); a tarefa "Conferência LOD/BEP do ARQ" concluída; "modelo federado e relatório de interferências" segue aguardando o P4.
3. P4 no piloto atual (uma disciplina): registrar a dispensa de interferências inter-disciplinas (BEP §9), mantendo a conferência de coerência do R03.
4. Pedir ao Arquitetônico as correções A1 a A5 (itens do quadro acima).
5. Lacunas: L-A31 (rufo sem termo 3E), L-A34 (`IsExternal`), L-07 (IfcOpenShell não instalado), L-02 (georreferência) seguem abertas.
6. Mudança de nível Cobertura: nenhuma além da ratificação.
