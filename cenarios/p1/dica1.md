**Dica 1: onde olhar.** Liste as colunas que o fornecedor entrega e compare com o contrato:
`SELECT column_name FROM information_schema.columns WHERE table_schema='chamados' AND table_name='pedidos_fornecedor';`
e `SELECT coluna FROM chamados.contrato_pedidos;`. Qual nome esta so num lado?
