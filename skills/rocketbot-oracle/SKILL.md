---
name: rocketbot-oracle
description: 'Oracle database integration: connect, execute queries and procedures. Use ao automatizar com o módulo
  Oracle no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - Oracle

> **Versao:** 1.1.3
> **Autor:** Jose Gonzalez
> **Repositorio:** https://github.com/rocketbot-cl/Oracle
> **Market:** https://market.rocketbot.com/module/Oracle

## Descricao
Oracle database integration: connect, execute queries and procedures.

## Comandos Disponiveis

### `connect`
**Nome:** Connect to a Oracle DB
**Descricao:** Configurate connection credentials
**Parametros:**
- `session`: Session: (input, optional)
- `user`: User: (input, optional)
- `password`: Password: (input, optional)
- `oracle_client_path`: Path to folder of the client: (folder_select, optional)
- `dsn`: DSN data: (textarea, optional)
- `result`: Assign to variable: (input, optional)

### `execute`
**Nome:** Execute a query
**Descricao:** Execute query
**Parametros:**
- `query`: Query: (input, optional)
- `session`: Session: (input, optional)
- `result`: Set result to var: (input, optional)

### `executeProcedure`
**Nome:** Execute a procedure
**Descricao:** Execute procedure in the Oracle Database
**Parametros:**
- `procedureName`: Name of the procedure: (input, optional)
- `session`: Session: (input, optional)
- `html`: Procedure parameters (html, optional)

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
