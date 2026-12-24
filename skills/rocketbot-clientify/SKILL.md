---
name: rocketbot-clientify
description: 'Module to interact with Clientify CRM: connect, manage deals, contacts, companies and products. Use
  ao automatizar com o módulo Clientify no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — Clientify

> **Versão:** 2.0.5  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/Clientify  
> **Market:** https://market.rocketbot.com/module/Clientify

## Descrição
Module to interact with Clientify CRM: connect, manage deals, contacts, companies and products.

## Comandos Disponíveis

### `connectToClientify`
**Nome:** Connects to Clientify  
**Descrição:** Connects to Clientify  
**Parâmetros:**
- `username`: Username [input] [required]
- `password`: Password [input] [required]
- `whereToStore`: Assign result to variable [input] [optional]

### `getDealsWithQuery`
**Nome:** Get deals with filters  
**Descrição:** Gets all your deals with filters  
**Parâmetros:**
- `deals_filter`: Specific deals filter [input] [optional]
- `owner_name`: Owner's name [input] [optional]
- `closed_date_greater_filter`: Filter greater than [select] [optional]
- `closed_date_greater`: Closed date [input] [optional]
- `closed_date_lesser_filter`: Filter lesser than [select] [optional]
- `closed_date_lesser`: Closed date [input] [optional]
- `status_id`: Status [select] [optional]
- `pipeline_desc`: Pipeline [input] [optional]
- `date_filter`: Date filter [select] [optional]
- `greater_filter`: Filter greater than [select] [optional]
- `date_greater`: Date [input] [optional]
- `lesser_filter`: Filter lesser than [select] [optional]
- `date_lesser`: Date [input] [optional]
- `whereToStore`: Assign result to variable [input] [optional]

### `getDeal`
**Nome:** Get deal by ID  
**Descrição:** Gets all propertys of a deal by ID  
**Parâmetros:**
- `deal_id`: Deal ID [input] [required]
- `whereToStore`: Assign result to variable [input] [optional]
- `onlyGetDeals`: Only Deals information [checkbox] [optional]

### `getProducts`
**Nome:** Get products  
**Descrição:** This command allows you to get all products from Clientify  
**Parâmetros:**
- `whereToStore`: Assign result to variable [input] [optional]

### `getCompanies`
**Nome:** Get companies by query  
**Descrição:** Get companies by name, after date of creation or after date of modification  
**Parâmetros:**
- `filter_type`: Filter type [select] [optional]
- `filter_value`: Value to search [input] [optional]
- `whereToStore`: Assign result to variable [input] [optional]

### `getContacts`
**Nome:** Get contacts by query  
**Descrição:** Get contacts by name, phone or email  
**Parâmetros:**
- `filter_type`: Filter type [select] [optional]
- `filter_value`: Value to search [input] [optional]
- `whereToStore`: Assign result to variable [input] [optional]

### `createDeal`
**Nome:** Create deal  
**Descrição:** This command allows you to create a deal  
**Parâmetros:**
- `deal_name`: Deal name [input] [required]
- `deal_amount`: Deal amount [input] [optional]
- `contact_id`: Contact ID [input] [optional]
- `company_id`: Company ID [input] [optional]
- `close_date`: Close date [input] [optional]
- `products`: Products [textarea] [optional]
- `custom_fields`: Custom fields [textarea] [optional]
- `whereToStore`: Assign result to variable [input] [optional]

## Aprendizados e Melhorias
> Esta secao e atualizada automaticamente pelo assistente a cada execucao.

### Padroes Observados
_(vazio)_

### Erros Comuns e Solucoes
_(vazio)_

### Melhores Praticas
_(vazio)_

### Historico de Versoes da Skill
_(vazio)_
