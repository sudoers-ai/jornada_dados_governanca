# Os chamados do dia a dia: como são feitos

> [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README e do
[desafios/desafios.md](../desafios/desafios.md).

## Um chamado é uma pasta

Cada chamado é uma pasta em `cenarios/<c>/`:

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Titulo`, `**De:** quem pediu` e o que é "resolvido" |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `consulta.sql` | o problema. O `make cenario` cópia para `chamados/<c>.sql` e roda |
| `desfazer.sql` | apaga o que o chamado criou (o `make cenario c=0` usa) |
| `conferir.sql` | devolve linhas `(ok, texto)`; as linhas `-- objeto: schema.nome` dizem o que tem que existir |

É um arquivo comum a todos, o [`guarda.sql`](./guarda.sql): os dados base
(`gov.clientes_cadastro`, `gov.defeitos_plantados`) não podem mudar, porque a
foto do ambiente é fixa. Todo chamado se resolve no schema `chamados`, que nasce
vazio a cada `make cenario` e some com o `make cenario c=0`. O motor fica em
`liga/cenarios.py`; o estado do aluno, em `.cenarios.json` e na pasta
`chamados/`, os dois fora do git.

## Os níveis

- **Júnior (j1-j3):** o pedido diz o que está errado e onde olhar. A conferência
  aponta o problema.
- **Pleno (p1-p3):** o pedido traz só o sintoma, e a causa fica escondida. A
  conferência não diz qual linha: ela conta o que ainda não bate e dá um exemplo
  para o aluno investigar. As dicas fazem o resto: a 1a orienta, a 2a aponta o
  lugar e a 3a quase entrega.
- **Sênior (s1-s3):** o pedido diz o que precisa acontecer, e o como é decisão do
  aluno. A conferência roda o trabalho dele em vários casos (veja abaixo).

## As regras

- **Nenhum atalho resolve.** O defeito fica numa peca nova (o schema `chamados`),
  que nem o `make gabarito` nem o `make carregar` consertam.
- **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
- **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
- **O repositório não sabe de tokens.** O relógio, o preço das dicas e os tokens
  de conhecimento são da Jornada.
- **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.
- **CPF e afins são sintéticos:** nos chamados, os CPFs tem dígitos repetidos
  (`11111111111`...), nunca um número de pessoa real.

## O Sênior: a conferência roda o trabalho do aluno

No Sênior, a entrega nem sempre é uma visão: no `s2` é um `PROCEDURE` (o direito
ao esquecimento) e no `s3` são testes de dados (uma visão com uma linha por
teste). Para saber se funcionam, a conferência precisa **rodar** o trabalho em
vários casos: chamar o procedimento duas vezes e para um id que não existe,
plantar um defeito de cada dimensão e ver o teste certo ficar vermelho. Por
isso, o `conferir.sql` desses chamados começa com `BEGIN` e **nunca** confirma:
a conexão do motor não faz commit, então, quando ela fecha, o PostgreSQL desfaz
tudo. Os erros do aluno são pegos (um `PROCEDURE` que estoura vira uma linha com
`ok = false`) em vez de derrubar a conferência.

## Os 9 chamados

| | Chamado | De quem | Nível |
|---|---|---|---|
| j1 | De quem é esta tabela? | Comercial | Júnior |
| j2 | Esse campo pode ir para o parceiro? | Marketing, via Jurídico | Júnior |
| j3 | Qual é a definição de faturamento? | Financeiro | Júnior |
| p1 | O fornecedor mudou a coluna sem avisar | Comercial | Pleno |
| p2 | O indicador de completude está mentindo | Qualidade de Dados | Pleno |
| p3 | O mesmo cliente entrou duas vezes na campanha | Marketing | Pleno |
| s1 | O jurídico quer saber onde está o CPF do cliente | Jurídico e Privacidade | Sênior |
| s2 | Direito ao esquecimento: apague o cliente de tudo | Jurídico e Privacidade | Sênior |
| s3 | A auditoria quer uma bateria de testes do cadastro | Auditoria | Sênior |

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/<c>.sql (...) e confere que passa
```

Se a pasta também tiver soluções erradas, com o nome `<c>.errada*.sql`
(`p1.errada1.sql`...), o teste aplica cada uma antes da certa e confere que a
conferência **reprova**: é a prova de que meia solução não fecha o chamado.

O teste guarda e devolve o estado do aluno, e falha se algo fora do schema
`chamados` mudar.
