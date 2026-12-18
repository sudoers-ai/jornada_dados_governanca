-- ==========================================================================
-- Chamado s2: direito ao esquecimento (anonimizar - LGPD)
--
-- Edite ESTE arquivo (chamados/s2.sql) e rode:
--     make sql f=chamados/s2.sql   depois   make conferir c=s2
-- O original fica em cenarios/s2/consulta.sql.
-- ==========================================================================

-- O cadastro (dados sinteticos: CPFs de digitos repetidos).
DROP TABLE IF EXISTS chamados.cadastro CASCADE;
CREATE TABLE chamados.cadastro (
    id bigint PRIMARY KEY, nome text, cpf char(11), email text, ativo boolean);
INSERT INTO chamados.cadastro VALUES
  (1,  'Ana',  '11111111111', 'ana@x.test',  true),
  (7,  'Beto', '22222222222', 'beto@x.test', true),
  (12, 'Caio', '33333333333', 'caio@x.test', false);

-- O extrato enviado ao parceiro (o cliente 7 aparece em duas linhas).
DROP TABLE IF EXISTS chamados.export_parceiro CASCADE;
CREATE TABLE chamados.export_parceiro (id_cliente bigint, nome text, cpf char(11));
INSERT INTO chamados.export_parceiro VALUES
  (1, 'Ana',  '11111111111'),
  (7, 'Beto', '22222222222'),
  (7, 'Beto', '22222222222');

-- O historico de pedidos: NAO tem dado pessoal, e deve ficar intacto.
DROP TABLE IF EXISTS chamados.pedidos CASCADE;
CREATE TABLE chamados.pedidos (id integer, id_cliente bigint, valor numeric(10,2));
INSERT INTO chamados.pedidos VALUES
  (100, 7, 250.00), (101, 7, 80.00), (102, 1, 50.00);

-- O procedimento ATUAL (incompleto): so zera o nome no cadastro.
DROP PROCEDURE IF EXISTS chamados.anonimizar(bigint);
CREATE PROCEDURE chamados.anonimizar(p_id bigint)
LANGUAGE plpgsql AS $PROC$
BEGIN
    -- TODO (voce): anonimize o cliente p_id em TODAS as copias, sem apagar linhas.
    UPDATE chamados.cadastro SET nome = NULL WHERE id = p_id;
END;
$PROC$;
