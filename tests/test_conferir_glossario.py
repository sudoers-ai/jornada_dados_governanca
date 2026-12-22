#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""A conferencia da etapa 2 aprova o numero certo e reprova o errado, usando so o
resumo dos numeros de referencia e o arquivo do aluno. Sem banco: psycopg2, yaml,
a conexao e os artefatos sao dubles. Os numeros daqui sao inventados."""
import math
import os
import re
import sys
import types
from datetime import datetime, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
sys.modules.update({"psycopg2": types.ModuleType("psycopg2"), "yaml": types.ModuleType("yaml")})

from liga import gov, resumo                                  # noqa: E402

fat, ativos, corte = 1234567.89, 57, 52
REF = {chave: resumo.guardar(chave, texto) for chave, texto in (
    ("faturamento", "1234567.89"), ("cliente_ativo", "57"), ("cliente_ativo_corte_na_foto", "52"))}
gov._referencia = lambda etapa: REF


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


assert conferir(fat, ativos) == [], "os numeros certos foram reprovados"
assert "(1234567.89)" in saida and "(57)" in saida, saida

# a folga e a mesma de sempre, |obtido - esperado| <= 0.02, inclusive nas bordas
DESVIOS = (0, 0.001, 0.0099, 0.01, 0.015, 0.0199, 0.019999999, 0.02, 0.020000001, 0.0201, 0.025, 0.03, 1)
for d in [s * v for v in DESVIOS for s in (1, -1)]:
    for obtido, certo, termo in ((fat + d, fat, "faturamento"), (ativos + d, ativos, "cliente_ativo")):
        pend = conferir(obtido, ativos) if termo == "faturamento" else conferir(fat, obtido)
        assert (pend == []) == (not abs(obtido - certo) > 0.02), (termo, d, pend)
        if pend:
            assert len(pend) == 1 and pend[0].startswith(termo + ":"), pend
            assert "nao bate" in pend[0] and str(certo) not in pend[0].replace("deu %s," % obtido, ""), "a mensagem mostrou o valor: " + pend[0]
for errado in (None, math.inf, -math.inf, math.nan, 1e308):
    assert len(conferir(errado, ativos)) == 1 and len(conferir(fat, errado)) == 1, errado

# quem corta na foto do DW continua reprovado, e a conferencia explica sem dizer o certo
pend = conferir(fat, corte)
assert len(pend) == 1 and pend[0].startswith("cliente_ativo:"), pend
assert "corta na foto do DW" in saida and str(ativos) not in saida, saida
for outro in (corte + 1, corte - 1, corte + 0.001, None):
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
