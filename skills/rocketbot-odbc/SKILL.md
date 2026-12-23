---
name: rocketbot-odbc
description: ODBC database connectivity Use ao automatizar com o módulo odbc no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - odbc

> **Versao:** 5.2.1
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/odbc
> **Market:** https://market.rocketbot.com/module/odbc

## Descricao
ODBC database connectivity

## Comandos Disponiveis

### `listDrivers`
**Nome:** List odbc drivers
**Descricao:** Return an list with all odbc drivers
**Parametros:**
- `filter`: Filter: (input, optional)
- `result`: Assign result to variable: (input, optional)

### `connect`
**Nome:** Connect DB
**Descricao:** Connect to db from odbc driver
**Parametros:**
- `html`: Select driver (html, required)
- `params`: Parameters: (input, optional)

### `execute_query`
**Nome:** Execute query
**Descricao:** Execute query to connected db
**Parametros:**
- `query`: Query: (input, required)
- `params`: Params: (input, optional)
- `var_`: Assign result to variable: (input, optional)

### `closeConn`
**Nome:** Close connection
**Descricao:** Close odbc connection
**Parametros:** (nenhum)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
