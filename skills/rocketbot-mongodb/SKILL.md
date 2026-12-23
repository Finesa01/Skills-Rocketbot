---
name: rocketbot-mongodb
description: 'MongoDB database integration: connect, CRUD operations on collections and documents. Use ao automatizar
  com o módulo MongoDB no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - MongoDB

> **Versao:** 1.4.3
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/MongoDB
> **Market:** https://market.rocketbot.com/module/MongoDB

## Descricao
MongoDB database integration: connect, CRUD operations on collections and documents.

## Comandos Disponiveis

### `connect`
**Nome:** Connect to MongoDB
**Descricao:** Connect to a MongoDB
**Parametros:**
- `url`: URL:  (input, optional)
- `result`: Result Variable:  (input, optional)

### `getDatabases`
**Nome:** List database
**Descricao:** List all databases
**Parametros:**
- `result`: Result variable:  (input, optional)

### `getCollections`
**Nome:** List collections
**Descricao:** List all database collections
**Parametros:**
- `db`: Database name:  (input, optional)
- `result`: Result variable:  (input, optional)

### `getDocuments`
**Nome:** List document
**Descricao:** List all collection documents
**Parametros:**
- `db`: Database name:  (input, optional)
- `collection`: Collection name:  (input, optional)
- `result`: Result variable:  (input, optional)

### `createCollection`
**Nome:** Create Collection
**Descricao:** Create a collection in a database
**Parametros:**
- `db`: Database name:  (input, optional)
- `collection`: Collection name:  (input, optional)

### `createDocument`
**Nome:** Create document
**Descricao:** Create a document in a collection
**Parametros:**
- `db`: Database name:  (input, optional)
- `collection`: Collection name:  (input, optional)
- `doc`: Document:  (input, optional)
- `result`: Result variable:  (input, optional)

### `findById`
**Nome:** Find by Id
**Descricao:** Find by id
**Parametros:**
- `db`: Database name:  (input, optional)
- `collection`: Collection name:  (input, optional)
- `id`: Id:  (input, optional)
- `result`: Result variable:  (input, optional)

### `find`
**Nome:** Find
**Descricao:** Find by key value
**Parametros:**
- `db`: Database name:  (input, optional)
- `collection`: Collection name:  (input, optional)
- `dict`: Dictionary:  (input, optional)
- `result`: Result variable:  (input, optional)

### `findAndReplace`
**Nome:** Update by Id
**Descricao:** Find by id and update values
**Parametros:**
- `db`: Database name:  (input, optional)
- `collection`: Collection name:  (input, optional)
- `id`: Id:  (input, optional)
- `new`: New value:  (input, optional)
- `result`: Result variable:  (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
