# -*- coding: utf-8 -*-
"""
Os chamados do dia a dia: um problema de verdade, criado no seu ambiente.

    make cenario c=j1     abre o chamado j1 (cria o problema e mostra o pedido)
    make dica c=j1        a próxima dica (são 3: onde olhar, o que está errado, como resolver)
    make conferir c=j1    resolveu? sem estragar o resto?
    make cenarios         os chamados: abertos, resolvidos e as dicas vistas
    make cenario c=0      desfaz os chamados abertos (os seus arquivos ficam)

Cada chamado é uma pasta em cenarios/<c>/:

    chamado.md            o pedido: '# Título' e '**De:** quem pediu'
    dica1.md a dica3.md   as dicas
    consulta.sql          o problema: vira chamados/<c>.sql, o arquivo que o aluno corrige
    desfazer.sql          apaga o que o chamado criou (schema chamados)
    conferir.sql          devolve linhas (ok, texto): o que precisa estar certo.
                          As linhas '-- objeto: schema.nome' dizem o que tem que existir.

O repositório não sabe de tokens: o relógio e os tokens de conhecimento são da Jornada.
O estado fica em .cenarios.json (fora do git).
"""
import datetime
import json
import os
import re
import shutil
import sys

from liga.banco import RAIZ, V, A, R, C, N, F, conexao_dw

PASTA = os.path.join(RAIZ, "cenarios")
TRABALHO = os.path.join(RAIZ, "chamados")
ESTADO = os.path.join(RAIZ, ".cenarios.json")
ORDEM = ["j1", "j2", "j3", "p1", "p2", "p3", "s1", "s2", "s3"]
NIVEIS = [("j", "Junior"), ("p", "Pleno"), ("s", "Senior")]
DICAS = 3


def existentes():
    return [c for c in ORDEM if os.path.isfile(os.path.join(PASTA, c, "chamado.md"))]


def ler(c, nome):
    with open(os.path.join(PASTA, c, nome), encoding="utf-8") as f:
        return f.read()


def titulo(c):
    return next((l[2:].strip() for l in ler(c, "chamado.md").splitlines() if l.startswith("# ")), c)


def para_terminal(md):
    linhas = []
    for l in md.strip().splitlines():
        if re.match(r"^\s*<!--.*-->\s*$", l):  # marcador HTML (ex.: dos videos): so o GitHub mostra
            continue
        if l.startswith("# "):
            l = N + l[2:].strip() + F
        elif l.startswith("## "):
            l = N + l[3:].strip() + F
        elif l.startswith(">"):
            l = C + "|" + F + l[1:]
        l = re.sub(r"\*\*(.+?)\*\*", N + r"\1" + F, l)
        l = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", l)
        linhas.append("  " + l.replace(chr(96), ""))
    return "\n".join(linhas)


def estado():
    try:
        with open(ESTADO, encoding="utf-8") as f:
            e = json.load(f)
    except (OSError, ValueError):
        e = {}
    for k in ("abertos", "resolvidos", "dicas"):
        e.setdefault(k, {})
    return e


def gravar(e):
    with open(ESTADO, "w", encoding="utf-8") as f:
        json.dump(e, f, ensure_ascii=False, indent=2)
        f.write("\n")


def agora():
    return datetime.datetime.now().replace(microsecond=0).isoformat()


def arquivo_do_aluno(c):
    return os.path.join(TRABALHO, c + ".sql")


def desconhecido(c):
    print("%sX Chamado desconhecido: %s.%s Os que existem: %s" % (R, c, F, ", ".join(existentes()) or "nenhum"))
    return 1


def executar_arquivo(cur, caminho):
    with open(caminho, encoding="utf-8") as f:
        cur.execute(f.read())


def erro_curto(e):
    return str(getattr(e, "pgerror", None) or e).strip().splitlines()[0][:200]


def checar(cur, caminho):
    with open(caminho, encoding="utf-8") as f:
        cur.execute(f.read())
    return [(bool(ok), str(texto)) for ok, texto in cur.fetchall()]


def objetos(c):
    return re.findall(r"^--\s*objeto:\s*(\S+)", ler(c, "conferir.sql"), re.M)


def abrir(c):
    e = estado()
    if c == "0":
        if not e["abertos"]:
            print("  Nenhum chamado aberto. Para ver todos: make cenarios")
            return 0
        con = conexao_dw()
        try:
            cur = con.cursor()
            for x in list(e["abertos"]):
                if os.path.isfile(os.path.join(PASTA, x, "desfazer.sql")):
                    executar_arquivo(cur, os.path.join(PASTA, x, "desfazer.sql"))
        finally:
            con.close()
        print("%sOK Desfeito(s): %s.%s Os seus arquivos em chamados/ continuam la." % (V, ", ".join(e["abertos"]), F))
        e["abertos"] = {}
        gravar(e)
        return 0
    if c not in existentes():
        return desconhecido(c)

    os.makedirs(TRABALHO, exist_ok=True)
    destino = arquivo_do_aluno(c)
    original = ler(c, "consulta.sql")
    guardado = None
    if os.path.isfile(destino):
        with open(destino, encoding="utf-8") as f:
            if f.read() != original:
                guardado = os.path.join(TRABALHO, c + ".anterior.sql")
                shutil.copyfile(destino, guardado)
    with open(destino, "w", encoding="utf-8") as f:
        f.write(original)

    con = conexao_dw()
    try:
        cur = con.cursor()
        cur.execute("DROP SCHEMA IF EXISTS chamados CASCADE; CREATE SCHEMA chamados")
        executar_arquivo(cur, destino)
    except Exception as erro:
        print("%sX Nao consegui criar o chamado %s:%s %s" % (R, c, F, erro_curto(erro)))
        print("   O ambiente esta carregado? Veja com: make status")
        return 1
    finally:
        con.close()

    e["abertos"][c] = agora()
    e["resolvidos"].pop(c, None)
    gravar(e)
    print()
    print(para_terminal(ler(c, "chamado.md")))
    print()
    print("  %sO seu arquivo:%s chamados/%s.sql" % (N, F, c))
    if guardado:
        print("  %s   A versao que voce tinha ficou em chamados/%s.anterior.sql%s" % (C, c, F))
    print("  %sRecriar:%s   make sql f=chamados/%s.sql" % (N, F, c))
    print("  %sConferir:%s  make conferir c=%s" % (N, F, c))
    print("  %sTravou?%s    make dica c=%s" % (N, F, c))
    print()
    print("%sOK Chamado %s aberto.%s" % (V, c, F))
    return 0


def dica(c):
    if c not in existentes():
        return desconhecido(c)
    e = estado()
    if c not in e["abertos"] and c not in e["resolvidos"]:
        print("%sX Abra o chamado primeiro:%s make cenario c=%s" % (R, F, c))
        return 1
    vistas = int(e["dicas"].get(c) or 0)
    if vistas >= DICAS:
        print("  Voce ja viu as %d dicas. Aqui estao de novo:\n" % DICAS)
        for n in range(1, DICAS + 1):
            print(para_terminal(ler(c, "dica%d.md" % n)) + "\n")
        return 0
    n = vistas + 1
    print()
    print(para_terminal(ler(c, "dica%d.md" % n)))
    print()
    e["dicas"][c] = n
    gravar(e)
    resto = DICAS - n
    print("  %s(dica %d de %d%s)%s" % (C, n, DICAS, "; a proxima: make dica c=%s" % c if resto else "", F))
    return 0


def listar():
    e = estado()
    tem = existentes()
    print()
    print("  %sChamados do dia a dia%s  %s(abra um com: make cenario c=j1)%s" % (N, F, C, F))
    for letra, nome in NIVEIS:
        deste = [c for c in tem if c[0] == letra]
        print()
        if not deste:
            print("  %s  %s(ainda nao chegaram)%s" % (nome, C, F))
            continue
        print("  " + nome)
        for c in deste:
            if c in e["resolvidos"]:
                situacao = V + "OK resolvido" + F
            elif c in e["abertos"]:
                situacao = A + "aberto" + F
            else:
                situacao = C + "-" + F
            d = int(e["dicas"].get(c) or 0)
            dicas = (" - %d dica%s" % (d, "s" if d > 1 else "")) if d else ""
            print("    %s  %-58s %s%s" % (c, titulo(c)[:58], situacao, dicas))
    print()
    return 0


def conferir(c):
    if c not in existentes():
        return desconhecido(c)
    e = estado()
    if c not in e["abertos"]:
        print("%sX O chamado %s nao esta aberto. Abra com: make cenario c=%s%s" % (R, c, c, F))
        return 1
    con = conexao_dw()
    try:
        cur = con.cursor()
        falhas = [t for ok, t in checar(cur, os.path.join(PASTA, "guarda.sql")) if not ok]
        if falhas:
            for t in falhas:
                print("  %sX%s %s" % (R, F, t))
            print("%sX Os dados base mudaram: o chamado se resolve no schema chamados, sem mexer no resto.%s" % (R, F))
            return 1
        for obj in objetos(c):
            cur.execute("SELECT to_regclass(%s)", (obj,))
            if cur.fetchone()[0] is None:
                print("%sX %s nao existe. Recrie com: make sql f=chamados/%s.sql%s" % (R, obj, c, F))
                return 1
        try:
            linhas = checar(cur, os.path.join(PASTA, c, "conferir.sql"))
        except Exception as erro:
            print("  %s%s%s" % (C, erro_curto(erro), F))
            print("%sX Nao consegui conferir: confira o seu chamados/%s.sql.%s" % (R, c, F))
            return 1
    finally:
        con.close()

    print()
    print("  %s%s%s - %s" % (N, c, F, titulo(c)))
    for ok, texto in linhas:
        print("  %s %s" % (V + "OK" + F if ok else R + "X" + F, texto))
    print()
    ruins = [t for ok, t in linhas if not ok]
    if ruins:
        print("%sX Ainda nao: %s%s" % (R, ruins[0], F))
        return 1
    e["resolvidos"][c] = agora()
    gravar(e)
    print("%sOK Chamado %s resolvido.%s" % (V, c, F))
    return 0


def main(args):
    cmd, c = (args + ["", ""])[:2]
    c = c.strip().lower()
    if cmd == "abrir" and c:
        return abrir(c)
    if cmd == "dica" and c:
        return dica(c)
    if cmd == "conferir" and c:
        return conferir(c)
    if cmd == "listar":
        return listar()
    print("uso: python -m liga.cenarios abrir|dica|conferir <c> | listar")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
