# Retrospectiva — 2026-01-residencia-toledo

**Versão final** (gerente-projeto, 2026-12-03). **Aprovada** pelo responsável técnico/cliente (usuário humano)
em 2026-12-03 (`decisoes.md` #166). Consolidada de `decisoes.md` (#1-#167), `portoes.md`, pareceres em
`revisao/`, relatórios em `federado/` e histórico do git. As lições aprovadas foram levadas à branch
`memoria/2026-01-residencia-toledo`; o merge dela na `main` depende de aprovação humana.

Cada agente propõe lições. Formato obrigatório: o que aconteceu, evidência
(NC, interferência, decisão, commit), lição, onde aplicar (memoria/<area>.md ou checklist).

## Resumo do piloto
- Escopo: só arquitetura (#2); Estrutural, MEP, HVAC e Incêndio fora do piloto e não iniciados.
- Portões P0-P6 aprovados entre 2026-11-25 e 2026-12-03. P6 com ART/RRT **dispensada** (piloto): o projeto não pode ser usado para aprovação, licença ou obra sem ART/RRT e sem as disciplinas fora do escopo (#164).
- P1: 4 revisões (R00-R03). P2: 10 versões (v1-v9.1) até a aprovação do cliente (#105). P3: R00-R10.1, incluindo revisão gráfica, famílias reais e reconferência após mudança de projeto.
- `decisoes.md`: 167 registros, a maioria LACUNA ou decisão do cliente; riscos aceitos sem consulta prévia: ZEIS (#74), Art. 41, § 4º (#88), pórtico e cobertura junto à divisa (#93), conforto térmico por split sem simulação (#98), parede alta na divisa (L-A37).

## O que funcionou
- Portões com evidência por commit: cada aprovação aponta para hash e arquivo; o git bastou como auditoria.
- Revisor antes do cliente: os pareceres prévios do P2 (v6, v7, v9) pegaram NC impeditivas (Art. 90; iluminação 1/6) antes de a proposta chegar ao cliente (64a3778, 1f1f685, 39a43f3).
- Reconferência após mudança de projeto: o P5 cobriu o R04/R05; as mudanças R07/R08 passaram por nova conferência (0eff5f8) antes do P6, e as 3 NC menores fecharam no R09.
- Regra de LACUNA: nada foi respondido de memória; normas faltantes viraram pedidos e várias entraram no acervo durante o projeto (NBR 15220, NBR 15575 vigentes e emendas, NBR 10844; #58).
- Quantitativos e áreas extraídos do modelo, conferidos por amostra em todos os pareceres (rooms = memorial = CSV).
- P4 com detecção real de interferências (IfcOpenShell) mesmo com uma só disciplina: 3 moderadas e 5 leves corrigidas no R04/R05 (2b29491).
- Biblioteca de famílias reais (.bimf, 27 famílias, BEP R03) e visualizador 3D a partir do IFC melhoraram a comunicação com o cliente (#138, #139, #146).

## O que falhou

### Perdas de trabalho por interrupção (casos concretos)
| Caso | O que aconteceu | Evidência |
|---|---|---|
| P3 inicial | trabalho do P3 perdido no reinício do Orca | relato do orquestrador; commit WIP 04c4700 |
| P2 v7 | agente parado por cota de uso no meio da versão | relato do orquestrador |
| P3 R05 | perdido **2 vezes**: limite de uso e timeout de API com contexto grande do agente | relato do orquestrador; R05 concluído em 04f1361 |
| P3 R07 e R09 | parados por limite; salvos como WIP pelo orquestrador | relato do orquestrador; e3b910b, 5ed08fe |
| Ferramentas | venv do IfcOpenShell criado no scratchpad temporário da sessão; dependências (manifold3d, rtree) descobertas depois | #137, #156 |

**Lição:** commit por etapa concluída (modelo salvo, IFC exportado, prancha gerada), contexto enxuto e **agente novo** com briefing curto em vez de retomar contextos enormes; ferramentas em local durável com versão registrada.

### Outros problemas
- **Ciclos de NC longos no P2** (10 versões): decisões do cliente que contrariavam o Código de Obras (#97 violava o Art. 90 e foi substituída pela #101; #93 × #98 sobre área transparente) e ajustes que ficaram só no memorial, não no modelo (parecer v6, #91/#92).
- **Premissas sem norma**: tolerância de interferência de 10 mm (L-10), telha cerâmica a 30% (L-A32), consumo de 150 L/dia (L-A40), manobra de garagem (L-R01-05), proteção contra queda (L-A41); normas fora do acervo (NBR 14718, NBR 5626:2020, ISO 10456, NR-35, Código Civil).
- **Edições normativas trocadas no meio do projeto**: o P1 citou NBR 15575:2013, já revogada; a troca para as vigentes e emendas veio só na R03 (#58).
- **Dados do terreno e zoneamento por declaração**: ZR1 (que é ZEIS, L-R01-07), topografia e zona 3A sem documento (#20, #59, #74).
- **Limites do BIMCraft**: .rfa do cliente não carregável (#94); famílias genéricas até o R08; cotas e textos com limitações (cota 10000 da ARQ-02 virou texto fixo, #161; fontes próprias e textos pequenos aceitos como exceção, #163); IFC sem `IsExternal`/`Pset_*Common` (L-A34).
- **Revisão gráfica tardia**: sobreposições de texto, cotas "TOTAL" e hierarquia de texto só tratadas no R10 (#157-#159), embora apontadas desde o P2 v1 (#57).
- Numeração cruzada de `decisoes.md` feita à mão gerou referências erradas (c76b2e7).

## Lições aprovadas (2026-12-03)

| Agente | Evidência | Lição proposta | Destino | Aprovada (humano) |
|---|---|---|---|---|
| geral | 04c4700; R05 perdido 2x; R07/R09 WIP; #137 | Commit por etapa concluída; contexto enxuto; agente novo com briefing curto em vez de retomar contexto enorme; ferramentas fora de diretório temporário, com versão registrada no BEP. | memoria/geral.md | sim, 2026-12-03 |
| geral | #58; L-R02-02 | No início do projeto, `listar_acervo` e fixar em `decisoes.md` as edições vigentes **e as emendas** de cada norma; revalidar quando o acervo mudar. | memoria/geral.md | sim, 2026-12-03 |
| geral | #102, #103 | Lei federal geral (Código Civil, Art. 1.301) não flexibiliza regra municipal mais restritiva (Código de Obras, Art. 90): o Art. 1.299 ressalva os regulamentos administrativos. Aplicar a mais restritiva. | memoria/geral.md | sim, 2026-12-03 |
| geral | NC-P2v7-01; #98 | Requisito de desempenho (NBR 15575, área transparente) pode conflitar com mínimo legal municipal (iluminação 1/6); o mínimo legal prevalece e o desempenho vai para simulação ou premissa registrada. | memoria/geral.md | sim, 2026-12-03 |
| geral (gerente-projeto) | #97 → #101; #93 → #98 | Antes de registrar decisão do cliente que mexe em aberturas, recuos ou iluminação, checagem rápida do arquitetonico/revisor contra o código; riscos aceitos numa lista única para o P6. | memoria/geral.md | sim, 2026-12-03 |
| geral (gerente-projeto) | c76b2e7 | Numerar `decisoes.md` por script e conferir referências cruzadas antes do commit. | memoria/geral.md | sim, 2026-12-03 |
| geral (gerente-projeto) | #164 | ART/RRT dispensada só em piloto, sempre com restrição de uso registrada no P6. | memoria/geral.md | sim, 2026-12-03 |
| documentacao-inicial | L-R01-07; #74 | Verificar no P1 se a zona declarada se sobrepõe a ZEIS ou zona especial (zoneamento, Art. 37) e pedir consulta prévia antes do P2. | memoria/documentacao.md | sim, 2026-12-03 |
| documentacao-inicial | diretrizes-projeto.md R01-R03 | Programa dimensionado por mobiliário e circulação (NBR 15575-1:2025, Anexo F, informativo) desde o P1, além dos mínimos legais. | memoria/documentacao.md | sim, 2026-12-03 |
| documentacao-inicial | R03; #58, #59 | Citar só edições vigentes; checar emendas no acervo; zona bioclimática pela NBR 15220-3:2024 com evidência da consulta ABNT (TR 15220-3-1). | memoria/documentacao.md | sim, 2026-12-03 |
| arquitetonico | parecer P2 v6 (#91) | Toda alteração vai primeiro ao modelo; memorial, pranchas e quantitativos são regenerados dele na mesma entrega. | memoria/arquitetonico.md | sim, 2026-12-03 |
| arquitetonico | NC-P2v7-01; #97 | A cada mudança de fachada, conferir Art. 90 (1,50 m da divisa) e iluminação 1/6 do compartimento inteiro (sala/cozinha conjugadas não se dividem). | memoria/arquitetonico.md | sim, 2026-12-03 |
| arquitetonico | NC-P5-01 | Calhas e platibandas entram na verificação de pé-direito (≥ 80% do teto com 2,50 m, NBR 15575-1:2025, item 16.1.1). | memoria/arquitetonico.md | sim, 2026-12-03 |
| arquitetonico | NC-P5-02/03; #157-#159 | Pranchas com eixos, cotas gerais, níveis e carimbo (NBR 6492:2021, 4.5 e 5.5.2) e hierarquia de texto (Anexo A, Tabela A.3) desde a primeira emissão; cota total única abaixo da cadeia, nunca texto "TOTAL"; sem sobreposições. | memoria/arquitetonico.md | sim, 2026-12-03 |
| arquitetonico | NC-R08-03 | Cobertura com declividade > 30% exige dispositivos de segurança (NBR 15575-5:2021, item 9.2.3). | memoria/arquitetonico.md | sim, 2026-12-03 |
| bim | #94; #146; BEP R03 | Famílias reais da biblioteca .bimf desde o P2; .rfa não carrega no BIMCraft (só referência de dimensões). | memoria/bim.md | sim, 2026-12-03 |
| bim | #161; #163; L-A34 | Registrar no BEP os limites do BIMCraft: cotas podem perder associatividade (não converter em texto), fontes e alturas de texto próprias, IFC sem `IsExternal`/`Pset_*Common`, proxies. | memoria/bim.md | sim, 2026-12-03 |
| bim | 2b29491 | Rodar detecção de interferências intra-disciplina (calhas, mobiliário, pórtico) já no P3, mesmo com uma disciplina. | memoria/bim.md | sim, 2026-12-03 |
| bim | L-10 (#132) | Tolerâncias de interferência precisam de fonte ou aprovação explícita do responsável técnico. | memoria/bim.md | sim, 2026-12-03 |
| bim | #137, #156 | Ambiente IFC (IfcOpenShell, trimesh, manifold3d, rtree) em `<venv IfcOpenShell>`, com versões no BEP. | memoria/bim.md | sim, 2026-12-03 |
| revisor | pareceres P2 v6, v7, v9 | Parecer prévio antes de cada submissão ao cliente, com quadro de decisões cumpridas. | memoria/checklist-revisor.md | sim, 2026-12-03 |
| revisor | 0eff5f8 | Reconferência obrigatória quando o projeto muda depois do parecer do P5. | memoria/checklist-revisor.md | sim, 2026-12-03 |
| revisor | #157-#161 | Revisão gráfica das pranchas (sobreposição, hierarquia de texto, cotas associativas) como item de parecer. | memoria/checklist-revisor.md | sim, 2026-12-03 |
| revisor | NC-P2v6-01; NC-P2v7-01; NC-P5-01; NC-R08-03 | Itens permanentes: aberturas a ≥ 1,50 m da divisa; iluminação do compartimento inteiro; pé-direito com calhas; segurança em cobertura > 30%. | memoria/checklist-revisor.md | sim, 2026-12-03 |
