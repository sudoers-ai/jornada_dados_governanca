-- objeto: chamados.contrato_pedidos
-- objeto: chamados.contrato_versao
-- objeto: chamados.pedidos_fornecedor
WITH reais AS (
    SELECT column_name AS coluna
    FROM information_schema.columns
    WHERE table_schema = 'chamados' AND table_name = 'pedidos_fornecedor'
),
contrato AS (SELECT coluna FROM chamados.contrato_pedidos),
n AS (
    SELECT
      (SELECT count(*) FROM (SELECT coluna FROM reais EXCEPT SELECT coluna FROM contrato) f) AS faltam,
      (SELECT coluna FROM (SELECT coluna FROM reais EXCEPT SELECT coluna FROM contrato) f ORDER BY 1 LIMIT 1) AS ex_falta,
      (SELECT count(*) FROM (SELECT coluna FROM contrato EXCEPT SELECT coluna FROM reais) s) AS sobram,
      (SELECT coluna FROM (SELECT coluna FROM contrato EXCEPT SELECT coluna FROM reais) s ORDER BY 1 LIMIT 1) AS ex_sobra,
      (SELECT versao FROM chamados.contrato_versao LIMIT 1) AS versao
)
SELECT v.ok, v.texto
FROM n, LATERAL (VALUES
  (1, faltam = 0,
      CASE WHEN faltam = 0
           THEN 'o contrato descreve toda coluna que o fornecedor entrega hoje'
           ELSE format('%s coluna(s) que o fornecedor entrega estao fora do contrato (ex.: %s)', faltam, ex_falta) END),
  (2, sobram = 0,
      CASE WHEN sobram = 0
           THEN 'o contrato nao promete nenhuma coluna que o fornecedor deixou de enviar'
           ELSE format('%s coluna(s) no contrato ja nao existem na origem (ex.: %s)', sobram, ex_sobra) END),
  (3, split_part(versao, '.', 1)::int >= 2,
      CASE WHEN split_part(versao, '.', 1)::int >= 2
           THEN format('a versao do contrato subiu para %s: a mudanca quebra quem consome', versao)
           ELSE format('a versao continua %s: renomear ou remover coluna e mudanca MAIOR, precisa subir a versao principal', versao) END)
) v(i, ok, texto)
ORDER BY v.i;
