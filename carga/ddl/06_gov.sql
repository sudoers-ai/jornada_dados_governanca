-- ==========================================================================
-- Liga Sudoers - Governanca: schema `gov`
--
-- Estruturas que NAO dependem dos dados gerados. O cadastro de clientes
-- (com CPF SINTETICO) e a lista de defeitos plantados sao preenchidos pelo
-- carga/gov_cadastro.py logo depois deste arquivo.
--
-- TODO CPF, e-mail e telefone aqui e SINTETICO (gerado pelo Faker, semente
-- 42). Nenhum dado real de cliente existe neste repositorio.
--
-- A "foto" dos dados e fixa: 01/09/2026 00:00. O SLA e a qualidade usam
-- gov.ref() como "agora", para a conferencia ser igual em qualquer dia.
-- ==========================================================================
CREATE SCHEMA IF NOT EXISTS gov;

-- O "agora" fixo da disciplina (a foto do DW). Nada de now()/today() nos dados.
CREATE OR REPLACE FUNCTION gov.ref() RETURNS timestamp
    LANGUAGE sql IMMUTABLE AS $$ SELECT TIMESTAMP '2026-09-01 00:00:00' $$;

-- Cadastro de clientes: a tabela com os dados pessoais a serem classificados,
-- mascarados e checados. Preenchida pelo gov_cadastro.py.
CREATE TABLE gov.clientes_cadastro (
    id          bigint PRIMARY KEY,
    nome        varchar(255),
    cpf         char(11),
    email       varchar(255),
    telefone    varchar(20),
    uf          char(2),
    dt_cadastro date,
    consentimento_marketing boolean
);

-- Marcador de carga de cada tabela: alimenta o indicador de ATUALIDADE do SLA.
CREATE TABLE gov.carga_log (
    tabela       varchar(100) PRIMARY KEY,
    ultima_carga timestamp NOT NULL
);
INSERT INTO gov.carga_log (tabela, ultima_carga) VALUES
    ('public.fato_pedidos',      gov.ref() - interval '2 hours'),
    ('public.fato_ciclo_pedido', gov.ref() - interval '3 hours'),
    ('public.fato_entregas',     gov.ref() - interval '5 hours'),
    ('public.fato_peso_diario',  gov.ref() - interval '50 hours'),  -- ATRASADA (violacao plantada)
    ('gov.clientes_cadastro',    gov.ref() - interval '6 hours');

-- Onde o SLA registra as violacoes encontradas (make sla escreve aqui).
CREATE TABLE gov.sla_violacoes (
    id          serial PRIMARY KEY,
    indicador   varchar(30) NOT NULL,
    objeto      varchar(100) NOT NULL,
    detalhe     text NOT NULL,
    registrado_em timestamp NOT NULL DEFAULT now()
);

-- A lista de defeitos de qualidade plantados no cadastro. E a "verdade" que
-- as regras do aluno (etapa 6) tem que reencontrar. Preenchida pelo
-- gov_cadastro.py (uma linha por celula defeituosa).
CREATE TABLE gov.defeitos_plantados (
    cliente_id bigint NOT NULL,
    coluna     varchar(40) NOT NULL,
    dimensao   varchar(30) NOT NULL,
    PRIMARY KEY (cliente_id, coluna, dimensao)
);
