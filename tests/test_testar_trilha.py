#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Uma conferencia que quebra (excecao) nao conta como «reprovou»: o
testar_trilha tem que falhar e dizer o nome da etapa. Sem banco: a liga e
trocada por dubles."""
import contextlib
import importlib.util
import io
import os
import sys
import types

AQUI = os.path.dirname(os.path.abspath(__file__))


class Rel:
    pend = ["nada feito"]


def quebra():
    raise RuntimeError("servico fora do ar")


banco = types.ModuleType("liga.banco")
banco.V = banco.R = banco.F = ""
gov = types.ModuleType("liga.gov")
gov.ART, gov.ULTIMA, gov.CURTO = {}, 2, {1: "inventario", 2: "glossario"}
liga = types.ModuleType("liga")
liga.banco, liga.gov = banco, gov
sys.modules.update({"liga": liga, "liga.banco": banco, "liga.gov": gov})

spec = importlib.util.spec_from_file_location("testar_trilha", os.path.join(AQUI, "testar_trilha.py"))
trilha = importlib.util.module_from_spec(spec)
spec.loader.exec_module(trilha)
trilha.ARTEFATOS = []


def rodar(etapas):
    gov.ETAPAS = etapas
    sys.argv = ["testar_trilha.py", "--reprova"]
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        codigo = trilha.main()
    return codigo, saida.getvalue()


codigo, saida = rodar({1: Rel, 2: Rel})
assert codigo == 0, "as duas reprovam vazias e o teste falhou:\n" + saida
codigo, saida = rodar({1: Rel, 2: quebra})
assert codigo == 1, "a excecao da etapa 2 contou como reprovacao:\n" + saida
assert "etapa 2 (glossario)" in saida, "falta o nome da etapa que quebrou:\n" + saida
print("OK testar_trilha: excecao na conferencia vira falha, com o nome da etapa")
