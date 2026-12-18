# Carga - de onde vem o ambiente

> [README principal](../README.md)

Você não precisa rodar nada desta pasta: o `make subir` faz tudo na primeira
vez. Ela está aqui para quem quiser entender o ambiente que recebe.

## O caminho dos dados

```text
gerador/        ->  liga_sudoers       ->  carga/etl/   ->  liga_sudoers_dw   +  gov
(universo           (transacional,          (ETL em SQL)     (Data Warehouse)     (cadastro de
 semente 42)        a origem)                                                      clientes + CPF)
```

| Arquivo | Papel |
|---|---|
| `carregar.sh` | o roteiro inteiro: cria os bancos, o transacional, o histórico, o DW, o ETL e o schema gov |
| `ddl/00` a `ddl/03` | cria o transacional e o cadastro base |
| `carregar_historico.py` | 180 dias de pedidos, terminando em 01/09/2026 |
| `ddl/04` e `ddl/05` | cria o Data Warehouse (o mesmo da disciplina de Modelagem) |
| `etl/00` a `etl/12` | o ETL: do transacional para o dimensional |
| `ddl/06_gov.sql` | o schema gov: carga_log, sla_violações e defeitos_plantados |
| `gov_cadastro.py` | o cadastro de clientes, com CPF, e-mail e telefone SINTÉTICOS, e os defeitos plantados |
| `exportar_base.py` | gera o `ddl/02_oltp_dados_base.sql`. Só para quem mantém o repositório |

## Por que os números são sempre os mesmos

O gerador é **determinístico** (semente 42) e a foto do DW é **fixa** (01/09/2026):
nada de `now()` nos dados. Por isso a conferência é igual em qualquer máquina.

Todo CPF, e-mail e telefone é **sintético** (gerado pelo Faker). Nenhum dado real
de pessoa existe aqui.

## Recomeçar do zero

```bash
make carregar args=--limpar
```
