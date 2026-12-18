# O fornecedor mudou a coluna sem avisar

**De:** Capitao Manza, do Comercial

O painel de faturamento parou de fechar com a origem desde a última carga. O
fornecedor dos pedidos (o time de vendas) entregou a tabela de hoje em
`chamados.pedidos_fornecedor`, e o `make validar-contrato` começou a acusar
divergência: o contrato `chamados.contrato_pedidos` (versão em
`chamados.contrato_versao`) não descreve mais o que chega.

Alguém mexeu no esquema sem subir a versão e sem avisar quem consome. Descubra
o que mudou, atualize o contrato para refletir a tabela de verdade e trate a
versão como manda a regra de mudanças.

**Está resolvido quando:** o contrato descreve exatamente as colunas que o
fornecedor entrega hoje, sem prometer nenhuma que sumiu, e a versão subiu
porque a mudança quebra quem consome.

## Como resolver

Chamado Pleno: o pedido traz o sintoma, e a causa é sua para descobrir.

1. Compare as colunas de `chamados.pedidos_fornecedor` com as linhas de
   `chamados.contrato_pedidos`. O que entrou? O que saiu de nome?
2. Edite `chamados/p1.sql`: deixe o contrato igual a tabela real e ajuste a
   versão em `chamados.contrato_versao`.
3. Rode `make sql f=chamados/p1.sql` e depois `make conferir c=p1`.
