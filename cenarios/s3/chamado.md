# A auditoria quer uma bateria de testes do cadastro

**De:** A Fera, da Especialista em Dados (a pedido da Auditoria)

A auditoria quer um painel que, a qualquer momento, diga se o cadastro de
clientes está saudável: uma linha por teste, verde ou vermelho. Não basta um
número solto -- eles querem ver cada dimensão de qualidade separada:
completude, validade, unicidade, consistencia e atualidade.

Monte a visão `chamados.testes_qualidade` sobre `chamados.cadastro_q`, com um
teste por dimensão. A UF válida está em `chamados.uf_valida`; a data de
referência da Liga (a "foto") e `gov.ref()` -- não use o relógio da máquina, se
não o teste muda de resultado conforme o dia.

**Está resolvido quando:** a bateria tem um teste para cada uma das cinco
dimensões, fica toda verde com os dados limpos, e cada teste fica vermelho
quando o defeito da sua dimensão aparece.

## Como resolver

Chamado Sênior: você decide os testes, os limites e como medir cada dimensão.

1. Veja os dados: `SELECT * FROM chamados.cadastro_q;` e as UFs válidas em
   `chamados.uf_valida`.
2. Para cada dimensão, escreva uma linha com `teste`, `dimensao`, `ok` (booleano)
   e `detalhe`.
3. Monte a visão em `chamados/s3.sql`, rode `make sql f=chamados/s3.sql` e
   depois `make conferir c=s3`.
