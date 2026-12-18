# Os chamados do dia a dia

> [README principal](../README.md)

Terminou a trilha? Agora vem o trabalho de verdade: alguém da Liga relata um
problema, sem dizer a causa. Você investiga, e se travar pede uma dica.

```bash
make cenarios          # a lista dos chamados
make cenario c=j1      # abre um chamado
make dica c=j1         # a proxima dica (sao 3)
make conferir c=j1     # resolveu? sem estragar o resto?
make cenario c=0       # desfaz os chamados abertos
```

Os chamados vêm em três níveis. No **Júnior**, o pedido já diz o que está
errado. No **Pleno**, você recebe só o sintoma e investiga a causa. No
**Sênior**, você decide como resolver, e a conferência roda o seu trabalho.

## Júnior

| | O chamado | De quem |
|---|---|---|
| j1 | De quem é esta tabela? | Comercial |
| j2 | Esse campo pode ir para o parceiro? | Marketing, via Jurídico |
| j3 | Qual é a definição de faturamento? | Financeiro |

## Pleno

| | O chamado | De quem |
|---|---|---|
| p1 | O fornecedor mudou a coluna sem avisar | Comercial |
| p2 | O indicador de completude está mentindo | Qualidade de Dados |
| p3 | O mesmo cliente entrou duas vezes na campanha | Marketing |

## Sênior

| | O chamado | De quem |
|---|---|---|
| s1 | O jurídico quer saber onde está o CPF do cliente | Jurídico e Privacidade |
| s2 | Direito ao esquecimento: apague o cliente de tudo | Jurídico e Privacidade |
| s3 | A auditoria quer uma bateria de testes do cadastro | Auditoria |

Como os chamados são feitos: [cenários/README.md](../cenarios/README.md).
