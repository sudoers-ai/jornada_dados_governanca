#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A conferencia da etapa 2 aprova o numero certo e reprova o errado, usando so
liga/referencia.json e o arquivo do aluno. Sem banco: psycopg2, yaml, a conexao
e os artefatos sao dubles."""
import json
import os
import re
import sys
import types
from datetime import datetime, timedelta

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
    rel = gov.etapa2()
    global saida
    saida = "\n".join(rel.render())
    return rel.pend


fat, ativos = REF["faturamento"], REF["cliente_ativo"]
assert conferir(fat, ativos) == [], "os numeros certos foram reprovados"
for errado in (fat + 1, fat - 0.03, None):
    pend = conferir(errado, ativos)
    assert len(pend) == 1 and pend[0].startswith("faturamento:"), (errado, pend)
    assert "nao bate" in pend[0] and str(fat) not in pend[0], "a mensagem mostrou o valor: " + pend[0]
for errado in (ativos + 1, ativos - 1):
    pend = conferir(fat, errado)
    assert len(pend) == 1 and pend[0].startswith("cliente_ativo:"), (errado, pend)
    assert "nao bate" in pend[0] and str(ativos) not in pend[0], "a mensagem mostrou o valor: " + pend[0]


# quem corta na foto do DW continua reprovado, e a conferencia explica sem dizer o certo
assert "cliente_ativo_corte_na_foto" in REF, "referencia.json: falta o numero de quem corta na foto"
corte = REF["cliente_ativo_corte_na_foto"]
assert corte != ativos, "o numero do corte na foto nao pode ser o certo"
pend = conferir(fat, corte)
assert len(pend) == 1 and pend[0].startswith("cliente_ativo:"), pend
assert "corta na foto do DW" in saida and str(ativos) not in saida, saida
for outro in (corte + 1, corte - 1, None):
    conferir(fat, outro)
    assert "corta na foto" not in saida, (outro, saida)


def texto(caminho):
    """O arquivo em uma linha so, sem os # dos comentarios."""
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return " ".join(fh.read().replace("#", " ").split())


# a janela do «cliente ativo» esta escrita para o aluno, contada a partir de gov.ref()
foto = datetime.fromisoformat(re.search(r"SELECT TIMESTAMP '([^']+)'", texto("carga/ddl/06_gov.sql")).group(1))
for caminho in ("trilha/02_glossario/README.md", "governanca/glossario.yaml"):
    lido = texto(caminho)
    for data in (foto - timedelta(days=30), foto):
        assert data.strftime("%d/%m/%Y %H:%M") in lido, "%s: falta a data %s" % (caminho, data)
    assert "nem cancelado, nem devolvido" in lido, caminho + ": falta dizer que o pedido tem de ser valido"
    assert "Não há data final" in lido, caminho + ": falta dizer que a janela nao tem data final"
    assert "não corte na data da foto" in lido, caminho + ": falta dizer que nao se corta na foto"
    assert "período recente" not in lido, caminho + ": janela vaga"
print("OK etapa 2: aprova o numero certo, reprova o errado sem dizer o certo, e a janela esta escrita")
