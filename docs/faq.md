# FAQ e erros comuns

> [README principal](../README.md)

| O que apareceu | O que e | O que fazer |
|---|---|---|
| `docker: command not found` | Docker nao instalado ou sem integracao WSL | veja [docs/windows.md](windows.md) |
| `Cannot connect to the Docker daemon` | o Docker nao esta aberto | abra o Docker Desktop (ou `sudo systemctl start docker`) |
| a porta 9101 esta ocupada | outro programa usa a porta | troque `PORTA_POSTGRES` no `.env` e `make subir` |
| `make conferir e=N` reprova e aparece `Error 1` no fim | a conferencia nao passou | leia cada `X`: ele diz o que resolver |
| o ambiente nao carrega | a carga nao terminou | `make carregar args=--limpar` |
| quero recomecar do zero | | `make limpar` e depois `make subir` |

A conferencia so **le** o ambiente: pode rodar quantas vezes quiser, nao altera
nada. Travou numa etapa? `make gabarito e=N` aplica a resposta pronta.

Ainda preso? `make diagnostico` junta tudo que o instrutor precisa.
