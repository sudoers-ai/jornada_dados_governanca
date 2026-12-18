#!/usr/bin/env bash
# Junta, num relatorio so, tudo que o instrutor precisa para te ajudar.
set -uo pipefail
linha() { echo; echo "==================== $1 ===================="; }
linha "sistema"
uname -a; docker --version 2>&1; docker compose version 2>&1
echo "memoria do Docker: $(( $(docker info --format '{{.MemTotal}}' 2>/dev/null || echo 0) / 1024 / 1024 )) MB"
linha "arquivo .env"
[ -f .env ] && cat .env || echo "(sem .env - usando os padroes)"
linha "containers"
docker ps -a --filter "name=governanca_" --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
linha "onde o aluno esta na trilha (make status)"
bash scripts/status.sh 2>&1 | sed 's/\x1b\[[0-9;]*m//g'
for c in governanca_postgres governanca_ferramentas; do
  linha "ultimas linhas do log: $c"
  docker logs --tail 15 "$c" 2>&1
done
