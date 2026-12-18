# Liga Sudoers - Governança, Catálogo, Contratos e Qualidade de Dados

<!-- JORNADA_NOME: pendente -->

> Parte da Jornada de Dados. Repositório **autocontido**: roda sozinho, 100%
> Docker. No Windows, siga antes o [guia do WSL2](docs/windows.md).

Dois relatórios da Liga mostram faturamentos diferentes, e ninguém sabe quem é
o dono do número. Nesta disciplina você põe ordem na casa: descobre de quem é
cada tabela, combina uma definição só, cataloga a linhagem, escreve o contrato
de dados, define o SLA e as regras de qualidade, classifica o que é sensível e
decide o que a IA pode ler. **Aqui se DEFINEM as regras**; a implementação e o
monitoramento são de outras disciplinas.

## Antes de comecar

```bash
make verificar   # confere Docker, porta e memoria
make subir       # sobe o banco e carrega o ambiente (leva ~1 min na 1a vez)
make status      # onde eu parei?
```

O ambiente usa a porta `9101` (só em `127.0.0.1`). Ocupada? Troque no `.env`.

## A trilha (8 etapas)

Cada etapa pede um artefato que você escreve (um YAML, um SQL) e se prova com
`make conferir e=N`. Travou? `make gabarito e=N` aplica a resposta pronta.

| Etapa | Você constrói | A prova |
|---|---|---|
| 0 - [ambiente](#etapa-0-ambiente) | subir e carregar | o DW e o cadastro carregados |
| 1 - [inventário](trilha/01_inventario/README.md) | o dono, o steward e o custodian de cada tabela | toda tabela tem responsável |
| 2 - [glossário](trilha/02_glossario/README.md) | uma definição só de faturamento e cliente ativo | os dois relatórios batem |
| 3 - [catálogo](trilha/03_catalogo/README.md) | o catálogo e a linhagem | da coluna do painel a coluna de origem |
| 4 - [contrato](trilha/04_contrato/README.md) | o contrato vendas -> dados | mudança de esquema sem aviso e barrada |
| 5 - [SLA](trilha/05_sla/README.md) | atualidade, completude e disponibilidade | a violação plantada e registrada |
| 6 - [qualidade](trilha/06_qualidade/README.md) | as regras por dimensão | os defeitos plantados são achados |
| 7 - [LGPD](trilha/07_lgpd/README.md) | classificação, perfis e máscara | cada perfil vê só o que pode |
| 8 - [IA](trilha/08_ia/README.md) | a proveniência e a permissão | nada sem dono ou sem permissão é liberado |

Depois da trilha, os [chamados do dia a dia](desafios/desafios.md).

## Etapa 0: ambiente

`make subir` sobe dois serviços (veja [docker-compose.yml](docker-compose.yml)):

- **postgres** - o transacional (`liga_sudoers`, a origem), o Data Warehouse
  (`liga_sudoers_dw`, o patrimônio governado) e o schema `gov`;
- **ferramentas** - Python com os verificadores (não expõe porta).

Confira:

```bash
make conferir e=0
```

De onde vem o ambiente: [carga/README.md](carga/README.md). Os dados são
**deterministicos** (semente 42, foto de 01/09/2026): todo aluno vê os mesmos
números.

## Recursos

- [Comandos make](docs/comandos.md) · [Glossário](docs/glossario.md) · [FAQ](docs/faq.md)
- [Guia de Windows (WSL2)](docs/windows.md) · [Checklist](docs/checklist.md)

## 📺 Recursos complementares

As aulas do canal **@TalkSudoers** que apoiam esta trilha vêm de dois cursos: o
[Curso Data Modeling](https://www.youtube.com/playlist?list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)
e a série [A História do Bit](https://www.youtube.com/playlist?list=PLN6BLxkzCZuM).
Cada roteiro indica os vídeos da sua etapa; a lista completa:

**Curso Data Modeling**
- [Data Modeling 01 - Introducao ao ambiente](https://www.youtube.com/watch?v=Kc-mmy8eMcA)
- [Data Modeling 02 - DER e ambiente transacional](https://www.youtube.com/watch?v=_fgJFmmQVaU)
- [Data Modeling 03 - Entendendo o transacional e suas limitações](https://www.youtube.com/watch?v=5o1Dxz91rKY)
- [Data Modeling 06 - Construindo meu Data Warehouse](https://www.youtube.com/watch?v=7iB8tvWbVpw)
- [Data Modeling 07 - O poder do ETL e do SQL para manipular os dados](https://www.youtube.com/watch?v=DHinno_tFmc)

**A História do Bit**
- [Cap. 04 - A Forma do Conhecimento (da tabua de argila ao Data Vault)](https://www.youtube.com/watch?v=N4nfVag-UWY)
- [Cap. 08 - A Era da Inteligencia (quando os sistemas comecaram a decidir)](https://www.youtube.com/watch?v=ocJKaszdTgA)

Governança ainda não tem um curso próprio no canal: etapas sem aula ficam sem
vídeo, de propósito.
