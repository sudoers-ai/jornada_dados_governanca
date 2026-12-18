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
     o seu artefato-esqueleto e o seu gabarito.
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

# 5. cada etapa tem roteiro, esqueleto e gabarito -------------------------
ETAPA_ART = {
    1: ("governanca/inventario.yaml", "gabarito/inventario.yaml"),
    2: ("governanca/glossario.yaml", "gabarito/glossario.yaml"),
    3: ("governanca/catalogo.yaml", "gabarito/catalogo.yaml"),
    4: ("contratos/vendas_pedidos.yaml", "gabarito/vendas_pedidos.yaml"),
    5: ("governanca/sla.yaml", "gabarito/sla.yaml"),
    6: ("qualidade/regras.yaml", "gabarito/regras.yaml"),
    7: ("lgpd/classificacao.yaml", "gabarito/classificacao.yaml"),
    8: ("ia/liberacao.yaml", "gabarito/liberacao.yaml"),
}
import glob
for n, (art, gab) in ETAPA_ART.items():
    if not glob.glob(os.path.join(RAIZ, "trilha", "%02d_*" % n, "README.md")):
        erros.append("etapa %d: falta a pasta de roteiro trilha/%02d_*/README.md" % (n, n))
    for p in (art, gab):
        if not os.path.exists(os.path.join(RAIZ, p)):
            erros.append("etapa %d: falta o arquivo %s" % (n, p))

print("links: %d   comandos make: %d" % (n_links, n_make))
if erros:
    for e in erros:
        print("%sX%s %s" % (R, F, e))
    print("%s%d problema(s).%s" % (R, len(erros), F))
    sys.exit(1)
print("%sOK Documentacao consistente.%s" % (V, F))
