# Os chamados do dia a dia

> [README principal](../README.md)

Terminou a trilha? Agora vem o trabalho de verdade: alguem da Liga relata um
problema, sem dizer a causa. Voce investiga, e se travar pede uma dica.

```bash
make cenarios          # a lista dos chamados
make cenario c=j1      # abre um chamado
make dica c=j1         # a proxima dica (sao 3)
make conferir c=j1     # resolveu? sem estragar o resto?
make cenario c=0       # desfaz os chamados abertos
```

Os chamados vem em tres niveis. No **Junior**, o pedido ja diz o que esta
errado. No **Pleno**, voce recebe so o sintoma e investiga a causa. No
**Senior**, voce decide como resolver, e a conferencia roda o seu trabalho.

## Junior

| | O chamado | De quem |
|---|---|---|
| j1 | De quem e esta tabela? | Comercial |
| j2 | Esse campo pode ir para o parceiro? | Marketing, via Juridico |
| j3 | Qual e a definicao de faturamento? | Financeiro |

## Pleno

| | O chamado | De quem |
|---|---|---|
| p1 | O fornecedor mudou a coluna sem avisar | Comercial |
| p2 | O indicador de completude esta mentindo | Qualidade de Dados |
| p3 | O mesmo cliente entrou duas vezes na campanha | Marketing |

## Senior

| | O chamado | De quem |
|---|---|---|
| s1 | O juridico quer saber onde esta o CPF do cliente | Juridico e Privacidade |
| s2 | Direito ao esquecimento: apague o cliente de tudo | Juridico e Privacidade |
| s3 | A auditoria quer uma bateria de testes do cadastro | Auditoria |

Como os chamados sao feitos: [cenarios/README.md](../cenarios/README.md).
