# Etapa 3 - O catálogo e a linhagem

> [README principal](../../README.md) · Etapa 3 de 8 · artefato: `governanca/catalogo.yaml`

Quando o painel mostra um número estranho, a primeira pergunta é: **de onde vem
essa coluna?** O catálogo responde com metadados (técnicos e de negócio) e com a
**linhagem**: o caminho da coluna do painel até a coluna de origem.

## O que você vai fazer

Documentar três colunas do painel (`faturamento_mensal`, `clientes_ativos`,
`peso_medio_diario`): o que significam, o tipo técnico e a linhagem, salto a
salto, até o transacional.

## Sua vez

Abra `governanca/catalogo.yaml`. Para cada coluna, escreva a
`descricao_negocio`, o `tipo_tecnico` e a `linhagem` como uma lista de saltos no
formato `dw:schema.tabela.coluna` (no Data Warehouse) ou
`oltp:schema.tabela.coluna` (no transacional, a origem). A linhagem tem que
**chegar ao transacional**.

Gere as paginas do catálogo:

```bash
make catalogo   # escreve saida/catalogo/index.md
```

## Como saber que deu certo

```bash
make conferir e=3
```

A prova: **da coluna do painel se chega a coluna de origem**, e cada salto aponta
para uma coluna que existe de verdade.

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ e erros comuns» do curso, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Data Modeling 06 - Construindo meu Data Warehouse (DW)](https://www.youtube.com/watch?v=7iB8tvWbVpw)
- [Data Modeling 07 - O Poder do ETL e do SQL para manipular os dados.](https://www.youtube.com/watch?v=DHinno_tFmc)
<!-- videos:fim -->
