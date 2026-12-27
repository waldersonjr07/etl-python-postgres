# ETL 

Pipeline **E-T-L (Extract, Transform & Load)** em Python conectado a um banco de dados **PostgreSQL** local. O script extrai registros da tabela `projetos`, aplica regras de limpeza, filtragem e conversão de tipos, exibe o resultado formatado em tabela no terminal e gera um json identado.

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

3. **Load (Carga):**
    * Exporta os registros tratados para o arquivo `projetos_concluidos.json` utilizando o módulo nativo json do Python.
    * Aplica codificação UTF-8 `(encoding="utf-8")` e `ensure_ascii=False` para preservar acentuação e caracteres especiais.
    * Formata o arquivo de saída com indentação `(indent=4)` para facilitar a leitura.
    * Exibe o resultado em formato tabular alinhado no terminal usando *f-strings*.

## Tecnologias

* Python 3.11+
* PostgreSQL
* [`psycopg` (v3)](https://www.psycopg.org/psycopg3/)
* [`python-dotenv`](https://github.com/theskumar/python-dotenv)