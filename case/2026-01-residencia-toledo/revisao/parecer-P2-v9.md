# Parecer de revisão P2-v9 (reconferência prévia) — 2026-01-residencia-toledo — 2026-11-30

Revisor independente. Objeto: reconferência do estudo preliminar arquitetônico P2 v9, que acumula o v8 e responde ao `parecer-P2-v7.md`, **antes** da aprovação do cliente (portão P2 ★). Só leitura; nada foi escrito fora de `revisao/`.

## Escopo

| Fonte | Arquivos | Commit |
|---|---|---|
| Arquitetônico (branch `arquitetonico`) | `arq/memorial-descritivo.md` ("Alterações v8 → v9", "Atendimento ao parecer P2 v7 (v8)", §2, §5.1, §5.2, §5.2.1, §5.2.2, §6, §7, §9, §10), `arq/esquadrias.csv`, `arq/quantitativos.csv`, `arq/plantas/planta-terreo-v9.png`, `3d-v9-norte.png`, `corte-bb-v9.png` (demais PNG v9 listadas, não abertas uma a uma), `arq/modelo/arq.bimc`, aberto só para leitura com `open`, `inspect_model`, `query_elements` (windows, doors, walls, levels; components: sofá, mesinha, carros), `schedule` (rooms, components) e `render` 3D do revisor (azimutes 60° e 235°, 12°) | a56276b |
| Decisões | `decisoes.md` da `main` (#93, #96 a #100) | 65b8c6c |
| Parecer anterior | `revisao/parecer-P2-v7.md` | — |
| Checklist | `memoria/checklist-revisor.md` | — |

Itens normativos lidos com `ler_item` nesta revisão: CODIGO DE OBRAS TOLEDO, Art. 49, Art. 90 e Art. 96; Zoneamento Toledo, Art. 71 e Art. 73; NBR 15575-1:2025, item 11.4. Por busca: CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo I, verbete "Vestíbulo", único em que aparece "porta") e Art. 83 (Capítulo V, Seção I "Das Edificações Residenciais"). Já lidos no v7 e sem mudança: Art. 215 (Anexos I e IV), Art. 48; NBR 15575-4/Em1-Em2:2021, item 14 (Tabela 16).

## Contagem

| Severidade | Qtd. |
|---|---|
| IMPEDITIVA | 0 |
| NÃO IMPEDITIVA | 0 |
| OBSERVAÇÃO | 19 (inclui os riscos aceitos) |

## Status das NC do parecer v7

| NC v7 | Status | Evidência no modelo (não só no memorial) |
|---|---|---|
| NC-P2v7-01 (iluminação 1/6 da sala, impeditiva) | **fechada** | Room 100272 continua um só compartimento, com 25,87 m² (`schedule` rooms; o único roomseparator segue na garagem). Exigido: 25,87/6 = **4,312 m²** (CODIGO DE OBRAS TOLEDO, Art. 215, Anexo IV, sala de estar, e nota I). Modelo: J01 (window 100527) com 1570 x 2300 mm = 3,611 m²; J05 e J06 (100481/100482) com 1000 x 600 mm = 1,20 m²; P01 (door 100249) do tipo `Porta - Madeira 900x2100`, sem vidro. Total **4,811 m² ≥ 4,312 m²: +0,499 m², +11,6%**. Ventilação: 3,611 x 0,5 + 1,20 x 0,9 = **2,886 m² ≥ 25,87/12 = 2,156 m²: +33,8%**. A divisão "estar 1/6 + cozinha 1/8" saiu do memorial (§5.2, L-A10). As contas do memorial conferem |
| NC-P2v7-02 (empenas leste abertas e fresta, não impeditiva) | **fechada** | Wall 100236 (sala, y 4845 a 11535) com `attach_top` no roof 100232 e altura de 4512 mm; wall 100522 (quartos, y 11535 a 15495) com `attach_top` no roof 100233; wall 100235 (fachada norte) com `attach_top` no roof 100232 e altura de 3146 mm, antes 3000: não há mais fresta. No render 3D do revisor visto de leste (azimute 235°), as duas empenas na divisa aparecem cegas e fechadas até o telhado. O corte BB v9 mostra a parede norte fechada até o telhado. Quantitativo de bloco 190 refeito pelo revisor: Σ comprimento x altura máxima das 9 paredes = **157,78 m²**, igual ao `quantitativos.csv`. Ressalva sobre o nível da wall 100522 em OBS-16 |

Observações do v7: OBS-05 (textos de folga e de forro) **fechada** (memorial, cortes e `esquadrias.csv` J05/J06 corrigidos). OBS-08 (projeção do pórtico) **fechada em §5.1** (≈ 2,88 m², TO 111,49 m²), mas §2 ainda diz 111,46 m² e 2,85 m² (OBS-18). OBS-11 (sinalização) **encerrada** por decisão do cliente (#99), com o âmbito confirmado abaixo. OBS-15 (térmico) passa a ser risco aceito (#98, OBS-05 deste parecer). OBS-01 a OBS-04, OBS-06, OBS-07, OBS-09, OBS-10 e OBS-12 a OBS-14 seguem como estão, renumeradas abaixo.

## Contas e verificações refeitas a partir do modelo

| Conta | Dados do modelo | Resultado do revisor | Memorial |
|---|---|---|---|
| Iluminação da sala, compartimento único (Anexo IV) | J01 1570 x 2300; J05, J06 1000 x 600; P01 cega; room 25,87 m² | 4,811 contra 4,312 m², +11,6% | confere |
| Ventilação da sala | J01 a 50% (correr); J05, J06 a 90% (maxim-ar), premissas L-A10 | 2,886 contra 2,156 m², +33,8% | confere |
| At da sala (Tabela 16) | idem | **4,811 m² > 4,0 m²**: excede em 0,811 m² (+20,3%) | confere; risco aceito (#98, L-A28): OBS-05 |
| P01 × divisa leste (Art. 90) | door 100249: `at` x 1950, largura 900 → vão **x 1500 a 2400**; divisa leste em x = 0 (wall 100236 com eixo em x 95 e 190 mm de espessura: face externa em x 0) | ponto mais próximo a **1,50 m**: atende, sem folga | confere |
| J01 × divisas (Art. 90) | window 100527: `at` x 3285, largura 1570 → vão **x 2500 a 4070**; peitoril 600, topo 2900 | leste a **2,50 m**; oeste (x 10000) a **5,93 m**: atende | confere |
| Paredes entre os vãos | face interna da parede oeste da sala (wall 100452: eixo em x 4240, 140 mm) em x 4170 | P01–J01: 100 mm (2400 a 2500); J01–parede oeste: 100 mm (4070 a 4170); trecho cego a leste: x 190 a 1500 | confere |
| Verga sobre a J01 | wall 100235 com altura de 3146,16 mm (topo preso ao roof 100232, plano na direção E-O); topo da J01 a 2900 | **0,246 m** na face interna (y 4940), como diz o memorial. Na face externa (y 4750) a face inferior do telhado, a 22,8°, fica em ≈ 3,07 m, o que deixa ≈ 0,17 m entre o topo do vão e o telhado: OBS-14 | confere na face interna; **nenhum corte passa pela J01** (BB em x 2100 corta a P01): só o 3D e a nota do corte BB mostram a verga (OBS-14) |
| J07 | `query_elements` windows: 6 janelas (J01 a J06), sem J07; tipo `Janela - Correr 1200x1500` sem uso no modelo | eliminada no modelo, no `esquadrias.csv` (16 linhas) e no `quantitativos.csv` | **diverge em §6, "Observações por esquadria"** (OBS-17) |
| Arco da P01 × mesinha | P01 de 900 mm com dobradiça na jamba leste (x 1500, y 4940), abrindo para dentro; mesinha (component 100282) com centro em (1600, 6350), 600 x 600 mm → x 1300 a 1900, **y 6050 a 6650** | O ponto mais próximo da mesinha, (1500, 6050), fica a 1,11 m da dobradiça, contra um raio de 0,90 m: **folga de 0,21 m**, sem conflito. Sofá (100279): x 190 a 890, y 4960 a 6660, fora do arco e da folha aberta (x 1500) | confere; o memorial diz "mesinha a partir de y ~5900", mas no modelo ela começa em y 6050 (OBS-18) |
| Condensadora × garagem | sem elemento no modelo (só textos 100525/100526 e o memorial §5.2.1): face da garagem da wall 100452 (x 4310), y 7500, a ≈ 1,80 m do piso; carro B (component 100307): x 5210 a 7010, y 4440 a 9140; circulação de 0,80 m à frente dos carros: y 9140 a 9940 | A condensadora fica **ao lado do carro B**, na faixa lateral de 0,90 m (x 4310 a 5210), **fora da circulação de 0,80 m** (que fica a 1,64 m ao sul dela). Com ≈ 0,30 m de profundidade (valor típico, não modelado), a faixa lateral cai para ≈ 0,60 m à altura do aparelho, acima do teto do carro (1,31 m). Faixa da vaga B entre a parede (x 4310) e o eixo do vão (≈ x 7060): 2,75 m, ou ≈ 2,45 m descontada a condensadora, contra 2,40 m (Art. 96, II, por referência: ver Citações) | sem conflito com a circulação; observações em OBS-15 |
| 3E da J01 | type_guid fe1ebd2a → `Classificacao 3E` = 3E 20 04 02 02 00 00 | igual ao `esquadrias.csv`, ao `quantitativos.csv` e ao memorial §6 | confere |

## Fachada norte e Art. 90: interpretação de "abertura"

- **Texto lido.** CODIGO DE OBRAS TOLEDO, Art. 90, caput: "distância mínima de 1,50m ... perpendicular ao ponto mais próximo da abertura em relação à divisa"; parágrafo único: "Não serão permitidas, em qualquer caso, aberturas distando menos de 1,50m ... da divisa". Zoneamento Toledo, Art. 71, II: "quando houver aberturas, deverá ser respeitado o recuo de 1,50m".
- **Glossário.** O Anexo I (Art. 215) não tem verbete para "abertura" nem para "vão"; "porta" só aparece em "Vestíbulo". Art. 49 ("todos os compartimentos devem ter aberturas para o exterior", com o parágrafo único remetendo ao Anexo IV de iluminação e ventilação) e Zoneamento Toledo, Art. 73 ("aberturas para iluminação e ventilação") ligam o termo a iluminação e ventilação. Isso pesa a favor de a porta cega **não** ser abertura, mas nenhum desses textos é uma definição, e o parágrafo único do Art. 90 diz "em qualquer caso", sem qualificar.
- **Conclusão do revisor.** O texto é ambíguo, e o memorial (§5.2.2 e "Alterações v8 → v9") registra isso corretamente. Tratar a P01 como abertura é a leitura **mais restritiva**, e o projeto atende mesmo assim (P01 a 1,50 m, J01 a 2,50 m). O Art. 90 está antes do título "Subseção II — Dos Edifícios Multifamiliares", isto é, nas disposições das edificações residenciais (Capítulo V, Seção I, depois do Art. 83), e por isso vale para a casa. **Atende.** A margem é zero na P01 (OBS-09).

## Âmbito do Art. 96 (sinalização de veículos)

Lido com `ler_item`: o título "Subseção II — Dos Edifícios Multifamiliares" aparece logo depois do Art. 90 (p. 25), e o título "Subseção III — Das Edificações Corporativas e Comerciais" logo depois do § 3º do Art. 96 (p. 26). **O Art. 96 está, portanto, na subseção dos edifícios multifamiliares. Confirmado.** O caput e o inciso III não citam tipologia, e o memorial registra essa ressalva. A dispensa da sinalização (#99) tem apoio na posição do artigo; L-A27 fechada; o pedido #100 foi atendido no memorial (o Gerente de projeto deve mudar o status em `decisoes.md`). Consequência para a coerência: os incisos II e IV e o § 3º também estão na Subseção II (ver Citações).

## Não conformidades

Nenhuma NC nova. As divergências encontradas não têm exigência normativa própria e ficam como observações (regra do revisor).

## Observações (não são NC)

| ID | Tema | Registro |
|---|---|---|
| OBS-01 | **Risco aceito (#93)**: pórtico e caixa do rolo no recuo frontal | y 0 a 595 (modelo); Zoneamento Toledo, Art. 69, I (lido no v6); L-P1-03 / L-A22; reavaliação pelo responsável técnico antes de qualquer protocolo |
| OBS-02 | **Risco aceito (#93)**: pórtico e cobertura externa a 0,19 m da divisa oeste | sem mudança no v9; L-A22 |
| OBS-03 | **Risco aceito (#88)**: Art. 41, § 4º | sem mudança (rebaixo de 3,00 m × vão de 5,50 m; L-A8) |
| OBS-04 | **Risco aceito (#74) / LACUNA L-A21**: ZEIS e PMHIS | sem mudança |
| OBS-05 | **Risco aceito (#98) / L-A28**: At da sala de **4,811 m² > 4,0 m²** (NBR 15575-4/Em1-Em2:2021, item 14, Tabela 16), com o controle de temperatura por split hi-wall como premissa do cliente | **Documentado**: `decisoes.md` #98 ("risco aceito"), memorial "Alterações v8 → v9", §5.2, §5.2.1, §7 item 7 e L-A28. O memorial diz, corretamente, que o split não é caminho previsto pela norma: a comprovação formal exigiria o procedimento de simulação (NBR 15575-1:2025, item 11.4, lido), em que o nível mínimo se avalia "considerando somente o uso da ventilação natural nos APP" (item 11.4, 11.4.7.2). Os quartos ficam a 0,8 e 1,2 ponto do limite de Pt (19,2% e 18,8%) |
| OBS-06 | Redação da #98 | A #98 diz "Substitui a #93 (At ≤ 4,0 m²)". A #93 também registra os riscos aceitos do pórtico no recuo e da cobertura a 0,19 m da divisa (OBS-01, OBS-02), que continuam valendo. O Gerente de projeto deve deixar claro que a #98 substitui só o item de At da #93 |
| OBS-07 | **Decisão do v9 sem registro** | O memorial ("Alterações v8 → v9") diz que a decisão do cliente que define a fachada do v9 (janela única e P01 deslocada a 1,50 m) "ainda não [está] registrada em `decisoes.md`". A #97 em vigor manda "porta de entrada centralizada e duas janelas de mesma largura", ou seja, o v9 contraria a #97 registrada. O Gerente de projeto deve registrar a nova decisão (e substituir a #97) antes da aprovação P2 |
| OBS-08 | Pedido #100 | Atendido no memorial (L-A27, quadro do Art. 96); status "aberto" em `decisoes.md` a atualizar pelo Gerente de projeto |
| OBS-09 | Margens nulas ou pequenas no Art. 90 | P01 com a jamba **exatamente** a 1,50 m (sem tolerância); J02 a 1,55 m. Qualquer marco, guarnição ou ajuste no P3 que desloque o vão para leste deixa de atender, se a porta for tratada como abertura. L-A26 recomenda confirmar com a prefeitura se porta cega é abertura |
| OBS-10 | Premissas de abertura efetiva e "abertura = vão" | Correr 50%, maxim-ar 90%, P08 50% (L-A10). A iluminação tem +11,6% de margem sobre o vão; perfis, vidro e caixilho do P3 (L-A24) |
| OBS-11 | Peitoril de 0,60 m da J01 | Térreo, sem guarda-corpo. O memorial recomenda vidro de segurança **sem citar exigência** (correto: nenhuma norma de vidro ou de guarda-corpo foi lida). Na busca do revisor também não apareceu exigência aplicável; detalhar no P3 (L-A25) |
| OBS-12 | Pé-direito real da sala e rufo do clerestório | Sem mudança: margem de 0,23 m sobre 2,50 m (NBR 15575-1:2025, item 16.1.1) na face inferior de uma cobertura genérica; folga mínima de 0,19 m do rufo (L-A25) |
| OBS-13 | J01 sem família | Window 100527 é do tipo `Janela - Correr 1570x2300` **sem família** (`family` ausente e sem os parâmetros Frame Width/Depth), ao contrário das J02/J03 (`Sliding Window`). `operation` = sliding e 3E corretos; conferir a exportação IFC da J01 no P3 (Gerente BIM) |
| OBS-14 | Verga da J01 e o corte | A verga de 0,246 m confere com o modelo na face interna; na face externa, sob o telhado de 22,8°, ficam ≈ 0,17 m. **Nenhum corte v9 passa pela J01** (AA em y 7500, BB em x 2100 pela P01, CC em x 7000), então o "coerente com o corte" só se vê no 3D e na nota do corte BB. Verga, apoio do telhado e contraverga ficam para o P3 (Estrutural). Recomenda-se um corte pela J01 nas pranchas do P3 |
| OBS-15 | Condensadora do split | Não modelada (só texto e marca "AC"). Fica na faixa lateral de 0,90 m entre a parede 100452 e o carro B, fora da circulação de 0,80 m; à altura do aparelho a faixa cai para ≈ 0,60 m. A descarga de ar sobre o carro, o acesso para manutenção e o dreno (nunca para o vizinho nem para a calçada, Art. 76 citado) ficam para o HVAC e o MEP no P3. Modelar o volume no P3 |
| OBS-16 | **Wall 100522 no nível errado** | A empena leste dos quartos (wall 100522) tem `level` = **Meio-fio (referência), −350**, e `top_level` = Alinhamento (−275), com altura de 3813,91 mm. As demais paredes da casa estão no Térreo (0). A base fica 0,35 m abaixo do piso; o render 3D de leste mostra o degrau na base da parede da divisa. No IFC ela vai para o storey "Meio-fio", e o `quantitativos.csv` soma 3,96 x 0,35 ≈ 1,39 m² de alvenaria abaixo do piso (contida nos 157,78 m²). Corrigir o nível base para Térreo, mantendo o topo preso ao roof 100233, antes do P3/P4 |
| OBS-17 | **Memorial §6, "Observações por esquadria", desatualizado** | O texto ainda diz "**P01** cega e centralizada no v8", "**J01, J07, J02 e J03** de correr", "**J01 e J07** iguais (1,20 x 1,50 m ...)" e "Total: 10 portas e portões + 7 janelas = **17** esquadrias (v7: 16)". Isso contradiz a tabela da mesma seção, o topo do memorial ("17 para 16 esquadrias"), o `esquadrias.csv` (16 linhas) e o modelo (6 janelas). Há o mesmo resíduo do v8 em §9 ("J05 a J07 1,00 x 0,55", item histórico do v5, aceitável como histórico) |
| OBS-18 | Textos menores | (a) §2: área de projeção "111,46 m²" e "pórtico e caixa do rolo 2,85", contra 111,49 m² e ≈ 2,88 m² em §5.1 e §7; (b) "mesinha a partir de y ~5900" (no modelo, y 6050; a folga ao arco é de 0,21 m); (c) §7 item 2 cita só a J02 (1,55 m) como referência das aberturas, quando o mínimo agora é a P01 (1,50 m) |
| OBS-19 | Pendências do P3 sem mudança | Nome do IFC e 3E de pilares, vigas, portão e faixa permeável (P-A5 a P-A7, L-A23); faixa permeável de 0,70 m (L-A23); portas × NBR 9050 (L-A18, L-A19); Upar, CTpar e Ucob (L-R02-03); parede 100452 de 140 mm a passar para 190 mm e externa (§9) |

## Decisões do cliente: verificação (#96 em diante)

| Decisão | Situação no v9 |
|---|---|
| #96 (parecer v7) | NC-P2v7-01 fechada (acima) |
| #97 (P01 centralizada e duas janelas) | **Superada no v9** por decisão do cliente que ainda não está em `decisoes.md` (OBS-07) |
| #98 (split hi-wall; At > 4,0 m², risco aceito) | Cumprida e documentada (memorial §5.2.1, L-A28; ponto da evaporadora, da condensadora, do dreno e elétrico indicado); OBS-05, OBS-06, OBS-15 |
| #99 (sinalização removida) | Cumprida: sem textos 100502/100503 e sem linha no `quantitativos.csv`; âmbito confirmado pela leitura do Art. 96 |
| #100 (reler o Art. 96) | Atendido no memorial; status a atualizar (OBS-08) |

## Citações incorretas ou revogadas

- CODIGO DE OBRAS TOLEDO, Art. 90 (caput e parágrafo único), Art. 49, Art. 96 (caput, III; posição na Subseção II); Zoneamento Toledo, Art. 71 e Art. 73; NBR 15575-1:2025, item 11.4; NBR 15575-4/Em1-Em2:2021, item 14 (Tabela 16): conferidas, **corretas**.
- **A ajustar (sem NC):** o memorial §2 (coluna "Mínimo legal": "vaga 2,40 x 4,50 livre (Art. 96, II)") e §5.2 (garagem: "permanente (Art. 96, IV)") tratam como exigência dispositivos que o próprio memorial passou a considerar da Subseção II, de edifícios multifamiliares, e por isso dispensou o inciso III. O quadro do Art. 96 do v8 já diz "citados como referência"; §2 e §5.2 têm de usar o mesmo critério, para não aplicar o artigo pela metade.
- Código Civil, Art. 1.301, § 1º: fora do acervo, citado de segunda mão; o memorial registra isso. Não sustenta exigência neste parecer.
- Nenhuma norma revogada citada.

## Lacunas normativas

- Definição de "abertura" no Código de Obras e no Zoneamento de Toledo: não existe no acervo (Anexo I lido). Interpretação conservadora adotada; confirmação com a prefeitura recomendada (L-A26).
- L-P1-03, L-A21 (PMHIS), L-P1-13/L-A23, L-R03-03 (Tabelas 17/18), L-A17, L-A18, L-A19: sem mudança.

## Incoerências modelo × planta × memorial × quantitativo

Amostra conferida: 7 rooms (25,87; 10,93; 9,99; 3,54; 3,21; 37,13; 1,91 m²) = memorial §2 = `quantitativos.csv`; 6 janelas e 10 portas (marca, tipo, largura, altura, peitoril, posição, 3E) = `esquadrias.csv` = tabela do §6 (J07 ausente nos três); P01 e J01 na planta v9 (posição relativa, arco para dentro com dobradiça a leste) = modelo; parede de bloco 190 com 9 un, 47,80 m e 157,78 m² = Σ do modelo; mobiliário (sofá, mesinha, carros) = memorial §3, com a diferença de texto da OBS-18. Divergências: OBS-16 (nível da wall 100522), OBS-17 (§6 "Observações por esquadria"), OBS-18 (textos), OBS-14 (verga só no 3D, sem corte), OBS-15 (condensadora só como anotação).

## Conclusão

**APTO COM RESSALVAS à aprovação P2 pelo cliente.** As duas NC do v7 estão fechadas, com evidência no modelo. Pela proporção de 1/6 sobre o compartimento único, a sala tem 4,811 m² de iluminação contra 4,312 m² exigidos (+11,6%). As empenas leste e a fachada norte estão fechadas até o telhado. Na fachada norte do v9, a J01 fica a 2,50 m da divisa e a P01 a 1,50 m, atendendo ao Art. 90 mesmo na leitura mais restritiva de "abertura". Não há NC nova. Ressalvas, nenhuma impeditiva:
1. Antes da aprovação, o Gerente de projeto registra em `decisoes.md` a decisão do cliente que define o v9 e substitui a #97 (OBS-07), esclarece o alcance da #98 sobre a #93 (OBS-06) e atualiza o status da #100 (OBS-08).
2. Correções de documento e de modelo pelo Arquitetônico até o P3/P5: OBS-16 (nível da wall 100522), OBS-17 e OBS-18 (textos do memorial) e a citação do Art. 96, II e IV como referência.
3. Riscos aceitos pelo cliente, mantidos como observação: At da sala acima de 4,0 m² com split hi-wall (#98), pórtico no recuo e cobertura a 0,19 m da divisa (#93), Art. 41, § 4º (#88), ZEIS/PMHIS (#74).
