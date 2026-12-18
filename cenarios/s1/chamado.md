# O jurídico quer saber onde está o CPF do cliente

**De:** Jurídico e Privacidade da Liga

Um cliente pediu, pela LGPD, para saber onde a Liga guarda os dados dele. O
jurídico precisa de um mapa: toda tabela e coluna que guarda dado pessoal
(CPF, e-mail, telefone, nome), não só o cadastro oficial em `gov`, mas também
as cópias que foram parar em outros lugares (backups, exports para BI).

A resposta óbvia -- "está no cadastro de clientes" -- está incompleta: há cópias
espalhadas. Monte a visão `chamados.mapa_pessoal` que lista cada lugar com dado
pessoal. O `chamados.dicionario` já diz quais nomes de coluna são dado pessoal.

**Está resolvido quando:** o mapa cobre todo lugar com dado pessoal em `gov` e
nas cópias do schema `chamados`, inclui todo lugar que guarda CPF, e não lista
colunas que não são dado pessoal (um protocolo de 11 dígitos não é CPF).

## Como resolver

Chamado Sênior: o pedido traz a pergunta; a investigação e as decisões são suas.

1. Veja o que o jurídico considera dado pessoal: `SELECT * FROM chamados.dicionario;`
2. Procure essas colunas em todas as tabelas, não só no cadastro. O catálogo do
   banco está em `information_schema.columns`.
3. Monte a visão `chamados.mapa_pessoal(schema_nome, tabela, coluna, classe)` em
   `chamados/s1.sql`, rode `make sql f=chamados/s1.sql` e `make conferir c=s1`.
