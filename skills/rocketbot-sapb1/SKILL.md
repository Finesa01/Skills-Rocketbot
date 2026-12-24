---
name: rocketbot-sapb1
description: 'SAP Business One automation: connect, login, wait/click/select items, send text, get text, handle
  pop-ups, get forms/matrix data. Use ao automatizar com o módulo SAPB1 no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - SAPB1

> **Versao:** 3.3.8
> **Autor:** Nicolas Liendro
> **Repositorio:** https://github.com/rocketbot-cl/SAPB1
> **Market:** https://market.rocketbot.com/module/SAPB1

## Descricao
SAP Business One automation: connect, login, wait/click/select items, send text, get text, handle pop-ups, get forms/matrix data.

## Comandos Disponiveis

### `connect`
**Nome:** Connect to SAP B1
**Descricao:** Connect to SAP B1. The application must be open at the time of executing the command.
**Parametros:**
- `result`: Set result to a variable (input, optional)

### `login`
**Nome:** Login to SAP B1
**Descricao:** Login to SAP B1
**Parametros:**
- `user`: User (input, required)
- `password`: Password (input, required)
- `db`: Database name (Optional) (input, optional)
- `society`: Society (Optional) (input, optional)
- `login_timeout`: Login timeout (Optional) (input, optional)
- `sync_sap`: Synchronous mode (checkbox, optional)
- `async_sap`: Asynchronous mode (checkbox, optional)

### `wait_object`
**Nome:** Wait
**Descricao:** Wait for an item
**Parametros:**
- `form_id`: Form (input, required)
- `item_id`: Item (input, required)
- `timeout`: Timeout (Seconds - Optional) (input, optional)
- `res`: Set result to a variable (input, optional)

### `click`
**Nome:** Click
**Descricao:** Do a click on an item
**Parametros:**
- `form_id`: Form (input, required)
- `item_id`: Item (input, required)
- `row`: Row (input, optional)
- `column`: Column (input, optional)
- `click_type`: Type (select, optional)
- `specific`: Click on picker (checkbox, optional)

### `select`
**Nome:** Select
**Descricao:** Select an item
**Parametros:**
- `form_id`: Form (input, required)
- `item_id`: Item (input, required)
- `row`: Row (input, optional)
- `column`: Column (input, optional)
- `type`: Type (select, optional)
- `value`: Parameter (input, required)

### `activate_menu`
**Nome:** Activate menu item
**Descricao:** Activate menu item
**Parametros:**
- `menu_id`: Menu item (input, required)

### `send_text`
**Nome:** Send text or key
**Descricao:** Send text or key to a text input.
**Parametros:**
- `text`: Text (input, optional)
- `key`: Send key (select, optional)

### `get_value`
**Nome:** Get text
**Descricao:** Get text from an item
**Parametros:**
- `form_id`: Form (input, required)
- `item_id`: Item (input, required)
- `row`: Row (input, optional)
- `column`: Column (input, optional)
- `res`: Set result to a variable (input, required)

### `pop_up`
**Nome:** Click on pop up
**Descricao:** Click on pop up window
**Parametros:**
- `item_id`: Set result to a variable (input, required)

### `data`
**Nome:** Get visible forms and menus data
**Descricao:** Get data of forms and menus visible at the moment of execution.
**Parametros:**
- `result`: Set result to a variable (input, required)

### `matrix`
**Nome:** Get visible matrix data
**Descricao:** Get matrix data. Matrix must be visible at the moment of execution.
**Parametros:**
- `form_id`: Form (input, required)
- `item_id`: Item (input, required)
- `result`: Set result to a variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
