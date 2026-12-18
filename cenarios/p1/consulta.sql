-- ==========================================================================
-- Chamado p1: o fornecedor mudou a coluna sem avisar (contrato de dados)
--
-- Edite ESTE arquivo (chamados/p1.sql) e rode:
--     make sql f=chamados/p1.sql   depois   make conferir c=p1
-- O original fica em cenarios/p1/consulta.sql.
-- ==========================================================================

-- A tabela que o fornecedor ENTREGA HOJE (dados sinteticos).
DROP TABLE IF EXISTS chamados.pedidos_fornecedor CASCADE;
CREATE TABLE chamados.pedidos_fornecedor (
    id          integer PRIMARY KEY,
    dt_venda    timestamp NOT NULL,
    valor_bruto numeric(10,2) NOT NULL,   -- antes se chamava valor_total
    status      varchar(20) NOT NULL,
    cliente_id  bigint NOT NULL,
    cupom       varchar(20)               -- coluna nova
);
INSERT INTO chamados.pedidos_fornecedor VALUES
  (1, '2026-08-20 10:00', 100.00, 'pago',      501, NULL),
  (2, '2026-08-20 11:00', 250.50, 'pago',      502, 'BEMVINDO'),
  (3, '2026-08-21 09:30',  75.00, 'cancelado', 503, NULL),
  (4, '2026-08-21 14:00', 480.00, 'enviado',   501, 'FRETE10'),
  (5, '2026-08-22 16:45', 320.00, 'pago',      504, NULL);

-- O contrato ACORDADO, do jeito que estava ANTES da mudanca (versao 1.0.0).
DROP TABLE IF EXISTS chamados.contrato_pedidos CASCADE;
CREATE TABLE chamados.contrato_pedidos (
    coluna text PRIMARY KEY,
    tipo   text NOT NULL
);
INSERT INTO chamados.contrato_pedidos (coluna, tipo) VALUES
  ('id',          'integer'),
  ('dt_venda',    'timestamp'),
  ('valor_total', 'numeric'),    -- o fornecedor renomeou esta coluna
  ('status',      'varchar'),
  ('cliente_id',  'bigint');

DROP TABLE IF EXISTS chamados.contrato_versao CASCADE;
CREATE TABLE chamados.contrato_versao (versao text NOT NULL);
INSERT INTO chamados.contrato_versao (versao) VALUES ('1.0.0');

-- TODO (voce): deixe chamados.contrato_pedidos igual as colunas reais de
-- chamados.pedidos_fornecedor (acima) e suba a versao em chamados.contrato_versao.
-- Renomear ou remover coluna quebra quem consome: e mudanca MAIOR (ex.: 2.0.0).
