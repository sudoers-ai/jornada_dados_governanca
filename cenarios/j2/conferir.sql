-- objeto: chamados.classificacao
-- objeto: chamados.extrato_parceiro
SELECT ok, texto FROM (
  SELECT ((SELECT count(*) FROM chamados.classificacao
             WHERE coluna='cpf'   AND lower(classe) IN ('restrita','confidencial') AND dado_pessoal) = 1
          AND (SELECT count(*) FROM chamados.classificacao
             WHERE coluna='email' AND lower(classe) IN ('restrita','confidencial') AND dado_pessoal) = 1) AS ok,
         'cpf e email classificados como dado pessoal confidencial ou restrito' AS texto
  UNION ALL
  SELECT NOT EXISTS (
           SELECT 1 FROM chamados.extrato_parceiro e JOIN gov.clientes_cadastro g ON g.id = e.id
           WHERE e.cpf = g.cpf::text),
         'a visao do parceiro nao expoe o CPF cru'
) t;
