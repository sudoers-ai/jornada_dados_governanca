# -*- coding: utf-8 -*-
"""
Os numeros de referencia nao ficam escritos no repositorio: liga/referencia.json
guarda as casas decimais e um resumo com sal de cada um. A conferencia resume os
numeros vizinhos do que o aluno obteve, dentro da folga, e so fica sabendo o
esperado quando o aluno chega nele.

Alcance: isto tira o numero da vista, nao o torna segredo. Quem testar valores um
a um acha, sobretudo os inteiros pequenos.
"""
import hashlib
import math

VOLTAS = 20000      # cada palpite custa isso


def resumo(chave, texto):
    sal = ("governanca/etapa2/" + chave).encode("utf-8")        # fixo: o gerador repete byte a byte
    return hashlib.pbkdf2_hmac("sha256", texto.encode("utf-8"), sal, VOLTAS).hex()


def guardar(chave, texto):
    """O registro de um numero, a partir do texto que o banco devolve."""
    casas = len(texto.partition(".")[2])
    if casas > 2 or "%.*f" % (casas, float(texto)) != texto:
        raise ValueError("numero fora do formato esperado (ate 2 casas)")
    return {"casas": casas, "resumo": resumo(chave, texto)}


def achar(chave, guardado, x, folga=0.0):
    """O texto do numero guardado, se ele estiver a ate `folga` de x; senao None."""
    casas = guardado["casas"]
    escala = 10 ** casas
    if x is None or not math.isfinite(x * escala):
        return None
    meio, alcance = round(x * escala), int(folga * escala) + 1
    for k in range(meio - alcance, meio + alcance + 1):
        texto = "%.*f" % (casas, k / escala)
        if abs(x - float(texto)) <= folga and resumo(chave, texto) == guardado["resumo"]:
            return texto
    return None
