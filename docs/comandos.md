# Comandos make

> [README principal](../README.md)

Todo `make` corresponde a comandos `docker`. O Makefile so poupa digitacao.

## Ambiente

| Comando | O que faz |
|---|---|
| `make verificar` | confere Docker, porta e memoria antes de subir |
| `make subir` | sobe o banco e as ferramentas e carrega o ambiente |
| `make status` | onde eu parei? os servicos e cada etapa |
| `make carregar args=--limpar` | apaga tudo e carrega de novo |
| `make derruba` | para os containers (mantem os dados) |
| `make limpar` | apaga o banco (os seus artefatos ficam) |
| `make logs s=postgres` | segue os logs de um servico |
| `make consertar` | recria os containers sem apagar os dados |
| `make diagnostico` | junta tudo para o instrutor te ajudar |

## Trilha

| Comando | O que faz |
|---|---|
| `make conferir e=N` | confere a etapa N (0 a 8) |
| `make gabarito e=N` | aplica a resposta pronta da etapa N |
| `make psql` | abre o psql no Data Warehouse |
| `make sql f=arquivo.sql` | roda um .sql no DW |

## Comandos de governanca

| Comando | O que faz |
|---|---|
| `make catalogo` | gera as paginas do catalogo em `saida/catalogo/` |
| `make relatorios` | mostra o faturamento pelos dois relatorios |
| `make validar-contrato` | compara o contrato com a origem |
| `make sla` | avalia o SLA e registra as violacoes |
| `make qualidade` | roda as regras de qualidade |
| `make liberar-ia` | mostra o que a IA pode ler e o que foi barrado |

## Chamados

| Comando | O que faz |
|---|---|
| `make cenarios` | a lista dos chamados |
| `make cenario c=j1` | abre um chamado (c=0 desfaz) |
| `make dica c=j1` | a proxima dica |
| `make conferir c=j1` | resolveu? |
