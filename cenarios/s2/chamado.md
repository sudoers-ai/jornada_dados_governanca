# Direito ao esquecimento: apague o cliente de tudo

**De:** Jurídico e Privacidade da Liga

Um cliente exerceu o direito ao esquecimento (LGPD). Precisamos remover os
dados pessoais dele de todos os lugares: o cadastro em `chamados.cadastro` e o
extrato que mandamos ao parceiro em `chamados.export_parceiro`. O cliente em
questão e o de `id = 7`.

Atenção: a Liga precisa manter o histórico de pedidos (`chamados.pedidos`) para
contabilidade -- então é anonimizar, NÃO apagar: as linhas ficam, mas sem o dado
pessoal. Escreva o procedimento `chamados.anonimizar(p_id)` que faz isso, e que
possa ser chamado de novo sem erro e não estoure para um id que não existe.

**Está resolvido quando:** chamar `CALL chamados.anonimizar(7)` tira CPF, e-mail
e nome do cliente 7 no cadastro e no extrato (sem apagar linhas), deixa os
pedidos e os outros clientes intactos, e roda sem erro mesmo repetido ou para um
id ausente.

## Como resolver

Chamado Sênior: o como é sua decisão (anonimizar e não apagar, cobrir todas as cópias).

1. Veja onde o cliente 7 aparece: `chamados.cadastro`, `chamados.export_parceiro`
   e `chamados.pedidos`.
2. Decida o que é "anonimizar": quais colunas zerar e quais manter (id, valores).
3. Escreva o PROCEDURE em `chamados/s2.sql`, rode `make sql f=chamados/s2.sql` e
   depois `make conferir c=s2`.
