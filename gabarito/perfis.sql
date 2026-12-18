-- ==========================================================================
-- Perfis de acesso e visao de dados minimos - GABARITO (lgpd/perfis.sql)
--
-- Modelo: os privilegios vao para PERFIS (roles sem login). A visao do
-- marketing mostra so o necessario; o CPF e o e-mail ficam fora dela, e a
-- tabela crua nao e concedida ao marketing. Pode rodar de novo.
-- ==========================================================================
SET client_min_messages = warning;

DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'perfil_marketing') THEN
    CREATE ROLE perfil_marketing NOLOGIN;
  END IF;
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'perfil_analista') THEN
    CREATE ROLE perfil_analista NOLOGIN;
  END IF;
END $$;

GRANT USAGE ON SCHEMA gov TO perfil_marketing, perfil_analista;

-- A visao de dados minimos para campanhas: SEM CPF, e-mail nem telefone.
CREATE OR REPLACE VIEW gov.vw_clientes_marketing AS
  SELECT id, nome, uf, consentimento_marketing
  FROM gov.clientes_cadastro
  WHERE consentimento_marketing;

-- O marketing le a visao, mas NAO a tabela crua.
REVOKE ALL ON gov.clientes_cadastro FROM perfil_marketing;
GRANT SELECT ON gov.vw_clientes_marketing TO perfil_marketing;

-- O analista (perfil de confianca) le a tabela crua.
GRANT SELECT ON gov.clientes_cadastro TO perfil_analista;
