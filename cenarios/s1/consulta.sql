-- ==========================================================================
-- Chamado s1: onde esta o CPF do cliente (mapa de dados pessoais - LGPD)
--
-- Edite ESTE arquivo (chamados/s1.sql) e rode:
--     make sql f=chamados/s1.sql   depois   make conferir c=s1
-- O original fica em cenarios/s1/consulta.sql.
-- ==========================================================================

-- O vocabulario do juridico: nomes de coluna que sao dado pessoal, e a classe.
DROP TABLE IF EXISTS chamados.dicionario CASCADE;
CREATE TABLE chamados.dicionario (coluna text PRIMARY KEY, classe text NOT NULL);
INSERT INTO chamados.dicionario (coluna, classe) VALUES
  ('cpf',      'restrita'),
  ('email',    'confidencial'),
  ('telefone', 'confidencial'),
  ('nome',     'interna');

-- As copias do cadastro que foram parar em outros lugares (dados sinteticos).
DROP TABLE IF EXISTS chamados.backup_2025 CASCADE;
CREATE TABLE chamados.backup_2025 (id bigint, nome text, cpf char(11), email text);

DROP TABLE IF EXISTS chamados.export_bi CASCADE;
CREATE TABLE chamados.export_bi (cliente_id bigint, cpf char(11), uf char(2), telefone varchar(20));

-- Decoys: nao tem dado pessoal, ou tem uma coluna de 11 digitos que NAO e CPF.
DROP TABLE IF EXISTS chamados.pedidos CASCADE;
CREATE TABLE chamados.pedidos (id integer, cliente_id bigint, valor numeric(10,2));

DROP TABLE IF EXISTS chamados.suporte CASCADE;
CREATE TABLE chamados.suporte (id integer, protocolo char(11), assunto text);

-- A visao ATUAL (incompleta): olha so o cadastro oficial em gov, e esquece as copias.
DROP VIEW IF EXISTS chamados.mapa_pessoal CASCADE;
CREATE VIEW chamados.mapa_pessoal AS
  SELECT 'gov'::text AS schema_nome, 'clientes_cadastro'::text AS tabela,
         d.coluna, d.classe
  FROM chamados.dicionario d;

-- TODO (voce): refaca chamados.mapa_pessoal para listar TODO lugar com dado
-- pessoal em gov e em chamados, cruzando information_schema.columns com o
-- chamados.dicionario. Nao liste a propria tabela dicionario nem decoys.
