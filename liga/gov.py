# -*- coding: utf-8 -*-
"""
O coracao da verificacao de Governanca.

Cada etapa que conta pede um ARTEFATO que o aluno escreve (um YAML, um SQL) e
confere esse artefato contra o estado real dos bancos. A conferencia so LE: nao
altera o DW nem o transacional. O schema gov e os perfis de acesso so sao
lidos (a etapa 7 e que os cria, pelo SQL do aluno).

As etapas, e o que o aluno constroi:
  1 inventario    governanca/inventario.yaml   (dono, steward e custodian de cada tabela)
  2 glossario     governanca/glossario.yaml    (faturamento e cliente ativo, uma definicao so)
  3 catalogo      governanca/catalogo.yaml     (metadados e linhagem ate a origem)
  4 contrato      contratos/vendas_pedidos.yaml(esquema, semantica e versao)
  5 sla           governanca/sla.yaml          (atualidade, completude e disponibilidade)
  6 qualidade     qualidade/regras.yaml        (as regras por dimensao)
  7 lgpd          lgpd/classificacao.yaml + lgpd/perfis.sql  (classificacao e acesso minimo)
  8 ia            ia/liberacao.yaml            (proveniencia e permissao do que a IA le)

Este modulo tambem move os comandos de conveniencia do Makefile:
  python -m liga.gov catalogo|qualidade|sla|validar-contrato|liberar-ia|relatorios
"""
import json
import os
import sys

from liga import resumo
from liga.banco import (A, C, F, N, R, RAIZ, V, colunas, conexao_dw, conexao_oltp,
                        existe_coluna, familia, ler_yaml, tabelas_base,
                        tem_placeholder, um, ErroArtefato)

ART = {
    1: "governanca/inventario.yaml",
    2: "governanca/glossario.yaml",
    3: "governanca/catalogo.yaml",
    4: "contratos/vendas_pedidos.yaml",
    5: "governanca/sla.yaml",
    6: "qualidade/regras.yaml",
    7: "lgpd/classificacao.yaml",
    8: "ia/liberacao.yaml",
}
TITULO = {
    0: "Ambiente", 1: "Quem e o dono?", 2: "O glossario",
    3: "O catalogo e a linhagem", 4: "O contrato de dados", 5: "O SLA",
    6: "Perfil e regras de qualidade", 7: "Dados sensiveis e LGPD", 8: "Pronto para a IA?",
}
CURTO = {
    0: "ambiente", 1: "inventario", 2: "glossario", 3: "catalogo", 4: "contrato",
    5: "SLA", 6: "qualidade", 7: "LGPD", 8: "IA",
}
ROTEIRO = {n: "trilha/%02d_%s/README.md" % (n, s) for n, s in {
    0: "ambiente", 1: "inventario", 2: "glossario", 3: "catalogo", 4: "contrato",
    5: "sla", 6: "qualidade", 7: "lgpd", 8: "ia"}.items()}
ROTEIRO[0] = "README.md"
ULTIMA = 8

PAINEL = ["faturamento_mensal", "clientes_ativos", "peso_medio_diario"]


class Rel:
    """Acumula as linhas do relatorio e as pendencias de uma etapa."""
    def __init__(self):
        self.linhas, self.pend = [], []

    def ok(self, t):
        self.linhas.append((V, "OK", t))

    def erro(self, t, *detalhes):
        self.pend.append(t)
        self.linhas.append((R, "X", t))
        for d in detalhes:
            self.linhas.append(("det", "", d))

    def aviso(self, t):
        self.linhas.append((A, "!", t))

    def render(self):
        out = []
        for cor, marca, t in self.linhas:
            if cor == "det":
                out.append("       %s" % t)
            else:
                out.append("  %s%s%s %s" % (cor, marca, F, t))
        return out


def _ler(rel, etapa):
    try:
        dados = ler_yaml(ART[etapa])
    except ErroArtefato as e:
        rel.erro("artefato nao lido: %s (%s)" % (str(e), ART[etapa]))
        return None, True
    if not dados or tem_placeholder(dados):
        rel.erro("%s ainda tem o marcador ??? do esqueleto (preencha com a sua resposta)" % ART[etapa])
        return dados, True
    return dados, False


def _num(v):
    return float(str(v).replace(",", "."))


def etapa1():
    rel = Rel()
    dados, parar = _ler(rel, 1)
    if parar:
        return rel
    con = conexao_dw()
    cur = con.cursor()
    try:
        reais = set(tabelas_base(cur, "public"))
        reais.add("clientes_cadastro")  # o cadastro de clientes (schema gov) tambem e governado
    finally:
        con.close()
    inv = dados.get("tabelas") or {}
    if not isinstance(inv, dict):
        rel.erro("inventario.yaml: a chave 'tabelas' deve mapear cada tabela -> {dono, steward, custodian}")
        return rel
    faltando = sorted(t for t in reais if t not in inv)
    if faltando:
        rel.erro("tabelas do DW sem entrada no inventario: %s" % ", ".join(faltando))
    sobrando = sorted(t for t in inv if t not in reais)
    if sobrando:
        rel.aviso("tabelas no inventario que nao existem no DW (ignoradas): %s" % ", ".join(sobrando))
    sem_resp = []
    for t in sorted(reais & set(inv)):
        e = inv[t] or {}
        for papel in ("dono", "steward", "custodian"):
            v = str(e.get(papel) or "").strip()
            if not v or "?" in v:
                sem_resp.append("%s.%s" % (t, papel))
    if sem_resp:
        rel.erro("responsavel em branco: %s" % ", ".join(sem_resp))
    if not faltando and not sem_resp:
        rel.ok("as %d tabelas do DW tem dono, steward e custodian" % len(reais))
    return rel


def _escalar(cur, sql):
    cur.execute("SELECT (%s) AS v" % sql.rstrip().rstrip(";"))
    return cur.fetchone()[0]


def _referencia(etapa):
    """Os numeros esperados, so em resumo (liga/resumo.py); fixos porque os dados sao deterministicos."""
    with open(os.path.join(RAIZ, "liga", "referencia.json"), encoding="utf-8") as fh:
        return json.load(fh)["etapa%d" % etapa]


def etapa2():
    rel = Rel()
    dados, parar = _ler(rel, 2)
    if parar:
        return rel
    termos = dados.get("termos") or {}
    ref = _referencia(2)
    con = conexao_dw()
    cur = con.cursor()
    try:
        for termo in ("faturamento", "cliente_ativo"):
            d = termos.get(termo) or {}
            definicao = str(d.get("definicao") or "").strip()
            sql = str(d.get("sql") or "").strip()
            if len(definicao) < 15 or "?" in definicao:
                rel.erro("%s: falta uma definicao de negocio (texto claro, sem ???)" % termo)
                continue
            if not sql or "?" in sql:
                rel.erro("%s: falta a consulta SQL que mede o termo" % termo)
                continue
            try:
                got = _escalar(cur, sql)
            except Exception as e:
                rel.erro("%s: a consulta nao rodou: %s" % (termo, str(e).splitlines()[0][:150]))
                continue
            x = None if got is None else _num(got)
            esperado = resumo.achar(termo, ref[termo], x, 0.02)
            if esperado is None:
                detalhes = ["o comercial e o financeiro so batem quando os dois usam esta definicao"]
                chave = termo + "_corte_na_foto"            # um erro conhecido, nao a resposta
                if chave in ref and resumo.achar(chave, ref[chave], x) is not None:
                    detalhes.append("esse e o numero de quem corta na foto do DW (01/09/2026 00:00): nao corte, "
                                    "os pedidos feitos depois dela, no proprio dia 01/09, tambem contam")
                rel.erro("%s: a consulta deu %s, e nao bate" % (termo, got), *detalhes)
            else:
                rel.ok("%s: definido e medido (%s)" % (termo, esperado))
    finally:
        con.close()
    return rel


def _hop_valido(cur_dw, cur_oltp, hop):
    try:
        base, resto = str(hop).split(":", 1)
        schema, tabela, coluna = resto.split(".")
    except ValueError:
        return None
    cur = cur_dw if base == "dw" else cur_oltp if base == "oltp" else None
    if cur is None:
        return None
    return existe_coluna(cur, schema, tabela, coluna)


def etapa3():
    rel = Rel()
    dados, parar = _ler(rel, 3)
    if parar:
        return rel
    cols = dados.get("colunas") or {}
    con_dw, con_oltp = conexao_dw(), conexao_oltp()
    cur_dw, cur_oltp = con_dw.cursor(), con_oltp.cursor()
    try:
        for nome in PAINEL:
            d = cols.get(nome) or {}
            neg = str(d.get("descricao_negocio") or "").strip()
            tec = str(d.get("tipo_tecnico") or "").strip()
            linhagem = d.get("linhagem") or []
            if len(neg) < 10 or "?" in neg:
                rel.erro("%s: falta a descricao de negocio" % nome)
            if not tec or "?" in tec:
                rel.erro("%s: falta o metadado tecnico (tipo da coluna)" % nome)
            if not isinstance(linhagem, list) or len(linhagem) < 2:
                rel.erro("%s: a linhagem precisa de pelo menos 2 saltos (do painel ate a origem)" % nome)
                continue
            ruins = [h for h in linhagem if not _hop_valido(cur_dw, cur_oltp, h)]
            if ruins:
                rel.erro("%s: salto(s) de linhagem que nao apontam para uma coluna real: %s"
                         % (nome, ", ".join(str(r) for r in ruins)),
                         "use o formato dw:public.tabela.coluna ou oltp:public.tabela.coluna")
                continue
            if not any(str(h).startswith("oltp:") for h in linhagem):
                rel.erro("%s: a linhagem nao chega ao transacional (origem): falta um salto oltp:" % nome)
                continue
            rel.ok("%s: metadados completos e linhagem ate a origem (%d saltos)" % (nome, len(linhagem)))
    finally:
        con_dw.close()
        con_oltp.close()
    return rel


def validar_contrato(dados=None, rel=None):
    rel = rel or Rel()
    if dados is None:
        try:
            dados = ler_yaml("contratos/vendas_pedidos.yaml")
        except ErroArtefato as e:
            rel.erro(str(e))
            return rel
    if not dados or tem_placeholder(dados):
        rel.erro("contratos/vendas_pedidos.yaml ainda tem o marcador ??? do esqueleto")
        return rel
    ver = str(dados.get("versao") or "")
    import re as _re
    if not _re.match(r"^\d+\.\d+(\.\d+)?$", ver):
        rel.erro("versao ausente ou fora do formato semver (ex.: 1.0.0): '%s'" % ver)
    resp = dados.get("responsaveis") or {}
    if not str(resp.get("produtor") or "").strip() or not str(resp.get("consumidor") or "").strip():
        rel.erro("responsaveis: faltam o produtor (vendas) e/ou o consumidor (dados)")
    esquema = dados.get("esquema") or []
    declaradas = {c.get("coluna"): c for c in esquema if isinstance(c, dict)}
    con = conexao_oltp()
    cur = con.cursor()
    try:
        reais = colunas(cur, "public", "pedidos")
    finally:
        con.close()
    for nome, info in declaradas.items():
        if nome not in reais:
            rel.erro("o contrato declara a coluna '%s', que nao existe em public.pedidos" % nome)
            continue
        tipo_real, obrig_real = reais[nome]
        if familia(info.get("tipo")) != familia(tipo_real):
            rel.erro("%s: tipo declarado %s, mas no transacional e %s" % (nome, info.get("tipo"), tipo_real))
        if obrig_real and not info.get("obrigatorio"):
            rel.erro("%s: a coluna e NOT NULL na origem, mas o contrato nao a marca como obrigatorio" % nome)
    faltam = [c for c, (_, nn) in reais.items() if nn and c not in declaradas]
    if faltam:
        rel.erro("colunas obrigatorias da origem fora do contrato: %s" % ", ".join(faltam),
                 "um contrato tem que descrever TODAS as colunas obrigatorias do produtor")
    for chave in ("id", "valor_total", "dt_venda"):
        sem = (declaradas.get(chave) or {}).get("semantica")
        if chave in declaradas and (not str(sem or "").strip() or "?" in str(sem)):
            rel.erro("%s: falta a semantica (o que a coluna significa para o negocio)" % chave)
    if not rel.pend:
        rel.ok("contrato v%s: esquema bate com public.pedidos, com semantica e responsaveis" % ver)
    return rel


def etapa4():
    return validar_contrato()


def avaliar_sla(registrar=False):
    try:
        dados = ler_yaml("governanca/sla.yaml")
    except ErroArtefato as e:
        return [], str(e)
    ind = dados.get("indicadores") or {}
    violacoes = []
    con = conexao_dw()
    cur = con.cursor()
    try:
        a = ind.get("atualidade") or {}
        if str(a.get("max_horas") or "").strip() not in ("", "???"):
            maxh = _num(a["max_horas"])
            cur.execute("SELECT tabela, EXTRACT(EPOCH FROM (gov.ref() - ultima_carga))/3600 FROM gov.carga_log")
            for tabela, horas in cur.fetchall():
                if float(horas) > maxh:
                    violacoes.append(("atualidade", tabela,
                                      "ultima carga ha %.0fh (limite %.0fh)" % (horas, maxh)))
        c = ind.get("completude") or {}
        if c.get("tabela") and c.get("coluna") and str(c.get("min_preenchido_pct") or "").strip() not in ("", "???"):
            alvo = str(c["tabela"])
            sch, tab = alvo.split(".") if "." in alvo else ("gov", alvo)
            pct = um(cur, "SELECT 100.0 * count(%s) / NULLIF(count(*),0) FROM %s.%s" % (c["coluna"], sch, tab))
            if pct is not None and float(pct) < _num(c["min_preenchido_pct"]):
                violacoes.append(("completude", "%s.%s.%s" % (sch, tab, c["coluna"]),
                                  "%.1f%% preenchido (minimo %s%%)" % (pct, c["min_preenchido_pct"])))
        d = ind.get("disponibilidade") or {}
        if d.get("tabela") and str(d.get("min_linhas") or "").strip() not in ("", "???"):
            alvo = str(d["tabela"])
            sch, tab = alvo.split(".") if "." in alvo else ("public", alvo)
            n = um(cur, "SELECT count(*) FROM %s.%s" % (sch, tab))
            if n is not None and int(n) < int(_num(d["min_linhas"])):
                violacoes.append(("disponibilidade", "%s.%s" % (sch, tab),
                                  "%d linhas (minimo %s)" % (n, d["min_linhas"])))
        if registrar:
            cur.execute("TRUNCATE gov.sla_violacoes RESTART IDENTITY")
            for indq, obj, det in violacoes:
                cur.execute("INSERT INTO gov.sla_violacoes (indicador, objeto, detalhe) VALUES (%s,%s,%s)",
                            (indq, obj, det))
    finally:
        con.close()
    return violacoes, None


def etapa5():
    rel = Rel()
    dados, parar = _ler(rel, 5)
    if parar:
        return rel
    ind = dados.get("indicadores") or {}
    for chave, campos in (("atualidade", ["max_horas"]),
                          ("completude", ["tabela", "coluna", "min_preenchido_pct"]),
                          ("disponibilidade", ["tabela", "min_linhas"])):
        d = ind.get(chave) or {}
        faltam = [c for c in campos if str(d.get(c) or "").strip() in ("", "???") or "?" in str(d.get(c))]
        if faltam:
            rel.erro("indicador %s: faltam os campos %s" % (chave, ", ".join(faltam)))
    if rel.pend:
        return rel
    violacoes, erro = avaliar_sla(registrar=True)
    if erro:
        rel.erro("nao consegui avaliar o SLA: %s" % erro)
        return rel
    plantada = [x for x in violacoes if x[0] == "atualidade" and "fato_peso_diario" in x[1]]
    if plantada:
        rel.ok("os 3 indicadores estao definidos e o SLA roda")
        rel.ok("violacao plantada registrada: %s em %s (%s)" % plantada[0])
        outras = [x for x in violacoes if x not in plantada]
        if outras:
            rel.ok("o SLA tambem pegou: %s" % "; ".join("%s/%s" % (v[0], v[1]) for v in outras))
    else:
        rel.erro("o SLA rodou, mas nao registrou a violacao de atualidade de public.fato_peso_diario",
                 "o indicador de atualidade precisa de um limite (max_horas) que pegue uma carga atrasada")
    return rel


def _sqlstr(s):
    return "'" + str(s).replace("'", "''") + "'"


def avaliar_qualidade():
    try:
        dados = ler_yaml("qualidade/regras.yaml")
    except ErroArtefato as e:
        return set(), str(e)
    regras = dados.get("regras") or []
    flags = set()
    con = conexao_dw()
    cur = con.cursor()
    try:
        for r in regras:
            if not isinstance(r, dict):
                continue
            coluna = r.get("coluna")
            dim = r.get("dimensao")
            tipo = r.get("tipo")
            par = r.get("parametros") or {}
            if not coluna or not dim or not tipo or "?" in "%s%s%s" % (coluna, dim, tipo):
                continue
            if tipo == "unico":
                cur.execute("SELECT id FROM gov.clientes_cadastro WHERE %s IN "
                            "(SELECT %s FROM gov.clientes_cadastro WHERE %s IS NOT NULL "
                            " GROUP BY %s HAVING count(*) > 1)" % (coluna, coluna, coluna, coluna))
                for (cid,) in cur.fetchall():
                    flags.add((cid, coluna, dim))
                continue
            cond = None
            if tipo == "nao_nulo":
                cond = "%s IS NULL" % coluna
            elif tipo == "nao_futuro":
                cond = "%s > gov.ref()::date" % coluna
            elif tipo == "formato" and par.get("regex"):
                cond = "%s !~ %s" % (coluna, _sqlstr(par["regex"]))
            elif tipo == "dominio" and par.get("valores"):
                lista = ", ".join(_sqlstr(str(v)) for v in par["valores"])
                cond = "%s NOT IN (%s)" % (coluna, lista)
            if cond is None:
                continue
            cur.execute("SELECT id FROM gov.clientes_cadastro WHERE %s" % cond)
            for (cid,) in cur.fetchall():
                flags.add((cid, coluna, dim))
    finally:
        con.close()
    return flags, None


def etapa6():
    rel = Rel()
    dados, parar = _ler(rel, 6)
    if parar:
        return rel
    flags, erro = avaliar_qualidade()
    if erro:
        rel.erro("nao consegui rodar as regras: %s" % erro)
        return rel
    con = conexao_dw()
    cur = con.cursor()
    try:
        cur.execute("SELECT cliente_id, coluna, dimensao FROM gov.defeitos_plantados ORDER BY cliente_id")
        plantados = [tuple(x) for x in cur.fetchall()]
    finally:
        con.close()
    nao_pegos = [p for p in plantados if p not in flags]
    if not nao_pegos:
        dims = sorted({p[2] for p in plantados})
        rel.ok("as suas regras acharam os %d defeitos plantados, nas dimensoes: %s"
               % (len(plantados), ", ".join(dims)))
    else:
        rel.erro("faltou achar %d de %d defeitos plantados" % (len(nao_pegos), len(plantados)))
        for cid, col, dim in nao_pegos[:6]:
            rel.erro(" cliente %s, coluna %s (dimensao %s) nao foi pego por nenhuma regra" % (cid, col, dim))
    return rel


SENSIVEIS = {
    "cpf": ("restrita", "confidencial"),
    "email": ("confidencial", "restrita"),
    "telefone": ("confidencial", "restrita"),
    "nome": ("interna", "confidencial", "restrita"),
}


def _pode(cur, role, sql):
    try:
        cur.execute("SET ROLE %s" % role)
        cur.execute(sql)
        cur.fetchall()
        ok = True
    except Exception:
        ok = False
    finally:
        try:
            cur.execute("RESET ROLE")
        except Exception:
            pass
    return ok


def etapa7():
    rel = Rel()
    dados, parar = _ler(rel, 7)
    if parar:
        return rel
    classif = dados.get("colunas") or {}
    for col, classes_ok in SENSIVEIS.items():
        d = classif.get(col) or {}
        classe = str(d.get("classe") or "").strip().lower()
        pessoal = d.get("dado_pessoal")
        if not classe or "?" in classe:
            rel.erro("classificacao: falta a classe da coluna %s" % col)
            continue
        if pessoal is not True:
            rel.erro("classificacao: %s e dado pessoal e precisa de dado_pessoal: true" % col)
        if classe not in classes_ok:
            rel.erro("classificacao: %s esta como '%s'; o minimo para esse dado e %s"
                     % (col, classe, " ou ".join(classes_ok)))
    con = conexao_dw()
    cur = con.cursor()
    try:
        tem_role = bool(um(cur, "SELECT count(*) FROM pg_roles WHERE rolname='perfil_marketing'"))
        tem_view = existe_coluna(cur, "gov", "vw_clientes_marketing", "id")
        if not tem_role:
            rel.erro("falta o perfil perfil_marketing (rode lgpd/perfis.sql)",
                     "🧭 Travou? Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve.",
                     "Leia o «FAQ e erros comuns» do curso, rode make conferir e=7 para ver o que falta e peça ajuda na Recepção da Liga (o grupo em que você entra pelo link que o Cogno te envia",
                     "no privado ao entrar na Liga): cole essa saída e marque o Oráculo.",
                     "Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.")
        if not tem_view:
            rel.erro("falta a visao de dados minimos gov.vw_clientes_marketing (lgpd/perfis.sql)")
        if tem_view:
            cols_view = set(colunas(cur, "gov", "vw_clientes_marketing"))
            vazou = cols_view & {"cpf", "email", "telefone"}
            if vazou:
                rel.erro("a visao do marketing expoe dado sensivel: %s" % ", ".join(sorted(vazou)))
        if tem_role and tem_view:
            pode_view = _pode(cur, "perfil_marketing", "SELECT id FROM gov.vw_clientes_marketing LIMIT 1")
            pode_cpf = _pode(cur, "perfil_marketing", "SELECT cpf FROM gov.clientes_cadastro LIMIT 1")
            if pode_view and not pode_cpf:
                rel.ok("perfil_marketing le a visao minima e e BARRADO no CPF da tabela crua")
            else:
                if not pode_view:
                    rel.erro("perfil_marketing nao consegue ler gov.vw_clientes_marketing (falta o GRANT)")
                if pode_cpf:
                    rel.erro("perfil_marketing conseguiu ler o CPF da tabela crua (deveria ser barrado)")
    finally:
        con.close()
    if not rel.pend:
        rel.ok("classificacao completa: CPF, e-mail, telefone e nome marcados como dado pessoal")
    return rel


def liberar_ia():
    lib = ler_yaml("ia/liberacao.yaml").get("liberados") or []
    try:
        inv = ler_yaml("governanca/inventario.yaml").get("tabelas") or {}
    except ErroArtefato:
        inv = {}
    try:
        classif = ler_yaml("lgpd/classificacao.yaml").get("colunas") or {}
    except ErroArtefato:
        classif = {}
    aprovados, bloqueados = [], []
    for item in lib:
        if not isinstance(item, dict):
            continue
        tabela = str(item.get("tabela") or "")
        coluna = str(item.get("coluna") or "")
        tab_simples = tabela.split(".")[-1]
        dono = str((inv.get(tab_simples) or {}).get("dono") or "").strip()
        permissao = item.get("permissao") is True
        mascarado = item.get("mascarado") is True
        classe = str((classif.get(coluna) or {}).get("classe") or "").lower()
        motivos = []
        if not dono or "?" in dono:
            motivos.append("tabela sem dono no inventario")
        if not permissao:
            motivos.append("sem permissao registrada")
        if classe in ("confidencial", "restrita") and not mascarado:
            motivos.append("dado %s sem mascara" % classe)
        if motivos:
            bloqueados.append((tabela, coluna, "; ".join(motivos)))
        else:
            aprovados.append((tabela, coluna))
    return aprovados, bloqueados


def etapa8():
    rel = Rel()
    dados, parar = _ler(rel, 8)
    if parar:
        return rel
    aprovados, bloqueados = liberar_ia()
    if bloqueados:
        rel.erro("ha dados liberados que nao passam na porta da IA:")
        for tab, col, motivo in bloqueados:
            rel.erro(" %s.%s: %s" % (tab, col, motivo))
        rel.erro("nenhum dado sem dono, sem permissao ou sensivel-sem-mascara pode ser liberado")
    elif not aprovados:
        rel.erro("a liberacao esta vazia: libere ao menos os dados seguros que a IA precisa")
    else:
        rel.ok("%d conjunto(s) liberado(s), todos com dono, permissao e classificacao adequada" % len(aprovados))
        rel.ok("exemplos: %s" % ", ".join("%s.%s" % (t, c) for t, c in aprovados[:4]))
    return rel


ETAPAS = {1: etapa1, 2: etapa2, 3: etapa3, 4: etapa4, 5: etapa5, 6: etapa6, 7: etapa7, 8: etapa8}


def _cmd_catalogo():
    import os
    cols = ler_yaml("governanca/catalogo.yaml").get("colunas") or {}
    try:
        inv = ler_yaml("governanca/inventario.yaml").get("tabelas") or {}
    except ErroArtefato:
        inv = {}
    con = conexao_dw()
    cur = con.cursor()
    saida = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "saida", "catalogo")
    os.makedirs(saida, exist_ok=True)
    linhas = ["# Catalogo de dados da Liga Sudoers", "",
              "> Pagina gerada por make catalogo, a partir de governanca/catalogo.yaml e do inventario.", "",
              "## Tabelas do Data Warehouse", "",
              "| Tabela | Dono | Steward | Custodian |", "|---|---|---|---|"]
    try:
        for t in tabelas_base(cur, "public"):
            e = inv.get(t) or {}
            linhas.append("| %s | %s | %s | %s |"
                          % (t, e.get("dono", "-"), e.get("steward", "-"), e.get("custodian", "-")))
        linhas.append("")
        linhas.append("## Colunas do painel, com linhagem")
        linhas.append("")
        for nome, d in cols.items():
            linhas.append("### %s" % nome)
            linhas.append("- Negocio: %s" % d.get("descricao_negocio", "-"))
            linhas.append("- Tecnico: %s" % d.get("tipo_tecnico", "-"))
            linhas.append("- Linhagem: %s" % " -> ".join(d.get("linhagem") or []))
            linhas.append("")
    finally:
        con.close()
    destino = os.path.join(saida, "index.md")
    with open(destino, "w", encoding="utf-8") as fh:
        fh.write("\n".join(linhas) + "\n")
    print("%sOK catalogo gerado:%s saida/catalogo/index.md" % (V, F))
    return 0


def _cmd_relatorios():
    try:
        termos = ler_yaml("governanca/glossario.yaml").get("termos") or {}
    except ErroArtefato:
        termos = {}
    con = conexao_dw()
    cur = con.cursor()
    try:
        print()
        print("  Faturamento da Liga, pelos dois relatorios:")
        for nome in ("comercial", "financeiro"):
            d = termos.get("faturamento") or {}
            sql = str(d.get("sql") or "").strip()
            try:
                v = _escalar(cur, sql) if sql and "?" not in sql else None
            except Exception:
                v = None
            print("    %-12s %s" % (nome + ":", v if v is not None else "(defina o glossario: etapa 2)"))
        print()
        print("  Quando os dois usam a definicao do glossario, batem no mesmo numero.")
        print()
    finally:
        con.close()
    return 0


def _render(rel):
    for l in rel.render():
        print(l)


def main(args):
    cmd = args[0] if args else ""
    if cmd == "catalogo":
        return _cmd_catalogo()
    if cmd == "relatorios":
        return _cmd_relatorios()
    if cmd == "qualidade":
        flags, erro = avaliar_qualidade()
        if erro:
            print("%sX%s %s" % (R, F, erro))
            return 1
        print("%d celula(s) sinalizada(s) pelas regras:" % len(flags))
        for cid, col, dim in sorted(flags)[:40]:
            print("  cliente %s  %s  (%s)" % (cid, col, dim))
        return 0
    if cmd == "sla":
        violacoes, erro = avaliar_sla(registrar=True)
        if erro:
            print("%sX%s %s" % (R, F, erro))
            return 1
        print("%d violacao(oes) de SLA registrada(s) em gov.sla_violacoes:" % len(violacoes))
        for indq, obj, det in violacoes:
            print("  [%s] %s: %s" % (indq, obj, det))
        return 0
    if cmd == "validar-contrato":
        rel = validar_contrato()
        _render(rel)
        print(("%sOK contrato valido.%s" if not rel.pend else "%sX contrato invalido.%s")
              % (V if not rel.pend else R, F))
        return 0 if not rel.pend else 1
    if cmd == "liberar-ia":
        aprovados, bloqueados = liberar_ia()
        print("Liberados para a IA (%d):" % len(aprovados))
        for t, c in aprovados:
            print("  OK %s.%s" % (t, c))
        print("Bloqueados (%d):" % len(bloqueados))
        for t, c, m in bloqueados:
            print("  X  %s.%s -> %s" % (t, c, m))
        return 0
    print("uso: python -m liga.gov catalogo|qualidade|sla|validar-contrato|liberar-ia|relatorios")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
