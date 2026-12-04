# Modelo 3D web — arq R05

- Origem: `arq/modelo/2026-01-residencia-toledo_arq_P3A_R05.ifc` (IFC4, main e0a45d8). Nada foi modelado: só conversão.
- Arquivo: `residencia-toledo_arq_R05.glb` (glTF 2.0 binário, ~103 KB, 107 nós, um mesh por nó, sem decimação).
  SHA-256: `4be667c0830eb1c66d06bdb2905d96eff8206562640fbd9f2df7b421e9ccaaf8`
- Conversão: `ifc2glb.py` (`<python do venv com IfcOpenShell> ifc2glb.py <in.ifc> <out.glb>`); venv fora do repo.
  Versões: IfcOpenShell 0.9.0.post1, trimesh 5.2.2, Python 3.15, numpy.
- Eixos/unidades: metros, y-up (glTF); IFC (x, y, z) vira (x, z, -y). Origem (0,0,0) no centro do lote 10x25 m
  (polilinha do IfcSite); x = x IFC (leste); z = -y IFC (norte do IFC fica em -z; z+ = lado da rua/calçada).
- BBox (m): x -5,00..5,00; y -0,45..4,75; z -12,50..15,50 (z até 15,5 = calçada além do lote).
- Nome do nó: `<categoria>__<nome IFC>__<id STEP>`. Ocultar telhado = esconder nós com prefixo `cobertura__`.
- Nós por categoria: mobiliario 23, parede 17, calha_rufo 12, piso_externo 9, porta 8, concreto 7, vidro 6, caixilho 6,
  loucas 5, cobertura 4, equipamento 2, portao 2, piso 2, veiculo 2, reservatorio 1, lote 1.
- Nós de cobertura (ids STEP): `cobertura__Cobertura - Telha cerâmica clara 150mm__397`, `...__330`, `...__173`,
  `cobertura__Cobertura - Telha cerâmica clara e forro inclinado - 175mm__240`.

## Paleta (material PBR por categoria)
parede #D7D7D4; cobertura terracota #BE5C3C; calha_rufo metálico #969EA6 (metallic .6); vidro azul #78AAD7 alfa .35;
caixilho #2D3034; porta madeira #966941; portao #46484C (metálico); piso bege #DAC8A5; piso_externo #BEBCB6;
mobiliario #A59B91; loucas #FAFAFA; veiculo #5F6268; concreto (pórtico/vigas/pilares) #AAAAA8;
reservatorio azul #3C78BE; equipamento #82878C; lote verde-acinzentado #96AF82.
Classificação: por tipo IFC e prefixo do Name (Calha/Rufo = metal; Portico/Caixa/Platibanda/Pilar = concreto).
Vidro x caixilho: pela transparência do estilo IFC da janela. Espaços, aberturas e grade não são exportados.

## Visualizador web (orquestrador, 2026-12-03)
- `visualizador/index.html` + `visualizador/modelo.js` (glb R09 em base64): página publicada no GitHub Pages: https://arefosco.github.io/bim-ai-agents/.
- `ifc2glb.py` atualizado: classes IfcSanitaryTerminal, IfcElectricAppliance, IfcUnitaryEquipment, IfcTank, IfcRailing; carros como proxy; "Portao" sem acento.
- `residencia-toledo_arq_R09.glb` gerado do IFC P3A_R09.
