# Parecer de revisão P2-v7 (reconferência prévia) — 2026-01-residencia-toledo — 2026-11-30

Revisor independente. Objeto: reconferência do estudo preliminar arquitetônico P2 v7, que responde ao `parecer-P2-v6.md`, **antes** da aprovação do cliente (portão P2 ★). Só leitura; nada foi escrito fora de `revisao/`.

## Escopo

| Fonte | Arquivos | Commit |
|---|---|---|
| Arquitetônico (branch `arquitetonico`) | `arq/memorial-descritivo.md` (P2-v7, seção "Atendimento ao parecer P2 v6", §2, §5, §6, §9, §10), `arq/esquadrias.csv`, `arq/quantitativos.csv`, `arq/plantas/planta-terreo-v7.png`, `implantacao-niveis-v7.png`, `corte-aa-v7.png`, `corte-bb-v7.png`, `corte-cc-v7.png`, `3d-v7.png`, `arq/modelo/arq.bimc` (aberto só para leitura: `inspect_model`; `query_elements` de windows, doors, rooms, roofs, walls (Térreo), structuralcolumn, beam e roomseparator; `schedule` de floors e windows; `render` 3D de leste e oeste), `decisoes.md` (#89 a #95) | 781e318 |
| Parecer anterior | `revisao/parecer-P2-v6.md` | — |
| Checklist | `memoria/checklist-revisor.md` | — |

Itens normativos lidos com `ler_item` nesta revisão: CODIGO DE OBRAS TOLEDO, Art. 41, Art. 48, Art. 52, Art. 90, Art. 96 e Art. 215 (Anexos I e IV); NBR 15575-1:2025, itens 3.11 e 16.1.1; NBR 15575-4/Em1-Em2:2021, item 14 (Tabela 16). Buscas sem resultado aplicável: Código de Obras de Toledo, regra de iluminação para compartimento que reúne sala e cozinha; pé-direito mínimo de habitação no Código de Obras (só o Art. 139, salas de aula).

## Contagem

| Severidade | Qtd. |
|---|---|
| IMPEDITIVA | 1 (nova) |
| NÃO IMPEDITIVA | 1 (nova) |
| OBSERVAÇÃO | 15 (inclui os riscos aceitos) |

## Status das NC do parecer v6

| NC v6 | Status | Evidência no modelo (não só no memorial) |
|---|---|---|
| NC-P2v6-01 (J02 a 0,865 m da divisa, impeditiva) | **fechada** | window 100441 (J02), `at` x 2175, largura 1250: vão **x 1550 a 2800**; divisa leste em x = 0 (planta v7: cota 10000 com face externa da parede leste na divisa). Ponto mais próximo a **1,55 m** ≥ 1,50 m (CODIGO DE OBRAS TOLEDO, Art. 90, caput e parágrafo único). Quarto 2: ilum. 1,875 m² ≥ 9,99/6 = 1,665; vent. 0,9375 ≥ 0,8325 (Anexo IV) |
| NC-P2v6-02 (sala no critério Pt em vez de At) | **fechada quanto ao At** | Tipos no modelo: J01 `Janela - Correr 1500x1850` (2,775 m²), J05 e J06 `Maxim-ar 1000x600 clerestorio` (0,60 m² cada), P01 `Porta - Madeira 900x2100` (sem vidro); J07 não existe mais (6 janelas). At pelo vão = **3,975 m² ≤ 4,0 m²** (NBR 15575-4/Em1-Em2:2021, item 14, Tabela 16). Ver a conta refeita e a nova NC-P2v7-01 (iluminação) |
| NC-P2v6-03 (pórtico no recuo; texto errado) | **fechada como risco aceito** | Texto do §5.1 corrigido; modelo: pilares 100309/100310 (y 0 a 400), viga 100311 e caixa do rolo 100312 (eixo y 445, 300 mm: y 295 a 595) dentro do recuo de 3,00 m. Decisão #93 registra o risco aceito pelo cliente → OBS-01 |
| NC-P2v6-04 (forro/pé-direito da sala) | **fechada** | Roof 100232 (base 2730, água N 22,8°, água S 30°, cumeeira 4552 em y ≈ 8284). O corte AA (y 7500) mostra a face inferior em ≈ 4,2 m e a face superior ≈ 0,16 m acima: a cota do telhado é a da face inferior. Pé-direito refeito abaixo (mínimo 2,73 m); clerestório abaixo do forro. Wall 100452 com topo preso ao roof 100232 (altura 4512) |
| NC-P2v6-05 (3E das janelas de correr) | **fechada** | `schedule` windows: J01, J02, J03 = 3E 20 04 02 02 00 00; J04 a J06 = 3E 20 04 02 08 00 00 (NBR 15965-5:2022, item 6.2.6, lido no v6). CSVs iguais |
| NC-P2v6-06 (faixa permeável da calçada) | **fechada** | Floors 100489 (23,0), 100490 (2,10), 100491 (0,84), 100492 (0,95) e 100493 (3,12, tipo `Calçada - Faixa permeável 100mm`); soma 30,01 m². Faixa contínua de 0,70 m interrompida só pela faixa de pedestre de 1,20 m e pela de veículos de 3,00 m = 30% da testada de 10,00 m (CODIGO DE OBRAS TOLEDO, Art. 41, III, a e b). Implantação v7 e quantitativos coerentes |
| NC-P2v6-07 (sinalização de veículos) | **fechada no nível do P2** | Implantação v7 indica placa e sinal luminoso nos pilares do pórtico, face para a rua (CODIGO DE OBRAS TOLEDO, Art. 96, III). Só anotação, sem elemento no modelo: ver OBS-11 |

Observações do v6: OBS-04 (garagem 6,75 m), OBS-05 (banheiro no quadro de áreas) e OBS-06 (textos) **fechadas** no memorial; OBS-07 e OBS-08 **fechadas** com corte e conta refeita (ver abaixo); OBS-09, OBS-10, OBS-12 e OBS-14 seguem como pendências do P3 (OBS-12 a OBS-15 deste parecer); OBS-11 e OBS-13 seguem como premissas (OBS-09 e OBS-10 deste parecer); OBS-01 a OBS-03 continuam como riscos aceitos.

## Contas críticas refeitas a partir do modelo

| Conta | Dados do modelo | Resultado do revisor | Memorial |
|---|---|---|---|
| At da sala (Tabela 16) | J01 1500 x 1850; J05 e J06 1000 x 600; P01 sem vidro; room 100272 = 25,87 m² (> 20 m²) | 2,775 + 0,600 + 0,600 = **3,975 m² ≤ 4,0 m²**, folga 0,025 m² (0,6%). A premissa "área transparente = vão" **se sustenta**: a NBR 15575-1:2025, item 3.11, define At,APP como a "soma das áreas de superfície dos elementos transparentes"; o vidro fica dentro do vão (quadro de 50 mm nas famílias), então o vão é limite superior do At e a conta fica a favor da segurança | confere |
| Iluminação da sala (Anexo IV) | idem; abertura = vão | **Com a divisão estar 1/6 + cozinha 1/8** (17,27/6 + 8,6/8): 3,953 m² exigidos contra 3,975, folga 0,022 m² (+0,5%), a conta confere. **Pelo texto do Código** (sala/cozinha é um só compartimento): 25,87/6 = **4,312 m² exigidos contra 3,975: faltam 0,337 m² (−7,8%)**. A premissa "abertura = vão" **se sustenta** (Anexo IV, nota I: "relação entre a área da abertura e a área do piso"); a **divisão não se sustenta** → NC-P2v7-01. Para a divisão fechar, a "cozinha" precisaria ter ≥ 8,08 m²; os 8,6 m² não estão delimitados no modelo (room 100272 único, sem separador; o único roomseparator, 100271, fica na garagem) | diverge |
| Ventilação da sala | J01 50% do vão; J05, J06 90% | 1,3875 + 1,08 = **2,4675 m² ≥ 25,87/12 = 2,156 m²** (+14%), com a sala inteira a 1/12 | confere |
| J02 × divisa (Art. 90) | J02 x 1550 a 2800; divisa x = 0 | **1,55 m ≥ 1,50 m** (folga 50 mm) | confere |
| Peitoril do clerestório × telhado da garagem | Roof 100231: base 2400 em y 2200, 4,6° (tg = 0,0805), telha 150 mm; J05 y 7000 a 8000 e J06 y 8200 a 9200, peitoril 3300 | Topo da telha: y 8000 (jamba S da J05) = 2867 + 150 = 3017 → **folga 0,28 m**; y 9200 (jamba S da J06) = 2963 + 150 = 3114 → **folga 0,19 m**. Peitoril acima do telhado em todo o vão | confere nos mínimos; o texto "0,29 m em y 7500" está deslocado (em y 7500 a folga é 0,32 m; os 0,28/0,29 m são da jamba sul da J05): OBS-05 |
| Clerestório × forro inclinado | Roof 100232 (face inferior) | Forro nas jambas: J05 4,01 m (y 7000) e 4,43 m (y 8000); J06 4,52 m (y 8200) e 4,02 m (y 9200). Topo das janelas 3,90 m: **abaixo do forro em ≥ 0,11 m**; o clerestório abre para o volume da sala | confere ("4,01 a 4,22 nas jambas" é impreciso: OBS-05) |
| Pé-direito da sala (NBR 15575-1:2025, item 16.1.1) | Roof 100232; sala de y 4940 a 11440 (face interna) | y 11440: **2,73 m** (mínimo); y 4940: 2730 + 990 x 0,4204 = **3,15 m**; cumeeira 4,55 m. **100% da superfície ≥ 2,50 m**: atende sem usar a regra dos 80%/2,30 m | confere; margem de 0,23 m sobre a face inferior de uma cobertura genérica de 150 mm: OBS-06 |
| Pé-direito da garagem (16.1.1) | Roof 100231; piso −140 | y 3000: 2400 + 800 x 0,0805 = 2464 → **2,60 m**; beiral (y 2200, rampa −176): 2,58 m | confere |

## Não conformidades (novas no v7)

| ID | Gravidade | Documento/local | Exigência (norma:ano, item) | Encontrado | Responsável | Status |
|---|---|---|---|---|---|---|
| NC-P2v7-01 | **IMPEDITIVA** | Memorial §5.2 (linha 01 Sala/Cozinha), §7 item 7, §10 L-A10 e L-A24; modelo room 100272 | CODIGO DE OBRAS TOLEDO, Art. 215, Anexo IV: "Sala de Estar ... Iluminação Mínima 1/6"; nota I: "As linhas 'iluminação mínima' e 'ventilação mínima' referem-se à relação entre a área da abertura e a área do piso"; Anexo I: "Compartimento: cada uma das divisões de uma edificação"; Art. 49: "todos os compartimentos devem ter aberturas para o exterior", e o parágrafo único remete ao Anexo IV; Art. 48, I: sala de estar e cozinha são de permanência prolongada | A sala/cozinha é **um só compartimento** (uma divisão, um room de 25,87 m², sem parede nem separador). O Anexo IV dá a proporção por compartimento e não traz regra para dividir um compartimento em sub-áreas com proporções diferentes; a única integração que o Código reconhece está nas definições de quitinete e loft/estúdio do Anexo I, sem regra de iluminação. A divisão "estar 17,27 m² a 1/6 + cozinha 8,6 m² a 1/8" é premissa do autor (L-A10), **sem apoio no texto lido**, e a área de 8,6 m² não existe no modelo. Pela proporção da sala, **exigido 4,312 m², disponível 3,975 m²: faltam 0,337 m² (−7,8%)**. O mínimo legal de iluminação não é demonstrado. A correção esbarra na decisão do cliente #93 (At ≤ 4,0 m² sem simulação), porque iluminação ≥ 4,312 m² de abertura e At ≤ 4,0 m² de vidro só convivem dentro de limites estreitos: é decisão de projeto e do cliente antes do P2 | Arquitetônico; Gerente de projeto (levar ao cliente) | aberta |
| NC-P2v7-02 | NÃO IMPEDITIVA | Modelo: wall 100236 (parede leste da casa, na divisa, x 95, y 4845 a 15495) com altura fixa de 3000 e **sem topo preso** aos roofs 100232 (sala, cumeeira 4552) e 100233 (quartos, cumeeira 3473); wall 100235 (fachada norte da sala) com topo em 3000 sob um telhado a ≈ 3,11 m em y 4845; corte AA v7 (lado leste da sala); render 3D do revisor visto de leste | CODIGO DE OBRAS TOLEDO, Art. 90, parágrafo único: "Não serão permitidas, em qualquer caso, aberturas distando menos de 1,50m ... da divisa". Memorial §5.1: "paredes cegas na divisa"; §2 e §9: "empena E-O" | No modelo (e no IFC dele exportado) os **triângulos das empenas leste da sala (3,00 a 4,55 m) e dos quartos ficam abertos, na divisa**: o volume da sala, que o memorial usa para o pé-direito e para o clerestório, não está fechado a leste, e o modelo mostra uma abertura a 0 m da divisa. Há também uma fresta de ≈ 0,1 m entre o topo da parede norte da sala e o telhado. O memorial descreve empena cega; o modelo não. Incoerência modelo × memorial que também afeta o volume (97 m³) e as áreas de parede do `quantitativos.csv` | Arquitetônico | aberta |

## Observações (não são NC)

| ID | Tema | Registro |
|---|---|---|
| OBS-01 | **Risco aceito (#93)**: pórtico e caixa do rolo no recuo frontal | Ocupam y 0 a 595 (modelo); Zoneamento Toledo, Art. 69, I (lido no v6); L-P1-03 aberta; reavaliação pelo responsável técnico antes de qualquer protocolo (pós-P6) |
| OBS-02 | **Risco aceito (#93)**: pórtico e cobertura externa a 0,19 m da divisa oeste | Pilar 100310 (x 9810 a 10000), pilares 100313/100314 (x 9735, 150 mm) e beiral do roof 100234 em x 9810. Agora registrado em `decisoes.md` #93, como pedido no OBS-03 do v6 |
| OBS-03 | **Risco aceito (#88)**: Art. 41, § 4º | O texto relido ("um acesso de veículos com, no máximo, 3,00m de comprimento") continua sem distinguir rebaixo e vão do portão de 5,50 m; o rebaixo e a faixa transversal de veículos da calçada têm 3,00 m (floor 100490) |
| OBS-04 | **Risco aceito (#74) / LACUNA L-A21**: ZEIS e PMHIS | O memorial §5.4 mostra que a ZR1 é ZEIS (Zoneamento Toledo, Art. 37, § 1º, segundo o autor) e que os parâmetros próprios estão na PMHIS, fora do acervo. Segue a ZR1; se houver financiamento do SNHIS, reconferir |
| OBS-05 | Textos de folga e de forro | Memorial e corte AA: "folga 0,29 m (y 7500)" (em y 7500 é 0,32 m; 0,28 m é a da jamba sul da J05, em y 8000); "forro 4,01 a 4,22 m nas jambas" (são 4,01/4,43 m na J05 e 4,52/4,02 m na J06). Os mínimos (0,19 m e 4,01 m) estão certos |
| OBS-06 | Pé-direito real da sala | O 2,73 m é medido na face inferior de uma cobertura genérica de 150 mm (LOD 200). Estrutura do telhado, forro e isolamento no P3 reduzem o pé-direito junto à parede sul; a margem é de 0,23 m sobre o mínimo de 2,50 m (NBR 15575-1:2025, item 16.1.1). L-A25 do autor |
| OBS-07 | Rufo do clerestório | Folga mínima de 0,19 m entre o topo da telha da garagem e o peitoril da J06; sem exigência normativa no acervo; detalhar rufo e contra-rufo no P3 (L-A25) |
| OBS-08 | TO do pórtico | Projeção declarada de 2,85 m²; a união das projeções no modelo (caixa do rolo de x 4215 a 9905 sobre os pilares) dá ≈ 2,88 m². Sem efeito na TO (44,6%) |
| OBS-09 | Margens das janelas | Iluminação e ventilação dos quartos com +12,6% a +15% (vão de correr a 50%); J02 a 50 mm do limite do Art. 90; P01 com a jamba exatamente a 1,50 m. Qualquer ajuste de marco, veneziana ou persiana no P3 obriga a refazer as contas |
| OBS-10 | Premissas de abertura efetiva | Maxim-ar 90%, correr 50%, P08 com veneziana a 50% (L-A10): premissas, não valores de fabricante |
| OBS-11 | Sinalização sem elemento de modelo | `quantitativos.csv`, última linha (sinalização, 2 un) tem origem "implantação (anotação; sem elemento no modelo)", fora da regra do checklist de quantitativo extraído do modelo; há também uma linha em branco antes dela. Aceitável no P2 se a sinalização for modelada no P3 |
| OBS-12 | Nome do IFC e 3E pendentes | `modelo/arq.ifc` contra o BEP R01 §5; pilares e vigas sem 3E; 3E do portão de enrolar e da faixa permeável a confirmar (P-A5, P-A6, P-A7 / L-A23) |
| OBS-13 | Faixa permeável de 0,70 m | A largura é premissa (Anexo III ilegível, L-P1-13 / L-A23); o Art. 41, III não fixa largura. Confirmar com a prefeitura |
| OBS-14 | Portas e NBR 9050 | L-A18 e L-A19 sem mudança (0,80 m por referência; ≈ 0,76 m de vão livre nas portas de giro abertas) |
| OBS-15 | Térmico | Upar, CTpar e Ucob não calculados (L-R02-03); com At ≤ 4,0 m² a sala deixa de levar a UH à simulação pela Tabela 16, mas o NBR 15575-1:2025, item 11.1 a) continua dependendo dos demais critérios do procedimento simplificado |

## Decisões do cliente: verificação (#89 em diante)

| Decisão | Situação no v7 |
|---|---|
| #89 (sala 6,50 m; garagem 5,50 x 6,75; portas de correr aparentes; 0,80 x 2,10; P07 0,80) | cumprida no modelo (room 100272 de 3,98 x 6,50; room 100277 = 37,13 m²; P03, P04, P09 `Porta Correr Aparente`; P07 800) |
| #90 (J01 a J03 de correr; P04 deslocada) | cumprida (família `Sliding Window`; P04 em x 3530, vão 3130 a 3930) |
| #92 (levar ao modelo os ajustes e a NC-02) | cumprida para J02, J01, J05/J06, J07, P01, calçada, 3E; ver NC-P2v7-02 (empenas) |
| #93 (At ≤ 4,0 m² sem simulação; pórtico no recuo e cobertura a 0,19 m como risco aceito) | At = 3,975 m² cumprido; **é a decisão que entra em conflito com a iluminação mínima pelo texto do Código** (NC-P2v7-01); riscos em OBS-01 e OBS-02 |
| #94, #95 | sem efeito sobre o P2 |

## Citações incorretas ou revogadas

- Memorial §5.2 e §2: o Anexo IV (CODIGO DE OBRAS TOLEDO, Art. 215) é citado para aplicar 1/6 ao estar e 1/8 à cozinha dentro do mesmo compartimento; o texto lido não traz essa divisão (NC-P2v7-01). A citação da nota I ("área de abertura") está correta.
- Memorial §5.2: NBR 15575-4/Em1-Em2:2021, item 14 (11.2.7, Tabela 16) com At,APP ≤ 4,0 m² para Ap > 20 m²: **correta**.
- Memorial §2 e §5.2: NBR 15575-1:2025, item 16.1.1 (2,50 m; 80% e 2,30 m em teto inclinado): **correta** e aplicada.
- CODIGO DE OBRAS TOLEDO, Art. 41, III, a e b, Art. 90 e Art. 96, III: citações conferidas, **corretas**.
- Nenhuma norma revogada citada (NBR 15575-1:2025, 15575-4/Em1-Em2:2021, 15965-5:2022 vigentes no acervo).

## Lacunas normativas

- Iluminação de compartimento que reúne sala e cozinha: o Código de Obras de Toledo (Art. 48, 49, 215 e Anexos I e IV, lidos) não traz regra; na falta dela, vale a proporção do compartimento (sala, 1/6). Se o autor quiser outra leitura, precisa de fonte (interpretação da prefeitura) registrada em `decisoes.md`.
- L-P1-03 (avanço sobre o recuo frontal), L-A21 (PMHIS), L-P1-13/L-A23 (Anexo III ilegível), L-R03-03 (Tabelas 17/18), L-A17, L-A18, L-A19: sem mudança.

## Incoerências modelo × planta × memorial × quantitativo

Amostra conferida: 7 rooms (25,87; 10,93; 9,99; 3,54; 3,21; 37,13; 1,91 m²) = memorial = quantitativos; 6 janelas e 10 portas (marca, tipo, largura, altura, peitoril, 3E) = `esquadrias.csv` = memorial §6 (J07 ausente nos três; P01 de madeira nos três); 11 pisos do `schedule` = quantitativos (calçada 23,0 + 2,10 + 0,84 + 0,95 + 3,12); pilares, viga e caixa do rolo = memorial §4.4; posição da J02 na planta v7 = modelo. Divergências: NC-P2v7-02 (empenas leste abertas no modelo contra "empena cega" no memorial), OBS-05 (textos de folga e de forro), OBS-08 (projeção do pórtico), OBS-11 (sinalização só como anotação).

## Conclusão

**Reprovado nesta reconferência prévia: NÃO APTO à aprovação P2 pelo cliente.** Todas as NC do v6 estão fechadas ou viraram risco aceito, com evidência no modelo, e as contas de At, J02, clerestório e pé-direito conferem. Mas a NC-P2v7-01 é impeditiva: pelo texto do CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo IV), a sala/cozinha precisa de 4,312 m² de iluminação e tem 3,975 m². A divisão em estar a 1/6 e cozinha a 1/8 não tem apoio no texto lido. Como a correção conflita com a decisão #93 (At ≤ 4,0 m² sem simulação), o cliente tem de decidir antes de aprovar o P2. Depois de fechada a NC-P2v7-01, o P2 v7 fica **apto, com ressalvas**: a NC-P2v7-02 (empenas no modelo) não impede o estudo preliminar, mas precisa estar corrigida ou com plano aceito pelo Gerente de projeto até o P5. Os riscos aceitos seguem como observação (OBS-01 a OBS-04).
