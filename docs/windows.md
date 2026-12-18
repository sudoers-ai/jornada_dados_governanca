# Windows: preparar o WSL2

> [README principal](../README.md)

Este laboratorio roda em Docker, dentro do **WSL2** (o Linux do Windows). Faca
uma vez.

## 1. Instalar o WSL2

No **PowerShell como administrador**:

```powershell
wsl --install
```

Reinicie o computador quando pedir. Isso instala o Ubuntu.

## 2. Docker Desktop

Instale o [Docker Desktop](https://www.docker.com/products/docker-desktop/). Em
**Settings > Resources > WSL Integration**, ligue a integracao com o Ubuntu. Em
**Resources**, deixe pelo menos **2 GB** de memoria.

## 3. Trabalhar DENTRO do Ubuntu

Abra o **Ubuntu** (menu Iniciar) e clone o repositorio **dentro** do Linux
(nunca em `/mnt/c`, que e lento):

```bash
cd ~
git clone <endereco-do-repositorio> jornada_dados_governanca
cd jornada_dados_governanca
make verificar
make subir
```

Todos os comandos `make` deste repositorio rodam no terminal do Ubuntu.

## Problemas comuns

| Mensagem | O que fazer |
|---|---|
| `docker: command not found` | ligue a WSL Integration no Docker Desktop (passo 2) |
| `Cannot connect to the Docker daemon` | abra o Docker Desktop e espere ele subir |
| a porta 9101 esta ocupada | troque `PORTA_POSTGRES` no `.env` |

Mais em [docs/faq.md](faq.md).
