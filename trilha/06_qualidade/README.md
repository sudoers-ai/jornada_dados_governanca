# Etapa 6 - Perfil e regras de qualidade

> [README principal](../../README.md) · Etapa 6 de 8 · artefato: `qualidade/regras.yaml`

Aqui a governanca **define as regras** de qualidade por dimensao. A implementacao
(nos pipelines) e o monitoramento (em operacao) sao de outras disciplinas; aqui
se diz o que e um defeito.

## O que voce vai fazer

Escrever regras, por dimensao, sobre o cadastro de clientes
(`gov.clientes_cadastro`), de modo que elas reencontrem **todos os defeitos
plantados**. Tipos de regra disponiveis:

- `nao_nulo` (completude), `unico` (unicidade), `nao_futuro` (atualidade);
- `formato` com `parametros.regex` (validade);
- `dominio` com `parametros.valores` (consistencia).

## Sua vez

Abra `qualidade/regras.yaml`. Olhe o cadastro e descubra os defeitos:

```bash
make psql
SELECT * FROM gov.clientes_cadastro WHERE cpf IS NULL;
make qualidade   # roda as suas regras e lista o que acharam
```

## Como saber que deu certo

```bash
make conferir e=6
```

A prova: **os defeitos plantados sao todos encontrados**. Falta uma dimensao?
Fica um defeito sem regra, e a conferencia reprova.

## Travou?

`make gabarito e=6` aplica as regras de referencia.
