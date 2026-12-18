# Direito ao esquecimento: apague o cliente de tudo

**De:** Juridico e Privacidade da Liga

Um cliente exerceu o direito ao esquecimento (LGPD). Precisamos remover os
dados pessoais dele de todos os lugares: o cadastro em `chamados.cadastro` e o
extrato que mandamos ao parceiro em `chamados.export_parceiro`. O cliente em
questao e o de `id = 7`.

Atencao: a Liga precisa manter o historico de pedidos (`chamados.pedidos`) para
contabilidade -- entao e anonimizar, NAO apagar: as linhas ficam, mas sem o dado
pessoal. Escreva o procedimento `chamados.anonimizar(p_id)` que faz isso, e que
possa ser chamado de novo sem erro e nao estoure para um id que nao existe.

**Esta resolvido quando:** chamar `CALL chamados.anonimizar(7)` tira CPF, e-mail
e nome do cliente 7 no cadastro e no extrato (sem apagar linhas), deixa os
pedidos e os outros clientes intactos, e roda sem erro mesmo repetido ou para um
id ausente.

## Como resolver

Chamado Senior: o como e sua decisao (anonimizar e nao apagar, cobrir todas as copias).

1. Veja onde o cliente 7 aparece: `chamados.cadastro`, `chamados.export_parceiro`
   e `chamados.pedidos`.
2. Decida o que e "anonimizar": quais colunas zerar e quais manter (id, valores).
3. Escreva o PROCEDURE em `chamados/s2.sql`, rode `make sql f=chamados/s2.sql` e
   depois `make conferir c=s2`.
