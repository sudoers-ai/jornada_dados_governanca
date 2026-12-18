#!/usr/bin/env bash
# make limpar - APAGA os containers e volumes DESTE projeto e so deles.
set -uo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; R="\033[91m"; N="\033[1m"; F="\033[0m"
projeto=$(docker compose config 2>/dev/null | sed -n 's/^name: *//p' | head -1)
if [ -z "$projeto" ]; then
  echo -e "  ${R}X${F} nao consegui ler o docker-compose.yml. O Docker esta aberto? (make verificar)"; exit 1
fi
containers=$(docker ps -a --filter "label=com.docker.compose.project=$projeto" --format '{{.Names}}' 2>/dev/null | sort)
echo
if [ -z "$containers" ]; then
  echo "  Nada para apagar: o ambiente deste repositorio nao existe."; echo; exit 0
fi
echo -e "${N}Vai ser APAGADO (sem volta):${F}"
for c in $containers; do printf "  container  %s\n" "$c"; done
echo "  volume     o banco (transacional, DW e schema gov)"
echo
echo "  Os arquivos da pasta do repositorio nao sao apagados."
echo "  So quer encerrar? Use make derruba: ele mantem os dados."
echo
if [ "${SIM:-}" != "1" ]; then
  read -r -p "  Para confirmar, digite APAGAR: " resposta
  [ "$resposta" = "APAGAR" ] || { echo "  Nada foi apagado."; echo; exit 0; }
fi
if ! docker compose down -v; then
  echo; echo -e "  ${R}X${F} o Docker nao conseguiu apagar tudo: leia a mensagem acima e rode make limpar de novo."; echo; exit 1
fi
echo; echo -e "  ${V}OK${F} ambiente apagado. Para recomecar: make subir"; echo
