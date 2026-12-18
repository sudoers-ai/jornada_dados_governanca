#!/usr/bin/env bash
# make conferir e=N - "fiz certo?" Confere UMA etapa da trilha (0 a 8),
# olhando o ESTADO do ambiente (os bancos e os seus artefatos). So le.
set -uo pipefail
cd "$(dirname "$0")/.." && . scripts/comum.sh
e="${1:-}"
case "$e" in
  [0-8]) ;;
  *)
    echo "uso: make conferir e=N   (N e a etapa, de 0 a 8)"
    echo "     0 ambiente | 1 inventario | 2 glossario | 3 catalogo | 4 contrato"
    echo "     5 SLA | 6 qualidade | 7 LGPD | 8 IA"
    echo "     Para conferir um chamado: make conferir c=j1"
    exit 1 ;;
esac
exigir_no_ar || exit 1
estados=""
for s in $SERVICOS; do estados="$estados${estados:+,}$s=$(saude "$s")"; done
no_ferramentas python -m liga.trilha conferir "$e" "$estados"
