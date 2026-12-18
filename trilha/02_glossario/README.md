# Etapa 2 - O glossario

> [README principal](../../README.md) · Etapa 2 de 8 · artefato: `governanca/glossario.yaml`

Os dois relatorios batiam cabeca porque cada um entendia **faturamento** de um
jeito: um somava tudo, o outro tirava os cancelados e devolvidos. Governanca e,
antes de ferramenta, **combinar uma definicao so**.

## O que voce vai fazer

Definir, de uma vez, dois termos, cada um com a consulta SQL que o mede:

- **faturamento:** a receita que de fato aconteceu;
- **cliente ativo:** quem comprou no periodo recente.

## Sua vez

Abra `governanca/glossario.yaml` e preencha, para cada termo, a `definicao`
(texto claro, de negocio) e o `sql` (uma consulta que devolve UM numero). Dica:
a fato `public.fato_ciclo_pedido` tem uma linha por pedido, com `status_atual`,
`valor_total`, `dt_criado` e `sk_pessoa`. A foto do DW e `gov.ref()`.

Depois, veja os dois relatorios baterem:

```bash
make relatorios
```

## Como saber que deu certo

```bash
make conferir e=2
```

A prova: a sua definicao mede o numero certo (sem cancelados nem devolvidos). Se
o seu SQL incluir os pedidos cancelados, o numero nao bate e a conferencia
reprova.

## Travou?

`make gabarito e=2` aplica as definicoes de referencia.
