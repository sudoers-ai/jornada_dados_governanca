-- objeto: chamados.mapa_pessoal
WITH verdade AS (
    SELECT c.table_schema AS schema_nome, c.table_name AS tabela,
           c.column_name AS coluna, d.classe
    FROM information_schema.columns c
    JOIN chamados.dicionario d ON d.coluna = c.column_name
    WHERE c.table_schema IN ('gov', 'chamados')
      AND c.table_name <> 'dicionario'
),
aluno AS (
    SELECT schema_nome::text, tabela::text, coluna::text
    FROM chamados.mapa_pessoal
),
faltam AS (SELECT schema_nome, tabela, coluna FROM verdade
           EXCEPT SELECT schema_nome, tabela, coluna FROM aluno),
sobram AS (SELECT schema_nome, tabela, coluna FROM aluno
           EXCEPT SELECT schema_nome, tabela, coluna FROM verdade),
n AS (
    SELECT (SELECT count(*) FROM faltam) AS faltam,
           (SELECT schema_nome||'.'||tabela||'.'||coluna FROM faltam ORDER BY 1 LIMIT 1) AS ex_falta,
           (SELECT count(*) FROM sobram) AS sobram,
           (SELECT schema_nome||'.'||tabela||'.'||coluna FROM sobram ORDER BY 1 LIMIT 1) AS ex_sobra,
           (SELECT count(*) FROM verdade) AS total,
           (SELECT count(*) FROM verdade WHERE coluna = 'cpf') AS cpfs,
           (SELECT count(*) FROM aluno   WHERE coluna = 'cpf') AS cpfs_aluno
)
SELECT v.ok, v.texto
FROM n, LATERAL (VALUES
  (1, faltam = 0,
      CASE WHEN faltam = 0
           THEN format('o mapa cobre os %s lugares com dado pessoal, em gov e nas copias', total)
           ELSE format('%s lugar(es) com dado pessoal ficaram de fora do mapa (ex.: %s)', faltam, ex_falta) END),
  (2, cpfs_aluno = cpfs,
      CASE WHEN cpfs_aluno = cpfs
           THEN format('todo lugar que guarda CPF esta no mapa (%s)', cpfs)
           ELSE format('o mapa lista %s lugar(es) com CPF, mas existem %s', cpfs_aluno, cpfs) END),
  (3, sobram = 0,
      CASE WHEN sobram = 0
           THEN 'o mapa nao inclui coluna que nao e dado pessoal (ex.: um protocolo de 11 digitos)'
           ELSE format('%s coluna(s) no mapa nao sao dado pessoal (ex.: %s)', sobram, ex_sobra) END)
) v(i, ok, texto)
ORDER BY v.i;
