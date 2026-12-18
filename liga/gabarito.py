# -*- coding: utf-8 -*-
"""
Aplica a RESPOSTA pronta de uma etapa:  make gabarito e=N

Copia o artefato de gabarito/ para o lugar onde o aluno trabalha. Na etapa 7,
tambem roda o lgpd/perfis.sql (que cria os perfis e a visao de dados minimos).
E o mesmo papel do modelagem/gabarito do piloto: destrava quem ficou preso.
"""
import os
import shutil
import sys

from liga.banco import C, F, R, RAIZ, V, conexao_dw

# etapa -> (arquivo de gabarito, destino do aluno)
MAPA = {
    1: ("gabarito/inventario.yaml",     "governanca/inventario.yaml"),
    2: ("gabarito/glossario.yaml",      "governanca/glossario.yaml"),
    3: ("gabarito/catalogo.yaml",       "governanca/catalogo.yaml"),
    4: ("gabarito/vendas_pedidos.yaml", "contratos/vendas_pedidos.yaml"),
    5: ("gabarito/sla.yaml",            "governanca/sla.yaml"),
    6: ("gabarito/regras.yaml",         "qualidade/regras.yaml"),
    7: ("gabarito/classificacao.yaml",  "lgpd/classificacao.yaml"),
    8: ("gabarito/liberacao.yaml",      "ia/liberacao.yaml"),
}


def aplicar(n):
    if n not in MAPA:
        print("%sX%s nao conheco a etapa %s. As que tem gabarito: %s"
              % (R, F, n, ", ".join(str(k) for k in MAPA)))
        return 1
    origem, destino = MAPA[n]
    shutil.copyfile(os.path.join(RAIZ, origem), os.path.join(RAIZ, destino))
    print("%sOK%s etapa %d: %s preenchido a partir de %s" % (V, F, n, destino, origem))
    if n == 7:
        perfil_gab = os.path.join(RAIZ, "gabarito", "perfis.sql")
        perfil_dst = os.path.join(RAIZ, "lgpd", "perfis.sql")
        shutil.copyfile(perfil_gab, perfil_dst)
        con = conexao_dw()
        try:
            with open(perfil_dst, encoding="utf-8") as fh:
                con.cursor().execute(fh.read())
            print("%sOK%s lgpd/perfis.sql aplicado (perfis e visao de dados minimos criados)" % (V, F))
        finally:
            con.close()
    return 0


def main(args):
    n = None
    for a in args:
        a = a.replace("e=", "")
        if a.isdigit():
            n = int(a)
    if n is None:
        print("uso: make gabarito e=N   (N de 1 a 8)")
        return 2
    return aplicar(n)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
