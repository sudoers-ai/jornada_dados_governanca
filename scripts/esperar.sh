#!/usr/bin/env bash
# Espera os containers ficarem saudaveis antes de rodar um script.
set -uo pipefail
V="\033[92m"; A="\033[93m"; R="\033[91m"; C="\033[90m"; F="\033[0m"
ALVOS=(governanca_postgres governanca_ferramentas)
LIMITE=180
estado() {
  docker inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{else}}{{.State.Status}}{{end}}' "$1" 2>/dev/null || echo "ausente"
}
for c in "${ALVOS[@]}"; do
  inicio=$(date +%s); avisou=0
  while true; do
    e=$(estado "$c")
    if [ "$e" = "healthy" ]; then
      [ "$avisou" = 1 ] && echo -e "\r  ${V}OK${F} $c pronto                              "
      break
    fi
    if [ "$e" = "ausente" ]; then
      echo -e "  ${R}X${F} o container $c nao existe. Rode: make subir"; exit 1
    fi
    agora=$(date +%s)
    if [ $((agora - inicio)) -ge "$LIMITE" ]; then
      echo -e "\n  ${R}X${F} $c nao ficou pronto em ${LIMITE}s (estado: $e)."
      echo "     Veja o motivo com: docker logs $c | tail -30"; exit 1
    fi
    avisou=1
    echo -ne "\r  ${A}...${F} esperando $c ... ${C}$((agora - inicio))s${F}   "
    sleep 2
  done
done
