---
name: rocketbot-postgresql
description: 'PostgreSQL database: connect, execute queries, close connection. Use ao automatizar com o módulo PostgreSQL
  no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - PostgreSQL

> **Versao:** 2.0.0
> **Autor:** Marcela Vergara
> **Repositorio:** https://github.com/rocketbot-cl/PostgreSQL
> **Market:** https://market.rocketbot.com/module/PostgreSQL

## Descricao
PostgreSQL database: connect, execute queries, close connection.

## Comandos Disponiveis

### `connect`
**Nome:** Connect DB
**Descricao:** Connect to PostgreSQL DB
**Parametros:**
- `hostname`: Hostname (input, required)
- `dbport`: Port (input, required)
- `username`: Username (input, required)
- `password`: Password (input, required)
- `database`: Database (input, required)
- `var_`: Assign to variable (input, optional)

### `execute`
**Nome:** Execute a query
**Descricao:** Execute query
**Parametros:**
- `query_`: Query (input, required)
- `var_`: Set result to var (input, optional)

### `closeConn`
**Nome:** Close Connection
**Descricao:** Close connection to PostgreSQL DB
**Parametros:** (none)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
