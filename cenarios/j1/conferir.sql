-- objeto: chamados.inventario
-- objeto: chamados.faturamento_regional
SELECT ok, texto FROM (
  SELECT (SELECT count(*) FROM chamados.inventario
            WHERE tabela = 'faturamento_regional'
              AND coalesce(dono,'') <> '' AND coalesce(steward,'') <> '' AND coalesce(custodian,'') <> '') = 1 AS ok,
         'faturamento_regional tem dono, steward e custodian no inventario' AS texto
  UNION ALL
  SELECT bool_and(coalesce(dono,'') <> '' AND coalesce(steward,'') <> '' AND coalesce(custodian,'') <> ''),
         'toda tabela registrada tem o responsavel completo'
  FROM chamados.inventario
) t;
