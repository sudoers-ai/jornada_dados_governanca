# A auditoria quer uma bateria de testes do cadastro

**De:** A Fera, da Especialista em Dados (a pedido da Auditoria)

A auditoria quer um painel que, a qualquer momento, diga se o cadastro de
clientes esta saudavel: uma linha por teste, verde ou vermelho. Nao basta um
numero solto -- eles querem ver cada dimensao de qualidade separada:
completude, validade, unicidade, consistencia e atualidade.

Monte a visao `chamados.testes_qualidade` sobre `chamados.cadastro_q`, com um
teste por dimensao. A UF valida esta em `chamados.uf_valida`; a data de
referencia da Liga (a "foto") e `gov.ref()` -- nao use o relogio da maquina, se
nao o teste muda de resultado conforme o dia.

**Esta resolvido quando:** a bateria tem um teste para cada uma das cinco
dimensoes, fica toda verde com os dados limpos, e cada teste fica vermelho
quando o defeito da sua dimensao aparece.

## Como resolver

Chamado Senior: voce decide os testes, os limites e como medir cada dimensao.

1. Veja os dados: `SELECT * FROM chamados.cadastro_q;` e as UFs validas em
   `chamados.uf_valida`.
2. Para cada dimensao, escreva uma linha com `teste`, `dimensao`, `ok` (booleano)
   e `detalhe`.
3. Monte a visao em `chamados/s3.sql`, rode `make sql f=chamados/s3.sql` e
   depois `make conferir c=s3`.
