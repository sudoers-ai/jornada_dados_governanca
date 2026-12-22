# -*- coding: utf-8 -*-
"""
Prova as DUAS regras da trilha, do zero, dentro do container ferramentas:

    make testar-trilha

  1. REPROVAR COM NADA FEITO: com os artefatos como o aluno os recebe
     (os ??? do esqueleto), make conferir e=N reprova em TODAS as etapas
     que contam (1 a 8).
  2. PASSAR COM O GABARITO: depois de make gabarito e=N em cada etapa, o
     make conferir e=N passa em todas.

Guarda os artefatos do aluno antes e devolve no fim (idempotente).
Falha se qualquer etapa nao reprovar vazia ou nao passar com o gabarito.
"""
import os
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.banco import V, R, F
from liga import gov

ARTEFATOS = sorted(set(gov.ART.values()) | {"lgpd/perfis.sql"})


def reprova(n):
    """True: reprovou. False: passou. None: a conferencia quebrou, e quebrar nao
    e reprovar."""
    try:
        return bool(gov.ETAPAS[n]().pend)
    except Exception as e:                      # noqa: BLE001
        print("  %sX%s etapa %d (%s) quebrou: %s"
              % (R, F, n, gov.CURTO[n], (str(e).splitlines() or [repr(e)])[0][:150]))
        return None


def passa(n):
    try:
        rel = gov.ETAPAS[n]()
        if rel.pend:
            for l in rel.render():
                print("    " + l)
        return not rel.pend
    except Exception as e:                      # noqa: BLE001
        print("  %sX%s etapa %d quebrou: %s" % (R, F, n, str(e).splitlines()[0][:150]))
        return False


def main():
    so_reprova = "--reprova" in sys.argv
    guarda = tempfile.mkdtemp()
    for a in ARTEFATOS:
        shutil.copyfile(os.path.join(RAIZ, a), os.path.join(guarda, a.replace("/", "__")))
    erros = []
    try:
        print("1) reprovar com nada feito (os artefatos do esqueleto):")
        for n in range(1, gov.ULTIMA + 1):
            resultado = reprova(n)
            if resultado is None:
                erros.append("etapa %d (%s): a conferencia quebrou" % (n, gov.CURTO[n]))
            elif resultado:
                print("  %sOK%s etapa %d reprova vazia" % (V, F, n))
            else:
                erros.append("etapa %d NAO reprovou com nada feito" % n)
                print("  %sX%s etapa %d NAO reprovou com nada feito" % (R, F, n))

        if not so_reprova:
            from liga import gabarito  # so existe na prova privada
            print()
            print("2) passar com o gabarito:")
            for n in range(1, gov.ULTIMA + 1):
                gabarito.aplicar(n)
            for n in range(1, gov.ULTIMA + 1):
                if passa(n):
                    print("  %sOK%s etapa %d passa com o gabarito" % (V, F, n))
                else:
                    erros.append("etapa %d NAO passou com o gabarito" % n)
                    print("  %sX%s etapa %d NAO passou com o gabarito" % (R, F, n))
    finally:
        for a in ARTEFATOS:
            shutil.copyfile(os.path.join(guarda, a.replace("/", "__")), os.path.join(RAIZ, a))
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        for e in erros:
            print("%sX%s %s" % (R, F, e))
        print("%sX %d problema(s) na trilha.%s" % (R, len(erros), F))
        return 1
    if so_reprova:
        print("%sOK trilha: %d etapas reprovam com nada feito.%s" % (V, gov.ULTIMA, F))
    else:
        print("%sOK trilha: %d etapas reprovam com nada feito e passam com o gabarito.%s"
              % (V, gov.ULTIMA, F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
