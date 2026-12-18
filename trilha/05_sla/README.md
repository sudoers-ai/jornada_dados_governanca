# Etapa 5 - O SLA

> [README principal](../../README.md) · Etapa 5 de 8 · artefato: `governanca/sla.yaml`

Um dado pode estar certo e, ainda assim, chegar tarde ou incompleto. O **SLA de
dados** combina o nível de serviço: quão atual, quão completo e quão disponível
o dado precisa estar.

## O que você vai fazer

Definir três indicadores, com os limites que, se furados, viram **violação
registrada**:

- **atualidade:** quanto tempo, no máximo, desde a última carga;
- **completude:** quanto de uma coluna precisa estar preenchido;
- **disponibilidade:** quantas linhas, no mínimo, uma tabela precisa ter.

## Sua vez

Abra `governanca/sla.yaml` e defina os limites. Há uma carga atrasada plantada
no ambiente: escolha um `max_horas` que a pegue. Depois:

```bash
make sla   # avalia e registra em gov.sla_violacoes
```

## Como saber que deu certo

```bash
make conferir e=5
```

A prova: **a violação plantada é registrada**. Se o limite de atualidade for
frouxo demais, a violação passa batido e a conferência reprova.

## Travou?

`make gabarito e=5` aplica os limites de referência.
