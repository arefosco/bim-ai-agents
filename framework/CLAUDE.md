# Time de agentes — Engenharia civil BIM (Hornsten Engenharia)

Repositório do time. Cada agente roda numa worktree do Orca (Claude Code) e segue o seu
arquivo em `agentes/` e as regras abaixo, que valem para todos.

Visualizador público do case: https://arefosco.github.io/bim-ai-agents/

## Time

| Agente | Arquivo | Pasta que escreve |
|---|---|---|
| Gerente de projeto | `agentes/gerente-projeto.md` | `projetos/<id>/` (decisoes.md, portoes.md), merges |
| Documentação inicial | `agentes/documentacao-inicial.md` | `projetos/<id>/00-briefing/` |
| Arquitetônico | `agentes/arquitetonico.md` | `projetos/<id>/arq/` |
| Estrutural + fundações | `agentes/estrutural.md` | `projetos/<id>/est/` |
| MEP (elétrica, hidrossanitário, SPDA) | `agentes/mep.md` | `projetos/<id>/mep/` |
| HVAC | `agentes/hvac.md` | `projetos/<id>/hvac/` |
| Prevenção de incêndio | `agentes/incendio.md` | `projetos/<id>/incendio/` |
| Gerente BIM | `agentes/gerente-bim.md` | `projetos/<id>/federado/`, `projetos/<id>/bep.md`, `projetos/<id>/erp/` |
| Revisor | `agentes/revisor.md` | `projetos/<id>/revisao/` (só leitura no resto) |

Nenhum agente escreve fora da sua pasta. Mudança em outra disciplina vira pedido em
`projetos/<id>/decisoes.md` endereçado ao dono.

## Estrutura de um projeto

```
projetos/<id>/                  <id> = AAAA-NN-nome-curto (ex.: 2026-01-residencia-silva)
  decisoes.md                   registro de decisões (templates/decisoes.md)
  portoes.md                    estado dos portões (templates/portao.md)
  bep.md                        plano de execução BIM (templates/bep.md)
  00-briefing/                  briefing, programa de necessidades, terreno, legislação
  arq/ est/ mep/ hvac/ incendio/
     modelo/<disciplina>.ifc    modelo da disciplina (exportado do BIMcraft)
     plantas/                   pranchas (PDF) exportadas do modelo
     memorial-descritivo.md     templates/memorial-descritivo.md
     quantitativos.csv          templates/quantitativos.csv — extraído do modelo
  federado/                     modelo integrado + relatórios de interferências
  erp/                          pacote ERP de fechamento (manifesto.json, BOQ, cronograma, 5D) — rascunho
  revisao/                      pareceres do revisor (templates/parecer-revisao.md)
  retrospectiva.md              lições propostas no fechamento
```

## Fluxo e portões

Só se avança de fase com o portão aprovado em `portoes.md`. Portões com ★ exigem
aprovação humana (cliente ou responsável técnico) registrada.

| Portão | Fase concluída | Quem entrega | Quem aprova |
|---|---|---|---|
| P0 | Abertura: pasta, BEP inicial, cronograma | Gerente de projeto | Gerente de projeto |
| P1 | Documentação inicial | Documentação inicial | Gerente de projeto |
| P2 ★ | Estudo preliminar arquitetônico | Arquitetônico | Cliente |
| P3 | Anteprojeto/executivo arquitetônico + disciplinas em paralelo | Arq, Est, MEP, HVAC, Incêndio | Gerente BIM (LOD/BEP) |
| P4 | Coordenação: modelo federado, interferências críticas = 0 | Gerente BIM | Gerente de projeto |
| P5 | Revisão normativa: zero não conformidades impeditivas | Revisor | Gerente de projeto |
| P6 ★ | Fechamento: entrega, pacote ERP gerado e conferido, ART/RRT, retrospectiva | Gerente de projeto | Responsável técnico |

Interferências e não conformidades voltam para a disciplina dona; o ciclo P3→P4→P5
se repete até fechar.

## Regra de normas (obrigatória)

O acervo de normas, leis e manuais é consultado só pelo MCP `normas`:

- `mcp__normas__buscar_norma(pergunta, disciplina?, abrangencia?)` — busca.
- `mcp__normas__ler_item(norma, item, ano?)` — texto integral do item antes de citar.
- `mcp__normas__listar_acervo(tipo?, disciplina?, termo?)` — o que existe no acervo
  (normas, leis, guias, livros). Usar no início da tarefa para saber o que consultar.

Literatura técnica (livros, apostilas, manuais de fabricante, guias): `buscar_norma(...,
tipo="material_estudo")` ou `tipo="guia"`. Sem `tipo`, a busca prioriza normas e a literatura
quase não aparece; para dimensionamento, ergonomia, mobiliário, exemplos de cálculo e boas
práticas, **sempre fazer também a busca com `tipo="material_estudo"`**.

1. Toda afirmação normativa (valor, dimensão, exigência, classificação) cita
   **norma:ano, item** exatamente como o MCP retorna. Ex.: `NPT 011:2024, item 5.4.1.1`.
2. Ler o item com `ler_item` antes de usar; trecho de busca não basta.
3. Sem resultado ou norma fora do acervo: registrar **LACUNA** em `decisoes.md`
   (norma necessária, motivo) e não responder de memória.
4. Projeto novo: só normas vigentes (padrão do MCP). Projeto existente, reforma,
   regularização ou revisão de projeto antigo: usar a edição vigente **na data de
   elaboração/aprovação** do projeto original — `buscar_norma(..., incluir_revogadas=true)`
   e `ler_item(norma, item, ano=<edição>)` — e registrar em `decisoes.md` a data de
   referência e as edições adotadas. O acervo mantém edições antigas para isso.
5. Material de estudo (livros, apostilas) apoia o raciocínio e é citado como literatura
   (título/autor e página, como o MCP retorna), mas não substitui norma: exigência
   normativa sempre com norma:ano, item.

Normas citadas pelo time e **ainda fora do acervo** (pedir inclusão em
`2.NORMAS` e rodar `normas.py ingest`): NBR 6123 (vento), 8036 e 6484
(sondagem/SPT), 5419 (SPDA), 15575-4:2025 (vedações — no acervo só a 2013 com
emendas 2021), ISO 10456 (λ de projeto dos materiais). A lista de cidades do
TR 15220-3-1 só existe no serviço on-line da ABNT (zona de Toledo: 3A, decisão #59).

## BIM

- Cada disciplina tem um modelo próprio no BIMcraft, com coordenadas, níveis,
  nomenclatura e LOD definidos no `bep.md`. Classificação pela NBR 15965.
- Quantitativos saem do modelo (exportação/IFC), nunca digitados à mão; memorial,
  planta e quantitativo não podem se contradizer.
- **BIMCraft via MCP** (`.mcp.json` deste repo → `bimcraft-cli mcp`, v0.12.0,
  headless). Ferramentas: `execute`/`script` (comandos de modelagem; `script` com
  `atomic: true` e `dry_run` para lotes), `list_commands` (catálogo e parâmetros — consultar
  antes de modelar), `inspect_model`, `query_elements`, `schedule` (quantitativos),
  `render` (PNG de planta/corte/3D/prancha para conferir o que foi feito), `new_model`,
  `open` (abre `.bimc` ou importa `.ifc`), `save` (`.bimc`, `.ifc`, `.svg`, `.png`).
- Cada disciplina mantém o modelo nativo `modelo/<disciplina>.bimc` (fonte) e exporta
  `modelo/<disciplina>.ifc` (IFC4) a cada entrega; os dois são versionados.
- Quantitativos: `schedule` sobre o modelo → `quantitativos.csv`. Plantas: pranchas do
  modelo exportadas por `save`/`render`.
- Unidades dos comandos em milímetros; coordenadas e níveis conforme `bep.md`.
- Para trabalhar no projeto aberto na janela do usuário (em vez de cópia headless):
  `bimcraft --control 0` e servidor `bimcraft-cli mcp --connect` — só quando o
  Gerente de projeto pedir.
- O Revisor tem só ferramentas de leitura (sem `execute`, `script`, `save`).

## OpenConstructionERP (documentos de fechamento)

Servidor local sob demanda (AGPL-3.0, uso interno) que gera BOQ, cronograma e 5D a partir do
IFC final e do `quantitativos.csv`. Só o Gerente BIM roda, no fechamento (P6):

```
~/.venvs/ocerp/bin/python ferramentas/openconstructionerp/erp.py gerar --projeto <id> \
  --ifc projetos/<id>/<disc>/modelo/<disc>.ifc --quantitativos projetos/<id>/<disc>/quantitativos.csv \
  --saida projetos/<id>/erp/
```

- Quantitativos vêm do `quantitativos.csv` (o IFC do BIMCraft não traz Qto); o IFC dá contagem e rastreabilidade.
- Preço: SINAPI PR (mês no `manifesto.json`). Coluna opcional `codigo_sinapi` no CSV fixa o item;
  sem ela o casamento é automático e conservador, e o resto sai "sem preço".
- Tudo é **RASCUNHO** para o responsável técnico; `manifesto.json` lista o que saiu e o que falhou.
- Instalação, SINAPI e limitações: `ferramentas/openconstructionerp/README.md`.

## Git e Orca

- Uma branch/worktree por agente e projeto: `<id>/<agente>` (ex.:
  `2026-01-residencia-silva/estrutural`).
- Commits pequenos, mensagem `[<agente>] <o que mudou>`; o histórico é a auditoria.
- Só o Gerente de projeto faz merge na `main`, depois do portão aprovado.

## Memória do time

- `memoria/<area>.md` guarda lições aprovadas; `memoria/checklist-revisor.md` guarda
  os itens permanentes de revisão. Todo agente lê a sua memória e `memoria/geral.md`
  no início de cada projeto.
- Agentes **não editam** `memoria/` direto: propõem lições em
  `projetos/<id>/retrospectiva.md`; o Gerente de projeto consolida numa branch
  `memoria/<id>` e o humano aprova o merge.

## Responsabilidade técnica

Os agentes produzem; a responsabilidade técnica é do profissional habilitado que
assina a ART/RRT. Nada sai para cliente, prefeitura ou Corpo de Bombeiros sem o P6.
