---
name: rocketbot-sap-rfc
description: 'SAP RFC connection: connect to SAP via RFC protocol and execute remote functions. Use ao automatizar
  com o módulo SAP_RFC no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - SAP_RFC

> **Versao:** 1.1
> **Autor:** Nicolas Liendro
> **Repositorio:** https://github.com/rocketbot-cl/SAP_RFC
> **Market:** https://market.rocketbot.com/module/SAP_RFC

## Descricao
SAP RFC connection: connect to SAP via RFC protocol and execute remote functions.

## Comandos Disponiveis

### `connect`
**Nome:** Connect to SAP
**Descricao:** Connect to SAP using RFC
**Parametros:**
- `name`: Connection name (input, required)
- `app_server_host`: App Server Host (input, required)
- `client_id`: Client (input, required)
- `user`: User (input, required)
- `password`: Password (input, required)
- `system_number`: System Number (input, required)
- `language`: Language (input, optional)
- `sap_router`: SAP Router (input, optional)
- `system_id`: System ID (input, optional)
- `result`: Result (input, optional)

### `execute_function`
**Nome:** Execute function
**Descricao:** Execute a function using RFC
**Parametros:**
- `function_name`: Function name (input, required)
- `html`: Parameters Table (html, optional)
- `result`: Result (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
