# Carga - de onde vem o ambiente

> [README principal](../README.md)

Voce nao precisa rodar nada desta pasta: o `make subir` faz tudo na primeira
vez. Ela esta aqui para quem quiser entender o ambiente que recebe.

## O caminho dos dados

```text
gerador/        ->  liga_sudoers       ->  carga/etl/   ->  liga_sudoers_dw   +  gov
(universo           (transacional,          (ETL em SQL)     (Data Warehouse)     (cadastro de
 semente 42)        a origem)                                                      clientes + CPF)
```

| Arquivo | Papel |
|---|---|
| `carregar.sh` | o roteiro inteiro: cria os bancos, o transacional, o historico, o DW, o ETL e o schema gov |
| `ddl/00` a `ddl/03` | cria o transacional e o cadastro base |
| `carregar_historico.py` | 180 dias de pedidos, terminando em 01/09/2026 |
| `ddl/04` e `ddl/05` | cria o Data Warehouse (o mesmo da disciplina de Modelagem) |
| `etl/00` a `etl/12` | o ETL: do transacional para o dimensional |
| `ddl/06_gov.sql` | o schema gov: carga_log, sla_violacoes e defeitos_plantados |
| `gov_cadastro.py` | o cadastro de clientes, com CPF, e-mail e telefone SINTETICOS, e os defeitos plantados |
| `exportar_base.py` | gera o `ddl/02_oltp_dados_base.sql`. So para quem mantem o repositorio |

## Por que os numeros sao sempre os mesmos

O gerador e **deterministico** (semente 42) e a foto do DW e **fixa** (01/09/2026):
nada de `now()` nos dados. Por isso a conferencia e igual em qualquer maquina.

Todo CPF, e-mail e telefone e **sintetico** (gerado pelo Faker). Nenhum dado real
de pessoa existe aqui.

## Recomecar do zero

```bash
make carregar args=--limpar
```
