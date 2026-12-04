# Portões — 2026-01-residencia-toledo

Projeto: residência unifamiliar térrea, Toledo-PR (piloto, escopo reduzido — ver `decisoes.md` #2).
Abertura: 2026-11-25. Gerente de projeto: gerente-projeto.

## P0 Abertura
- [x] Estrutura do projeto criada
- [x] BEP inicial aprovado (bep.md v0.1, branch `2026-01-residencia-toledo/gerente-bim`; lacunas L-01 a L-12 em decisoes.md #6-#17)
- [x] Cronograma e tarefas por agente
Aprovado por: gerente-projeto em: 2026-11-25 evidência (commit): ca853a8 (estrutura/cronograma), a07055a e 0d4a009 (BEP)

## P1 Documentação inicial
- [x] Briefing e programa de necessidades validados (00-briefing/briefing.md; áreas desejadas pendentes, P-02)
- [x] Terreno documentado com fontes (00-briefing/terreno.md; orientação #18, cotas #20)
- [x] Parâmetros urbanísticos com citação (00-briefing/legislacao.md; zona ZR1 declarada pelo cliente, #24)
- [x] Enquadramento preliminar de incêndio (00-briefing/enquadramento-incendio.md: A-1, excluída do CSCIP, Art. 5, § 1º, I)
Aprovado por: gerente-projeto em: 2026-11-25 evidência: 154ea82 (documentacao-inicial), 31da810 (BEP, pedidos #19/#21), decisoes #22-#42

**Aprovado com ressalvas:**
1. Padrão de acabamento passa a **R1-B** (#22). O briefing ainda diz R1-N: atualização pedida à documentacao-inicial (#23), não bloqueante, não reabre o P1.
2. Zona **ZR1** declarada pelo cliente (#24). A confirmação documental (consulta prévia / guia amarela, P-10) segue recomendada antes do P6.
3. Lacunas L-P1-02 a L-P1-15 rastreadas em decisoes #28-#42, cada uma com dono; nenhuma impede o P2.

**P1 R01 — aprovado com ressalvas** por gerente-projeto em 2026-11-26. Evidência: 3d789b0 (documentacao-inicial: `diretrizes-projeto.md` novo; briefing, legislação, pendências e terreno revisados), c5ccbfb (BEP R01), decisoes #44-#57. Os quatro critérios do P1 se mantêm. **R02/R03** (88350bd, 5199a7c, decisoes #58-#75): mantidos; zona 3A e edições vigentes da NBR 15575.
Ressalvas R01:
1. **L-R01-07 (#50): a ZR1 é ZEIS** (zoneamento-Toledo, Art. 37, § 1º). **Atualizado em 2026-11-26 (#74):** sem consulta prévia no piloto; ZR1 com os parâmetros de legislacao.md; ZEIS fora do escopo, risco aceito pelo cliente. **O P2 não depende da consulta prévia.**
2. Dados do cliente respondidos em 2026-11-26: 2 sedãs médios ≈ 4,70 x 1,80 m lado a lado (#72); quarto 2 para até 2 pessoas, ≈ 9 m² (#73); lote na sede urbana (#75).
3. Lacunas abertas e resolvidas atualizadas em decisoes #7-#41 (nota R01) e novas em #44-#54.

**Diretrizes obrigatórias para o arquitetonico no P2 v2 (R01, 2026-11-26):**
- Seguir **`00-briefing/diretrizes-projeto.md` R03** (5199a7c): programa dimensionado por mobiliário e circulação (áreas são metas, NBR 15575-1:2025, Anexo F, L-R01-02 #45), **requisitos térmicos da zona 3A** (#59) e **Pt ≤ 20% do piso** por ambiente (At ≤ 4,0 m² se Ap > 20 m²; acima disso, simulação; L-R03-03 #69). Citar só edições vigentes (#58). Seguir também o **BEP R01** (c5ccbfb).
- Garagem para **2 sedãs médios lado a lado** (≈ 4,70 x 1,80 m, #72); quarto 2 para até 2 pessoas, ≈ 9 m² (#73).
- **Mobiliário no modelo** (LOD 200, categoria `component`, classificação 3E 56 04 00 00 00 00, nome `Mobiliario - <descrição> - <LxPxA mm>`; bep.md §7), usado para conferir circulações, folgas, giro de portas e posição de esquadrias.
- Corrigir os pontos da revisão do orquestrador sobre o P2 v1 (#57):
  1. **Banheiro sem janela**: prever abertura para o exterior (CODIGO DE OBRAS TOLEDO, Art. 49; Anexo IV, 1/8 e 1/16), ou justificar a exceção do Art. 50 no memorial.
  2. **Portão da garagem**: trocar o portão de giro (≈ 3,5 m) por **portão de correr**, sem abrir sobre a calçada (Art. 44, § 2º).
  3. **Garagem com 4,50 m de profundidade, sem folga**: adotar a premissa 5,50 x 5,00 m de L-R01-05 (#48) ou justificar, com a varredura da segunda vaga a partir do acesso de 3,00 m.
  4. **Sala/cozinha com ≈ 3,1 m de largura, sem layout**: redimensionar com layout de mobiliário conforme `diretrizes-projeto.md`.
  5. **Implantação**: sem textos sobrepostos; inclinações em **%**, não em graus.
- ZR1 (#74): projetar pelos parâmetros de legislacao.md (TO 70%, CA 1,0, TP 15%, recuo frontal 3,00 m, afastamento 1,50 m com abertura). ZEIS fora do escopo (risco aceito); a verificação de sensibilidade às demais zonas continua desejável no memorial.

Diretrizes do P1 (2026-11-25), que continuam valendo:
- Projetar atendendo à **ZR1** (zoneamento-Toledo, Anexo XXIII, conforme legislacao.md §2): TO 70% (projeção ≤ 175,00 m²), CA básico 1,0 (≤ 250,00 m²), TP 15% (≥ 37,50 m², sem redução por cisterna, L-P1-08), **recuo frontal 3,00 m**, laterais e fundos 1,50 m onde houver aberturas (nenhuma abertura a menos de 1,50 m da divisa, CODIGO DE OBRAS TOLEDO, Art. 90, par. único). Garagem coberta fora do recuo frontal (L-P1-03).
- Registrar no memorial uma **verificação de sensibilidade** do estudo às demais zonas candidatas (ZR2, ZR3, ZR4, ZC, ZL1, ZL2 de legislacao.md §1), em especial ao recuo frontal de 4,00 m (ZL1/ZL2) e à TP de 20-25%.
- **Acesso de veículos**: um único acesso de no máximo **3,00 m** em um dos limites da testada (testada ≤ 10 m), sem rampa ou degrau sobre o passeio, portão sem abrir sobre a calçada (CODIGO DE OBRAS TOLEDO, Art. 41, § 2º a § 4º; Art. 44). Garagem: **opção A — vagas lado a lado** (decisão #43), garagem alargada após o acesso de 3,00 m; **opção B descartada**. Vagas de 2,40 x 4,50 m livres (Art. 96, II).
- **Calçada** no padrão exigido pela prefeitura de Toledo; o nível da calçada pode ser rebaixado em relação ao terreno, com a transição dentro do lote (decisão #43 b; CODIGO DE OBRAS TOLEDO, Art. 41, I e II). **Exceção:** no trecho da rampa da garagem, o acesso de veículos atende aos requisitos mínimos do código de obras (decisão #43 c; Art. 41, § 2º a § 4º; Art. 44).
- Apresentar a solução da calçada/desnível de 200 mm (L-P1-13, #39) e da drenagem (L-P1-15); ratificar níveis do BEP (L-09, #14).
- Mínimos de compartimentos conforme briefing.md (banheiro 2,20 m², L-P1-05; sala e cozinha cada uma com seu mínimo, L-P1-04; pé-direito 2,50 m, L-P1-02).

## P2 ★ Estudo preliminar (cliente)
**APROVADO pelo cliente em 2026-11-30** (v9.1, 15b8d04). Histórico: pronto para a decisão do cliente. Entregue no **v9**; limpeza **v9.1** em andamento pelo arquitetonico. Parecer do revisor **APTO COM RESSALVAS** (39a43f3, `revisao/parecer-P2-v9.md`): NC do v7 fechadas, sem NC nova; ressalvas tratadas em decisoes #101-#104 e notas de #93, #98, #100. Riscos aceitos pelo cliente em vigor: ZEIS (#74), Art. 41, § 4º (#88), pórtico/caixa do rolo no recuo e cobertura a 0,19 m da divisa (#93, NC-03), conforto térmico por split sem simulação (#98). Falta: aprovação do cliente (usuário humano) registrada abaixo.

**Reaberto em 2026-11-26 para o estudo preliminar v2** (#57). O P2 v1 não foi submetido ao cliente; os pontos da revisão do orquestrador estão nas diretrizes do P1 R01, acima.
- [x] Atende briefing, `diretrizes-projeto.md` R03 (térmico 3A, Pt ≤ 20%) e índices urbanísticos da ZR1 (#74; não depende de consulta prévia)
- [x] Mobiliário LOD 200 no modelo (BEP R01)
- [x] Pontos da revisão do P2 v1 corrigidos (#57)
- [x] P2 v3 (2026-11-27): v2 (72e7a77, 27e8a4e) revisado pelo orquestrador e pelo cliente; v3 em elaboração pelo arquitetonico com as decisões #76 (garagem: acesso 3,00 m, portão na largura da garagem sem invadir a calçada, entrada em diagonal), #77 (lavanderia junto da cozinha) e #78 (luz e ventilação a oeste na sala/cozinha, Art. 90)
- [x] P2 v4 (2026-11-27): v3 (8ebb459) revisado pelo cliente; v4 em elaboração pelo arquitetonico com os ajustes #79-#87 e o risco aceito #88 (Art. 41, § 4º)
- [x] P2 v6 (2026-11-27): parecer prévio do revisor (64a3778) **NÃO APTO**: NC-P2v6-01 impeditiva (J02, Art. 90) aberta; ajustes v4–v6 (#89, #90) e NC-02 (#93) a levar ao modelo (pedido #92)
- [x] P2 v7 (2026-11-30): parecer do revisor (1f1f685) **NÃO APTO**; NC do v6 fechadas; NC-P2v7-01 impeditiva (iluminação 1/6 da sala) tratada por #97 (fachada norte) e #98 (split hi-wall substitui #93, risco aceito); sinalização de veículos removida (#99), releitura pedida (#100)
- [x] P2 v9 (2026-11-30): parecer APTO COM RESSALVAS (39a43f3); fachada norte com janela única (#101, substitui #97); sinalização dispensada com fundamento (#100)
- [x] Aprovação do cliente registrada (usuário humano): decisoes #105
Aprovado por: cliente (usuário humano) em: 2026-11-30 evidência: 15b8d04 (arquitetonico, P2 v9.1) + parecer 39a43f3 (revisor, APTO COM RESSALVAS)

## P3 Disciplinas
| Disciplina | IFC/LOD | Plantas | Memorial | Quantitativos | Status |
|---|---|---|---|---|---|
| Arquitetônico | IFC4 `2026-01-residencia-toledo_arq_P3A_R03.ifc`, LOD 300 (BEP R02) | ARQ-01 a ARQ-05 (PDF A2) | memorial-descritivo.md R03 | quantitativos.csv (do modelo) | aprovado com ressalvas (A1–A5 corrigidas em 364ffde; R1 aceita em P3A) |
| Estrutural | — | — | — | — | fora do escopo (decisoes #2) |
| MEP | — | — | — | — | fora do escopo (decisoes #2) |
| HVAC | — | — | — | — | fora do escopo (decisoes #2) |
| Incêndio | — | — | — | — | fora do escopo (decisoes #2) |
Aprovado por (Gerente BIM): gerente-bim em: 2026-12-01 evidência: 364ffde (arquitetonico, P3 R03) + 74c3088 (`federado/verificacao-P3-arq.md`, BEP R02); decisoes #115. Escopo: só arquitetura; Est/MEP/HVAC/Incêndio fora do piloto (#2).

## P4 Coordenação
**APROVADO em 2026-12-01** (#130). Dono: gerente-bim (#116). No piloto: federado só com o modelo arquitetônico, sem pares de interferência (BEP §9); vale como verificação de integridade (coerência IFC × quantitativos × pranchas do R03).
- [x] Modelo federado completo (só ARQ R03 no piloto; 2b29491)
- [x] Interferências críticas = 0 (relatório: `federado/relatorio-interferencias-P4.md`, 2b29491; 3 moderadas e 5 leves → P3 R04; matriz multidisciplinar inativa, #116)
Aprovado por: gerente-projeto em: 2026-12-01 evidência: 2b29491

## P5 Revisão normativa
**APROVADO em 2026-12-01** (#134). Parecer APROVADO COM RESSALVAS, 0 NC impeditivas; ressalvas corrigidas no P3 R05.
- [x] Parecer final sem NC impeditiva (arquivo: `revisao/parecer-P5-arq-R04.md`, fc397bd)
Aprovado por: gerente-projeto em: 2026-12-01 evidência: fc397bd (revisor) + 04f1361 (arquitetonico, P3 R05)

## P6 ★ Fechamento (responsável técnico)
**APROVADO em 2026-12-03** (#167). Projeto piloto encerrado.
- [x] Revisão humana final: pranchas R10 (`2026-01-residencia-toledo_arq_P3A_R10_pranchas.pdf`, f66d92d), IFC R09 e visualizador 3D (https://arefosco.github.io/bim-ai-agents/): OK (#162); exceções gráficas aceitas (#163)
- [x] ART/RRT nº: **DISPENSADA** (projeto piloto, #164). **Restrição de uso:** o projeto não pode ser usado para aprovação, licença ou obra sem ART/RRT e sem as disciplinas fora do escopo
- [x] Retrospectiva consolidada e aprovada (`retrospectiva.md`, #166)
- [x] Branch `memoria/2026-01-residencia-toledo` aberta (merge na main pendente de aprovação humana)
- [x] Evidência da zona 3A: aceita por declaração do responsável (#59, #165; L-R03-01 fechada)
- [x] Pendências fora do escopo listadas abaixo como "não iniciadas, fora do piloto"
Aprovado por: responsável técnico/cliente (usuário humano) em: 2026-12-03 evidência: 9244958

### Pendências não iniciadas, fora do piloto
| Disciplina / tema | Itens | Origem |
|---|---|---|
| Estrutural | laje/plataforma do reservatório sobre 6 pilaretes; painéis leste e sul a +4,35; parede de 4,35 m na divisa oeste; ancoragens de 3 kN e linha de vida da cobertura da sala; vergas, pilaretes, estrutura do telhado, pórtico; sondagem e fundações | #135, #149, #154; 74c3088 §7 |
| MEP | condutores e calhas (C2/C3/C6/C7/C8, Calha 4), ralo da garagem, perda de carga e pressão (10 kPa), dimensionamento do reservatório, dreno do split, elétrica, SPDA | #135, #150, #155; L-A39, L-A40 |
| HVAC | split hi-wall (evaporadora e condensadora) e comprovação térmica por simulação | #98 |
| Incêndio | confirmação do enquadramento A-1 (excluída do CSCIP) e NPA 001 | L-P1-10 (#36) |
| Consultas à prefeitura | consulta prévia (ZR1 × ZEIS), avanço do pórtico sobre o recuo, cobertura a 0,19 m e parede alta na divisa, rebaixo de guia (Art. 41, § 4º), calçada padrão | #74, #88, #93, L-A37, L-P1-14 |
| Documentos do terreno | levantamento planialtimétrico e georreferenciado, matrícula | L-02 (#7), L-P1-11 |

## Cronograma
| Fase | Início | Fim |
|---|---|---|
| P0 Abertura + BEP | 2026-11-25 | 2026-11-26 |
| P1 Documentação inicial | 2026-11-26 | 2026-11-30 |
| P2 ★ Estudo preliminar | 2026-12-01 | 2026-12-04 (+ aprovação do cliente) |
| P3 Anteprojeto arquitetônico | após P2 | +5 dias úteis |
| P4 Coordenação | após P3 | +2 dias úteis |
| P5 Revisão normativa | após P4 | +3 dias úteis |
| P6 ★ Fechamento | após P5 | +2 dias úteis |

## Tarefas abertas
| Item | Dono | Prazo | Origem (portão/NC/interferência) | Status |
|---|---|---|---|---|
| `bep.md` inicial (coordenadas, níveis, nomenclatura, LOD, NBR 15965) | gerente-bim | 2026-11-26 | P0 | concluído (a07055a, 0d4a009) |
| BEP R01: tabela de códigos NBR 15965 e lacunas L-04 a L-08 | gerente-bim | antes do P3 | P0 / decisoes #9-#13 | concluído (c5ccbfb); L-06 parcial, L-07 aberta |
| L-09: ratificar níveis Térreo 0 / Cobertura 3000 | arquitetonico | P2 | decisoes #14 | aberto |
| L-01, L-03: norte verdadeiro e levantamento planialtimétrico | humano/cliente | P2 | decisoes #6, #8 | concluído (#18, #20; BEP 31da810) |
| `00-briefing/`: briefing e programa de necessidades validados; terreno documentado; parâmetros urbanísticos de Toledo-PR com citação (decisoes #4, LACUNAs onde faltar); enquadramento preliminar de incêndio | documentacao-inicial | 2026-11-30 | P1 | concluído (154ea82) |
| Atualizar briefing.md/pendencias.md para R1-B | documentacao-inicial | 2026-11-30 | decisoes #23 | concluído (d374c8f) |
| L-P1-13: calçada/desnível de 200 mm | arquitetonico | 2026-12-04 | decisoes #39 | encaminhado pelo #43, aguarda solução do arquitetonico no P2 |
| Estudo preliminar: `arq/modelo/arquitetonico.bimc` + `.ifc`, plantas em `arq/plantas/`, atendendo briefing (decisoes #3, #22) e às diretrizes do P1 (ZR1, sensibilidade, acesso 3,00 m, recuo 3,00 m, garagem opção A) | arquitetonico | 2026-12-04 | P2 ★ | v1 revisado; substituído pelo v2 |
| Estudo preliminar v2 a v9.1 | arquitetonico | 2026-12-04 | P2 ★ / #57 | concluído (15b8d04; aprovado #105) |
| Consulta prévia à prefeitura: ZR1 x ZEIS (P-10, P-16) | humano/cliente | — | #50, #54 | dispensada no piloto, risco aceito (#74) |
| Dados do cliente: carros (P-14), quarto 2 (P-15) | humano/cliente | P2 | #52, #53 | concluído (#72, #73) |
| Incluir no acervo NBR 15220-2/3, Lei PMHIS, Lei de Parcelamento | humano | antes do P5 | #44, #47 | NBR 15220 concluída (R02); PMHIS/Parcelamento aberto |
| Incluir no acervo NBR 15575-4:2025 e 15575-1:2021; atualizar lista do `CLAUDE.md` | humano | antes do P5 | #68, #70 | aberto |
| Evidência da consulta ABNT da zona 3A | humano (responsável técnico) | P6 | #67 | aceita por declaração (#165) |
| Anteprojeto: IFC/LOD conforme BEP, plantas, `memorial-descritivo.md`, `quantitativos.csv` (do modelo) | arquitetonico | 2026-12-07 | P3 | ativo |
| OBS-09: margens nulas no Art. 90 (P01 a 1,50 m exatos, J02 a 1,55 m); marcos/guarnições do P3 não podem deslocar vãos para leste | arquitetonico | P3 | parecer 39a43f3 | aberto |
| OBS-10: premissas de abertura efetiva e "abertura = vão" (L-A10, L-A24): confirmar com perfis, vidro e caixilho | arquitetonico | P3 | parecer 39a43f3 | aberto |
| OBS-11: peitoril de 0,60 m da J01 sem guarda-corpo; vidro de segurança sem exigência citada: buscar norma ou registrar LACUNA | arquitetonico | P3 | parecer 39a43f3 | aberto |
| OBS-12: pé-direito real da sala (margem 0,23 m) e rufo do clerestório (0,19 m), L-A25 | arquitetonico | P3 | parecer 39a43f3 | aberto |
| OBS-13: J01 sem família (window 100527); conferir exportação IFC | arquitetonico | P3 | parecer 39a43f3 | aberto |
| OBS-14: verga da J01 (≈ 0,17 m na face externa); nenhum corte passa pela J01 | arquitetonico | P3 | parecer 39a43f3 | aberto |
| OBS-15: condensadora do split não modelada; faixa lateral de ≈ 0,60 m junto ao carro B | arquitetonico | P3 | parecer 39a43f3 | aberto |
| OBS-19: pendências do P3 (nome do IFC e 3E de pilares, vigas, portão e faixa permeável P-A5 a P-A7, L-A23; portas × NBR 9050 L-A18/L-A19; Upar, CTpar, Ucob L-R02-03; parede 100452) | arquitetonico | P3 | parecer 39a43f3 | aberto |
| OBS-06, OBS-07, OBS-08 (registro de decisões) | gerente-projeto | P2 | parecer 39a43f3 | concluído (94ca010: notas #93/#98, #101, #100) |
| Conferência LOD/BEP do ARQ (P3) | gerente-bim | P3 | P3 | concluído (74c3088) |
| Ressalvas A1–A5 do P3 | arquitetonico | antes do P4 | 74c3088 | concluído (364ffde) |
| P4: federado só ARQ + verificação de integridade em `federado/` | gerente-bim | 2026-12-03 | P4 / #116 | concluído (2b29491) |
| NC-1 (moderada): calhas × paredes e telha | arquitetonico | P3 R04 | P4 2b29491 / #131 | concluído (R04/R05, 04f1361) |
| NC-2 (moderada): paredes × cobertura (topo +3,00 sem `attach_top`) | arquitetonico | P3 R04 | P4 2b29491 / #131 | concluído (R04/R05, 04f1361) |
| NC-3 (moderada): escada marinheiro × cobertura externa sem abertura | arquitetonico | P3 R04 | P4 2b29491 / #131 | concluído (R04/R05, 04f1361) |
| NC-4 (leve): caixa do rolo × pilares do pórtico | arquitetonico | P3 R04 | P4 2b29491 / #131 | concluído (R04/R05, 04f1361) |
| NC-5 (leve): muro × pilares do pórtico (alvenaria duplicada) | arquitetonico | P3 R04 | P4 2b29491 / #131 | concluído (R04/R05, 04f1361) |
| NC-6 (leve): calha × pilares da cobertura | arquitetonico | P3 R04 | P4 2b29491 / #131 | concluído (R04/R05, 04f1361) |
| NC-7 (leve): estante TV × parede 100452 | arquitetonico | P3 R04 | P4 2b29491 / #131 | concluído (R04/R05, 04f1361) |
| NC-8 (leve): cama × giro da P05 (folga 5 mm) | arquitetonico | P3 R04 | P4 2b29491 / #131 | concluído (R04/R05, 04f1361) |
| P5: parecer de revisão normativa sobre o P3 R04 | revisor | após R04 | P5 | concluído (fc397bd) |
| NC-P5-01 a 03 do parecer P5 | arquitetonico | P5 | fc397bd | concluído (04f1361) |
| Rasgo 75 x 100 mm da calha nas paredes 100239/100241 | estrutural, mep | — | #135 | não iniciado, fora do piloto |
| Venv do IfcOpenShell em local durável + versão no BEP | gerente-bim | P6 | #137 | concluído (8d126c8, 48b25e2) |
| Reconferência do arq R08 (alterações R07/R08 após o P5) | revisor | antes do P6 | #152 | concluído (0eff5f8) |
| NC-R08-01 a 03 | arquitetonico | antes do P6 | 0eff5f8 | concluído (R09, 5ed08fe) |
| Estrutural: ancoragens 3 kN na cinta dos oitões, linha de vida da cobertura da sala | estrutural | — | #154 | não iniciado, fora do piloto |
| MEP: capacidade da Calha 4 | mep | — | #155 | não iniciado, fora do piloto |
| Aceite do cliente: ambientes 04/05/07 só pelo número, rótulos da calçada a 1,8 mm, fontes do BIMCraft | humano/cliente | P6 | #160 | concluído (#163) |
| Cota 10000 da ARQ-02 como texto fixo: restaurar associatividade | arquitetonico | P3 executivo | #161 | aberto |
| BEP: códigos 3E 08 06 04 e 3E 40 02, código do guarda-corpo, manifold3d/rtree no venv | gerente-bim | antes do P6 | #156 | aberto |
| Biblioteca: reservatório retangular, bancadas 300/450/600, ifc2glb.py, nível auxiliar | gerente-bim | antes do P6 | #151 | aberto |
| Estrutural: painéis +4,35, plataforma em 6 pilaretes, parede 4,35 m na divisa | estrutural | — | #149 | não iniciado, fora do piloto |
| MEP: ralo da garagem, condutores C2/C3/C6/C7/C8, perda de carga | mep | — | #150 | não iniciado, fora do piloto |
| P6: revisão final, ART/RRT, evidência 3A, retrospectiva | humano (responsável técnico) / gerente-projeto | — | P6 | concluído (#162-#167) |
| Lacunas abertas do memorial L-A29, L-A31 a L-A41 | ver decisoes #117-#129 | P5/P6 | P3 | aberto |
| Estrutural: laje/plataforma do reservatório (~21 kN), abertura da escada na cobertura externa, vergas e pilaretes, estrutura do telhado, pórtico e pilares da cobertura externa, platibanda de 3,60 m na divisa oeste | estrutural | — | 74c3088 §7 | não iniciado, fora do piloto |
| MEP: condutores C1–C7, ladrão e aviso do reservatório, dimensionamento de 1 000 L (L-A39, L-A40), pressão mínima, dreno do split, pontos elétricos | mep | — | 74c3088 §7 | não iniciado, fora do piloto |
| HVAC: evaporadora e condensadora (0,575 m do carro B) | hvac | — | 74c3088 §7 | não iniciado, fora do piloto |
| Incêndio: nenhuma pendência | incendio | — | 74c3088 §7 | não iniciado, fora do piloto |
| Parecer de revisão normativa em `revisao/` (checklist-revisor) | revisor | P4 + 3 d.u. | P5 | aguarda P4 |
