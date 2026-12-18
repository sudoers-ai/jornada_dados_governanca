-- ==========================================================================
-- Perfis de acesso e visao de dados minimos - a SUA vez (etapa 7)
--
-- Crie o perfil_marketing (role sem login) e a visao gov.vw_clientes_marketing
-- com SO os campos que uma campanha precisa (id, nome, uf, consentimento).
-- O CPF, o e-mail e o telefone ficam DE FORA, e o marketing NAO recebe acesso
-- a tabela crua gov.clientes_cadastro.
--
-- Rode com: make sql f=lgpd/perfis.sql
-- Roteiro:  trilha/07_lgpd/README.md
-- ==========================================================================
SET client_min_messages = warning;

-- TODO: crie o perfil_marketing e, se quiser, o perfil_analista (de confianca).

-- TODO: CREATE OR REPLACE VIEW gov.vw_clientes_marketing AS SELECT ... ;

-- TODO: GRANT USAGE no schema gov e SELECT na visao ao perfil_marketing,
--       sem dar acesso a gov.clientes_cadastro.
