-- objeto: chamados.testes_qualidade
-- objeto: chamados.cadastro_q
-- objeto: chamados.uf_valida
BEGIN;
CREATE TEMP TABLE _res(caso text, dimensao text, ok boolean);

INSERT INTO _res SELECT 'limpo', dimensao, ok FROM chamados.testes_qualidade;

UPDATE chamados.cadastro_q SET cpf = NULL WHERE id = 1;
INSERT INTO _res SELECT 'completude', dimensao, ok FROM chamados.testes_qualidade;
UPDATE chamados.cadastro_q SET cpf = '11111111111' WHERE id = 1;

UPDATE chamados.cadastro_q SET email = 'semarroba' WHERE id = 1;
INSERT INTO _res SELECT 'validade', dimensao, ok FROM chamados.testes_qualidade;
UPDATE chamados.cadastro_q SET email = 'ana@x.test' WHERE id = 1;

UPDATE chamados.cadastro_q SET cpf = '11111111111' WHERE id = 2;
INSERT INTO _res SELECT 'unicidade', dimensao, ok FROM chamados.testes_qualidade;
UPDATE chamados.cadastro_q SET cpf = '22222222222' WHERE id = 2;

UPDATE chamados.cadastro_q SET uf = 'XX' WHERE id = 1;
INSERT INTO _res SELECT 'consistencia', dimensao, ok FROM chamados.testes_qualidade;
UPDATE chamados.cadastro_q SET uf = 'SP' WHERE id = 1;

UPDATE chamados.cadastro_q SET dt_cadastro = gov.ref()::date + 10 WHERE id = 1;
INSERT INTO _res SELECT 'atualidade', dimensao, ok FROM chamados.testes_qualidade;
UPDATE chamados.cadastro_q SET dt_cadastro = DATE '2026-08-01' WHERE id = 1;

WITH req AS (
    SELECT unnest(ARRAY['completude','validade','unicidade','consistencia','atualidade']) AS dim
),
presentes AS (
    SELECT r.dim, (SELECT count(*) FROM _res WHERE caso = 'limpo' AND dimensao = r.dim) > 0 AS tem
    FROM req r
),
pegou AS (
    SELECT r.dim,
           (SELECT bool_and(ok) FROM _res WHERE caso = r.dim AND dimensao = r.dim) AS ficou_ok,
           (SELECT count(*) FROM _res WHERE caso = r.dim AND dimensao = r.dim) AS tem
    FROM req r
),
n AS (
    SELECT (SELECT count(*) FROM presentes WHERE NOT tem) AS faltam_dim,
           (SELECT string_agg(dim, ', ') FROM presentes WHERE NOT tem) AS quais_faltam,
           (SELECT bool_and(ok) FROM _res WHERE caso = 'limpo') AS base_ok,
           (SELECT string_agg(DISTINCT dimensao, ', ') FROM _res WHERE caso = 'limpo' AND NOT ok) AS base_ruins,
           (SELECT count(*) FROM pegou WHERE tem = 0 OR ficou_ok IS NOT FALSE) AS nao_pegou,
           (SELECT string_agg(dim, ', ') FROM pegou WHERE tem = 0 OR ficou_ok IS NOT FALSE) AS quais_nao
)
SELECT v.ok, v.texto
FROM n, LATERAL (VALUES
  (1, faltam_dim = 0,
      CASE WHEN faltam_dim = 0
           THEN 'a bateria tem um teste para cada dimensao: completude, validade, unicidade, consistencia e atualidade'
           ELSE format('faltam testes para: %s', quais_faltam) END),
  (2, coalesce(base_ok, false),
      CASE WHEN coalesce(base_ok, false)
           THEN 'com os dados limpos, toda a bateria fica verde'
           ELSE format('a bateria acusa defeito onde nao ha (ou falta teste): %s', coalesce(base_ruins, '-')) END),
  (3, nao_pegou = 0,
      CASE WHEN nao_pegou = 0
           THEN 'cada teste fica vermelho quando o defeito da sua dimensao e plantado'
           ELSE format('teste(s) que nao pegaram o defeito plantado: %s', quais_nao) END)
) v(i, ok, texto)
ORDER BY v.i;
