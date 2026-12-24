---
name: rocketbot-mercadolibre
description: MercadoLibre API integration for orders, invoices, and shipping. Use ao automatizar com o módulo MercadoLibre
  no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - MercadoLibre

> **Versao:** 1.1.1
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/MercadoLibre
> **Market:** https://market.rocketbot.com/module/MercadoLibre

## Descricao
MercadoLibre API integration for orders, invoices, and shipping.

## Comandos Disponiveis

### `setCredentials`
**Nome:** Set credentials
**Descricao:** Set credentials to make available the API
**Parametros:**
- `client_id`: client_id: (input, optional)
- `client_secret`: client_secret: (input, optional)
- `redirect_uri`: redirect_uri (input, optional)
- `code`: code (input, optional)

### `getCode`
**Nome:** Get code
**Descricao:** Get the code to work with the API
**Parametros:**
- `client_id:`: client_id: (input, optional)
- `redirect_uri`: redirect_uri (input, optional)

### `searchAllOrders`
**Nome:** Get all orders
**Descricao:** Get all the orders from the seller
**Parametros:**
- `filter`: Filter (select, optional)
- `result`: Result (input, optional)

### `uploadInvoice`
**Nome:** Upload invoice
**Descricao:** Upload invoice
**Parametros:**
- `pack_id`: PACK_ID (input, optional)
- `invoice_path`: Invoice path (file_select, optional)

### `getShippingDetail`
**Nome:** Get shipping details
**Descricao:** Get shipping details
**Parametros:**
- `shipping_id`: shipping_id (input, optional)
- `result`: Result (input, optional)

### `get_billing_info`
**Nome:** Get billing info
**Descricao:** Get the information uploaded in an order regarding a buyer's billing data
**Parametros:**
- `order_id`: order_id (input, optional)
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
