-- Chamado j2: a visao do parceiro expoe CPF e e-mail crus.
-- O seu trabalho: (1) classificar cpf e email em chamados.classificacao;
--                 (2) refazer a visao chamados.extrato_parceiro mascarando o CPF.
-- Edite chamados/j2.sql e rode: make sql f=chamados/j2.sql ; make conferir c=j2

DROP TABLE IF EXISTS chamados.classificacao CASCADE;
CREATE TABLE chamados.classificacao (
    coluna       text PRIMARY KEY,
    classe       text,     -- publica | interna | confidencial | restrita
    dado_pessoal boolean
);

-- A visao do jeito que chegou: VAZANDO o CPF e o e-mail crus.
DROP VIEW IF EXISTS chamados.extrato_parceiro CASCADE;
CREATE VIEW chamados.extrato_parceiro AS
  SELECT id, nome, cpf::text AS cpf, email::text AS email FROM gov.clientes_cadastro;

-- TODO (voce):
-- 1) classifique:
--    INSERT INTO chamados.classificacao (coluna, classe, dado_pessoal) VALUES
--      ('cpf', '???', true), ('email', '???', true);
-- 2) refaca a visao mantendo a coluna cpf, porem MASCARADA (sem o numero cru).
