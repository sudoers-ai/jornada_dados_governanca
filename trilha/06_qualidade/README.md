# Etapa 6 - Perfil e regras de qualidade

> [README principal](../../README.md) · Etapa 6 de 8 · artefato: `qualidade/regras.yaml`

Aqui a governança **define as regras** de qualidade por dimensão. A implementação
(nos pipelines) e o monitoramento (em operação) são de outras disciplinas; aqui
se diz o que é um defeito.

## O que você vai fazer

Escrever regras, por dimensão, sobre o cadastro de clientes
(`gov.clientes_cadastro`), de modo que elas reencontrem **todos os defeitos
plantados**. Tipos de regra disponiveis:

- `nao_nulo` (completude), `unico` (unicidade), `nao_futuro` (atualidade);
- `formato` com `parametros.regex` (validade);
- `dominio` com `parametros.valores` (consistencia).

## Sua vez

Abra `qualidade/regras.yaml`. Olhe o cadastro e descubra os defeitos:

```bash
make psql
SELECT * FROM gov.clientes_cadastro WHERE cpf IS NULL;
make qualidade   # roda as suas regras e lista o que acharam
```

## Como saber que deu certo

```bash
make conferir e=6
```

A prova: **os defeitos plantados são todos encontrados**. Falta uma dimensão?
Fica um defeito sem regra, e a conferência reprova.

## Travou?

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «FAQ e erros comuns» do curso, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Qualidade de Dados  Negócio Define, Você Executa!](https://www.youtube.com/shorts/Hg0D4-jEIWA) — corte rápido
<!-- videos:fim -->
