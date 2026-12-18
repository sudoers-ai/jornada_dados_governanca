# Etapa 8 - Pronto para a IA?

> [README principal](../../README.md) · Etapa 8 de 8 · artefato: `ia/liberacao.yaml`

Uma IA vai ler os dados da Liga. Antes de liberar, a governança junta tudo:
cada dado precisa de **dono** (etapa 1), **permissão** e **classificação
adequada** (etapa 7). O que não passa nessa porta não entra.

## O que você vai fazer

Listar o que a IA pode ler (`ia/liberacao.yaml`). Cada item precisa de uma
tabela com dono no inventário, `permissao: true` e uma classificação que
permita o uso: dado confidencial ou restrito só entra com `mascarado: true`.

## Sua vez

Abra `ia/liberacao.yaml` e monte a liberação. Depois:

```bash
make liberar-ia   # mostra o aprovado e o bloqueado, com o motivo
```

## Como saber que deu certo

```bash
make conferir e=8
```

A prova: **nenhum dado sem dono ou sem permissão é liberado**. Se você liberar o
CPF cru, ou uma tabela sem dono, a porta barra e a conferência reprova.

## Travou?

`make gabarito e=8` aplica a liberação de referência.

## Aula no canal

- [A História do Bit, Cap. 08 - A Era da Inteligencia (quando os sistemas comecaram a decidir)](https://www.youtube.com/watch?v=ocJKaszdTgA)
