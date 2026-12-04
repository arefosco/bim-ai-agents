# Relatório de interferências P4 — 2026-01-residencia-toledo

Data: 2026-11-30 · Autor: Gerente BIM · Objeto: `arq/modelo/2026-01-residencia-toledo_arq_P3A_R03.ifc` (IFC4, 111 elementos com geometria) · BEP R02

## Conclusão

**Interferências críticas = 0. Critério do P4 atendido (escopo do piloto: só `arq`).**
Achados: 0 críticas, 3 moderadas e 5 leves (não críticas, todas com dono Arquitetônico) e 11 grupos aceitos. As moderadas exigem plano com dono e prazo (BEP §8); proposta de plano abaixo, para o Gerente de projeto registrar. Não editei `decisoes.md` nem `portoes.md`.

## 1. Federado

- `federado/2026-01-residencia-toledo_fed_P4_R00.bimc`: modelo de coordenação com o IFC R03 **importado** (`open` do IFC, 110 elementos; níveis Meio-fio −350, Alinhamento −275, Terreno −150, Térreo 0, Cobertura 3000; origem e norte conforme BEP §4). Conferido em 3D (`federado/fed_P4_R00_3D.png`).
- Tentei antes o comando `link` (referência não editável): no BIMCraft 0.12.0 headless o vínculo de IFC não aparece em plantas nem em 3D (render vazio) e não é consultável (`query_elements`), por isso o federado é a importação. Com uma só disciplina o `.bimc` equivale ao `arq` importado; quando entrar a segunda disciplina, usar `link` das disciplinas (BEP §8) ou importar cada IFC em modelo próprio.
- IFC de federado **não exportado**: seria cópia do R03 sem informação nova. Exportar quando houver 2 ou mais disciplinas.

## 2. Método, ferramentas e tolerância (BEP §8)

- IfcOpenShell 0.9.0.post1 (geometria, malhas em coordenadas do mundo), trimesh 5.2.2 + manifold3d 3.5.5 (interseção booleana de sólidos), rtree 1.4.1, Python 3.15.2, em venv fora do repositório. **Isto resolve parcialmente L-07 (IfcOpenShell agora disponível para o Gerente BIM, só no ambiente local; IfcClash não usado).** Scripts versionados: `federado/clash_p4.py` (todos os pares) e `federado/folgas_p4.py` (mobiliário × portas e folgas dos elementos especiais). Saídas brutas: `federado/clash-p4-bruto.json` (105 pares candidatos) e `federado/folgas-p4-bruto.txt`.
- Detecção: todos os pares de 111 elementos (6 105 pares); candidato = caixas AABB com **penetração ≥ 10 mm nos 3 eixos**; volume de interseção por boolean (manifold) quando as duas malhas são fechadas e, nas abertas (telhados, paredes com vãos), por amostragem de grade de 10 mm (25 mm se grande) com teste de paridade de raios.
- **Tolerância usada: 10 mm** (penetração mínima para reportar e folga mínima aceitável; é o valor "folga 10 mm" do BEP §8 para Estrutural×Arq e MEP×Arq, aplicado aqui a Arq×Arq). Os valores do §8 seguem **sem fonte normativa (L-10)**. Penetração < 10 mm não é reportada (ex.: rufo de 2 mm embutido na parede).
- Limitação: volume por amostragem em malhas abertas pode subestimar (volume 0 não prova ausência: a estante TV 100281, por exemplo, deu 0 e foi confirmada por caixa). Por isso as sobreposições de caixa sem volume foram conferidas pelas coordenadas. Identificação: `Tag` do IFC = id do elemento no `arq.bimc`; GUID no IFC.

## 3. Pares avaliados (modelo único `arq`)

| Par | Evidência | Resultado |
|---|---|---|
| Parede × esquadria (10 portas, 6 janelas) | volume parede×esquadria = 0 em 16 de 16; cada esquadria dentro do seu `IfcOpeningElement` | **conforme** |
| Parede × parede | 9 cantos/Ts (penetração = espessura, volume 0) | aceita (junção) |
| Reservatório × cobertura | folga vertical plataforma (+2,92) × telha 100234 = **17 mm** (≥ 10); × telha 100232 35 mm; × telha 100233 contato 0 | sem interferência; ver R-1 |
| Reservatório × paredes da lavanderia | plataforma apoiada nas paredes 100238, 100239, 100241 (contato, sem volume) | conforme (apoio) |
| Escada marinheiro × cobertura externa 100234 | atravessa a telha (0,00077 m³) | **NC-3** |
| Escada × reservatório, piso | folga 30 mm (reservatório), 65 mm (contrapiso), base no passeio | sem interferência |
| Calhas × platibanda 100586 | folga 110 mm em Y (calhas 100587/100588 e rufos: 112 mm no mínimo) | sem interferência |
| Calhas × paredes, telhado, pilares | 9 pares com sobreposição | **NC-1**, NC-6 |
| Calhas × calhas | 2 junções | aceita |
| Paredes × cobertura | 7 pares com volume | **NC-2** |
| Mobiliário × portas | 7 portas de giro e 3 de correr; zona de giro W×W | NC-8; sem outras |
| Mobiliário × paredes, mobiliário × mobiliário, mobiliário × esquadrias | 30 peças | NC-7; box × J04 aceito; mobiliário × mobiliário: nenhum |
| Condensadora × paredes/carros | encostada na parede 100452 (contato); sem outro elemento a menos de 150 mm | aceita |
| Pórtico (pilares, viga, caixa do rolo, muro, portões) | pares listados abaixo | NC-4, NC-5, aceitas |

## 4. Interferências

### Críticas: 0

### Moderadas (exigem plano; dono Arquitetônico)

| ID | Pares (Tag IFC) | Descrição | Dono | Plano proposto |
|---|---|---|---|---|
| NC-1 | calha 100581 × paredes 100239 (0,0558 m³), 100238, 100236, 100452, 100243 e telha 100234 (0,0374 m³); calha 100582 × paredes 100241 (0,0398 m³), 100243; calha 100533 × parede 100451 (0,0016 m³) | calhas de eixo sobre a linha da parede: ~75 mm de 150 mm de largura dentro da alvenaria (a 100533, 105 mm no topo da parede); a 100581 também entra 75 mm na beirada da telha 100234 | arquitetonico | R04: deslocar o eixo das calhas 100581, 100582 e 100533 (ou rasgo previsto no memorial); conferir os condutores C-x e o ladrão |
| NC-2 | telha 100233 × paredes 100239 (0,221 m³), 100238, 100237, 100244, 100245, 100236; telha 100232 × parede 100451 (0,026 m³); total ≈ 0,30 m³ | paredes com topo em +3,00 (nível Cobertura, sem `attach_top`) entram na camada da telha (eaves +2,73); ajuste de topo e de quantitativo | arquitetonico | R04: `attach_top` à cobertura ou topo abaixo da face inferior da telha; reconferir alvenaria 168,68 m² e memorial |
| NC-3 | escada 100665 × telha 100234 (0,00077 m³) | a escada atravessa a cobertura externa sem abertura nem colarinho modelados (declarado no memorial R02.1 como a prever com o Estrutural) | arquitetonico (modelo); estrutural (detalhe, fora do piloto) | R04: abertura/colarinho modelados (ou nota no memorial); validar com o Estrutural quando entrar |

### Leves (não críticas)

| ID | Pares | Descrição | Dono |
|---|---|---|---|
| NC-4 | caixa do rolo 100312 × pilares 100309/100310 (0,003 m³ cada) | caixa de 300×300 estendida por todo o eixo dos pilares (x 4215 a 9905), invade 95 mm de cada pilar; vão livre é 4310 a 9810 | arquitetonico |
| NC-5 | muro 100248 × pilares 100309/100310 (0,048 m³ cada) | muro contínuo atravessa os pilares do pórtico (quantitativo de alvenaria duplicado) | arquitetonico |
| NC-6 | calha 100581 × pilar 100314 (0,00007 m³); calha 100582 × pilar 100313 (0,00012 m³) | ponta da calha a 30 a 40 mm dentro do canto do pilar de cobertura | arquitetonico |
| NC-7 | estante TV 100281 × parede 100452 | face da estante (x 4170) penetra 25 mm a parede (x 4145), 800×600 mm | arquitetonico |
| NC-8 | cama solteiro 100298 × giro da porta P05 | folga de **5 mm** entre a folha aberta a 90° e a cama (abaixo de 10 mm); layout LOD 200 | arquitetonico |

### Aceitas

| Grupo | Pares | Motivo |
|---|---|---|
| A-1 | pórtico viga 100311 × pilares 100309/100310 (0,0072 m³ cada) | nó viga-pilar, sobreposição de modelagem |
| A-2 | calhas 100535/100536/100581 entre si (0,0001 e 0,0011 m³) | junções de trechos |
| A-3 | parede × parede (9 cantos e Ts) | junções |
| A-4 | pilar 100310 × piso 100267 (0,0007 m³) | pilar atravessa o passeio/rampa |
| A-5 | muro 100248 × pisos 100267/100268; portões PG01/PG02 × pisos | assentamento no piso (≤ 0,0028 m³ nas aberturas, 0,0002 m³ nas folhas) |
| A-6 | pilares de cobertura 100313/100314 × telha 100234 (0,0005 e 0,0006 m³) | topo do pilar dentro da camada da telha; apoio do madeiramento (estrutura do telhado declarada, não modelada) |
| A-7 | esquadrias × `IfcOpeningElement` e piso × abertura | vão preenchido pela esquadria |
| A-8 | rufos 100589/100590 × paredes e telha | embutimento de 2 mm previsto (abaixo da tolerância) |
| A-9 | condensadora 100531 × parede 100452 | contato de montagem; recuos de manutenção são do HVAC |
| A-10 | box 100304 × janela J04 (abertura 550 mm × 10 mm, sobreposição vertical 500 mm) | box de 2,00 m ao lado do peitoril de 1,50 m: janela de maxim-ar (abre para fora), função preservada; confirmar o detalhe do box |
| A-11 | P03/P04/P09 (correr) × mobiliário | a caixa da porta inclui o trilho; a folha corre sobre a parede, sem conflito real (a zona W×W do script não se aplica) |

### Riscos de folga (sem interferência hoje)

- **R-1:** folga plataforma × telha 100234 = **17 mm** (memorial R02.1 cita 22 mm; diferença de 5 mm). Depende da inclinação de 30 % da telha (premissa L-A32): aumentar a inclinação sobe a cumeeira e elimina a folga. Ao entrar o Estrutural, tratar como interferência provável.
- R-2: escada a 30 mm do reservatório; calha 100587/100588 a 20 mm abaixo da telha 100231 (beiral).

## 5. Matriz multidisciplinar e prontidão

- A matriz do BEP §8 (Estrutural, MEP, HVAC, Incêndio × Arquitetônico e entre si) **fica inativa no piloto**: só existe o `arq` (decisões #2 e #106). Não há par multidisciplinar a avaliar; este relatório cobre apenas a integridade do modelo único.
- **Prontidão para receber as outras disciplinas:** o R03 passou na verificação de LOD/BEP do P3 (`verificacao-P3-arq.md`), tem origem, níveis, norte e classificação conforme o BEP, e o ambiente de detecção está operacional (script por pares com tolerância configurável). Pendências antes de ativar a matriz: (a) corrigir NC-1 a NC-3 no R04 para que o ruído de auto-interferência não se misture com os pares novos; (b) confirmar as tolerâncias do §8 (L-10); (c) pares-alvo já previstos: reservatório/pórtico/abertura da escada × Estrutural (R-1), condutores C1 a C7 e ladrão × Arq (MEP), condensadora × Arq (HVAC).

## 6. Para o Gerente de projeto

1. Aprovar o P4 do piloto com NC-1 a NC-3 (moderadas) com plano (dono arquitetonico, prazo: R04) e NC-4 a NC-8 como leves; ou exigir o R04 antes de fechar. Critério "zero críticas" cumprido.
2. Pedir ao Arquitetônico, via `decisoes.md`, a correção de NC-1 a NC-8 no R04.
3. Registrar L-07 como parcialmente resolvida (IfcOpenShell em venv local; IfcClash não instalado).
