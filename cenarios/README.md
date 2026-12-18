# Os chamados do dia a dia: como sao feitos

> [README principal](../README.md)

Para quem mantem o repositorio. O aluno usa so os comandos do README e do
[desafios/desafios.md](../desafios/desafios.md).

## Um chamado e uma pasta

Cada chamado e uma pasta em `cenarios/<c>/`:

| Arquivo | O que e |
|---|---|
| `chamado.md` | o pedido: `# Titulo`, `**De:** quem pediu` e o que e "resolvido" |
| `dica1.md` a `dica3.md` | onde olhar, o que esta errado, como resolver |
| `consulta.sql` | o problema. O `make cenario` copia para `chamados/<c>.sql` e roda |
| `desfazer.sql` | apaga o que o chamado criou (o `make cenario c=0` usa) |
| `conferir.sql` | devolve linhas `(ok, texto)`; as linhas `-- objeto: schema.nome` dizem o que tem que existir |

E um arquivo comum a todos, o [`guarda.sql`](./guarda.sql): os dados base
(`gov.clientes_cadastro`, `gov.defeitos_plantados`) nao podem mudar, porque a
foto do ambiente e fixa. Todo chamado se resolve no schema `chamados`, que nasce
vazio a cada `make cenario` e some com o `make cenario c=0`. O motor fica em
`liga/cenarios.py`; o estado do aluno, em `.cenarios.json` e na pasta
`chamados/`, os dois fora do git.

## Os niveis

- **Junior (j1-j3):** o pedido diz o que esta errado e onde olhar. A conferencia
  aponta o problema.
- **Pleno (p1-p3):** o pedido traz so o sintoma, e a causa fica escondida. A
  conferencia nao diz qual linha: ela conta o que ainda nao bate e da um exemplo
  para o aluno investigar. As dicas fazem o resto: a 1a orienta, a 2a aponta o
  lugar e a 3a quase entrega.
- **Senior (s1-s3):** o pedido diz o que precisa acontecer, e o como e decisao do
  aluno. A conferencia roda o trabalho dele em varios casos (veja abaixo).

## As regras

- **Nenhum atalho resolve.** O defeito fica numa peca nova (o schema `chamados`),
  que nem o `make gabarito` nem o `make carregar` consertam.
- **So vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
- **A ultima linha diz o que falta**, em portugues: e ela que a Jornada mostra.
- **O repositorio nao sabe de tokens.** O relogio, o preco das dicas e os tokens
  de conhecimento sao da Jornada.
- **Sem solucao aqui:** o repositorio e publico. As solucoes ficam num lugar privado.
- **CPF e afins sao sinteticos:** nos chamados, os CPFs tem digitos repetidos
  (`11111111111`...), nunca um numero de pessoa real.

## O Senior: a conferencia roda o trabalho do aluno

No Senior, a entrega nem sempre e uma visao: no `s2` e um `PROCEDURE` (o direito
ao esquecimento) e no `s3` sao testes de dados (uma visao com uma linha por
teste). Para saber se funcionam, a conferencia precisa **rodar** o trabalho em
varios casos: chamar o procedimento duas vezes e para um id que nao existe,
plantar um defeito de cada dimensao e ver o teste certo ficar vermelho. Por
isso, o `conferir.sql` desses chamados comeca com `BEGIN` e **nunca** confirma:
a conexao do motor nao faz commit, entao, quando ela fecha, o PostgreSQL desfaz
tudo. Os erros do aluno sao pegos (um `PROCEDURE` que estoura vira uma linha com
`ok = false`) em vez de derrubar a conferencia.

## Os 9 chamados

| | Chamado | De quem | Nivel |
|---|---|---|---|
| j1 | De quem e esta tabela? | Comercial | Junior |
| j2 | Esse campo pode ir para o parceiro? | Marketing, via Juridico | Junior |
| j3 | Qual e a definicao de faturamento? | Financeiro | Junior |
| p1 | O fornecedor mudou a coluna sem avisar | Comercial | Pleno |
| p2 | O indicador de completude esta mentindo | Qualidade de Dados | Pleno |
| p3 | O mesmo cliente entrou duas vezes na campanha | Marketing | Pleno |
| s1 | O juridico quer saber onde esta o CPF do cliente | Juridico e Privacidade | Senior |
| s2 | Direito ao esquecimento: apague o cliente de tudo | Juridico e Privacidade | Senior |
| s3 | A auditoria quer uma bateria de testes do cadastro | Auditoria | Senior |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/<c>.sql (...) e confere que passa
```

Se a pasta tambem tiver solucoes erradas, com o nome `<c>.errada*.sql`
(`p1.errada1.sql`...), o teste aplica cada uma antes da certa e confere que a
conferencia **reprova**: e a prova de que meia solucao nao fecha o chamado.

O teste guarda e devolve o estado do aluno, e falha se algo fora do schema
`chamados` mudar.
