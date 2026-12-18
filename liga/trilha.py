# -*- coding: utf-8 -*-
"""
Onde eu parei? Fiz certo?

    python -m liga.trilha status        -> make status
    python -m liga.trilha conferir N    -> make conferir e=N   (N de 0 a 8)

Os dois olham o ESTADO do ambiente (os bancos e os artefatos do aluno) e nao
alteram nada. As etapas 1 a 8 usam as conferencias de liga/gov.py.
"""
import sys

import psycopg2

from liga.banco import A, C, F, N, R, V, conexao_dw, um
from liga import gov

SERVICOS = ("postgres", "ferramentas")


def _dw():
    try:
        con = conexao_dw()
        return con, con.cursor()
    except psycopg2.OperationalError:
        return None, None


def _ambiente_ok(cur):
    """(carregado, resumo) do DW + gov."""
    try:
        pedidos = um(cur, "SELECT count(*) FROM public.fato_ciclo_pedido")
        clientes = um(cur, "SELECT count(*) FROM gov.clientes_cadastro")
        foto = um(cur, "SELECT max(dt_venda)::date FROM public.fato_pedidos")
    except psycopg2.Error:
        return False, ""
    if not pedidos or not clientes:
        return False, ""
    return True, "%s pedidos, %s clientes no cadastro, foto de %s" % (pedidos, clientes, foto)


def _etapa0(estados):
    rel = gov.Rel()
    if estados:
        if all(estados.get(s) in ("healthy", "running") for s in SERVICOS):
            rel.ok("os servicos estao no ar: %s" % ", ".join(SERVICOS))
        for s in SERVICOS:
            st = estados.get(s, "ausente")
            if st in ("healthy", "running"):
                continue
            if st == "starting":
                rel.erro("servico %s ainda iniciando: espere e confira de novo" % s)
            elif st == "ausente":
                rel.erro("servico %s nao foi criado (make subir)" % s)
            else:
                rel.erro("servico %s parado (%s): make subir (motivo: make logs s=%s)" % (s, st, s))
    con, cur = _dw()
    if cur is None:
        rel.erro("o PostgreSQL nao respondeu (make logs s=postgres; se precisar, make consertar)")
        return rel
    try:
        carregado, resumo = _ambiente_ok(cur)
        if carregado:
            rel.ok("ambiente carregado: %s" % resumo)
        else:
            rel.erro("o ambiente nao esta carregado (make subir, ou make carregar args=--limpar)")
    finally:
        con.close()
    return rel


def cmd_conferir(n, estados):
    print()
    print("%sConferindo a etapa %d - %s%s (%s)" % (N, n, gov.TITULO[n], F, gov.ROTEIRO[n]))
    print()
    rel = _etapa0(estados) if n == 0 else gov.ETAPAS[n]()
    for l in rel.render():
        print(l)
    print()
    seguinte = gov.ROTEIRO[n + 1] if n < gov.ULTIMA else "desafios/desafios.md"
    if rel.pend:
        print("%s%d item(ns) a corrigir.%s Cada X diz como resolver. Roteiro desta etapa: %s"
              % (R, len(rel.pend), F, gov.ROTEIRO[n]))
        print()
        return 1
    if n == gov.ULTIMA:
        print("%sOK Etapa %d conferida. Trilha completa! Agora os chamados: make cenarios%s" % (V, n, F))
    else:
        print("%sOK Etapa %d conferida.%s Roteiro seguinte: %s" % (V, n, F, seguinte))
    print()
    return 0


def cmd_status():
    print()
    con, cur = _dw()
    if cur is None:
        print("  %sO banco nao respondeu. Suba o ambiente: make subir%s" % (A, F))
        print()
        return 0
    try:
        carregado, resumo = _ambiente_ok(cur)
    finally:
        con.close()
    marca = lambda ok: ("%sOK%s" % (V, F)) if ok else ("%s--%s" % (C, F))
    print("  %s0 %-12s%s  %s %s" % (N, gov.CURTO[0], F, marca(carregado),
                                    resumo if carregado else "ambiente nao carregado (make subir)"))
    if not carregado:
        print()
        print("  %sSuba o ambiente e rode make status de novo.%s" % (A, F))
        print()
        return 0
    feitas = 0
    proxima = None
    for n in range(1, gov.ULTIMA + 1):
        try:
            rel = gov.ETAPAS[n]()
            ok = not rel.pend
        except Exception as e:                      # noqa: BLE001
            ok = False
        if ok:
            feitas += 1
            estado = "%sOK%s %s conferido" % (V, F, gov.ART[n])
        else:
            estado = "%s--%s %s" % (C, F, gov.CURTO[n])
            if proxima is None:
                proxima = n
        print("  %s%d %-12s%s  %s" % (N, n, gov.CURTO[n], F, estado))
    print()
    barra = "#" * feitas + "." * (gov.ULTIMA - feitas)
    print("  %s  %d de %d etapas conferidas" % (barra, feitas, gov.ULTIMA))
    if proxima is None:
        print("  %sTrilha completa. Agora os chamados: make cenarios%s" % (V, F))
    else:
        print("  %sContinue na etapa %d - %s%s   roteiro: %s"
              % (N, proxima, gov.TITULO[proxima], F, gov.ROTEIRO[proxima]))
    print("  %sO detalhe de uma etapa: make conferir e=N   (de 0 a %d)%s" % (C, gov.ULTIMA, F))
    print()
    return 0


def main():
    args = sys.argv[1:]
    if args[:1] == ["status"]:
        return cmd_status()
    if args[:1] == ["conferir"] and len(args) >= 2 and args[1].isdigit() and int(args[1]) <= gov.ULTIMA:
        estados = dict(p.split("=", 1) for p in args[2].split(",")) if len(args) > 2 and args[2] else {}
        return cmd_conferir(int(args[1]), estados)
    print("uso: python -m liga.trilha status | conferir N   (N de 0 a %d)" % gov.ULTIMA)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
