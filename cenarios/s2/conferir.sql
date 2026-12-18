-- objeto: chamados.cadastro
-- objeto: chamados.export_parceiro
-- objeto: chamados.pedidos
BEGIN;
CREATE TEMP TABLE _r(ok boolean);
DO $DO$
BEGIN
    CALL chamados.anonimizar(7);
    CALL chamados.anonimizar(7);          -- idempotente
    CALL chamados.anonimizar(999999);     -- id ausente: nao pode estourar
    INSERT INTO _r VALUES (true);
EXCEPTION WHEN OTHERS THEN
    INSERT INTO _r VALUES (false);
END
$DO$;
WITH n AS (
    SELECT (SELECT bool_and(ok) FROM _r) AS rodou,
           (SELECT count(*) FROM chamados.cadastro) AS n_cad,
           (SELECT count(*) FROM chamados.cadastro
              WHERE id = 7 AND cpf IS NULL AND email IS NULL AND nome IS NULL) AS c7_anon,
           (SELECT count(*) FROM chamados.cadastro WHERE id = 7 AND ativo) AS c7_ativo,
           (SELECT count(*) FROM chamados.cadastro
              WHERE id <> 7 AND (cpf IS NULL OR email IS NULL OR nome IS NULL)) AS outros_afetados,
           (SELECT count(*) FROM chamados.export_parceiro WHERE id_cliente = 7) AS ep7_linhas,
           (SELECT count(*) FROM chamados.export_parceiro
              WHERE id_cliente = 7 AND (cpf IS NOT NULL OR nome IS NOT NULL)) AS ep7_restos,
           (SELECT count(*) FROM chamados.pedidos) AS n_ped,
           (SELECT count(*) FROM chamados.pedidos WHERE id_cliente = 7) AS ped7
)
SELECT v.ok, v.texto
FROM n, LATERAL (VALUES
  (1, rodou,
      CASE WHEN rodou THEN 'o procedimento rodou sem erro, ate repetido e para um id inexistente'
           ELSE 'o procedimento estourou: precisa ser chamado de novo sem erro e tratar id ausente' END),
  (2, c7_anon = 1 AND c7_ativo = 1,
      CASE WHEN c7_anon = 1 AND c7_ativo = 1
           THEN 'o cliente 7 ficou sem CPF, e-mail e nome no cadastro, e a linha continua la'
           ELSE 'o cadastro do cliente 7 nao foi anonimizado por completo (ou a linha sumiu)' END),
  (3, ep7_linhas = 2 AND ep7_restos = 0,
      CASE WHEN ep7_linhas = 2 AND ep7_restos = 0
           THEN 'o cliente 7 tambem foi anonimizado no extrato do parceiro, sem perder linhas'
           ELSE format('o extrato do parceiro ainda expoe o cliente 7 (%s linha(s) com dado pessoal)', ep7_restos) END),
  (4, n_cad = 3 AND n_ped = 3 AND ped7 = 2,
      CASE WHEN n_cad = 3 AND n_ped = 3 AND ped7 = 2
           THEN 'nenhuma linha foi apagada: os pedidos e os outros clientes continuam la'
           ELSE 'alguma linha foi apagada: anonimizar nao e apagar; pedidos e clientes devem ficar' END),
  (5, outros_afetados = 0,
      CASE WHEN outros_afetados = 0
           THEN 'os outros clientes (1 e 12) continuam com os dados deles'
           ELSE format('%s outro(s) cliente(s) foram anonimizados por engano', outros_afetados) END)
) v(i, ok, texto)
ORDER BY v.i;
