---
name: rocketbot-firebird
description: Firebird database Use ao automatizar com o módulo FireBird no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - FireBird

> **Versao:** 1.0.2
> **Autor:** Zint3ch
> **Repositorio:** https://github.com/rocketbot-cl/FireBird
> **Market:** https://market.rocketbot.com/module/FireBird

## Descricao
Firebird database

## Comandos Disponiveis

### `connect`
**Nome:** Connect
**Descricao:** Connect to a Firebird database.
**Parametros:**
- `dns_`: DSN (Data Source Name) (input, required)
- `user_`: Username (input, required)
- `pass_`: Password (input, required)
- `session_`: Session (input, required)
- `var_`: Assign result to variable (input, optional)

### `query`
**Nome:** Query
**Descricao:** Execute a custom query.
**Parametros:**
- `query_`: Query (input, required)
- `session_`: Session (input, required)
- `var_`: Assign result to variable (input, optional)

### `update`
**Nome:** Update
**Descricao:** Make changes to a database table.
**Parametros:**
- `nombre_`: Table name (input, required)
- `new_`: New value per header/column (input, required)
- `where_`: Conditionals (input, optional)
- `session_`: Session (input, required)
- `var_`: Assign result to variable (input, optional)

### `insert`
**Nome:** Insert
**Descricao:** Insert a record into a table from the database
**Parametros:**
- `nombre_`: Table name (input, required)
- `colum_`: Table headers (input, required)
- `value_`: Values to insert (input, required)
- `session_`: Session (input, required)
- `var_`: Assign result to variable (input, optional)

### `create`
**Nome:** Create Table
**Descricao:** Create a table within the database.
**Parametros:**
- `nombre_`: Table name (input, required)
- `campo_`: Column & Data Type (input, required)
- `session_`: Session (input, required)
- `var_`: Assign result to variable (input, optional)

### `delete`
**Nome:** Delete Table
**Descricao:** Delete an existing table in the database.
**Parametros:**
- `nombre_`: Table name (input, required)
- `session_`: Session (input, required)
- `var_`: Assign result to variable (input, optional)

### `select`
**Nome:** Select Table
**Descricao:** Retrieve a whole table data from the database.
**Parametros:**
- `nombre_`: Table name (input, required)
- `session_`: Session (input, required)
- `var_`: Assign result to variable (input, optional)

### `close`
**Nome:** Close connection
**Descricao:** Close the connection to the database.
**Parametros:**
- `session_`: Session (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
