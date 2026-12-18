# -*- coding: utf-8 -*-
"""Conexao com os bancos da Liga e leitura dos artefatos (YAML).

Dois bancos, no mesmo PostgreSQL:
  liga_sudoers_dw  o Data Warehouse (o patrimonio GOVERNADO) e o schema gov
  liga_sudoers     o transacional (a ORIGEM dos dados de vendas)
"""
import os

import psycopg2
import yaml

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

_CFG = dict(host=os.getenv("PGHOST", "postgres"), user=os.getenv("PGUSER", "sudoers"),
            password=os.getenv("PGPASSWORD", "password"))


def conexao(banco):
    con = psycopg2.connect(dbname=banco, **_CFG)
    con.autocommit = True
    return con


def conexao_dw():
    return conexao("liga_sudoers_dw")


def conexao_oltp():
    return conexao("liga_sudoers")


def um(cur, consulta, parametros=None):
    cur.execute(consulta, parametros)
    linha = cur.fetchone()
    return linha[0] if linha else None


def existe_coluna(cur, schema, tabela, coluna):
    return bool(um(cur, "SELECT count(*) FROM information_schema.columns "
                        "WHERE table_schema=%s AND table_name=%s AND column_name=%s",
                   (schema, tabela, coluna)))


def colunas(cur, schema, tabela):
    """{coluna: (tipo, obrigatoria)} de uma tabela."""
    cur.execute("SELECT column_name, data_type, is_nullable FROM information_schema.columns "
                "WHERE table_schema=%s AND table_name=%s ORDER BY ordinal_position", (schema, tabela))
    return {c: (t, nn == "NO") for c, t, nn in cur.fetchall()}


def tabelas_base(cur, schema):
    cur.execute("SELECT table_name FROM information_schema.tables "
                "WHERE table_schema=%s AND table_type='BASE TABLE' ORDER BY table_name", (schema,))
    return [r[0] for r in cur.fetchall()]


class ErroArtefato(Exception):
    pass


def ler_yaml(caminho_rel):
    """Le um artefato YAML do repositorio. Caminho relativo a raiz."""
    caminho = os.path.join(RAIZ, caminho_rel)
    if not os.path.isfile(caminho):
        raise ErroArtefato("o arquivo %s nao existe" % caminho_rel)
    with open(caminho, encoding="utf-8") as fh:
        try:
            return yaml.safe_load(fh) or {}
        except yaml.YAMLError as e:
            raise ErroArtefato("o YAML de %s esta mal formado: %s"
                               % (caminho_rel, str(e).splitlines()[0]))


def tem_placeholder(valor):
    """True se o valor (texto ou estrutura) ainda tem o marcador ??? do esqueleto."""
    return "?" in _texto(valor)


def _texto(v):
    if isinstance(v, dict):
        return " ".join(_texto(x) for x in v.values())
    if isinstance(v, (list, tuple)):
        return " ".join(_texto(x) for x in v)
    return "" if v is None else str(v)


def familia(tipo):
    t = str(tipo).lower().split("(")[0].strip()
    if t in ("varchar", "char", "text", "character", "character varying", "string"):
        return "texto"
    if t in ("int", "integer", "smallint", "bigint", "serial"):
        return "inteiro"
    if t in ("numeric", "decimal", "double precision", "real", "money"):
        return "decimal"
    if t.startswith("timestamp"):
        return "timestamp"
    if t == "date":
        return "data"
    if t in ("boolean", "bool"):
        return "booleano"
    return t
