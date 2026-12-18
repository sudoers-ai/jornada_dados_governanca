-- Chamado j1: a tabela nova entrou sem responsavel no inventario.
-- O seu trabalho: registrar o dono, o steward e o custodian de faturamento_regional.
-- Edite este arquivo (chamados/j1.sql), complete o INSERT marcado e rode:
--   make sql f=chamados/j1.sql   depois   make conferir c=j1

DROP TABLE IF EXISTS chamados.inventario CASCADE;
CREATE TABLE chamados.inventario (
    tabela    text PRIMARY KEY,
    dono      text,
    steward   text,
    custodian text
);

INSERT INTO chamados.inventario (tabela, dono, steward, custodian) VALUES
  ('fato_pedidos',       'Comercial (Capitão Manza)', 'Analista de Vendas',     'Engenharia de Dados da Liga'),
  ('fato_ciclo_pedido',  'Operacoes (Thalyra)',      'Analista de Operacoes',  'Engenharia de Dados da Liga'),
  ('fato_entregas',      'Logistica (Thalyra)',      'Analista de Logistica',  'Engenharia de Dados da Liga'),
  ('dim_pessoas',        'Cadastro (Sudoers)',       'Steward de Clientes',    'Engenharia de Dados da Liga'),
  ('dim_produtos',       'Catalogo de Produtos',     'Analista de Produtos',   'Engenharia de Dados da Liga');

-- A tabela nova do relatorio do Comercial:
DROP TABLE IF EXISTS chamados.faturamento_regional CASCADE;
CREATE TABLE chamados.faturamento_regional (uf char(2), faturamento numeric(12,2));
INSERT INTO chamados.faturamento_regional VALUES ('SP', 1000), ('RJ', 500), ('MG', 300);

-- TODO (voce): registre o responsavel de faturamento_regional. Descomente e complete:
-- INSERT INTO chamados.inventario (tabela, dono, steward, custodian)
--   VALUES ('faturamento_regional', '???', '???', '???');
