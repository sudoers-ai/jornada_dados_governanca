-- ==========================================================================
-- Chamado p3: o mesmo cliente duas vezes na campanha (unicidade)
--
-- Edite ESTE arquivo (chamados/p3.sql) e rode:
--     make sql f=chamados/p3.sql   depois   make conferir c=p3
-- O original fica em cenarios/p3/consulta.sql.
-- ==========================================================================

-- A lista de contatos (dados sinteticos: CPFs de digitos repetidos).
DROP TABLE IF EXISTS chamados.contatos CASCADE;
CREATE TABLE chamados.contatos (id integer PRIMARY KEY, nome text, email text, cpf text);
INSERT INTO chamados.contatos (id, nome, email, cpf) VALUES
  (1, 'Ana Lima',  'ana@x.test',   '111.111.111-11'),
  (2, 'Bruno Sa',  'bruno@x.test', '22222222222'),
  (3, 'Ana Lima',  'ana@x.test',   '11111111111'),    -- mesmo cliente do id 1
  (4, 'Caio Reis', 'caio@x.test',  '33333333333'),
  (5, 'Bruno S.',  'bruno2@x.test','222.222.222-22'),  -- mesmo cliente do id 2
  (6, 'Duda Melo', 'duda@x.test',  '44444444444'),
  (7, 'Edu Rocha', 'edu@x.test',   NULL),              -- sem CPF
  (8, 'Edu Rocha', 'edu@x.test',   '');                -- sem CPF

-- A regra ATUAL (buga): compara o CPF do jeito que veio, entao "111.111.111-11"
-- e "11111111111" parecem clientes diferentes.
DROP VIEW IF EXISTS chamados.duplicados CASCADE;
CREATE VIEW chamados.duplicados AS
  SELECT id FROM (
    SELECT id, row_number() OVER (PARTITION BY cpf ORDER BY id) AS rn
    FROM chamados.contatos
    WHERE cpf IS NOT NULL AND cpf <> ''
  ) t
  WHERE rn > 1;

-- TODO (voce): normalize o CPF (so digitos) antes de comparar, para a regra
-- enxergar o mesmo cliente com e sem pontuacao. Contato sem CPF nao e repetido.
