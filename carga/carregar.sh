#!/usr/bin/env bash
# ==========================================================================
# Carrega o ambiente da disciplina de Governanca:
#
#   1) o banco TRANSACIONAL (liga_sudoers), origem dos dados de vendas;
#   2) o Data Warehouse (liga_sudoers_dw), o mesmo da disciplina de Modelagem,
#      que e o patrimonio de dados a ser GOVERNADO;
#   3) o schema `gov`, com o cadastro de clientes (CPF SINTETICO) e os
#      marcadores de carga usados pelo SLA e pela qualidade.
#
#   bash carga/carregar.sh            carrega (se ainda nao estiver carregado)
#   bash carga/carregar.sh --limpar   apaga TUDO e carrega de novo
#
# Os dados sao DETERMINISTICOS (semente 42, foto fixa de 01/09/2026): todo
# aluno, em qualquer maquina, ve exatamente os mesmos numeros.
# Roda dentro do container `ferramentas` (o `make subir` cuida disso).
# ==========================================================================
set -euo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; C="\033[90m"; F="\033[0m"

export PGHOST="${PGHOST:-postgres}" PGUSER=sudoers PGPASSWORD=password
export PGOPTIONS="--client-min-messages=warning"
OLTP="psql -v ON_ERROR_STOP=1 -q -d liga_sudoers"
DW="psql -v ON_ERROR_STOP=1 -q -d liga_sudoers_dw"

ja=$($DW -tAc "SELECT count(*) FROM information_schema.tables WHERE table_name = 'fato_ciclo_pedido'")
if [ "${1:-}" != "--limpar" ] && [ "$ja" != "0" ] \
   && [ "$($DW -tAc 'SELECT count(*) > 0 FROM fato_ciclo_pedido')" = "t" ] \
   && [ "$($DW -tAc "SELECT count(*) FROM information_schema.tables WHERE table_schema='gov' AND table_name='clientes_cadastro'")" != "0" ]; then
  echo -e "${V}OK O ambiente ja esta carregado.${F} Nada foi alterado."
  echo "   Para apagar tudo e carregar de novo: make carregar args=--limpar"
  exit 0
fi

echo "Carregando o ambiente da Liga Sudoers (leva menos de 1 minuto)..."
$OLTP -c "DROP SCHEMA public CASCADE; CREATE SCHEMA public;"
$DW   -c "DROP SCHEMA IF EXISTS gov CASCADE; DROP SCHEMA IF EXISTS stg CASCADE;
          DROP SCHEMA IF EXISTS oltp CASCADE; DROP SCHEMA public CASCADE; CREATE SCHEMA public;"

echo -e "  1/5 transacional: modelo e cadastro"
$OLTP -f carga/ddl/01_oltp_schema.sql
$OLTP -f carga/ddl/02_oltp_dados_base.sql > /dev/null
$OLTP -f carga/ddl/03_oltp_evolucao.sql

echo -e "  2/5 transacional: 180 dias de pedidos"
python carga/carregar_historico.py

echo -e "  3/5 dimensional: o star schema"
$DW -f carga/ddl/04_dw_schema.sql
$DW -f carga/ddl/05_dw_evolucao.sql

echo -e "  4/5 ETL: do transacional para o dimensional"
for f in carga/etl/*.sql; do
  echo -e "     ${C}$(basename "$f")${F}"
  $DW -f "$f" > /dev/null
done
$DW -c "DROP SCHEMA IF EXISTS oltp CASCADE;"

echo -e "  5/5 governanca: cadastro de clientes (CPF sintetico) e marcadores"
$DW -f carga/ddl/06_gov.sql
python carga/gov_cadastro.py

echo
$DW -c "SELECT (SELECT count(*) FROM fato_ciclo_pedido) AS pedidos,
               (SELECT count(*) FROM gov.clientes_cadastro) AS clientes_cadastro,
               (SELECT count(*) FROM gov.defeitos_plantados) AS defeitos_plantados,
               (SELECT max(dt_venda)::date FROM fato_pedidos) AS foto;"
echo -e "${V}OK Ambiente de governanca carregado.${F}"
