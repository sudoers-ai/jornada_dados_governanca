# O indicador de completude esta mentindo

**De:** Thalyra, da Qualidade de Dados

O painel diz que o cadastro de clientes esta com os CPFs quase todos
preenchidos, mas quando o time foi usar os dados metade dos CPFs estava em
branco ou com lixo (espacos, "N/D", zeros). O indicador de completude le a
tabela `chamados.cadastro_cpf` pela visao `chamados.cpf_status` e esta dando
numero bonito demais.

Descubra por que o indicador nao enxerga os CPFs vazios e conserte a regra: um
CPF so conta como preenchido quando existe de verdade.

**Esta resolvido quando:** a visao marca como preenchido apenas os CPFs de
fato preenchidos (11 digitos, nada de vazio, espacos ou placeholder), e o total
passa a refletir a realidade.

## Como resolver

Chamado Pleno: o pedido traz o sintoma, e a causa e sua para descobrir.

1. Olhe a tabela: `SELECT id, cpf FROM chamados.cadastro_cpf ORDER BY id;`
2. Compare com o que a visao marca: `SELECT * FROM chamados.cpf_status;`
3. Conserte a regra em `chamados/p2.sql`, rode `make sql f=chamados/p2.sql` e
   depois `make conferir c=p2`.
