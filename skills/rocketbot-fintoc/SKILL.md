---
name: rocketbot-fintoc
description: Fintoc API Use ao automatizar com o módulo Fintoc no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Fintoc

> **Versao:** 1.0.2
> **Autor:** Nicolas Garcia
> **Repositorio:** https://github.com/rocketbot-cl/Fintoc
> **Market:** https://market.rocketbot.com/module/Fintoc

## Descricao
Fintoc API

## Comandos Disponiveis

### `config`
**Nome:** Login Fintoc
**Descricao:** Connect with Fintoc using your Secret Key
**Parametros:**
- `secret_key`: Secret Key (input, required)
- `result`: Assign result to variable (input, required)

### `listLinks`
**Nome:** List Links
**Descricao:** Lists all the Links you have created. The listed Links are returned in order, with the last Link created being the first.
**Parametros:**
- `status`: Link Status (input, optional)
- `only_id`: Get only the ID (checkbox, optional)
- `result`: Assign result to variable (input, required)

### `retrieveLink`
**Nome:** Retrieve Link
**Descricao:** Get the details of a Link, including associated accounts and their balances.
**Parametros:**
- `link_token`: Link Token (input, required)
- `result`: Assign result to variable (input, required)

### `listInvoices`
**Nome:** List Invoices
**Descricao:** List all invoices
**Parametros:**
- `link_token`: Link Token (input, required)
- `result`: Assign result to variable (input, required)

### `listAccounts`
**Nome:** List Accounts
**Descricao:** List all accounts associated to a Link
**Parametros:**
- `link_token`: Link Token (input, required)
- `only_id`: Get only the ID (checkbox, optional)
- `result`: Assign result to variable (input, required)

### `retrieveAccount`
**Nome:** Retrieve Account
**Descricao:** Retrieve an account by its ID.
**Parametros:**
- `account_id`: Account ID (input, required)
- `link_token`: Link Token (input, required)
- `result`: Assign result to variable (input, required)

### `listMovements`
**Nome:** List Movements
**Descricao:** Retrieve a list of movements from a given account.
**Parametros:**
- `account_id`: Account ID (input, required)
- `link_token`: Link Token (input, required)
- `only_id`: Get only the ID (checkbox, optional)
- `result`: Assign result to variable (input, required)

### `retrieveMovement`
**Nome:** Retrieve Movement
**Descricao:** Retrieve a movement by its ID and the ID of the account it belongs to.
**Parametros:**
- `movement_id`: Movement ID (input, required)
- `account_id`: Account ID (input, required)
- `link_token`: Link Token (input, required)
- `result`: Assign result to variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
