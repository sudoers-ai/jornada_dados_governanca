# Etapa 1 - Quem é o dono?

> [README principal](../../README.md) · Etapa 1 de 8 · artefato: `governanca/inventario.yaml`

Dois relatórios da Liga mostram faturamentos diferentes, e ninguém sabe quem
responde pelo número. O primeiro passo da governança é saber **o que existe** e
**quem cuida**: o inventário.

## O que você vai fazer

Para cada tabela do Data Warehouse (e para o cadastro de clientes), registrar
três papeis:

- **dono (data owner):** quem responde pelo dado no negócio (uma área ou papel, nunca "TI");
- **steward (data steward):** quem cuida da definição e da qualidade;
- **custodian (data custodian):** quem cuida da guarda técnica.

Veja as tabelas que existem:

```bash
make psql
\dt public.*
```

## Sua vez

Abra `governanca/inventario.yaml` e troque cada `???` pela sua resposta. Pense em
quem, na Liga, responderia por cada dominio: o Comercial pelas vendas, a
Logística pelas entregas, o Financeiro pelos pagamentos, a Antifraude pelos
dispositivos, o Cadastro pelos clientes, a Plataforma de Dados pelas dimensões
técnicas (tempo, localidade).

## Como saber que deu certo

```bash
make conferir e=1
```

A prova desta etapa: **toda tabela do DW tem responsável**. Enquanto faltar um
dono, um steward ou um custodian, a conferência reprova.

## Travou?

`make gabarito e=1` preenche o inventário com uma resposta pronta, para você
comparar.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Capítulo 04 — A Forma do Conhecimento: Da Tábua de Argila ao Data Vault](https://www.youtube.com/watch?v=N4nfVag-UWY)
<!-- videos:fim -->
