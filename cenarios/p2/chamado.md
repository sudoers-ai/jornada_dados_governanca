# O indicador de completude está mentindo

**De:** Thalyra, da Qualidade de Dados

O painel diz que o cadastro de clientes está com os CPFs quase todos
preenchidos, mas quando o time foi usar os dados metade dos CPFs estava em
branco ou com lixo (espaços, "N/D", zeros). O indicador de completude lê a
tabela `chamados.cadastro_cpf` pela visão `chamados.cpf_status` e está dando
número bonito demais.

Descubra por que o indicador não enxerga os CPFs vazios e conserte a regra: um
CPF só conta como preenchido quando existe de verdade.

**Está resolvido quando:** a visão marca como preenchido apenas os CPFs de
fato preenchidos (11 dígitos, nada de vazio, espaços ou placeholder), e o total
passa a refletir a realidade.

## Como resolver

Chamado Pleno: o pedido traz o sintoma, e a causa é sua para descobrir.

1. Olhe a tabela: `SELECT id, cpf FROM chamados.cadastro_cpf ORDER BY id;`
2. Compare com o que a visão marca: `SELECT * FROM chamados.cpf_status;`
3. Conserte a regra em `chamados/p2.sql`, rode `make sql f=chamados/p2.sql` e
   depois `make conferir c=p2`.
