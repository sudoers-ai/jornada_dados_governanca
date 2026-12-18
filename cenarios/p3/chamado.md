# O mesmo cliente entrou duas vezes na campanha

**De:** Marketing

Mandamos uma campanha e varios clientes reclamaram que receberam a mesma
mensagem duas vezes. A lista saiu de `chamados.contatos`, e a visao
`chamados.duplicados` (que deveria apontar os repetidos) nao pegou esses casos.
O mesmo cliente aparece com o CPF escrito de jeitos diferentes: um com ponto e
traco, outro so com numeros.

Descubra por que a deduplicacao deixa passar o mesmo cliente e conserte a
regra para enxergar o repetido mesmo com a pontuacao diferente.

**Esta resolvido quando:** a visao aponta exatamente os contatos repetidos (o
mesmo CPF, com ou sem pontuacao), sem marcar como repetido quem e unico.

## Como resolver

Chamado Pleno: o pedido traz o sintoma, e a causa e sua para descobrir.

1. Veja os contatos: `SELECT id, nome, cpf FROM chamados.contatos ORDER BY id;`
2. Repare nos CPFs que sao o mesmo numero escrito de formas diferentes.
3. Conserte a regra em `chamados/p3.sql`, rode `make sql f=chamados/p3.sql` e
   depois `make conferir c=p3`.
