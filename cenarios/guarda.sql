-- Confere que os dados base (fora do schema chamados) nao foram alterados.
-- Devolve (ok, texto). Uma consulta so (varias linhas), por causa do driver.
SELECT ok, texto FROM (
  SELECT (SELECT count(*) FROM gov.clientes_cadastro) = 500 AS ok,
         'o cadastro de clientes continua intacto (500 linhas)' AS texto
  UNION ALL
  SELECT (SELECT count(*) FROM gov.defeitos_plantados) = 8,
         'os dados plantados continuam intactos'
) t;
