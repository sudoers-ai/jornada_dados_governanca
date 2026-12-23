# Etapa 4 - O contrato de dados

> [README principal](../../README.md) · Etapa 4 de 8 · artefato: `contratos/vendas_pedidos.yaml`

O time de vendas produz os pedidos; o time de dados consome. Quando vendas muda
uma coluna sem avisar, a carga quebra. O **contrato de dados** é o acordo entre
os dois: o esquema, a semântica e a versão.

## O que você vai fazer

Escrever o contrato da tabela `public.pedidos` (a origem, no transacional): as
colunas e seus tipos, quais são obrigatórias, a semântica das colunas chave, os
responsáveis (produtor e consumidor) e a versão.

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

A prova: **uma mudança de esquema sem aviso e barrada**. O `make validar-contrato`
compara o contrato com a tabela real; se o contrato não descreve todas as colunas
obrigatórias da origem, ou declara um tipo errado, reprova.

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ e erros comuns» do curso, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Data Modeling 02 - DER e ambiente transacional](https://www.youtube.com/watch?v=_fgJFmmQVaU)
- [Data Modeling 03 - Entendendo o transacional e suas limitações na modelagem analítica](https://www.youtube.com/watch?v=5o1Dxz91rKY)
- [Contrato de Dados  Evite Problemas e Colabore Melhor](https://www.youtube.com/shorts/34VocKcma38) — corte rápido
<!-- videos:fim -->
