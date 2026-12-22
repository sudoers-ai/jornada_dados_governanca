# ==========================================================================
# Liga Sudoers - Governanca, Catalogo, Contratos e Qualidade - atalhos
#
#   make ajuda      lista tudo
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (os servicos e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
FERR  := $(DC) exec -T ferramentas
PSQL  := psql -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers_dw

# as ferramentas rodam com o SEU usuario: os arquivos que elas gravam em /app
# (inventario, contratos) continuam seus, mesmo com UID != 1000 (ex.: runner)
export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_POSTGRES

# ---- familia de imagens e momento dos dados (peca comum: liga.mk) ----
# O core dos dados e o MOMENTO v1-padrao-2026-09, reproduzido pelo gerador
# canonico (md5 c3dfeabc, identico ao momento) e carregado por
# carga/carregar.sh; as extensoes (transportes, pagamentos, status, cadastro
# gov) rodam sobre ele. Por isso restaurar-momento recarrega essa carga
# gerativa e conferir-momento confere as contagens-ancora do momento.
LIGA_SERVICO_BANCO := postgres
LIGA_SERVICO_DADOS := liga-dados
LIGA_VOLUME_BANCO  := pgdata
LIGA_DB_USER       := sudoers
LIGA_DB_NAME       := liga_sudoers_dw
# o momento instalado = a pasta que o volume do liga-dados carrega
LIGA_CMD_MOMENTO   := $(FERR) sh -c 'ls -1 /momento 2>/dev/null | head -1'
# confere as contagens-ancora do momento no transacional (erro => reprova)
LIGA_CMD_CONFERIR  := $(FERR) psql -v ON_ERROR_STOP=1 -tAqX -U sudoers -d liga_sudoers -c "SELECT 1/(CASE WHEN (SELECT count(*) FROM pessoas)=500 AND (SELECT count(*) FROM produtos)=200 AND (SELECT count(*) FROM pedidos)=5000 AND (SELECT count(*) FROM itens_pedidos)=14976 THEN 1 ELSE 0 END)" >/dev/null
include liga.mk

.PHONY: ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        psql sql conferir gabarito catalogo qualidade sla validar-contrato liberar-ia relatorios \
        cenario dica cenarios testar-trilha testar-cenarios \
        testar-sem-solucao testar-com-solucao testar-docs restaurar-momento

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Governanca, Catalogo, Contratos e Qualidade de Dados"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-18s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 0 ambiente, 1 inventario, 2 glossario,"
	@echo "  3 catalogo, 4 contrato, 5 SLA, 6 qualidade, 7 LGPD, 8 IA"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe o banco e as ferramentas, e carrega tudo na primeira vez
	$(DC) up -d
	@echo "aguardando os containers ficarem prontos..."
	@bash scripts/esperar.sh
	@$(FERR) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar."
	@echo "  Primeira vez? Continue em trilha/01_inventario/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## carrega o ambiente (args=--limpar apaga TUDO e carrega de novo)
	@bash scripts/esperar.sh
	@$(FERR) bash carga/carregar.sh $(args)

status:      ## onde eu parei? os servicos e o que ja foi feito em cada etapa
	@bash scripts/status.sh

derruba:     ## para os containers (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA o banco (os seus artefatos continuam na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs de um servico (make logs s=postgres)
	$(DC) logs -f $(s)

consertar:   ## recria os containers (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
psql:        ## abre o psql no Data Warehouse (saia com \q)
	@docker exec -it governanca_postgres $(PSQL)

sql:         ## roda um arquivo .sql no DW (make sql f=lgpd/perfis.sql)
	@test -n "$(f)" || (echo "uso: make sql f=caminho/do/arquivo.sql" && exit 1)
	@$(FERR) psql -v ON_ERROR_STOP=1 -U sudoers -d liga_sudoers_dw -f $(f)

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@if [ -n "$(c)" ]; then bash scripts/cenario.sh conferir "$(c)"; else bash scripts/conferir.sh $(e); fi

gabarito:    ## aplica a RESPOSTA de uma etapa (make gabarito e=1)
	@test -n "$(e)" || (echo "uso: make gabarito e=N   (N de 1 a 8)" && exit 1)
	@bash scripts/esperar.sh && $(FERR) python -m liga.gabarito e=$(e)

# ------------------------------------------------- comandos de governanca
catalogo:    ## gera as paginas do catalogo em saida/catalogo/
	@bash scripts/esperar.sh && $(FERR) python -m liga.gov catalogo

qualidade:   ## roda as suas regras de qualidade e lista o que foi encontrado
	@bash scripts/esperar.sh && $(FERR) python -m liga.gov qualidade

sla:         ## avalia o SLA e registra as violacoes em gov.sla_violacoes
	@bash scripts/esperar.sh && $(FERR) python -m liga.gov sla

validar-contrato: ## compara o contrato com a tabela real da origem
	@bash scripts/esperar.sh && $(FERR) python -m liga.gov validar-contrato

liberar-ia:  ## mostra o que a IA pode ler e o que foi barrado, com o motivo
	@bash scripts/esperar.sh && $(FERR) python -m liga.gov liberar-ia

relatorios:  ## mostra o faturamento pelos dois relatorios (etapa 2)
	@bash scripts/esperar.sh && $(FERR) python -m liga.gov relatorios

# ---------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/cenario.sh abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@bash scripts/cenario.sh dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@bash scripts/cenario.sh listar

# ----------------------------------------------------------------- manutencao
testar-trilha: ## (manutencao) aplica os gabaritos em ordem e confere a trilha inteira
	@bash scripts/esperar.sh && $(FERR) python tests/testar_trilha.py $(args)

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes; if [ -n "$(s)" ]; then mkdir -p saida && cp -r "$(s)" saida/solucoes; fi
	@$(FERR) python tests/testar_cenarios.py $(if $(s),--solucoes saida/solucoes); r=$$?; rm -rf saida/solucoes; exit $$r

# ------------------------------------------------- provas publicas (sem solucao)
testar-docs: ## (prova) coerencia dos .md e sentinela da familia de imagens
	@python3 tests/conferir_docs.py
	@python3 checar_familia.py .
	@$(MAKE) --no-print-directory conferir-videos

testar-sem-solucao: subir ## (prova) etapas e chamados reprovam sem nada feito + docs
	@$(FERR) python tests/testar_trilha.py
	@$(FERR) python tests/testar_cenarios.py
	@$(MAKE) --no-print-directory testar-docs

testar-com-solucao: subir ## (prova, repo privado) aplica SOLUCOES=pasta: solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || (echo "uso: make testar-com-solucao SOLUCOES=caminho/da/pasta" && exit 1)
	@test -d "$(SOLUCOES)" || { echo "  A pasta das solucoes nao existe: $(SOLUCOES)"; exit 1; }
	@rm -rf saida/solucoes && mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@$(FERR) python tests/testar_cenarios.py --solucoes saida/solucoes; r=$$?; rm -rf saida/solucoes; exit $$r

# ---- restaurar-momento do governanca: carga GERATIVA (= momento) ----
# Sobrescreve o alvo generico do liga.mk: aqui o banco nao vem de uma imagem
# de dados, e sim do gerador canonico (identico ao momento por md5).
restaurar-momento:
	@if [ "$(SIM)" != "1" ]; then \
	  echo "  Isto APAGA o banco e recarrega o momento $(MOMENTO)."; \
	  printf "  Para confirmar, digite SIM: "; read r; \
	  [ "$$r" = "SIM" ] || { echo "  Cancelado."; exit 1; }; \
	fi
	@$(DC) up -d
	@bash scripts/esperar.sh
	@$(FERR) bash carga/carregar.sh --limpar
	@echo "  Momento $(MOMENTO) recarregado (carga do gerador canonico)."
