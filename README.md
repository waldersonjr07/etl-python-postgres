# mini-transform-etl

Pipeline **E-T (Extract & Transform)** em Python conectado a um banco de dados **PostgreSQL** local. O script extrai registros da tabela `projetos`, aplica regras de limpeza, filtragem e conversão de tipos, e exibe o resultado formatado em tabela no terminal.

> **Nota:** Este repositório implementa as etapas de **Extract (E)** e **Transform (T)**. A etapa de **Load (L)** ainda não foi implementada.

## O que o script faz

1. **Extract (Extração):**
   * Carrega as credenciais do banco via variáveis de ambiente (`.env`).
   * Conecta ao PostgreSQL utilizando `psycopg` (v3) e gerenciadores de contexto (`with`).
   * Executa `SELECT * FROM projetos;` utilizando `dict_row` para retornar cada registro como dicionário.

2. **Transform (Transformação):**
   * Padroniza o campo `status` (remove espaços extras e converte para maiúsculas).
   * Converte o campo `valor` de `Decimal` (PostgreSQL) para `float` (Python).
   * Filtra apenas registros com `valor > 0` e `status == 'CONCLUIDO'`.
   * Normaliza o campo `titulo` (remove espaços extras e aplica *Title Case*).

3. **Saída:**
   * Exibe os registros tratados em formato tabular alinhado no terminal usando *f-strings*.

## Tecnologias

* Python 3.11+
* PostgreSQL
* [`psycopg` (v3)](https://www.psycopg.org/psycopg3/)
* [`python-dotenv`](https://github.com/theskumar/python-dotenv)

## Estrutura do Projeto

```text
.
├── .gitignore
├── etl.py
├── requirements.txt
└── README.md
