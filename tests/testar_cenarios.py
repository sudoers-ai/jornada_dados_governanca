# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria:

    make testar-cenarios            abre, reprova, pede as dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e tambem: reabre o chamado, aplica cada
                                    PASTA/<c>.errada*.sql (tem que REPROVAR) e, por
                                    fim, PASTA/<c>.sql (tem que PASSAR)

As solucoes NAO ficam neste repositorio (publico). O estado do aluno
(.cenarios.json e a pasta chamados/) e guardado antes e devolvido no fim.
"""
import contextlib
import io
import os
import re
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios
from liga.banco import R, V, F, conexao_dw

ANSI = re.compile(r"\x1b\[[0-9;]*m")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [l.strip() for l in ANSI.sub("", buf.getvalue()).splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def aplicar_sql(caminho):
    con = conexao_dw()
    try:
        with open(caminho, encoding="utf-8") as f:
            con.cursor().execute(f.read())
    finally:
        con.close()


def chamados_schema():
    con = conexao_dw()
    try:
        cur = con.cursor()
        cur.execute("SELECT count(*) FROM information_schema.tables WHERE table_schema='chamados'")
        return cur.fetchone()[0]
    finally:
        con.close()


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)

    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %sX %s: %s%s" % (R, c, texto, F))

    try:
        rodar("abrir", "0")
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "consulta.sql", "desfazer.sql", "conferir.sql"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            cod, _ = rodar("conferir", c)
            if cod == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            if cod != 0:
                falhou(c, "nao abriu: " + ultima)
                continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("X"):
                falhou(c, "a conferencia passou sem resolver")
            else:
                print("  %sOK%s %s reprova o problema" % (V, F, c))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                pasta = os.path.join(RAIZ, solucoes)
                for errada in sorted(f for f in os.listdir(pasta)
                                     if f.startswith(c + ".errada") and f.endswith(".sql")):
                    rodar("abrir", c)                      # reabre: volta ao problema
                    aplicar_sql(os.path.join(pasta, errada))
                    cod, _ = rodar("conferir", c)
                    if cod == 0:
                        falhou(c, "a solucao errada %s passou" % errada)
                    else:
                        print("  %sOK%s %s reprova %s" % (V, F, c, errada))
                sol = os.path.join(pasta, c + ".sql")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol)
                    continue
                rodar("abrir", c)
                aplicar_sql(sol)
                cod, ultima = rodar("conferir", c)
                if cod != 0:
                    falhou(c, "a solucao nao passou: " + ultima)
                else:
                    print("  %sOK%s %s aprova a solucao" % (V, F, c))
        rodar("abrir", "0")
        if chamados_schema():
            falhou("c=0", "o desfazer deixou objetos no schema chamados")
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%sX %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%sOK %d chamado(s) testados%s.%s" % (V, len(cenarios.existentes()), " com as solucoes" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
