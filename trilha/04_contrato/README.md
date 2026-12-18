# Etapa 4 - O contrato de dados

> [README principal](../../README.md) · Etapa 4 de 8 · artefato: `contratos/vendas_pedidos.yaml`

O time de vendas produz os pedidos; o time de dados consome. Quando vendas muda
uma coluna sem avisar, a carga quebra. O **contrato de dados** e o acordo entre
os dois: o esquema, a semantica e a versao.

## O que voce vai fazer

Escrever o contrato da tabela `public.pedidos` (a origem, no transacional): as
colunas e seus tipos, quais sao obrigatorias, a semantica das colunas chave, os
responsaveis (produtor e consumidor) e a versao.

## Sua vez

Abra `contratos/vendas_pedidos.yaml`. Veja o esquema real da origem:

```bash
make psql
\d public.pedidos
```

(Troque o banco para o transacional com `\c liga_sudoers` antes.) Declare cada
coluna com `tipo` e `obrigatorio`, e a `semantica` de `id`, `valor_total` e
`dt_venda`. Use `versao` no formato semver (ex.: `1.0.0`).

Valide o contra a origem:

```bash
make validar-contrato
```

## Como saber que deu certo

```bash
make conferir e=4
```

A prova: **uma mudanca de esquema sem aviso e barrada**. O `make validar-contrato`
compara o contrato com a tabela real; se o contrato nao descreve todas as colunas
obrigatorias da origem, ou declara um tipo errado, reprova.

## Travou?

`make gabarito e=4` aplica o contrato de referencia.

## Aula no canal

- [Data Modeling 02 - DER e ambiente transacional](https://www.youtube.com/watch?v=_fgJFmmQVaU)

- [Data Modeling 03 - Entendendo o transacional e suas limitacoes](https://www.youtube.com/watch?v=5o1Dxz91rKY)
