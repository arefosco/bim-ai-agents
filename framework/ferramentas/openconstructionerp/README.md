# OpenConstructionERP no time BIM

Gera BOQ, cronograma e 5D (rascunhos) a partir do IFC final e do `quantitativos.csv`.
Servidor local, sob demanda: o `erp.py` sobe, usa e derruba. Licença do ERP: AGPL-3.0
(github.com/datadrivenconstruction/OpenConstructionERP); uso interno, sem expor o serviço a terceiros.

## Instalação
```
python3.12 -m venv ~/.venvs/ocerp
~/.venvs/ocerp/bin/pip install openconstructionerp openpyxl     # testado com 20.10.0
```

## Primeira configuração (uma vez por máquina)
Dados em `~/.openconstructionerp-bim` (fora do repositório; `credenciais.env` com chmod 600).
```
D=~/.openconstructionerp-bim; mkdir -p $D && chmod 700 $D
~/.venvs/ocerp/bin/openconstructionerp serve --embedded-pg --port 8091 --data-dir $D --no-demo --quiet &
# registrar o admin (o 1º usuário vira admin) e guardar em $D/credenciais.env:
#   OCERP_EMAIL=admin@example.com   OCERP_PASSWORD=<senha com letra e número>
curl -s -X POST http://127.0.0.1:8091/api/v1/users/auth/register/ -H 'content-type: application/json' \
  -d '{"email":"admin@example.com","password":"<senha>","full_name":"Admin Local","role":"admin"}'
chmod 600 $D/credenciais.env; kill %1
~/.venvs/ocerp/bin/python ferramentas/openconstructionerp/erp.py sinapi --uf PR   # baixa e importa SINAPI
~/.venvs/ocerp/bin/python ferramentas/openconstructionerp/erp.py status
```
Domínios `.local` são recusados no e-mail. Recuperação de admin: `openconstructionerp promote-admin`.

## SINAPI (preços)
`erp.py sinapi --uf PR [--mes AAAA-MM] [--xlsx arquivo]` baixa o zip mensal "formato xlsx" da Caixa,
extrai insumos (ISD) e composições (CSD), **sem desoneração**, da UF, e importa no ERP como catálogo
`SINAPI-<UF>-<AAAA-MM>-SD` (reimportar o mesmo mês substitui). Repetir todo mês (a Caixa publica ~dia 10).
Estado atual: PR, referência 11/2026, não desonerado, 12.021 itens.

## Uso
```
~/.venvs/ocerp/bin/python ferramentas/openconstructionerp/erp.py gerar --projeto <id> \
  --ifc <arq.ifc> --quantitativos <quantitativos.csv> --saida projetos/<id>/erp/ [--dias 180]
```
Saída: `qto-modelo.xlsx`, `boq.{xlsx,pdf,csv}`, `casamento-sinapi.csv`, `cronograma-gantt.pdf`,
`cronograma.{xml,csv}` (MSP XML), `5d-curva-s.json`, `5d-fluxo-caixa.xlsx`, `relatorio-validacao.xlsx`,
`manifesto.json` (versões, hashes das entradas, mês SINAPI, itens com/sem preço, falhas com motivo).
Falha em um documento não aborta os outros. Sem SINAPI carregada tudo sai "sem preço" (cronograma sai, 5D é pulado).
`erp.py teste` roda o fluxo com o piloto (Toledo R09) numa pasta temporária.

Preço por item: coluna opcional `codigo_sinapi` no `quantitativos.csv` (determinística). Sem ela, o
casamento é lexical e conservador (mesma unidade, todas as palavras da descrição); revisar `casamento-sinapi.csv`.
Ambientes e itens "fora do orçamento" nunca recebem preço.

## Limitações
- O IFC do BIMCraft não tem Qto (`IfcElementQuantity`): áreas/volumes do `qto-modelo.xlsx` saem zerados; vale a contagem
  de elementos. Quantidades da BOQ vêm do `quantitativos.csv`.
- SINAPI é mensal, por UF e por regime; o orçamento vale para o mês do manifesto. Composições SINAPI têm BDI e
  encargos próprios: conferir se cabem no escopo.
- Cronograma e 5D são gerados automaticamente da BOQ (prazo total `--dias`), sem lógica construtiva; só itens com preço entram no 5D.
- Todos os documentos são **RASCUNHO** para revisão do responsável técnico; não são orçamento nem cronograma oficiais.
- AGPL-3.0: uso interno; alterações ao código do ERP exigem publicação se o serviço for oferecido a terceiros.
