# O juridico quer saber onde esta o CPF do cliente

**De:** Juridico e Privacidade da Liga

Um cliente pediu, pela LGPD, para saber onde a Liga guarda os dados dele. O
juridico precisa de um mapa: toda tabela e coluna que guarda dado pessoal
(CPF, e-mail, telefone, nome), nao so o cadastro oficial em `gov`, mas tambem
as copias que foram parar em outros lugares (backups, exports para BI).

A resposta obvia -- "esta no cadastro de clientes" -- esta incompleta: ha copias
espalhadas. Monte a visao `chamados.mapa_pessoal` que lista cada lugar com dado
pessoal. O `chamados.dicionario` ja diz quais nomes de coluna sao dado pessoal.

**Esta resolvido quando:** o mapa cobre todo lugar com dado pessoal em `gov` e
nas copias do schema `chamados`, inclui todo lugar que guarda CPF, e nao lista
colunas que nao sao dado pessoal (um protocolo de 11 digitos nao e CPF).

## Como resolver

Chamado Senior: o pedido traz a pergunta; a investigacao e as decisoes sao suas.

1. Veja o que o juridico considera dado pessoal: `SELECT * FROM chamados.dicionario;`
2. Procure essas colunas em todas as tabelas, nao so no cadastro. O catalogo do
   banco esta em `information_schema.columns`.
3. Monte a visao `chamados.mapa_pessoal(schema_nome, tabela, coluna, classe)` em
   `chamados/s1.sql`, rode `make sql f=chamados/s1.sql` e `make conferir c=s1`.
