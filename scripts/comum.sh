#!/usr/bin/env bash
# Cores e funcoes usadas pelo status.sh, conferir.sh e cenario.sh.
# Tudo aqui so LE o ambiente: nenhum container e criado, parado ou alterado.
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; N="\033[1m"; F="\033[0m"

[ -f .env ] && set -a && . ./.env && set +a
PORTA_POSTGRES="${PORTA_POSTGRES:-9101}"

SERVICOS="postgres ferramentas"
container() { echo "governanca_$1"; }

saude() {
  local e
  e=$(docker inspect -f '{{if .State.Health}}{{if eq .State.Status "running"}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}{{else}}{{.State.Status}}{{end}}' "$(container "$1")" 2>/dev/null | tr -d '[:space:]')
  echo "${e:-ausente}"
}

no_ferramentas() { docker compose exec -T ferramentas "$@"; }

exigir_no_ar() {
  local s criados=0 fora=""
  if ! docker info >/dev/null 2>&1; then
    echo; echo -e "  ${R}X${F} O Docker nao esta respondendo. Ele esta aberto? (make verificar)"; echo; return 1
  fi
  for s in $SERVICOS; do
    [ "$(saude "$s")" != ausente ] && criados=$((criados + 1))
  done
  if [ "$criados" = 0 ]; then
    echo
    echo -e "  ${R}X${F} Nenhum servico no ar. Suba o ambiente com ${N}make subir${F} e confira de novo."
    echo; return 1
  fi
  for s in $SERVICOS; do
    case "$(saude "$s")" in healthy|starting) ;; *) fora="$fora $s" ;; esac
  done
  if [ -n "$fora" ]; then
    echo
    echo -e "  ${R}X${F} Fora do ar:$fora. Rode ${N}make subir${F} (e veja o estado com: make status)"
    echo; return 1
  fi
  bash scripts/esperar.sh || return 1
}
