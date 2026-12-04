#!/usr/bin/env python3
"""Tabela de esquadrias do P2 v9 -> esquadrias.csv + quadro de iluminacao/ventilacao.
Entrada: linhas dos schedules 'Esquadrias - Portas' e 'Esquadrias - Janelas' do modelo
(BIMCraft `schedule`; mark, tipo, largura, altura, peitoril, 3E); o resto e derivado aqui, com as premissas
declaradas no memorial (maxim-ar 90% efetivo; correr 2 folhas 50% efetivo (v6); P01 60% vidro; P08 meia folha vidro + meia veneziana a 50%).
Uso: python3 -I esquadrias.py > ../esquadrias.csv   (mm; areas em m2)"""
import csv, sys

PISO = {'Sala/Cozinha': 25.71, 'Quarto 1': 10.93, 'Quarto 2': 9.99, 'Banheiro': 3.54, 'Lavanderia': 3.18}
# mark: (ambiente/face, tipo, material/vidro, L, H, peitoril, 3E, obs)   -- L,H,peitoril do schedule (mm)
P = '3E 20 02 02 04 00 00'; C = '3E 20 02 02 02 00 00'; R = '3E 20 02 02 08 00 00'; J = '3E 20 04 02 08 00 00'; JC = '3E 20 04 02 02 00 00'
ESQ = [
 ('P01', 'Sala/Cozinha, face N (entrada)', 'giro 1 folha', 'madeira maciça/semioca, cega (sem vidro)', 900, 2100, 0, P, 'Sala/Cozinha'),
 ('P03', 'Cozinha -> Lavanderia, parede O da sala', 'correr aparente', 'madeira maciça/semioca, folha por fora da parede (face da sala)', 900, 2100, 0, C, None),
 ('P04', 'Sala -> Hall, parede S da sala', 'correr aparente', 'madeira, folha por fora da parede (face da sala)', 800, 2100, 0, C, None),
 ('P05', 'Hall -> Quarto 2, parede L do hall', 'giro 1 folha', 'madeira', 800, 2100, 0, P, None),
 ('P06', 'Hall -> Quarto 1, parede O do hall', 'giro 1 folha', 'madeira', 800, 2100, 0, P, None),
 ('P07', 'Hall -> Banheiro, parede S do hall', 'giro 1 folha', 'madeira (folha para dentro, abre 90 graus contra a parede O)', 800, 2100, 0, P, None),
 ('P08', 'Lavanderia -> Calçada coberta, parede O', 'giro 1 folha', 'madeira: meia folha de vidro + meia de veneziana (premissa)', 800, 2100, 0, P, 'Lavanderia'),
 ('P09', 'Garagem -> Calçada coberta, parede de fundo', 'correr aparente', 'madeira, folha por fora da parede (face da calçada coberta, a O do vão)', 900, 2100, 0, C, None),
 ('PG01', 'Muro frontal (alinhamento), pedestre', 'giro 1 folha (portão)', 'metálico (premissa)', 1000, 1800, 0, P, None),
 ('PG02', 'Pórtico frontal (alinhamento), veículos', 'enrolar (automático)', 'aço, lâminas (premissa); caixa do rolo 300 x 300 na face interna', 5500, 2400, 0, R, None),
 ('J01', 'Sala/Cozinha, face N, a O da P01 (janela única)', 'correr 2 folhas', 'alumínio, vidro incolor; v9: vidro laminado 4+4 mm (segurança, premissa OBS-11; NBR 15575-4/Em1-Em2:2021, 7.7.1), peitoril 0,55 m < 1,10 m', 1525, 2350, 550, JC, 'Sala/Cozinha'),
 ('J02', 'Quarto 2, face S', 'correr 2 folhas', 'alumínio, vidro incolor', 1250, 1500, 900, JC, 'Quarto 2, face S'),
 ('J03', 'Quarto 1, face O', 'correr 2 folhas', 'alumínio, vidro incolor (brise/vidro de baixo fator solar; veneziana ou persiana integrada para escurecimento (opção do P3))', 1400, 1500, 900, JC, 'Quarto 1, face O'),
 ('J04', 'Banheiro, face S', 'maxim-ar', 'madeira, vidro incolor (jateado a definir)', 1000, 600, 1500, J, 'Banheiro'),
 ('J05', 'Sala/Cozinha, face O (clerestório)', 'maxim-ar', 'madeira, vidro incolor', 1000, 600, 3300, J, 'Sala/Cozinha'),
 ('J06', 'Sala/Cozinha, face O (clerestório)', 'maxim-ar', 'madeira, vidro incolor', 1000, 600, 3300, J, 'Sala/Cozinha'),
]
OBS = {
 'P03': 'folha 1,00 x 2,12 m (vão + 2 x 0,05 de transpasse) em trilho na face da sala (v6: desenho corrigido, folha corre para o norte); trecho de parede livre de 1,00 m a N do vão (y 9335 a 10335), sem tomada, móvel ou outra porta',
 'P04': 'folha 0,90 x 2,12 m em trilho na face da sala; vão x 3130 a 3930 (v6: deslocado 200 mm para L, 240 mm de alvenaria até o canto da sala); trecho livre de 0,90 m a L do vão (x 2230 a 3130), sem tomada, móvel ou outra porta',
 'P09': 'folha 1,00 x 2,12 m em trilho na face externa (calçada coberta); trecho livre de 1,00 m a O do vão (x 8490 a 9490), sob a cobertura externa; a circulação de 0,80 m da garagem fica intacta',
 'P05': 'vão livre = largura nominal; abertura de alvenaria = vão + marco (P3)',
 'P06': 'idem P05', 'P07': 'era 0,70 no v4; 0,80 m pelo mínimo adotado; folha aberta contra a parede O',
 'P08': 'luz 0,80 m; meia folha de vidro 0,55 m2 e veneziana 0,8 x 0,75 m a 50%',
 'P01': 'P3: vão x 1520 a 2420 (centro x 1970); jamba a 1,52 m da divisa leste (+20 mm, OBS-09); porta cega tratada como abertura (leitura restritiva); 100 mm de parede até a J01 (R01)',
 'PG02': 'altura livre 2,40 m sob a viga do pórtico', 'J04': 'peitoril alto (1,50 m): box e vaso abaixo da janela, privacidade',
 'J03': 'v6: de correr, 50% do vão; a 2,29 m da divisa O (Art. 90 >= 1,50 m)',
 'J01': 'P3 R01: janela única 1,525 x 2,35 m, peitoril 0,55 m, topo 2,90 m, vão x 2520 a 4045 (2,52 m da divisa L; 100 mm de parede até a P01 e 100 mm até a parede O); de correr 2 folhas, vidro laminado 4+4',
 'J02': 'v7: 1,25 x 1,50 m (era 1,30 x 1,45), vão x 1550 a 2800: ponto mais próximo a 1,55 m da divisa L (Art. 90; NC-P2v6-01); 3E 20 04 02 02',
 'J05': 'v7: clerestório 1,00 x 0,60 m, peitoril 3,30 m, topo 3,90 m, y 7000 a 8000; abaixo do forro inclinado da sala; folga de 0,32 m sobre a telha da garagem em y 7500 e de 0,28 m na jamba sul (y 8000)',
 'J06': 'v7: idem J05, y 8200 a 9200; folga de 0,19 m sobre a telha da garagem na jamba sul',
}
IND = {  # esquadria: (area de iluminacao m2, area de ventilacao efetiva m2) quando nao for o padrao janela
 'P01': (0.0, 0.0), 'P08': (0.55, 0.30),
}

def main():
    w = csv.writer(sys.stdout, delimiter=';', lineterminator='\n')
    w.writerow(['codigo', 'ambiente_face', 'tipo', 'material_vidro', 'largura_mm', 'altura_mm', 'vao_livre_efetivo_mm',
                'peitoril_mm', 'area_iluminacao_m2', 'area_ventilacao_efetiva_m2', 'ventilacao_efetiva_pct_vao', 'classificacao_3E', 'quantidade', 'observacoes'])
    for cod, amb, tipo, mat, L, H, peit, c3e, room in ESQ:
        if cod.startswith('J'):
            ilum = L * H / 1e6; pct = 50 if tipo.startswith('correr') else 90; vent = pct / 100 * ilum
        else:
            ilum, vent = IND.get(cod, (0.0, 0.0)); pct = round(100 * vent / (L * H / 1e6)) if vent else 0
        w.writerow([cod, amb, tipo, mat, L, H, '' if cod.startswith('J') else L, peit, f'{ilum+1e-9:.2f}', f'{vent+1e-9:.2f}', pct, c3e, 1, OBS.get(cod, '')])

if __name__ == '__main__':
    main()
