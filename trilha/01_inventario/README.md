# Etapa 1 - Quem e o dono?

> [README principal](../../README.md) · Etapa 1 de 8 · artefato: `governanca/inventario.yaml`

Dois relatorios da Liga mostram faturamentos diferentes, e ninguem sabe quem
responde pelo numero. O primeiro passo da governanca e saber **o que existe** e
**quem cuida**: o inventario.

## O que voce vai fazer

Para cada tabela do Data Warehouse (e para o cadastro de clientes), registrar
tres papeis:

- **dono (data owner):** quem responde pelo dado no negocio (uma area ou papel, nunca "TI");
- **steward (data steward):** quem cuida da definicao e da qualidade;
- **custodian (data custodian):** quem cuida da guarda tecnica.

Veja as tabelas que existem:

```bash
make psql
\dt public.*
```

## Sua vez

Abra `governanca/inventario.yaml` e troque cada `???` pela sua resposta. Pense em
quem, na Liga, responderia por cada dominio: o Comercial pelas vendas, a
Logistica pelas entregas, o Financeiro pelos pagamentos, a Antifraude pelos
dispositivos, o Cadastro pelos clientes, a Plataforma de Dados pelas dimensoes
tecnicas (tempo, localidade).

## Como saber que deu certo

```bash
make conferir e=1
```

A prova desta etapa: **toda tabela do DW tem responsavel**. Enquanto faltar um
dono, um steward ou um custodian, a conferencia reprova.

## Travou?

`make gabarito e=1` preenche o inventario com uma resposta pronta, para voce
comparar.

## Aula no canal

- [A Historia do Bit, Cap. 04 - A Forma do Conhecimento (da tabua de argila ao Data Vault)](https://www.youtube.com/watch?v=N4nfVag-UWY)
