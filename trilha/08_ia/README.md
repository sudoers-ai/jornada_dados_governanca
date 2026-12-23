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

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ e erros comuns» do curso, rode `make conferir e=8` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos e artigos desta etapa

- [Capítulo 08 — A Era da Inteligência: Quando os Sistemas Começaram a Decidir](https://www.youtube.com/watch?v=ocJKaszdTgA)
- [Governança de Machine Learning importa!](https://www.youtube.com/shorts/tRqdzuiGugA) — corte rápido
- [Capítulo 08 — A Era da Inteligência: Quando os Sistemas Começaram a Decidir](https://medium.com/@aquino.vale/cap%C3%ADtulo-08-a-era-da-intelig%C3%AAncia-quando-os-sistemas-come%C3%A7aram-a-decidir-2d597759678c) — artigo
<!-- videos:fim -->
