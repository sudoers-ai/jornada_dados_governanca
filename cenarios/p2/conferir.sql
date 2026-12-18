-- objeto: chamados.cpf_status
WITH verdade AS (
    SELECT id, (cpf ~ '^[0-9]{11}$' AND cpf <> '00000000000') AS preenchido
    FROM chamados.cadastro_cpf
),
aluno AS (SELECT id, preenchido::boolean AS preenchido FROM chamados.cpf_status),
dif AS (
    SELECT v.id,
           coalesce(v.preenchido, false) AS certo,
           coalesce(a.preenchido, false) AS marcado
    FROM verdade v JOIN aluno a USING (id)
    WHERE coalesce(v.preenchido, false) IS DISTINCT FROM coalesce(a.preenchido, false)
),
n AS (
    SELECT (SELECT count(*) FROM aluno)   AS linhas,
           (SELECT count(*) FROM verdade) AS esperado,
           (SELECT count(*) FROM dif)     AS erradas,
           (SELECT id FROM dif ORDER BY id LIMIT 1) AS exemplo,
           (SELECT count(*) FROM dif WHERE marcado AND NOT certo) AS falsos_cheios,
           (SELECT count(*) FROM verdade WHERE coalesce(preenchido, false)) AS certo_cheios,
           (SELECT count(*) FROM aluno   WHERE coalesce(preenchido, false)) AS aluno_cheios
)
SELECT v.ok, v.texto
FROM n, LATERAL (VALUES
  (1, linhas = esperado,
      CASE WHEN linhas = esperado
           THEN format('a regra classifica os %s cadastros, um por linha', esperado)
           ELSE format('a regra devolveu %s linhas para %s cadastros', linhas, esperado) END),
  (2, erradas = 0,
      CASE WHEN erradas = 0
           THEN 'todo CPF vazio, em branco ou com placeholder conta como NAO preenchido'
           WHEN falsos_cheios > 0
           THEN format('%s cadastro(s) vazios ou invalidos ainda contam como preenchidos (ex.: id %s)', falsos_cheios, exemplo)
           ELSE format('%s cadastro(s) classificados ao contrario da verdade (ex.: id %s)', erradas, exemplo) END),
  (3, aluno_cheios = certo_cheios,
      CASE WHEN aluno_cheios = certo_cheios
           THEN format('o indicador mostra os %s CPFs de fato preenchidos', certo_cheios)
           ELSE format('o indicador conta %s preenchidos, mas so %s CPFs estao de fato preenchidos', aluno_cheios, certo_cheios) END)
) v(i, ok, texto)
ORDER BY v.i;
