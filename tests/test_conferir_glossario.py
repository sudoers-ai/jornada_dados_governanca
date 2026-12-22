#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A conferencia da etapa 2 aprova o numero certo e reprova o errado, usando so
liga/referencia.json e o arquivo do aluno. Sem banco: psycopg2, yaml, a conexao
e os artefatos sao dubles."""
import json
import os
import sys
import types

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
sys.modules.update({"psycopg2": types.ModuleType("psycopg2"), "yaml": types.ModuleType("yaml")})

from liga import gov                                          # noqa: E402

with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as fh:
    REF = json.load(fh)["etapa2"]


class Cursor:
    """So responde as consultas do aluno: outra consulta e erro."""
    def __init__(self, respostas):
        self.respostas = respostas

    def execute(self, sql):
        self.valor = self.respostas[sql]

    def fetchone(self):
        return (self.valor,)


def conferir(faturamento, cliente_ativo):
    aluno = {"termos": {t: {"definicao": "uma definicao de negocio", "sql": "SELECT " + t}
                        for t in ("faturamento", "cliente_ativo")}}
    respostas = {"SELECT (SELECT faturamento) AS v": faturamento,
                 "SELECT (SELECT cliente_ativo) AS v": cliente_ativo}

    def ler_yaml(caminho):
        assert caminho == gov.ART[2], "a conferencia leu outro arquivo: " + caminho
        return aluno

    gov.ler_yaml = ler_yaml
    gov.conexao_dw = lambda: types.SimpleNamespace(cursor=lambda: Cursor(respostas), close=lambda: None)
    return gov.etapa2().pend


fat, ativos = REF["faturamento"], REF["cliente_ativo"]
assert conferir(fat, ativos) == [], "os numeros certos foram reprovados"
for errado in (fat + 1, fat - 0.03, None):
    pend = conferir(errado, ativos)
    assert len(pend) == 1 and pend[0].startswith("faturamento:"), (errado, pend)
for errado in (ativos + 1, ativos - 1):
    pend = conferir(fat, errado)
    assert len(pend) == 1 and pend[0].startswith("cliente_ativo:"), (errado, pend)
print("OK etapa 2: aprova o numero certo e reprova o errado")
