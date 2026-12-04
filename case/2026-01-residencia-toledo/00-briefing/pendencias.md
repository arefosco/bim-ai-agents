# Pendências — 2026-01-residencia-toledo

Versão P1 rev. R03 · 2026-11-26 · Autor: Documentação inicial

## Pendências de dados e documentos
| ID | Pendência | Responsável | Impacto |
|---|---|---|---|
| P-01 | Nome e contato do cliente | cliente / Gerente de projeto | briefing |
| P-02 | Áreas desejadas por ambiente (hoje só mínimos legais) | cliente | programa |
| P-03 | Usuários/moradores (número, idades, mobilidade reduzida) | cliente | programa, acessibilidade |
| P-04 | **RESOLVIDA** (`decisoes.md` #23): cliente definiu R1-B; composição de 2 dormitórios, sala, banheiro, cozinha e tanque coerente (NBR 12721:2006, item 4, Tabela 1) | — | — |
| P-05 | Orçamento | cliente | decisões de projeto |
| P-06 | Prazo | cliente | cronograma |
| P-07 | Endereço, matrícula/título, inscrição municipal, nome da rua, esquina ou não | cliente | zona, ônus |
| P-08 | Haverá uso misto (consultório, comércio, home office com público)? | cliente | zona, incêndio |
| P-09 | Levantamento georreferenciado (SIRGAS 2000/UTM, 4 vértices, marco). As cotas do terreno e do meio-fio ficaram **resolvidas por declaração do cliente** (2026-11-25: plano, +200 mm sobre o meio-fio; BEP: terreno −150, meio-fio −350); formalizar a critério do responsável técnico | responsável técnico decide | BEP L-02 (coordenadas) |
| P-13 | Largura da calçada, nível do alinhamento e condição da rede pluvial e da guia da rua | cliente / prefeitura | acesso de veículos e drenagem (L-P1-13, L-P1-15) |
| P-10 | Confirmação documental da ZR1 (consulta prévia / certidão de zoneamento da prefeitura), **recomendada antes do P6**; hoje a zona é declarada pelo cliente | cliente ou Arquitetônico/Gerente de projeto | zona (L-P1-01) |
| P-11 | Infraestrutura da rua (água, esgoto, energia, drenagem, pavimentação, guia/sarjeta) | cliente / concessionárias | projeto |
| P-12 | Servidões, APP, faixas non aedificandi, ônus | cliente (matrícula) | implantação |
| P-14 | R01: modelo e dimensões dos 2 carros do cliente (largura com espelhos, comprimento) e a rotina de uso (quem sai primeiro) | cliente | folga e manobra da garagem (L-R01-05) |
| P-15 | R01: o quarto 2 é para 1 ou 2 pessoas? Há necessidade de armário embutido, mesa de estudo ou home office? (reforça P-03) | cliente | área do quarto 2 (6,00 ou 9,00 m²), `diretrizes-projeto.md` §1 |
| P-16 | R01: o município aplica à ZR1 o Anexo XXIII ou os parâmetros de ZEIS (Parcelamento/PMHIS)? Consulta prévia à prefeitura (reforça P-10) | cliente ou Arquitetônico/Gerente de projeto | TO, CA, TP, recuos (L-R01-07) |

## Lacunas e pedidos para decisoes.md
Para o Gerente de projeto transcrever (não edito `decisoes.md`). Autor sugerido: documentacao-inicial.

| ID | Tipo | Para | Descrição | Norma:ano, item |
|---|---|---|---|---|
| L-P1-01 | LACUNA | gerente-projeto / cliente | Zona ZR1 **declarada pelo cliente** (#23), sem documento; sem endereço e sem mapa legível no acervo. Confirmação documental recomendada antes do P6. ZR1 atende lote mínimo e testada com 250 m² / 10 m. Demais zonas mantidas só como referência. Atende o pedido #4 em parte | zoneamento-Toledo, Art. 22, Art. 93 (Anexos XXII a XXVIII); CODIGO DE OBRAS TOLEDO, Art. 5 e 9, II |
| L-P1-02 | LACUNA | arquitetonico / gerente-projeto | Pé-direito mínimo residencial: não retornou no código de obras de Toledo. Adotado NBR 15575-1:2013, item 16.1.1 (2,50 m; 2,30 m em halls, corredores, sanitários, despensas). Pedir busca adicional ou confirmação | NBR 15575-1:2013, item 16.1.1 |
| L-P1-03 | LACUNA | gerente-projeto | Avanços sobre o recuo frontal e tratamento da garagem coberta no recuo: zoneamento remete ao Código de Obras (Art. 70, § 3º) e o dispositivo não foi localizado no acervo. Garagem tratada como fora do recuo de 3,00 m (hipótese ZR1) | zoneamento-Toledo, Art. 70, § 3º |
| L-P1-04 | LACUNA | arquitetonico | Sala e cozinha conjugadas: o Anexo IV trata os compartimentos separadamente; não há regra de soma de áreas ou de aberturas. Premissa conservadora: respeitar cada mínimo (8,00 + 4,00 m²) e razões de iluminação/ventilação de cada parte. Confirmar com a prefeitura na pré-análise | CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo IV) |
| L-P1-05 | LACUNA | arquitetonico | Banheiro: Art. 87 (2,20 m²) diverge do Anexo IV (2,00 m²); adotar o maior (2,20 m²) até confirmar | CODIGO DE OBRAS TOLEDO, Art. 87; Art. 215 (Anexo IV) |
| L-P1-06 | PEDIDO | gerente-bim | **RESOLVIDA (2026-11-25, Gerente de projeto).** Vale a definição do BEP: origem no vértice NE, +x oeste, +y sul, rotação de 180°; x = 0 é a divisa leste. O cliente informou só "frente ao norte". Atualiza BEP L-01 (frente ao norte informada pelo cliente) | bep.md, seção 4 |
| L-P1-07 | LACUNA | gerente-projeto | NBR 15220 (zona bioclimática, desempenho térmico) fora do acervo; recomendações de insolação são de projeto, não normativas. Já listada em L-12 do BEP | `CLAUDE.md`, lista de normas fora do acervo |
| L-P1-08 | LACUNA | gerente-projeto | Redução de 5% da TP com cisterna: ambígua (5 pontos ou 5% do valor). Resolver com a prefeitura se o projeto usar a redução | zoneamento-Toledo, Art. 68, §§ 2º e 3º |
| L-P1-09 | LACUNA | gerente-projeto | Aplicabilidade da cisterna de 15 m³ à residência unifamiliar (seção sem título retornado; posição sugere edificações comerciais). Confirmar | CODIGO DE OBRAS TOLEDO, Art. 110 |
| L-P1-10 | LACUNA | gerente-projeto | NPA 001 e demais NPT/CSCIP além do Art. 5 não lidas; exigência de licenciamento para edificação unifamiliar excluída não verificada. Incêndio fora do escopo | CBMPR CSCIP 2026, Art. 5, § 1º, I |
| L-P1-11 | LACUNA | gerente-bim | BEP L-02 (coordenadas compartilhadas) segue em aberto: depende do levantamento georreferenciado (P-09), que não existe. Registrado como minha, mas não resolvível sem dado do cliente | bep.md, seção 11, L-02 |
| L-P1-13 | LACUNA | arquitetonico / gerente-projeto | Calçada: queda de 200 mm do alinhamento (−150) ao meio-fio (−350) dá 6,7% em 3,00 m, acima do máximo de 5%; cabe só com largura ≥ 4,00 m ou alinhamento mais baixo. Largura real (hierarquia viária, Lei do Sistema Viário não consultada) e nível do alinhamento desconhecidos | CODIGO DE OBRAS TOLEDO, Art. 41, I e II |
| L-P1-14 | LACUNA | gerente-projeto | Regra do rebaixo de guia para acesso de veículos (largura, autorização) não localizada; Art. 41, V trata só de esquina/travessia de pedestres; Anexo III é desenho. O acesso de veículos fica limitado a 3,00 m em um dos limites da testada, o que impede duas vagas lado a lado pelo acesso (ou exige vagas em fila / vão alargado após o alinhamento) | CODIGO DE OBRAS TOLEDO, Art. 41, § 2º a § 4º; Art. 44 |
| L-P1-15 | LACUNA | arquitetonico / gerente-projeto | Forma de ligar o lote à sarjeta/rede pluvial (Art. 76 veda lançar sobre a calçada) e condição da rede da rua não encontradas; NBR 10844 não consultada | CODIGO DE OBRAS TOLEDO, Art. 75 a 77 |
| L-P1-03b | PEDIDO | gerente-bim | BEP L-03 (cota do terreno e do meio-fio) atendida por declaração do cliente em 2026-11-25: terreno −150, meio-fio −350. Pode ser marcada como resolvida; formalização a critério do responsável técnico | bep.md, seção 11, L-03 |
| L-P1-12 | LACUNA | gerente-projeto | Anexo VI (vagas): texto da linha "Habitação Unifamiliar" desalinhado; proporção 1:1 lida por inferência da tabela. Conferir no PDF original | CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo VI) |

## Lacunas e pedidos para decisoes.md (R01)
Revisão R01 de 2026-11-26. Para o Gerente de projeto transcrever (não edito `decisoes.md`). Autor sugerido: documentacao-inicial. O número entre parênteses é a linha da lacuna em `decisoes.md`.

### Resolvidas
| ID | Lacuna | Como foi resolvida | Norma:ano, item |
|---|---|---|---|
| L-P1-02 (#28) | pé-direito residencial | três buscas adicionais em Toledo sem resultado; adoção da norma técnica, relida: 2,50 m; 2,30 m em halls, corredores, sanitários, despensas | NBR 15575-1:2013, item 16.1.1 |
| L-P1-05 (#31) | banheiro 2,20 x 2,00 m² | **superada por projeto**: o mínimo por mobiliário é ≈ 2,42 m², acima dos dois valores; alvo 3,0 m². A divergência do código segue existindo no texto, mas não limita | CODIGO DE OBRAS TOLEDO, Art. 87; Art. 215 (Anexo IV); NBR 15575-1:2013, Anexo G (Tabela 6, retornada em `item 1`) |
| L-P1-09 (#35) | cisterna de 15 m³ em residência | Art. 80 trata da cisterna de edificação residencial só em ZC, ZCS1, ZCS2 e ZL1/ZL2; ZR1 fora do rol; Art. 110 está na subseção comercial. Conclusão por interpretação, confirmar na pré-análise (P-16) | CODIGO DE OBRAS TOLEDO, Art. 80; Art. 110 |
| L-P1-15 (#41), em parte | pluvial | NBR 10844:1989 entrou no acervo (item 4.2.3 lido). O que falta passa a L-R01-03 e L-R01-06 | NBR 10844:1989, item 4.2.3 |

### Seguem abertas
| ID | Situação | Norma:ano, item |
|---|---|---|
| L-P1-01 (#27) | zona ZR1 declarada; a R01 achou que ZR1 é ZEIS (ver L-R01-07) | zoneamento-Toledo, Art. 22; Art. 37, § 1º |
| L-P1-03 (#29) | avanço de garagem **coberta** sobre o recuo frontal: sem dispositivo; só há o Art. 207-A (uma vaga descoberta em ZEIS, depende da PMHIS) | zoneamento-Toledo, Art. 70, § 3º; CODIGO DE OBRAS TOLEDO, Art. 207-A |
| L-P1-04 (#30) | sala e cozinha conjugadas sem regra de soma; o Anexo G da NBR 15575-1 dimensiona sala estar/jantar e cozinha separados; premissa conservadora mantida | CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo IV) |
| L-P1-07 (#33) | NBR 15220 segue fora do acervo; ver L-R01-01 | CLAUDE.md |
| L-P1-08 (#34) | redução da TP com cisterna: ambiguidade mantida; § 3º lido; o projeto não usa a redução | zoneamento-Toledo, Art. 68, § 2º e § 3º |
| L-P1-10 (#36) | NPA 001:2026 existe no acervo (item 6.3, tabela de modalidades por risco), mas a classificação de risco da residência unifamiliar não foi relida na R01; incêndio fora do escopo (#2) | NPA 001:2026, item 6.3.3 e 6.3.4 |
| L-P1-11 (#37) | levantamento georreferenciado | bep.md, seção 11, L-02 |
| L-P1-12 (#38) | Anexo VI desalinhado; relido, mesma ambiguidade; baixa prioridade | CODIGO DE OBRAS TOLEDO, Art. 215 (Anexo VI) |
| L-P1-13 (#39) | calçada: tem a solução da decisão #43; largura real e nível do alinhamento seguem desconhecidos (P-13); calçada padrão (Anexo III) ilegível | CODIGO DE OBRAS TOLEDO, Art. 41, I e II |
| L-P1-14 (#40) | rebaixo de guia: sem regra nova | CODIGO DE OBRAS TOLEDO, Art. 41, § 2º a § 4º; Art. 44 |

### Novas
| ID | Tipo | Para | Descrição | Norma:ano, item |
|---|---|---|---|---|
| L-R01-01 | LACUNA | gerente-projeto | Zona bioclimática de Toledo e diretrizes da NBR 15220-3 (aberturas, sombreamento, vedações): norma fora do acervo. Zona **não declarada**. Adotados os requisitos que valem em qualquer zona (U de parede ≤ 2,5; CT ≥ 130; cobertura U ≤ 2,3 com α ≤ 0,6). Pedir inclusão da NBR 15220 (partes 2 e 3) em `2.NORMAS`. Substitui L-P1-07 | NBR 15575-4:2013, item 11.2.1 e 11.2.2; NBR 15575-5:2013, item 11.2.1 |
| L-R01-02 | LACUNA | arquitetonico | As dimensões de mobiliário e circulação vêm de anexo **informativo** (Anexo G), que "não estabelece dimensões mínimas de cômodos". As áreas recomendadas de `diretrizes-projeto.md` são derivadas e não normativas; o Arquitetônico as adota como meta e registra a escolha no memorial | NBR 15575-1:2013, Anexo G, NOTA 1 (retornada em `item 1`) |
| L-R01-03 | LACUNA | arquitetonico / gerente-projeto | NBR 10844:1989: os itens de cálculo (intensidade pluviométrica, calhas, condutores) não são recuperáveis por `ler_item` (só 4.2.3). Dimensionamento de calhas e condutores não foi feito. Verificar a extração do PDF | NBR 10844:1989, item 4.2.3 |
| L-R01-04 | LACUNA | gerente-projeto | Lei PMHIS e Lei de Parcelamento do Solo Urbano fora do acervo; condicionam a vaga descoberta no recuo (Art. 207-A) e os parâmetros de ZEIS. Pedir inclusão | CODIGO DE OBRAS TOLEDO, Art. 207-A; zoneamento-Toledo, Art. 37, § 2º |
| L-R01-05 | LACUNA | arquitetonico | Folga de abertura de porta de carro, raio de giro e circulação em garagem residencial: nenhuma fonte no acervo. Premissa de projeto 5,50 x 5,00 m (27,5 m²) a validar com os veículos do cliente (P-14) e curva de varredura da segunda vaga a partir do acesso de 3,00 m | CODIGO DE OBRAS TOLEDO, Art. 96, II (só a vaga mínima) |
| L-R01-06 | LACUNA | arquitetonico | Intensidade pluviométrica e índice pluviométrico histórico de Toledo ausentes do acervo (condutores, calhas, cisterna da TP) | NBR 10844:1989; zoneamento-Toledo, Art. 68, § 3º |
| L-R01-07 | LACUNA | gerente-projeto / cliente | ZR1 é ZEIS pelo zoneamento (Art. 37, § 1º), e os parâmetros de ocupação das ZEIS vêm da legislação de parcelamento e da PMHIS (§ 2º). O Anexo XXIII (TO 70%, CA 1,0, TP 15%, recuos) pode não ser o único aplicável. Confirmar por consulta prévia (P-10, P-16). Risco para P2: TO, TP e recuos | zoneamento-Toledo, Art. 37, § 1º e § 2º; Art. 93 (Anexo XXIII) |
| L-R01-08 | PEDIDO | gerente-projeto | A lista de normas "ainda fora do acervo" em `CLAUDE.md` está desatualizada: NBR 6120:2019 já aparece no acervo. Atualizar a lista | NBR 6120:2019 (só existência confirmada) |

## Lacunas e pedidos para decisoes.md (R02)
Revisão R02 de 2026-11-26 (NBR 15220-1:2024, 15220-2:2022 e 15220-3:2024 entraram no acervo). Para o Gerente de projeto transcrever. Detalhe em `diretrizes-projeto.md` §4.A.

| ID | Tipo | Para | Descrição | Norma:ano, item |
|---|---|---|---|---|
| L-R01-01 | LACUNA (**parcial**) | gerente-projeto | NBR 15220 entrou no acervo; a zona de Toledo segue **não confirmada**. A 15220-3 manda buscar a zona do município no ABNT TR 15220-3-1 (fora do acervo); o Anexo A (Tabelas A.1 a A.3) saiu ilegível por OCR. Critério geográfico verificável (lat. mais ao sul que −24,2°, long. mais a oeste que −50,3°) satisfeito por Toledo para **2R**; sem TBSm e UR de Toledo no acervo. Candidatas **2R** ou **3A**. Pedir inclusão do ABNT TR 15220-3-1 ou a TBSm/UR de Toledo | NBR 15220-3:2024, item 5.1 (NOTA), 5.2.3.1, 5.2.4.1 |
| L-P1-07 | atualizada | gerente-projeto | NBR 15220 partes 1 a 3 agora no acervo; resta o TR 15220-3-1 (ver L-R01-01) | NBR 15220-3:2024, item 5.1 |
| L-R02-01 | PEDIDO | gerente-projeto | Pedir ao acervo (`2.NORMAS`) o ABNT TR 15220-3-1 (zona das 5 507 cidades) e, se possível, a Tabela A.1 a A.3 da 15220-3:2024 em texto legível (re-OCR do Anexo A, p. 18 a 20 da extração). Resolve L-R01-01 | NBR 15220-3:2024, item 5.1 (NOTA), Anexo A |
| L-R02-02 | LACUNA | arquitetonico / gerente-projeto | A NBR 15575:2013 do acervo remete às 8 zonas da 15220-3:2005 (não no acervo); a 15220-3:2024 usa 12 zonas e cancela a de 2005. Sem tabela de correspondência e sem edição mais nova da 15575 no acervo (busca com `incluir_revogadas` e `ler_item` com ano 2021: nada). Aplicado o conservador que vale em qualquer zona (U parede ≤ 2,5; CT ≥ 130; α ≤ 0,6; cobertura U ≤ 2,3). Decidir: aceitar a premissa ou pedir a edição vigente da NBR 15575-1, -4 e -5 | NBR 15575-1:2013, item 11.1; NBR 15575-4:2013, item 11.2.1 e 11.2.2; NBR 15575-5:2013, item 11.2.1; NBR 15220-3:2024, Prefácio (retornado em `item 6`) |
| L-R02-03 | LACUNA | arquitetonico | Dados para calcular U e CT: λ de projeto dos materiais (ISO 10456, normas de produto: fora do acervo), α por tipo de telha e cor, e Eq. NA.1 do Anexo NA (CT). A 15220-2 só fornece método, Rsi, Rse, câmaras de ar e espaço de cobertura. Usar dados do fabricante dos blocos e das telhas e registrar a fonte no memorial. Pedir ISO 10456 | NBR 15220-2:2022, item 6.7.1.1, Tabela B.2 (Anexo B), item 7 e Anexo NA |
| L-R02-04 | LACUNA | arquitetonico | Sem literatura de projeto bioclimático no acervo (só Gurgel, orientação das faces). Sem fonte para dimensionar beiral e brise por latitude, nem carta bioclimática. O beiral de 1,00 m é limite legal, não dimensionamento solar. Pedir livro de bioclimatismo ou usar simulação (NBR 15575-1:2013, item 11.5.2) para dimensionar o brise | Gurgel, *Áreas residenciais*, cap. 10 (apoio); zoneamento-Toledo, Art. 64, § 1º |
| L-R02-05 | PEDIDO | gerente-projeto | `CLAUDE.md`, lista "fora do acervo": retirar a NBR 15220 (partes 1, 2 e 3 já estão) e deixar o TR 15220-3-1, a ISO 10456 e a 15220-3:2005. Complementa L-R01-08 | NBR 15220-1:2024; 15220-2:2022; 15220-3:2024 |

Pendência de dado do cliente (P-17): altitude, nome do bairro e confirmação de que o lote está na sede urbana de Toledo (não em distrito), para a consulta do TR. Responsável: cliente / Gerente de projeto. Impacto: zona, L-R01-01. **R03: superada** pela declaração do responsável (zona 3A); mantida só se a evidência da consulta (L-R03-01) pedir endereço.

## Lacunas e pedidos para decisoes.md (R03)
Revisão R03 de 2026-11-26. Entraram no acervo: NBR 15575-1:2025, 15575-5:2021 e Em1:2025, 15575-4/Em1-Em2:2021, 15575-3/Em1:2021 e TR 15220-3-1:2024. A 15575-1:2013 e a 15575-5:2013 estão revogadas. Zona de Toledo: **3A**, "TR 15220-3-1:2024 (consulta ao serviço ABNT), informado pelo responsável em 2026-11-26". Detalhe em `diretrizes-projeto.md` §4 e §4.A. Para o Gerente de projeto transcrever.

### Resolvidas
| ID | Como foi resolvida | Norma:ano, item |
|---|---|---|
| L-R01-01 / L-R02-01 | zona 3A por declaração do responsável (a lista de cidades do TR 15220-3-1 fica em serviço da ABNT, fora do acervo). Evidência documental da consulta a anexar até o P6 (L-R03-01). O pedido de incluir o TR (L-R02-01) perde o objeto: o TR traz só o escopo | NBR 15220-3:2024, item 5.2.4.1 (retornado em `item 6`); TR 15220-3-1:2024, item 5 |
| L-R02-02 (parte) | edições vigentes no acervo; procedimento simplificado x simulação, intervalo 1 (TBSm < 25 °C) para a 3A, Ucob, CTpar e α aplicados à 3A | NBR 15575-1:2025, item 11.1, 11.3, 11.4.3; NBR 15575-5/Em1:2025, p.7; NBR 15575-4/Em1-Em2:2021, item 14 |
| L-P1-02 (#28), reconfirmada | pé-direito 2,50 m; 2,30 m em vestíbulos, halls, corredores, instalações sanitárias, despensas; 80% do teto com vigas | NBR 15575-1:2025, item 16.1.1 |
| L-R01-02, atualizada | o anexo de mobiliário é o **Anexo F** (2025), informativo, mesma NOTA 1; valores conferem com a R01, sem mudança de áreas | NBR 15575-1:2025, Anexo F, Tabelas F.1 e F.2 (retornado em `item 18.5`) |
| L-R02-05, atualizar | NBR 15575 parte 1, 5 (e 4 em emendas) e TR 15220-3-1 agora no acervo | NBR 15575-1:2025 |

### Parciais e abertas
| ID | Tipo | Para | Descrição | Norma:ano, item |
|---|---|---|---|---|
| L-R02-02 (restante) | LACUNA | gerente-projeto | Parede: a tabela de Upar das emendas de 2021 usa "zonas 3 a 8" sem citar subdivisões (a de cobertura, Em1:2025, cita). 3A lida como zona 3: premissa. A NBR 15575-4:2025, citada pela Em1:2025 da parte 5, não está no acervo. Pedir inclusão | NBR 15575-4/Em1-Em2:2021, item 14; NBR 15575-5/Em1:2025, p.5 |
| L-R02-03 (parcial) | LACUNA | arquitetonico | λ por medição ou comprovação do fabricante e α pelos métodos da Tabela 1 são aceitos; ISO 10456 (estimativa de λ acima de 0,3) e Eq. NA.1 de CT seguem fora | NBR 15575-1:2025, item 11.2 e Tabela 1 |
| L-R03-01 | PEDIDO | gerente-projeto / responsável | Anexar até o P6 a evidência documental da consulta ao serviço ABNT (zona 3A de Toledo): captura, protocolo ou relatório, com data | TR 15220-3-1:2024, item 5 |
| L-R03-02 | PEDIDO | gerente-projeto | Pedir ao acervo a NBR 15575-4:2025 e a 15575-1:2021 (citadas pelas emendas) ou confirmar que a tabela de Upar das emendas de 2021 é a vigente para a 3A | NBR 15575-5/Em1:2025, p.5; NBR 15575-1:2025, item 11.3 |
| L-R03-03 | LACUNA | arquitetonico | Não lidos: Tabelas 17 e 18 de Pt,APP (limite maior por fator solar, valem nas zonas 3 a 8, logo na 3A), cabeçalho de zona da tabela do Pv (extração ilegível), Tabelas 20 e 21 e ábaco da Figura 4 (níveis intermediário e superior). Se Pt > 20% ou At > 4,0 m², ler as tabelas ou simular. Diretriz do P2: Pt ≤ 20% | NBR 15575-4/Em1-Em2:2021, item 14 (11.2.5 a 11.2.7); NBR 15575-1:2025, item 11.4.7.9 |
| L-R03-04 | PEDIDO | gerente-projeto | `CLAUDE.md`, lista "fora do acervo": entraram NBR 15575-1:2025, 15575-5:2021 + Em1:2025 e TR 15220-3-1; segue fora a 15575-4:2025 e a ISO 10456. A NBR 15575-3/Em1:2021 (pisos) entrou, sem uso no escopo térmico | NBR 15575-3/Em1:2021 |
| L-R03-05 | LACUNA | arquitetonico | A NOTA da edição 2013 (aberturas de ventilação passíveis de vedação no frio, zonas 1 a 6) não foi localizada nas emendas; sem citação vigente, fica como boa prática | NBR 15575-4/Em1-Em2:2021, item 14 |

Mudanças que afetam o P2: **(a)** novo teto de vidro Pt ≤ 20% do piso (At ≤ 4,0 m² se Ap > 20 m²) no simplificado; **(b)** sem critério de 50% de sombreamento: beiral e brise vão para a simulação; **(c)** Tomín passa a valer (zona 3A); **(d)** áreas e mobiliário do §1 sem mudança.

## Estado do critério de P1
- Programa de necessidades: completo no que o cliente informou; áreas desejadas pendentes (P-02); padrão R1-B definido (P-04 resolvida).
- Parâmetros urbanísticos: todos preenchidos com citação para a ZR1, **zona declarada pelo cliente**; confirmação documental recomendada antes do P6 (L-P1-01, P-10). R01: ZR1 também é ZEIS (L-R01-07); confirmar antes de fechar o P2.
- R03: zona bioclimática 3A (declaração do responsável; evidência até o P6, L-R03-01); requisitos térmicos pelas edições vigentes da NBR 15575; áreas e mobiliário inalterados.
- R01: programa dimensionado por mobiliário e circulação em `diretrizes-projeto.md`; áreas desejadas (P-02), moradores do quarto 2 (P-15) e carros (P-14) pendentes.
