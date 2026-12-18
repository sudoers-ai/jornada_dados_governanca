-- objeto: chamados.faturamento_comercial
-- objeto: chamados.faturamento_financeiro
SELECT ok, texto FROM (
  SELECT (SELECT total FROM chamados.faturamento_comercial) = (SELECT total FROM chamados.faturamento_financeiro) AS ok,
         'o comercial e o financeiro batem no mesmo faturamento' AS texto
  UNION ALL
  SELECT (SELECT total FROM chamados.faturamento_financeiro) =
         (SELECT round(sum(valor_total), 2) FROM public.fato_ciclo_pedido
          WHERE status_atual NOT IN ('cancelado', 'devolvido')),
         'o numero segue a definicao do glossario (sem cancelados e devolvidos)'
) t;
