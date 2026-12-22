# -*- coding: utf-8 -*-
"""
Confere a coerencia da documentacao. Roda sem banco e sem Docker:

    python3 tests/conferir_docs.py

O que e conferido:
  1. todo link relativo citado nos .md existe;
  2. todo 'make <alvo>' citado existe no Makefile;
  3. todo 'e=<etapa>' citado e uma etapa da trilha (0 a 8);
  4. todo 'c=<chamado>' citado e um chamado que existe (ou 0);
  5. cada etapa que conta tem a sua pasta de roteiro (trilha/NN_*/README.md),
     o seu artefato-esqueleto.
"""
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros = []
IGNORAR = {".git", "saida", "__pycache__", "chamados", "node_modules"}


def ler(caminho):
    with open(os.path.join(RAIZ, caminho), encoding="utf-8") as fh:
        return fh.read()


def mds():
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in IGNORAR]
        for n in nomes:
            if n.endswith(".md"):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


# 1. links relativos ------------------------------------------------------
n_links = 0
for arq in mds():
    texto = re.sub(r"```.*?```", "", ler(arq), flags=re.S)
    for alvo in re.findall(r"\]\(([^)\s]+)", texto):
        if re.match(r"(https?|mailto):", alvo) or alvo.startswith("#"):
            continue
        caminho = unquote(alvo.split("#")[0])
        if not caminho:
            continue
        destino = os.path.normpath(os.path.join(RAIZ, os.path.dirname(arq), caminho))
        n_links += 1
        if not os.path.exists(destino):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))

# 2, 3, 4. make, e= e c= --------------------------------------------------
alvos_make = set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("Makefile"), re.M))
# Alvos que chegam do liga.mk comum (familia de imagens da Liga):
alvos_make |= {"instalar", "atualizar", "restaurar-momento",
               "conferir-momento", "liga-momento-instalado"}
if os.path.exists(os.path.join(RAIZ, "liga.mk")):
    alvos_make |= set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("liga.mk"), re.M))
ETAPAS = {str(n) for n in range(0, 9)} | {"N"}
CHAMADOS = {d for d in os.listdir(os.path.join(RAIZ, "cenarios"))
            if os.path.isfile(os.path.join(RAIZ, "cenarios", d, "chamado.md"))} | {"0", "j1"}
n_make = 0
for arq in mds():
    texto = ler(arq)
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git", "sure"):
            continue
        n_make += 1
        if alvo not in alvos_make:
            erros.append("%s: 'make %s' nao existe no Makefile" % (arq, alvo))
        for e in re.findall(r"\be=(\w+)", resto):
            if e not in ETAPAS:
                erros.append("%s: 'make %s e=%s': a trilha vai de 0 a 8" % (arq, alvo, e))
        for c in re.findall(r"\bc=(\w+)", resto):
            if c not in CHAMADOS:
                erros.append("%s: 'make %s c=%s': chamado desconhecido" % (arq, alvo, c))

# 5. cada etapa tem roteiro e esqueleto ------------------------------------
ETAPA_ART = {
    1: ("governanca/inventario.yaml",),
    2: ("governanca/glossario.yaml", "liga/referencia.json"),
    3: ("governanca/catalogo.yaml",),
    4: ("contratos/vendas_pedidos.yaml",),
    5: ("governanca/sla.yaml",),
    6: ("qualidade/regras.yaml",),
    7: ("lgpd/classificacao.yaml",),
    8: ("ia/liberacao.yaml",),
}
import glob
for n, arts in ETAPA_ART.items():
    if not glob.glob(os.path.join(RAIZ, "trilha", "%02d_*" % n, "README.md")):
        erros.append("etapa %d: falta a pasta de roteiro trilha/%02d_*/README.md" % (n, n))
    for p in arts:
        if not os.path.exists(os.path.join(RAIZ, p)):
            erros.append("etapa %d: falta o arquivo %s" % (n, p))

# os numeros da etapa 2 so ficam em resumo (liga/resumo.py), nunca escritos
import json
with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as _fh:
    _REF = json.load(_fh)["etapa2"]
_abertos = [k for k, v in _REF.items()
            if not (isinstance(v, dict) and sorted(v) == ["casas", "resumo"] and v["casas"] in (0, 1, 2)
                    and re.fullmatch(r"[0-9a-f]{64}", str(v["resumo"])))]
if _abertos:
    erros.append("liga/referencia.json: numero escrito em claro (so casas e resumo): %s" % ", ".join(_abertos))
else:
    sys.path.insert(0, RAIZ)
    from liga.resumo import resumo

    _numeros = {}       # numero escrito em algum texto do curso -> arquivo
    for _pasta, _subs, _nomes in os.walk(RAIZ):
        _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "chamados",
                                                  "dados", "carga", "gerador", "ferramentas")]
        for _n in _nomes:
            if not (_n.endswith((".md", ".py", ".sql", ".yaml", ".yml", ".json", ".sh")) or _n == "Makefile"):
                continue
            with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
                for _t in re.findall(r"(?<![0-9A-Za-z])\d+(?:[.,_]\d+)*(?![0-9A-Za-z])", _fh.read()):
                    _t = _t.replace("_", "")
                    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", _t):          # 1.234.567,89
                        _t = _t.replace(".", "")
                    _t = _t.replace(",", ".")
                    if _t.count(".") <= 1:
                        _numeros.setdefault(float(_t), os.path.relpath(os.path.join(_pasta, _n), RAIZ))
    for _k, _v in _REF.items():
        for _x, _arq in _numeros.items():
            _texto = "%.*f" % (_v["casas"], _x)
            if float(_texto) == _x and resumo(_k, _texto) == _v["resumo"]:
                erros.append("%s: tem escrito o numero de %s da etapa 2" % (_arq, _k))

# a resposta da trilha nao fica no repositorio publico: nem alvo make, nem
# arquivo, nem a oferta dela nos textos
_ALVO = "gabarito"
if re.search(r"^%s[\w-]*:" % _ALVO, open(os.path.join(RAIZ, "Makefile"), encoding="utf-8").read(), re.M):
    erros.append("Makefile: o alvo %s* nao volta ao repositorio publico" % _ALVO)
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "carga", "tests")]
    for _n in _nomes:
        _rel = os.path.relpath(os.path.join(_pasta, _n), RAIZ).replace(os.sep, "/")
        if _rel.startswith(_ALVO + "/") or _n.startswith(_ALVO):
            erros.append("%s: a resposta da trilha nao fica no repositorio publico" % _rel)
        elif _n.endswith((".md", ".py", ".sh", ".txt", ".ipynb")):
            with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
                if "make " + _ALVO in _fh.read():
                    erros.append("%s: oferece make %s" % (_rel, _ALVO))

# a secao de ajuda que o «Travou?» manda ler tem de existir no curso
_titulos, _citadas = set(), []
for _pasta, _subs, _nomes in os.walk(RAIZ):
    _subs[:] = [s for s in _subs if s not in (".git", "__pycache__", "saida", "trabalho",
                                              "chamados", "dados", "tests")]
    for _n in _nomes:
        if not _n.endswith((".md", ".py")):
            continue
        with open(os.path.join(_pasta, _n), encoding="utf-8", errors="ignore") as _fh:
            _txt = _fh.read()
        if _n.endswith(".md"):
            _titulos |= {re.sub(r"^#{1,6}\s+\W*", "", l).strip()
                         for l in _txt.splitlines() if re.match(r"#{1,6}\s", l)}
        _citadas += [(os.path.relpath(os.path.join(_pasta, _n), RAIZ), c)
                     for c in re.findall(r"Leia o «([^»]+)» d[oa] ", _txt)]
for _arq, _nome in _citadas:
    if _nome not in _titulos:
        erros.append("%s: manda ler «%s», que nao e titulo de secao do curso" % (_arq, _nome))

print("links: %d   comandos make: %d" % (n_links, n_make))
if erros:
    for e in erros:
        print("%sX%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%sOK Documentacao consistente.%s" % (V, F))
