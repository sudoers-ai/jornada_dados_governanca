-- ==========================================================================
-- Chamado p2: o indicador de completude do CPF esta mentindo (qualidade)
--
-- Edite ESTE arquivo (chamados/p2.sql) e rode:
--     make sql f=chamados/p2.sql   depois   make conferir c=p2
-- O original fica em cenarios/p2/consulta.sql.
-- ==========================================================================

-- O cadastro de CPFs (dados sinteticos: CPFs com digitos repetidos, nada real).
DROP TABLE IF EXISTS chamados.cadastro_cpf CASCADE;
CREATE TABLE chamados.cadastro_cpf (id integer PRIMARY KEY, cpf text);
INSERT INTO chamados.cadastro_cpf (id, cpf) VALUES
  (1,  '11111111111'),   -- preenchido
  (2,  '22222222222'),   -- preenchido
  (3,  NULL),            -- vazio
  (4,  ''),              -- string vazia
  (5,  '   '),           -- so espacos
  (6,  '00000000000'),   -- placeholder de "sem CPF"
  (7,  'N/D'),           -- texto no lugar do numero
  (8,  '123'),           -- curto demais
  (9,  '33333333333'),   -- preenchido
  (10, '44444444444');   -- preenchido

-- A regra ATUAL (buga): considera preenchido quando o CPF nao e NULO.
DROP VIEW IF EXISTS chamados.cpf_status CASCADE;
CREATE VIEW chamados.cpf_status AS
  SELECT id, (cpf IS NOT NULL) AS preenchido
  FROM chamados.cadastro_cpf;

-- TODO (voce): refaca a visao chamados.cpf_status para so marcar preenchido um
-- CPF de verdade: 11 digitos, sem vazio, espacos nem placeholder de zeros.
