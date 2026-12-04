# Terreno — 2026-01-residencia-toledo

Versão P1 (rev. 2) · 2026-11-25 · Autor: Documentação inicial

## Dados fornecidos
| Item | Valor | Fonte |
|---|---|---|
| Município / UF | Toledo-PR | `decisoes.md` #3, 2026-11-25 |
| Endereço, inscrição, matrícula | **não fornecidos** | pendência P-07 |
| Dimensões | 10 m (frente) x 25 m (profundidade) | `decisoes.md` #3 |
| Área | 250 m² (10 x 25; confere) | `decisoes.md` #3 |
| Posição na quadra | meio de quadra, uma frente | `decisoes.md` #3 |
| Topografia | plano, sem desnível | cliente, 2026-11-25 (declaração, **não é levantamento formal**) |
| Nível do terreno em relação à rua | terreno **200 mm acima do meio-fio** | cliente, 2026-11-25 (declaração) |
| Orientação | frente (y = 0 no BEP) voltada para o **norte verdadeiro**; fundo (quintal, y = 25000) a **sul** | cliente, 2026-11-25 |

### Orientação dos eixos (BEP, confirmada pelo Gerente de projeto)
A definição do `bep.md` (seção 4) vale: origem no vértice frontal-esquerdo visto da rua. Com a rua ao norte, esse vértice é o **NE**. Eixo +x aponta para **oeste**, +y para **sul**: rotação pura de 180° do norte, sem espelhamento (`location angle 180` do BEP). Logo:
- x = 0 é a divisa **leste**; x = 10000 é a divisa **oeste**.
- y = 0 é a testada (norte); y = 25000 é o fundo (sul).
O cliente informou só "frente para o norte"; a atribuição de leste/oeste às divisas decorre do BEP, não de declaração do cliente. A versão anterior deste arquivo trazia uma opção alternativa (x = 0 a oeste) por erro de repasse; foi retirada.

### Cotas no sistema do BEP (Térreo = 0)
| Referência | Cota (mm) | Origem |
|---|---|---|
| Piso acabado do Térreo | 0 | BEP, seção 4 |
| Terreno natural (plano) | −150 | BEP, seção 4; coerente com a declaração do cliente |
| Meio-fio da rua | −350 | −150 − 200 mm (declaração do cliente) |

Conferência: terreno (−150) menos meio-fio (−350) = 200 mm, igual ao declarado. O piso acabado fica 350 mm acima do meio-fio e 150 mm acima do terreno. Esta é a base de cotas para o Arquitetônico; a decisão de piso +150 mm (BEP L-09) continua do Gerente BIM / Arquitetônico. O levantamento formal fica a critério do responsável técnico.

## Acesso de veículos à garagem (rebaixo de guia / rampa)
Regras do código de obras de Toledo (lidas por `ler_item`), aplicadas aos dados do cliente:

| Tema | Regra | Citação | Efeito no projeto |
|---|---|---|---|
| Acesso de veículos, lote com testada ≤ 10 m | no máximo **3,00 m** de comprimento por unidade; a soma dos acessos ≤ 30% da testada (3,00 m para testada de 10 m); a rampa de acesso fica **em um dos limites da testada** | CODIGO DE OBRAS TOLEDO, Art. 41, § 2º, § 3º e § 4º; Art. 41, III, b | O cruzamento da calçada é único, de até 3,00 m, junto a uma divisa. Duas vagas lado a lado (4,80 m) não cabem por um acesso de 3,00 m na testada: ou o vão se alarga depois da calçada/recuo, ou as vagas ficam em fila (2,40 x 9,00 m). Vaga enclausurada de uma mesma unidade é admitida (Art. 96, § 1º) |
| Calçada | contínua, de piso plano, sem degraus nem descontinuidade; **proibido** construir degraus, rampas ou variações bruscas sobre o passeio para acesso a estacionamento no lote | CODIGO DE OBRAS TOLEDO, Art. 40, § 1º; Art. 44 | Toda a acomodação de nível (rampa) deve ficar **dentro do lote**, depois do alinhamento; o rebaixo fica no meio-fio |
| Faixa de acesso de veículos na calçada | faixa transversal pavimentada, até 30% da testada, ou até 3,00 m em testada de 8 m; interrompe a faixa de permeabilização | CODIGO DE OBRAS TOLEDO, Art. 41, III, b e c | idem |
| Portão | basculante não pode abrir sobre a calçada | CODIGO DE OBRAS TOLEDO, Art. 44, § 2º | prever portão de correr ou basculante recuado; o recuo frontal de 3,00 m (hipótese ZR1) comporta |
| Vagas | 2,40 x 4,50 m livres; sinalização visual de entrada/saída junto ao logradouro; ventilação permanente | CODIGO DE OBRAS TOLEDO, Art. 96, II a IV | — |
| Rampa de garagem | 23% máximo e início a 4,50 m do alinhamento valem para vagas em **subsolo e pavimentos superiores**; trecho entre alinhamento e rampa com no máximo 5% | CODIGO DE OBRAS TOLEDO, Art. 96, VI, VII e § 3º | Garagem é térrea: o dispositivo não se aplica literalmente; uso o limite de 5% do § 3º só como referência |

**Cálculo com as cotas do cliente (premissas: garagem no piso 0; calçada ao nível do terreno no alinhamento, −150):**
- Subida do alinhamento até o piso da garagem: 150 mm. Com a porta da garagem a 3,00 m do alinhamento (recuo frontal de 3,00 m, hipótese ZR1), a inclinação é 150 / 3000 = **5,0%**, no limite da referência do § 3º. Se o piso da garagem for rebaixado em relação a 0, a inclinação cai (decisão do Arquitetônico, BEP L-09).
- Meio-fio (−350) ao piso da garagem (0): 350 mm de diferença; com calçada de largura W ≥ 3,00 m mais 3,00 m de recuo, a inclinação média é de no máximo 350 / 6000 = 5,8%.
- **Calçada:** o Art. 41, I exige inclinação de 2% a 5% do alinhamento ao meio-fio, e o Art. 41, II exige largura mínima de 3 m (conforme a hierarquia da via, Lei do Sistema Viário, que não consultei). Uma queda de 200 mm do alinhamento (−150) ao meio-fio (−350) dá 6,7% em 3,00 m, **acima do máximo de 5%**; só cabe com largura ≥ 4,00 m (200 / 0,05) ou com o alinhamento mais baixo que o terreno (≤ −200 mm para W = 3,00 m). A queda de 200 mm também exige ≥ 2% (largura ≤ 10 m). Largura real da calçada e nível no alinhamento: a levantar (L-P1-13).
- Rebaixo de guia para veículos (largura, autorização, custo): o Art. 41, V trata só de rebaixos em esquina e travessia de pedestres. Não encontrei no acervo a regra do rebaixo para acesso de veículos; o Anexo III (Calçada Padrão) é desenho, não legível (L-P1-14).
- Esquina: não se aplica, lote de meio de quadra (Art. 96, V; Art. 41, § 1º não se aplicam).

## Drenagem do lote
| Tema | Regra | Citação |
|---|---|---|
| Lançamento | vedado lançar águas pluviais sobre terreno vizinho ou sobre a calçada pública | CODIGO DE OBRAS TOLEDO, Art. 76 |
| Rede de esgoto | proibida a ligação de condutores de águas pluviais à rede de esgotos | CODIGO DE OBRAS TOLEDO, Art. 77 |
| Funcionalidade | instalações de drenagem devem garantir funcionamento aceitável, analisado e vistoriado para o Termo de Conclusão de Obra | CODIGO DE OBRAS TOLEDO, Art. 75 |
| Terra e detritos | usar artifícios para conter escoamento de terra e detritos na via pública (vias com meio-fio e pavimentação) | CODIGO DE OBRAS TOLEDO, Art. 45 |
| Calçada | inclina para o meio-fio, 2% a 5%, para escoar a água | CODIGO DE OBRAS TOLEDO, Art. 41, I |
| Permeabilidade / cisterna | TP da zona; cisterna pode reduzir a TP em 5% (ambiguidade L-P1-08); cisterna de 15 m³ do Art. 110 de aplicabilidade a confirmar (L-P1-09) | zoneamento-Toledo, Art. 68, §§ 2º e 3º; CODIGO DE OBRAS TOLEDO, Art. 110 |

Leitura com os dados do cliente: a rua fica 200 mm abaixo do terreno, o que favorece o escoamento por gravidade para a via; mas o Art. 76 impede lançar a água sobre a calçada. O acervo não traz a forma de ligar o lote à sarjeta/rede pluvial (tubo sob o passeio até a sarjeta ou boca de lobo), nem a condição da rede pluvial da rua (L-P1-15). Terreno plano significa que as declividades internas (pisos externos, quintal de 22 m de profundidade, garagem) têm de ser criadas no projeto; a queda disponível até a rua (200 mm até o meio-fio) é pequena. Cálculo de calhas e condutores (NBR 10844) não foi consultado. Considerações: manter a garagem e o piso de entrada acima do terreno (+150 mm), dirigir a água do quintal para as faixas permeáveis e para eventual cisterna, e evitar que o recuo frontal conduza água ao rebaixo de guia.

## Pendente (não fornecido, nada inferido)
| Item | Situação | Responsável |
|---|---|---|
| Norte verdadeiro (BEP L-01) | frente ao norte informada pelo cliente; eixos definidos pelo BEP (rotação 180°); ângulo exato em relação ao norte não medido | cliente / topógrafo, se o responsável técnico exigir |
| Coordenadas compartilhadas SIRGAS 2000/UTM e ponto de levantamento (BEP L-02, minha) | **não há dado**; continua o sistema local do BEP. Só um levantamento georreferenciado resolve | responsável técnico decide se contrata |
| Cota do terreno e do meio-fio (BEP L-03) | **resolvida por declaração do cliente** (2026-11-25): terreno plano, +200 mm sobre o meio-fio, meio-fio em −350 no BEP. Sem levantamento formal; formalização a critério do responsável técnico | — |
| Largura real da calçada e nível no alinhamento | não informados; condicionam o Art. 41, I e II (L-P1-13) | cliente / prefeitura |
| Matrícula, ônus, servidões, faixas non aedificandi, APP | não verificados | cliente |
| Infraestrutura (água, esgoto, energia, rede pluvial, pavimentação, guia/sarjeta) | não informada | cliente / concessionárias |
| Sondagem (SPT) | não há; Estrutural fora do escopo | — |
| Zoneamento do lote | desconhecido; ver `legislacao.md` | consulta prévia na prefeitura |
| Nome da rua | não informado | cliente |

## Insolação e orientação: recomendações para o Arquitetônico
**R01 (2026-11-26):** as diretrizes bioclimáticas, de setorização e de garagem estão agora em `diretrizes-projeto.md` §4 a §6, com citações de NBR 15575 e literatura de apoio (Gurgel). A seção abaixo fica como registro da versão anterior.

Premissa: frente ao norte, fundo ao sul, divisa leste em x = 0 e divisa oeste em x = 10000 (BEP). No hemisfério sul a fachada norte recebe mais sol ao longo do ano. **As recomendações são raciocínio de projeto, não exigência normativa**; a verificação por estudo de insolação cabe ao Arquitetônico. Zona bioclimática e NBR 15220 não puderam ser consultadas (norma fora do acervo, `CLAUDE.md`; L-P1-07, agora L-R01-01).

**Drenagem (R01):** a NBR 10844:1989 entrou no acervo, mas só o item 4.2.3 foi recuperado (a instalação pluvial só recolhe e conduz águas pluviais, sem interligar outras instalações). Os dados de chuva de Toledo seguem ausentes (L-R01-03, L-R01-06).

1. **Frente norte (10 m de testada):** melhor face para sol. A entrada é pela sala de estar, que combina com sala voltada ao norte. A garagem ocupa no mínimo 4,80 m de 10 m de frente (ou 3,00 m de acesso mais vagas em fila, conforme a seção de acesso de veículos): colocá-la junto a uma divisa deixa o restante da fachada norte para sala/cozinha.
2. **Beirais ao norte:** podem proteger do sol de verão. Beiral até 1,00 m não conta na taxa de ocupação (zoneamento-Toledo, Art. 65, III; Art. 64, § 1º) nem no recuo (zoneamento-Toledo, Art. 69). Dimensionar por estudo de insolação.
3. **Fundo sul (quintal):** pouca insolação direta. A porta da lavanderia para o quintal fica voltada ao sul. Para varal ao sol, usar a faixa norte do quintal, perto da casa, mas fora da sombra da edificação, ou as laterais.
4. **Divisa oeste (x = 10000):** sol forte à tarde; evitar dormitórios com grandes aberturas a oeste sem proteção. **Divisa leste (x = 0):** sol da manhã, mais amena para dormitórios. Qualquer abertura lateral exige 1,50 m de afastamento da divisa (CODIGO DE OBRAS TOLEDO, Art. 90, par. único; zoneamento-Toledo, Art. 71, II); com aberturas nos dois lados, a largura edificável cai para 7,00 m. Parede lateral cega pode encostar na divisa (zoneamento-Toledo, Art. 71, I; Anexo XXIII).
5. **Quartos:** a abertura vem de norte (frente), sul (fundo) ou laterais recuadas 1,50 m. Quartos a leste ou ao sul são mais frescos; ao norte, mais quentes no verão e iluminados no inverno. Decidir no estudo preliminar.
6. **Ventilação cruzada:** a orientação norte/sul favorece abertura em frente e fundo.

## Restrições do terreno (APP, non aedificandi, servidões)
Nenhuma identificada **porque nenhum documento foi recebido**; não significa ausência. Verificar na matrícula e na consulta prévia.
