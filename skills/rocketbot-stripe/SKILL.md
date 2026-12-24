---
name: rocketbot-stripe
description: Stripe invoice integration - login, create invoices, add items, customers and send invoices. Use ao
  automatizar com o módulo Stripe no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Stripe

> **Versao:** 1.0.1
> **Autor:** Sudhan Annamalai
> **Repositorio:** https://github.com/rocketbot-cl/Stripe
> **Market:** https://market.rocketbot.com/module/Stripe

## Descricao
Stripe invoice integration - login, create invoices, add items, customers and send invoices.

## Comandos Disponiveis

### `login`
**Nome:** Login
**Descricao:** Input the fresh token client id and client secret to get the access token
**Parametros:**
- `client_id`: client id (input, required)

### `create_invoice`
**Nome:** Create Invoice
**Descricao:** Create an invoice for the customer
**Parametros:**
- `due_date`: Days Till Due (input, required)

### `send_invoice`
**Nome:** Send Invoice
**Descricao:** Send invoice to the customer
**Parametros:**
_(nenhum parametro)_

### `add_item`
**Nome:** Add Item
**Descricao:** Add an item to the invoice
**Parametros:**
- `item`: Item Name (input, required)
- `amount`: Price (input, required)
- `quantity`: Quantity (input, required)
- `currency`: Currency (input, required)

### `add_recipient`
**Nome:** Add Customer
**Descricao:** Add a recipient to the invoice
**Parametros:**
- `name`: Customer Name (input, required)
- `email`: Email (input, required)
- `line1`: Address Line 1 (input, required)
- `line2`: Address Line 2 (input, optional)
- `city`: City (input, required)
- `country`: Country (input, required)
- `state`: State (input, optional)
- `postal_code`: Postal Code (input, required)
- `phone`: Phone (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
