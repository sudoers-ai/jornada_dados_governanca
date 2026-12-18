-- Chamado j3: dois relatorios, dois faturamentos.
-- O comercial soma TUDO (inclui cancelados e devolvidos); o financeiro ja segue
-- a definicao do glossario. O seu trabalho: alinhar o comercial a definicao.
-- Edite chamados/j3.sql e rode: make sql f=chamados/j3.sql ; make conferir c=j3

-- Relatorio do Comercial (ERRADO: inclui cancelados e devolvidos)
DROP VIEW IF EXISTS chamados.faturamento_comercial CASCADE;
CREATE VIEW chamados.faturamento_comercial AS
  SELECT round(sum(valor_total), 2) AS total FROM public.fato_ciclo_pedido;

-- Relatorio do Financeiro (segue o glossario)
DROP VIEW IF EXISTS chamados.faturamento_financeiro CASCADE;
CREATE VIEW chamados.faturamento_financeiro AS
  SELECT round(sum(valor_total), 2) AS total FROM public.fato_ciclo_pedido
  WHERE status_atual NOT IN ('cancelado', 'devolvido');

-- TODO (voce): refaca chamados.faturamento_comercial para seguir a MESMA
-- definicao do glossario (sem cancelados e sem devolvidos).
