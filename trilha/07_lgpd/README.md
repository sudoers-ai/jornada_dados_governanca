# Etapa 7 - Dados sensiveis e LGPD

> [README principal](../../README.md) · Etapa 7 de 8 · artefatos: `lgpd/classificacao.yaml` e `lgpd/perfis.sql`

O CPF, o e-mail e o telefone do cliente sao dados pessoais. Governanca aqui e
**classificar** o que e sensivel e garantir que **cada perfil ve so o que pode**.

> Todo CPF, e-mail e telefone deste ambiente e SINTETICO (gerado). Nenhum dado
> real de pessoa existe aqui.

## O que voce vai fazer

1. Classificar cada coluna do cadastro (`lgpd/classificacao.yaml`): a classe
   (publica, interna, confidencial, restrita) e se e dado pessoal.
2. Criar o acesso minimo (`lgpd/perfis.sql`): o `perfil_marketing` e uma visao
   `gov.vw_clientes_marketing` sem CPF, e-mail nem telefone, sem dar ao marketing
   acesso a tabela crua.

> A base legal (art. 7 da LGPD) e decisao do Juridico/Privacidade. Na duvida,
> escreva "a validar com Juridico", nunca invente enquadramento.

## Sua vez

Preencha a classificacao e escreva o `lgpd/perfis.sql`. Depois:

```bash
make sql f=lgpd/perfis.sql
```

## Como saber que deu certo

```bash
make conferir e=7
```

A prova: **cada perfil ve so o que pode**. O `perfil_marketing` le a visao
minima, mas e barrado no CPF da tabela crua; e o CPF esta classificado como dado
pessoal restrito.

## Travou?

`make gabarito e=7` preenche a classificacao e aplica o `perfis.sql` de
referencia.
