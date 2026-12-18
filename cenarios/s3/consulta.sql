-- ==========================================================================
-- Chamado s3: bateria de testes de qualidade do cadastro (uma linha por teste)
--
-- Edite ESTE arquivo (chamados/s3.sql) e rode:
--     make sql f=chamados/s3.sql   depois   make conferir c=s3
-- O original fica em cenarios/s3/consulta.sql.
-- ==========================================================================

-- O cadastro a testar (dados sinteticos, LIMPOS: sem defeito plantado).
DROP TABLE IF EXISTS chamados.cadastro_q CASCADE;
CREATE TABLE chamados.cadastro_q (
    id integer PRIMARY KEY, cpf char(11), email text, uf char(2), dt_cadastro date);
INSERT INTO chamados.cadastro_q VALUES
  (1, '11111111111', 'ana@x.test',   'SP', DATE '2026-08-01'),
  (2, '22222222222', 'bruno@x.test', 'MG', DATE '2026-08-10'),
  (3, '33333333333', 'caio@x.test',  'RJ', DATE '2026-08-15'),
  (4, '44444444444', 'duda@x.test',  'SP', DATE '2026-07-20');

-- As UFs que a Liga atende (a lista valida da dimensao consistencia).
DROP TABLE IF EXISTS chamados.uf_valida CASCADE;
CREATE TABLE chamados.uf_valida (uf char(2) PRIMARY KEY);
INSERT INTO chamados.uf_valida VALUES ('SP'), ('MG'), ('RJ');

-- A bateria ATUAL (incompleta): so completude e validade, e os dois sempre verde.
DROP VIEW IF EXISTS chamados.testes_qualidade CASCADE;
CREATE VIEW chamados.testes_qualidade AS
  SELECT 'CPF preenchido'::text AS teste, 'completude'::text AS dimensao,
         true AS ok, ''::text AS detalhe
  UNION ALL
  SELECT 'e-mail com @', 'validade', true, '';

-- TODO (voce): cubra as CINCO dimensoes (completude, validade, unicidade,
-- consistencia, atualidade) e faca cada 'ok' refletir os dados de verdade.
-- Para a atualidade, compare com gov.ref() (a foto da Liga), nunca com now().
