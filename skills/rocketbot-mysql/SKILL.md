---
name: rocketbot-mysql
description: MySQL database module Use ao automatizar com o módulo mysql no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - mysql

> **Versao:** 1.7.3
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/mysql
> **Market:** https://market.rocketbot.com/module/mysql

## Descricao
MySQL database module

## ✅ Boas Práticas (docs.rocketbot.com/buenas-practicas-en-la-creacion-de-bots)

- **Ciclo completo:** `connect` → validar `result` com `evaluateIf` → `query`/operações → fechar a
  sessão ao final do robô (mesmo em caminho de erro).
- **LIMIT em desenvolvimento:** ao testar a query no Studio, adicione `LIMIT` para não trazer todos
  os registros de uma vez — isso evita travar o robô por consumo de memória durante o debug. Em
  produção, também é recomendável seccionar a quantidade de registros processados por execução.
- **Nunca hardcode credenciais:** usar `host`/`user`/`pass` vindos de variável carregada de um baú
  de credenciais (Windows Credential Manager, `credentials_`, `AzureKeyVault`/`HashiCorpVault`),
  nunca escritos diretamente no comando.
- **Evitar SQL Injection:** não concatenar diretamente valores vindos do usuário/sistema externo na
  string de `query` — sanitizar ou usar valores validados antes de montar a query.

## Comandos Disponiveis

### `connect`
**Nome:** Connect
**Descricao:** Configure MySQL connection to server
**Parametros:**
- `host`: Url Server: (input, required)
- `port`: Port: (input, optional)
- `db`: Database: (input, required)
- `user`: User: (input, required)
- `pass`: Password: (input, required)
- `session`: Session: (input, optional)
- `result`: Result (input, optional)

### `query`
**Nome:** Query MySQL
**Descricao:** Create MySQL query (Select, insert, delete, etc)
**Parametros:**
- `query`: Query (input, required)
- `session`: Session: (input, optional)
- `result`: Result (input, optional)

### `manyUpdates`
**Nome:** Executes Multiple Updates
**Descricao:** Executes multiple updates at once
**Parametros:**
- `session`: Session: (input, optional)
- `result1`: Result (input, optional)
- `table`: Update to be performed (input, required)
- `list1`: List of values to assign in columns in order (input, required)
- `list2`: List of clauses (input, required)
- `onetable`: There is only one column (checkbox, optional)

### `importData`
**Nome:** Import data
**Descricao:** Import data to a MySQL database
**Parametros:**
- `session`: Session: (input, optional)
- `hoja`: Sheet name (input, required)
- `schema`: Table schema (input, optional)
- `tabla`: Name of the table (input, required)
- `path_file`: Base file path (file_select, required)
- `chunk`: Batch size (input, optional)
- `method`: Method (select, optional)

### `getLastInsertedId`
**Nome:** Get last row inserted
**Descricao:** Gets the last row inserted
**Parametros:**
- `table`: Table were the last insert happened: (input, required)
- `primaryKey`: Primary Key: (input, required)
- `session`: Session: (input, optional)
- `result`: Result (input, optional)

### `close`
**Nome:** Close connection
**Descricao:** Close oracle connection for session
**Parametros:**
- `session`: Session: (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
