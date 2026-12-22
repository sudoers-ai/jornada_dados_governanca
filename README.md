# Liga Sudoers - Governança, Catálogo, Contratos e Qualidade de Dados

> 🗺️ **Na Jornada, este curso é «O dado que ninguém assume».** Você põe ordem na casa: cada dado ganha dono, definição e regra, para que o relatório tenha uma verdade só.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_governanca) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da Jornada de Dados. Repositório **autocontido**: roda sozinho, 100%
> Docker. No Windows, siga antes o [guia do WSL2](docs/windows.md).

Dois relatórios da Liga mostram faturamentos diferentes, e ninguém sabe quem é
o dono do número. Nesta disciplina você põe ordem na casa: descobre de quem é
cada tabela, combina uma definição só, cataloga a linhagem, escreve o contrato
de dados, define o SLA e as regras de qualidade, classifica o que é sensível e
decide o que a IA pode ler. **Aqui se DEFINEM as regras**; a implementação e o
monitoramento são de outras disciplinas.

## Instalar

Você só precisa de **Docker** (com o Docker Compose v2). Não instala Python nem
nada na máquina: tudo roda em contêineres da família de imagens da Jornada.

```bash
make verificar   # confere Docker, porta e memoria
make instalar    # baixa as imagens da familia (uma vez; ~2,5 GB)
make subir       # sobe o banco e carrega o ambiente (leva ~1 min na 1a vez)
make status      # onde eu parei?
```

Precisa de cerca de **3 GB de disco** para as imagens e **4 GB de memória**
livres para o Docker. O ambiente usa a porta `9101` (só em `127.0.0.1`).
Ocupada? Troque no `.env`.

As imagens vêm fixadas em [`liga.versao`](liga.versao) (família `2027.1`,
momento `v1-padrao-2026-09`): todo aluno usa exatamente as mesmas imagens e
os mesmos números. Para trocar de versão depois, `make atualizar`.

## A trilha (8 etapas)

Cada etapa pede um artefato que você escreve (um YAML, um SQL) e se prova com
`make conferir e=N`.

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ e erros comuns» do curso, rode `make conferir e=N` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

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

De onde vem o ambiente: [carga/README.md](carga/README.md). Os dados são o
**momento `v1-padrao-2026-09`** da Liga (semente 42, foto de 01/09/2026):
todo aluno vê exatamente os mesmos números.

## Recursos

- [Comandos make](docs/comandos.md) · [Glossário](docs/glossario.md) · [FAQ](docs/faq.md)
- [Guia de Windows (WSL2)](docs/windows.md) · [Checklist](docs/checklist.md)

## 📺 Recursos complementares

As aulas do canal **@TalkSudoers** que apoiam esta trilha vêm de dois cursos: o
[Curso Data Modeling](https://www.youtube.com/playlist?list=PLD3-a_5KsN3mBrcfHfB8i3erZf_9eqfw8)
e a série [A História do Bit](https://www.youtube.com/playlist?list=PLN6BLxkzCZuM).
Cada etapa aponta o vídeo que casa com ela; abaixo ficam os cortes de apoio e as
aulas para aprofundar.

<!-- videos:inicio apoio -->
## 📚 Material de apoio

Cortes rápidos que ajudam no dia a dia.

**Contrato, qualidade e governança de dados**

- [Contrato de Dados  Evite Problemas e Colabore Melhor](https://www.youtube.com/shorts/34VocKcma38)
- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA)
- [Data Mesh não é só uma moda](https://www.youtube.com/shorts/NBCD5AgqPBs)
- [Governança de Machine Learning importa!](https://www.youtube.com/shorts/tRqdzuiGugA)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas mais longas, para quem quer ir além da trilha.

**Curso Data Modeling**

- [Data Modeling 01 - Introdução ao ambiente](https://www.youtube.com/watch?v=Kc-mmy8eMcA)

🇬🇧 Desafio Bilíngue: leia este artigo em inglês e converse sobre ele com o Cogno, em inglês, para ganhar a insígnia Bilíngue.

- [A little governance](https://medium.com/@aquino.vale/a-little-governance-f12156cf568e)
<!-- videos:fim aprofundar -->

Governança ainda não tem um curso próprio no canal: etapas sem aula ficam sem
vídeo, de propósito.
