-- objeto: chamados.duplicados
WITH norm AS (
    SELECT id, regexp_replace(cpf, '[^0-9]', '', 'g') AS cpfn
    FROM chamados.contatos
    WHERE cpf IS NOT NULL AND regexp_replace(cpf, '[^0-9]', '', 'g') <> ''
),
verdade AS (
    SELECT id FROM (
      SELECT id, row_number() OVER (PARTITION BY cpfn ORDER BY id) AS rn FROM norm
    ) t WHERE rn > 1
),
aluno AS (SELECT DISTINCT id FROM chamados.duplicados),
n AS (
    SELECT (SELECT count(*) FROM (SELECT id FROM verdade EXCEPT SELECT id FROM aluno) f) AS faltam,
           (SELECT min(id) FROM (SELECT id FROM verdade EXCEPT SELECT id FROM aluno) f) AS ex_falta,
           (SELECT count(*) FROM (SELECT id FROM aluno EXCEPT SELECT id FROM verdade) s) AS sobram,
           (SELECT min(id) FROM (SELECT id FROM aluno EXCEPT SELECT id FROM verdade) s) AS ex_sobra,
           (SELECT count(*) FROM verdade) AS total
)
SELECT v.ok, v.texto
FROM n, LATERAL (VALUES
  (1, faltam = 0,
      CASE WHEN faltam = 0
           THEN format('os %s contatos repetidos foram todos encontrados', total)
           ELSE format('%s cliente(s) repetido(s) passaram sem ser notados (ex.: id %s)', faltam, ex_falta) END),
  (2, sobram = 0,
      CASE WHEN sobram = 0
           THEN 'nenhum contato unico foi marcado como repetido por engano'
           ELSE format('%s contato(s) unicos foram marcados como repetidos (ex.: id %s)', sobram, ex_sobra) END)
) v(i, ok, texto)
ORDER BY v.i;
