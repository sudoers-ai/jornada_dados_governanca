# FAQ e erros comuns

> [README principal](../README.md)

| O que apareceu | O que é | O que fazer |
|---|---|---|
| `docker: command not found` | Docker não instalado ou sem integração WSL | veja [docs/windows.md](windows.md) |
| `Cannot connect to the Docker daemon` | o Docker não está aberto | abra o Docker Desktop (ou `sudo systemctl start docker`) |
| a porta 9101 está ocupada | outro programa usa a porta | troque `PORTA_POSTGRES` no `.env` e `make subir` |
| `make conferir e=N` reprova e aparece `Error 1` no fim | a conferência não passou | leia cada `X`: ele diz o que resolver |
| o ambiente não carrega | a carga não terminou | `make carregar args=--limpar` |
| quero recomeçar do zero | | `make limpar` e depois `make subir` |

A conferência só **lê** o ambiente: pode rodar quantas vezes quiser, não altera
nada.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ e erros comuns» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

Ainda preso? `make diagnostico` junta tudo que o instrutor precisa.
