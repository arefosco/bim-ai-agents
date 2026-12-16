# bim-ai-agents

Time de 9 agentes de IA (Claude Code + subagents + MCP) para projetos de engenharia BIM, com um case real de piloto: residência unifamiliar em Toledo-PR, do briefing ao anteprojeto arquitetônico, com portões P0 a P6.
Modelagem via BIMCraft (MCP) e consulta de normas ABNT/leis por um acervo local (MCP `normas`, ver [normas-rag](https://github.com/arefosco/normas-rag)).

![Perspectivas, prancha ARQ-06 R10](docs/img/ARQ-06.png)

**[Abrir modelo 3D interativo](https://arefosco.github.io/bim-ai-agents/)** (ou abra `docs/index.html` localmente, funciona por `file://`; precisa de internet para carregar o three.js do CDN).

## English summary

A portfolio repo with (1) a framework of 9 Claude Code subagents for a BIM engineering workflow
(project manager, initial documentation, architecture, structure, MEP, HVAC, fire safety, BIM manager, reviewer),
orchestrated through git worktrees and gated phases P0 to P6, and (2) a complete pilot case: a single-family house in
Toledo, Paraná (Brazil), taken from brief to architectural preliminary design. Agents model in BIMCraft via MCP and must
cite building codes through an MCP code-search server (`norma:year, item`), never from memory; gaps are logged, not guessed.
The pilot produced 168 decision records, 5 independent review reports, 0 critical clashes, and an IFC4 model, drawing set (PDF),
bill of quantities and an interactive 3D viewer. Pilot only: no ART/RRT, other disciplines out of scope, not for permitting or construction.
At closing (P6) the BIM manager runs a local OpenConstructionERP instance to draft BOQ, schedule and 5D cost documents from the IFC and quantity CSV, priced with SINAPI. Docs are in Portuguese.

## O que é

Cada agente é um subagent do Claude Code (`framework/agentes/*.md`) com pasta própria de escrita, ferramentas restritas e
regras comuns em `framework/CLAUDE.md`. O orquestrador (Claude Code) aciona o agente da fase; o Gerente de projeto controla os portões e faz o merge.

| Agente | Papel | Escreve em |
|---|---|---|
| Gerente de projeto | abertura, portões, decisões, merges, retrospectiva | `decisoes.md`, `portoes.md` |
| Documentação inicial | briefing, programa, terreno, legislação | `00-briefing/` |
| Arquitetônico | estudo preliminar ao executivo, memorial, quantitativos | `arq/` |
| Estrutural + fundações | concepção, dimensionamento, memorial de cálculo | `est/` |
| MEP | elétrica, hidrossanitário, gás, SPDA | `mep/` |
| HVAC | climatização, ventilação, exaustão | `hvac/` |
| Prevenção de incêndio | classificação, saídas, sistemas | `incendio/` |
| Gerente BIM | BEP (ISO 19650), federação, interferências | `federado/`, `bep.md` |
| Revisor | verificação normativa independente (só leitura) | `revisao/` |

| Portão | Fase concluída | Aprova |
|---|---|---|
| P0 | Abertura: pasta, BEP inicial, cronograma | Gerente de projeto |
| P1 | Documentação inicial | Gerente de projeto |
| P2 (humano) | Estudo preliminar arquitetônico | Cliente |
| P3 | Anteprojeto/executivo + disciplinas em paralelo | Gerente BIM (LOD/BEP) |
| P4 | Coordenação: federado, interferências críticas = 0 | Gerente de projeto |
| P5 | Revisão normativa: zero NC impeditivas | Gerente de projeto |
| P6 (humano) | Fechamento: entrega, ART/RRT, retrospectiva | Responsável técnico |

## Arquitetura

- **Claude Code como orquestrador**, um **subagent por disciplina**, cada um numa **worktree git** própria (`<id>/<agente>`); só o Gerente de projeto faz merge na `main`, após o portão. O histórico é a auditoria.
- **MCP BIMCraft** (`bimcraft-cli mcp`): `execute`/`script` para modelar, `inspect_model`/`query_elements`, `schedule` (quantitativos), `render` (conferência visual), `save` (`.bimc`, `.ifc`). Quantitativos saem do modelo, nunca digitados.
- **MCP `normas`** (acervo local de normas, leis e manuais; veja [normas-rag](https://github.com/arefosco/normas-rag)): `buscar_norma`, `ler_item`, `listar_acervo`.
- **Regras de citação normativa**: toda afirmação cita `norma:ano, item` (ex.: `NPT 011:2024, item 5.4.1.1`) após `ler_item`; sem resultado, registra-se **LACUNA** em `decisoes.md` e não se responde de memória; projetos existentes usam a edição vigente na data do projeto original.
- **Memória do time**: lições propostas em `retrospectiva.md`, consolidadas pelo Gerente de projeto e aprovadas por humano em `framework/memoria/`.
- **Pacote ERP no fechamento (P6)**: o Gerente BIM roda [OpenConstructionERP](https://github.com/datadrivenconstruction/OpenConstructionERP) local sob demanda (`framework/ferramentas/openconstructionerp/erp.py`) e gera BOQ, cronograma (Gantt/MS Project) e 5D a partir do IFC e do `quantitativos.csv`, com preços SINAPI. Tudo sai como rascunho para o responsável técnico.

```mermaid
flowchart LR
  P0[P0 Abertura + BEP] --> P1[P1 Documentação inicial]
  P1 --> P2{{P2 Estudo preliminar - cliente}}
  P2 --> P3[P3 Anteprojeto + disciplinas]
  P3 --> P4[P4 Coordenação BIM]
  P4 --> P5[P5 Revisão normativa]
  P5 --> P6{{P6 Fechamento - resp. técnico}}
  P4 -. interferências .-> P3
  P5 -. não conformidades .-> P3
```

## Case: residência unifamiliar em Toledo-PR

**Programa:** residência térrea, sala conjugada à cozinha, 2 quartos, banheiro, lavanderia e garagem coberta para 2 carros.
**Premissas:** lote de meio de quadra 10 x 25 m (250 m²), zona ZR1 (declarada pelo cliente), zona bioclimática 3A (NBR 15220), classe R1-B; norte para a rua.
**Números finais (R10):** taxa de ocupação 44,4%, coeficiente de aproveitamento 0,44, taxa de permeabilidade 47,3%.

**Linha do tempo (2026-11-25 a 2026-12-03)**
- P0 e P1: abertura, BEP e documentação inicial (revisões R00 a R03).
- P2: estudo preliminar em 10 versões (v1 a v9.1); pareceres prévios do revisor barraram NC impeditivas (Art. 90 do Código de Obras, iluminação 1/6) antes de chegar ao cliente; aprovado pelo cliente em 2026-11-30 (#105).
- P3: anteprojeto arquitetônico R00 a R10 (inclui revisão gráfica das pranchas e famílias reais da biblioteca `.bimf`).
- P4: federado com 0 interferências críticas (3 moderadas e 5 leves corrigidas no R04/R05); detecção real com IfcOpenShell.
- P5: parecer APROVADO COM RESSALVAS (0 NC impeditivas), reconferência após mudanças de projeto; NC menores fechadas no R09.
- P6: fechamento em 2026-12-03, com ART/RRT dispensada por ser piloto.

**Números:** 168 registros em `decisoes.md`, 5 pareceres do revisor, 27 famílias `.bimf`.

**Aprendizados** (completos em [retrospectiva.md](case/2026-01-residencia-toledo/retrospectiva.md))
- Portões com evidência por commit: o git bastou como auditoria.
- Revisor antes do cliente evita retrabalho; mudança de projeto exige reconferência.
- Regra de LACUNA funcionou: normas faltantes viraram pedidos de inclusão no acervo em vez de respostas de memória.
- Perdas por limite de uso e timeout: commit por etapa, contexto enxuto, agente novo com briefing curto, ferramentas fora de diretório temporário.
- Toda alteração entra primeiro no modelo; memorial, pranchas e quantitativos são regenerados dele.
- Limites do BIMCraft (cotas, textos, `IsExternal`/`Pset_*Common` no IFC) devem constar do BEP desde o início.

## Galeria

| Planta baixa (ARQ-02) | Cortes (ARQ-04) |
|---|---|
| ![ARQ-02](docs/img/ARQ-02.png) | ![ARQ-04](docs/img/ARQ-04.png) |

![Modelo 3D federado](docs/img/3d.png)

## Entregáveis

- Pranchas ARQ-01 a ARQ-06, rev. R10: [PDF](case/2026-01-residencia-toledo/arq/plantas/2026-01-residencia-toledo_arq_P3A_R10_pranchas.pdf)
- Modelo IFC4 (R09): [IFC](case/2026-01-residencia-toledo/arq/modelo/2026-01-residencia-toledo_arq_P3A_R09.ifc), fonte nativa [arq.bimc](case/2026-01-residencia-toledo/arq/modelo/arq.bimc)
- [Memorial descritivo](case/2026-01-residencia-toledo/arq/memorial-descritivo.md), [quantitativos](case/2026-01-residencia-toledo/arq/quantitativos.csv), [esquadrias](case/2026-01-residencia-toledo/arq/esquadrias.csv)
- [BEP](case/2026-01-residencia-toledo/bep.md), [decisões](case/2026-01-residencia-toledo/decisoes.md), [portões](case/2026-01-residencia-toledo/portoes.md)
- Pareceres do revisor: [`revisao/`](case/2026-01-residencia-toledo/revisao/) ([P5 R04](case/2026-01-residencia-toledo/revisao/parecer-P5-arq-R04.md), [reconferência R08](case/2026-01-residencia-toledo/revisao/parecer-reconferencia-R08.md))
- Coordenação: [relatório de interferências P4](case/2026-01-residencia-toledo/federado/relatorio-interferencias-P4.md); biblioteca de famílias: [catálogo](case/2026-01-residencia-toledo/federado/familias/catalogo.md)

## Limitações e aviso

Este é um projeto **PILOTO**, sem ART/RRT. Estrutural, MEP, HVAC e Incêndio ficaram **fora do escopo** e não foram iniciados. O material **não pode ser usado para aprovação, licenciamento ou obra**. Os agentes produzem; a responsabilidade técnica é de profissional habilitado. Zoneamento, topografia e zona bioclimática foram aceitos por declaração, sem documento comprobatório (ver `portoes.md`, P6).

## Como usar o framework

Pré-requisitos: [Claude Code](https://claude.com/claude-code), BIMCraft CLI (`bimcraft-cli`, com MCP headless), e um acervo de normas servido por MCP (veja [normas-rag](https://github.com/arefosco/normas-rag)); sem ele, as regras de citação do `CLAUDE.md` não podem ser cumpridas.

```bash
git init meu-time-bim && cd meu-time-bim
cp -r ../bim-ai-agents/framework/{CLAUDE.md,agentes,templates,memoria,ferramentas} .
cp ../bim-ai-agents/framework/.mcp.json.example .mcp.json   # ajuste o caminho do bimcraft-cli e adicione o servidor "normas"
mkdir -p .claude && ln -s ../agentes .claude/agents          # subagents do Claude Code
mkdir -p projetos/2026-NN-nome-curto && cp templates/{decisoes,portao,bep}.md projetos/2026-NN-nome-curto/
```

Depois, no Claude Code, peça ao Gerente de projeto para abrir o projeto (P0); siga os portões e use uma worktree por agente.

## Estrutura de pastas

```
framework/   CLAUDE.md (regras), agentes/, templates/, memoria/ (lições do piloto), ferramentas/ (ERP), .mcp.json.example
case/2026-01-residencia-toledo/
  decisoes.md portoes.md bep.md retrospectiva.md
  00-briefing/  arq/ (modelo, plantas, memorial, quantitativos, cálculos)  federado/  revisao/
docs/        visualizador 3D (GitHub Pages) e imagens
```

## Licença

MIT (veja [LICENSE](LICENSE)). As normas ABNT e as leis citadas pertencem aos respectivos titulares; este repositório **não distribui os textos**, apenas citações curtas no formato `norma:ano, item`.
