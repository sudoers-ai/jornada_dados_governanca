# Etapa 5 - O SLA

> [README principal](../../README.md) · Etapa 5 de 8 · artefato: `governanca/sla.yaml`

Um dado pode estar certo e, ainda assim, chegar tarde ou incompleto. O **SLA de
dados** combina o nivel de servico: quao atual, quao completo e quao disponivel
o dado precisa estar.

## O que voce vai fazer

Definir tres indicadores, com os limites que, se furados, viram **violacao
registrada**:

- **atualidade:** quanto tempo, no maximo, desde a ultima carga;
- **completude:** quanto de uma coluna precisa estar preenchido;
- **disponibilidade:** quantas linhas, no minimo, uma tabela precisa ter.

## Sua vez

Abra `governanca/sla.yaml` e defina os limites. Ha uma carga atrasada plantada
no ambiente: escolha um `max_horas` que a pegue. Depois:

```bash
make sla   # avalia e registra em gov.sla_violacoes
```

## Como saber que deu certo

```bash
make conferir e=5
```

A prova: **a violacao plantada e registrada**. Se o limite de atualidade for
frouxo demais, a violacao passa batido e a conferencia reprova.

## Travou?

`make gabarito e=5` aplica os limites de referencia.
