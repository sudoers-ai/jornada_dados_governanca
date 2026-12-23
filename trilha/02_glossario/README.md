# Etapa 2 - O glossário

> [README principal](../../README.md) · Etapa 2 de 8 · artefato: `governanca/glossario.yaml`

Os dois relatórios batiam cabeça porque cada um entendia **faturamento** de um
jeito: um somava tudo, o outro tirava os cancelados e devolvidos. Governança é,
antes de ferramenta, **combinar uma definição só**.

## O que você vai fazer

Definir, de uma vez, dois termos, cada um com a consulta SQL que o mede:

- **faturamento:** a receita que de fato aconteceu;
- **cliente ativo:** quem tem pelo menos um pedido válido (nem cancelado, nem
  devolvido) criado a partir de 02/08/2026 00:00, ou seja, desde 30 dias antes da
  foto do DW (01/09/2026 00:00, `gov.ref()`). Não há data final: não corte na data
  da foto, os pedidos feitos depois dela, no próprio dia 01/09, também contam.

## Sua vez

Abra `governanca/glossario.yaml` e preencha, para cada termo, a `definicao`
(texto claro, de negócio) e o `sql` (uma consulta que devolve UM número). Dica:
a fato `public.fato_ciclo_pedido` tem uma linha por pedido, com `status_atual`,
`valor_total`, `dt_criado` e `sk_pessoa`. A foto do DW e `gov.ref()`.

Depois, veja os dois relatórios baterem:

```bash
make relatorios
```

## Como saber que deu certo

```bash
make conferir e=2
```

A prova: a sua definição mede o número certo (sem cancelados nem devolvidos). Se
o seu SQL incluir os pedidos cancelados, o número não bate e a conferência
reprova.

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ e erros comuns» do curso, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.
