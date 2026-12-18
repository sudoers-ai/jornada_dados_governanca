# Etapa 3 - O catalogo e a linhagem

> [README principal](../../README.md) · Etapa 3 de 8 · artefato: `governanca/catalogo.yaml`

Quando o painel mostra um numero estranho, a primeira pergunta e: **de onde vem
essa coluna?** O catalogo responde com metadados (tecnicos e de negocio) e com a
**linhagem**: o caminho da coluna do painel ate a coluna de origem.

## O que voce vai fazer

Documentar tres colunas do painel (`faturamento_mensal`, `clientes_ativos`,
`peso_medio_diario`): o que significam, o tipo tecnico e a linhagem, salto a
salto, ate o transacional.

## Sua vez

Abra `governanca/catalogo.yaml`. Para cada coluna, escreva a
`descricao_negocio`, o `tipo_tecnico` e a `linhagem` como uma lista de saltos no
formato `dw:schema.tabela.coluna` (no Data Warehouse) ou
`oltp:schema.tabela.coluna` (no transacional, a origem). A linhagem tem que
**chegar ao transacional**.

Gere as paginas do catalogo:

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

`make gabarito e=3` preenche o catalogo de referencia.

## Aula no canal

- [Data Modeling 06 - Construindo meu Data Warehouse](https://www.youtube.com/watch?v=7iB8tvWbVpw)

- [Data Modeling 07 - O poder do ETL e do SQL para manipular os dados](https://www.youtube.com/watch?v=DHinno_tFmc)
