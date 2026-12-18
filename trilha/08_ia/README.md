# Etapa 8 - Pronto para a IA?

> [README principal](../../README.md) · Etapa 8 de 8 · artefato: `ia/liberacao.yaml`

Uma IA vai ler os dados da Liga. Antes de liberar, a governanca junta tudo:
cada dado precisa de **dono** (etapa 1), **permissao** e **classificacao
adequada** (etapa 7). O que nao passa nessa porta nao entra.

## O que voce vai fazer

Listar o que a IA pode ler (`ia/liberacao.yaml`). Cada item precisa de uma
tabela com dono no inventario, `permissao: true` e uma classificacao que
permita o uso: dado confidencial ou restrito so entra com `mascarado: true`.

## Sua vez

Abra `ia/liberacao.yaml` e monte a liberacao. Depois:

```bash
make liberar-ia   # mostra o aprovado e o bloqueado, com o motivo
```

## Como saber que deu certo

```bash
make conferir e=8
```

A prova: **nenhum dado sem dono ou sem permissao e liberado**. Se voce liberar o
CPF cru, ou uma tabela sem dono, a porta barra e a conferencia reprova.

## Travou?

`make gabarito e=8` aplica a liberacao de referencia.

## Aula no canal

- [A Historia do Bit, Cap. 08 - A Era da Inteligencia (quando os sistemas comecaram a decidir)](https://www.youtube.com/watch?v=ocJKaszdTgA)
