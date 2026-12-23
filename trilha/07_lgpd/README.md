# Etapa 7 - Dados sensíveis e LGPD

> [README principal](../../README.md) · Etapa 7 de 8 · artefatos: `lgpd/classificacao.yaml` e `lgpd/perfis.sql`

O CPF, o e-mail e o telefone do cliente são dados pessoais. Governança aqui é
**classificar** o que é sensível e garantir que **cada perfil vê só o que pode**.

> Todo CPF, e-mail e telefone deste ambiente é SINTÉTICO (gerado). Nenhum dado
> real de pessoa existe aqui.

## O que você vai fazer

1. Classificar cada coluna do cadastro (`lgpd/classificacao.yaml`): a classe
   (pública, interna, confidencial, restrita) e se é dado pessoal.
2. Criar o acesso mínimo (`lgpd/perfis.sql`): o `perfil_marketing` é uma visão
   `gov.vw_clientes_marketing` sem CPF, e-mail nem telefone, sem dar ao marketing
   acesso a tabela crua.

> A base legal (art. 7 da LGPD) é decisão do Jurídico/Privacidade. Na dúvida,
> escreva "a validar com Jurídico", nunca invente enquadramento.

## Sua vez

Preencha a classificação e escreva o `lgpd/perfis.sql`. Depois:

```bash
make sql f=lgpd/perfis.sql
```

## Como saber que deu certo

```bash
make conferir e=7
```

A prova: **cada perfil vê só o que pode**. O `perfil_marketing` lê a visão
mínima, mas é barrado no CPF da tabela crua; e o CPF está classificado como dado
pessoal restrito.

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ e erros comuns» do curso, rode `make conferir e=7` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
