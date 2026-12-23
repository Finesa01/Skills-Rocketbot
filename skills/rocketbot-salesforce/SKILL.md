---
name: rocketbot-salesforce
description: Connect and interact with the Salesforce CRM ecosystem. Use ao automatizar com o módulo Salesforce
  no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Salesforce

> **Versao:** 1.0.1
> **Autor:** Caleb Cipra
> **Repositorio:** https://github.com/rocketbot-cl/Salesforce
> **Market:** https://market.rocketbot.com/module/Salesforce

## Descricao
Connect and interact with the Salesforce CRM ecosystem.

## Comandos Disponiveis

### `connectToSalesforce`
**Nome:** Connects to Salesforce
**Descricao:** Enable the conection to Salesforce
**Parametros:**
- `username`: Username (input, required)
- `password`: Password (input, required)
- `client_id`: client_id (input, required)
- `client_secret`: client_secret (input, required)
- `token`: token (input, required)
- `domain`: domain (input, required)
- `whereToStore`: Assign result to variable (input, optional)

### `getListResources`
**Nome:** Get resources list
**Descricao:** Obtains the list of resources from Salesforce
**Parametros:**
- `whereToStore`: Assign result to variable (input, required)

### `getListObjects`
**Nome:** Get objects list
**Descricao:** Obtains the list of objects from Salesforce
**Parametros:**
- `resource`: Resource to use (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `getMetadata`
**Nome:** Get metadata
**Descricao:** Obtains the object's metadata from Salesforce
**Parametros:**
- `resource`: Resource to use (input, required)
- `theObject`: Object to use (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `createRecord`
**Nome:** Create a record
**Descricao:** Allows you to create a record in SalesForce
**Parametros:**
- `resource`: Resource to use (input, required)
- `theObject`: Object to use (input, required)
- `data`: Data to assign to the record (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `updateRecord`
**Nome:** Update a record
**Descricao:** Allows you to update a record in SalesForce
**Parametros:**
- `resource`: Resource to use (input, required)
- `theObject`: Object to use (input, required)
- `record`: Record to modify (input, required)
- `data`: Data to assign to the record (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `deleteRecord`
**Nome:** Delete a record
**Descricao:** Allows you to delete a record in SalesForce
**Parametros:**
- `resource`: Resource to use (input, required)
- `theObject`: Object to use (input, required)
- `record`: Record to delete (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `queryOnRecord`
**Nome:** Query of fields
**Descricao:** Allows you to get fields from a record in SalesForce
**Parametros:**
- `resource`: Resource to use (input, required)
- `theObject`: Object to use (input, required)
- `record`: Record to consult (input, required)
- `query`: Fields (input, required)
- `whereToStore`: Assign result to variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
