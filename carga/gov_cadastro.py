# -*- coding: utf-8 -*-
"""
Preenche gov.clientes_cadastro com CPF, e-mail e telefone SINTETICOS
(gerados pelo Faker com a semente 42) para os clientes do universo da Liga,
e PLANTA um conjunto fixo de defeitos de qualidade.

Nenhum dado real de pessoa existe aqui: tudo e inventado pelo gerador.
As datas e os defeitos sao fixos, para a conferencia ser igual em qualquer
maquina. Roda dentro do container `ferramentas` (chamado pelo carregar.sh).
"""
import os
import sys
from datetime import date, timedelta

import psycopg2
from faker import Faker

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)
from gerador.liga_sudoers_gen import gerar_universo  # noqa: E402

REF = date(2026, 9, 1)

# Defeitos plantados: (id do cliente, coluna, dimensao). A etapa 6 tem que
# reencontrar TODOS. Sao 8 celulas defeituosas, em 5 dimensoes.
DEFEITOS = [
    (7,   "cpf",         "completude"),
    (123, "cpf",         "completude"),
    (200, "cpf",         "unicidade"),
    (15,  "email",       "validade"),
    (16,  "email",       "validade"),
    (42,  "telefone",    "validade"),
    (88,  "uf",          "consistencia"),
    (300, "dt_cadastro", "atualidade"),
]
IDS_DEFEITO = {(d[0], d[1]): d[2] for d in DEFEITOS}


def main():
    conn = psycopg2.connect(host=os.getenv("PGHOST", "postgres"), dbname="liga_sudoers_dw",
                            user="sudoers", password="password")
    cur = conn.cursor()
    u = gerar_universo()
    fake = Faker("pt_BR")
    Faker.seed(42)

    cur.execute("TRUNCATE gov.clientes_cadastro, gov.defeitos_plantados")

    ufs = ("SP", "MG", "RJ", "SP", "SP", "MG", "RJ", "SP")
    cpf_de = {}
    linhas = []
    for i, p in enumerate(u.pessoas):
        cid = p["id"]
        cpf = fake.cpf().replace(".", "").replace("-", "")   # 11 digitos, sintetico
        email = ("%s@exemplo.test" % p["nome"].lower().replace(" ", ".")).replace("..", ".")
        telefone = "11" + "".join(fake.random_number(digits=9, fix_len=True).__str__())
        uf = ufs[i % len(ufs)]
        dt_cad = REF - timedelta(days=30 + (i * 7) % 500)
        consent = (i % 3 != 0)
        cpf_de[cid] = cpf

        # --- planta os defeitos ---
        if (cid, "cpf") in IDS_DEFEITO and IDS_DEFEITO[(cid, "cpf")] == "completude":
            cpf = None
        if (cid, "cpf") in IDS_DEFEITO and IDS_DEFEITO[(cid, "cpf")] == "unicidade":
            cpf = cpf_de.get(cid - 1)   # repete o CPF do cliente anterior
        if (cid, "email") in IDS_DEFEITO:
            email = email.replace("@", "_at_")               # e-mail invalido (sem @)
        if (cid, "telefone") in IDS_DEFEITO:
            telefone = "119999"                              # curto demais
        if (cid, "uf") in IDS_DEFEITO:
            uf = "XX"                                        # UF inexistente
        if (cid, "dt_cadastro") in IDS_DEFEITO:
            dt_cad = REF + timedelta(days=5)                 # cadastro no futuro

        linhas.append((cid, p["nome"], cpf, email, telefone, uf, dt_cad, consent))

    cur.executemany(
        "INSERT INTO gov.clientes_cadastro "
        "(id, nome, cpf, email, telefone, uf, dt_cadastro, consentimento_marketing) "
        "VALUES (%s,%s,%s,%s,%s,%s,%s,%s)", linhas)
    cur.executemany("INSERT INTO gov.defeitos_plantados (cliente_id, coluna, dimensao) "
                    "VALUES (%s,%s,%s)", DEFEITOS)
    conn.commit()
    cur.execute("SELECT count(*) FROM gov.clientes_cadastro")
    total = cur.fetchone()[0]
    print("     clientes_cadastro      %6d   (defeitos plantados: %d)" % (total, len(DEFEITOS)))
    conn.close()


if __name__ == "__main__":
    main()
