---
name: rocketbot-invofox
description: Invofox invoices Use ao automatizar com o módulo Invofox no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Invofox

> **Versao:** 1.2.2
> **Autor:** Nicolas Garcia
> **Repositorio:** https://github.com/rocketbot-cl/Invofox
> **Market:** https://market.rocketbot.com/module/Invofox

## Descricao
Invofox invoices

## Comandos Disponiveis

### `config`
**Nome:** Configure Invofox credentials
**Descricao:** Configure credentials to connect to the Invofox API.
**Parametros:**
- `session`: Session (input, required)
- `api_key`: API Key (input, required)
- `result`: Assign result to variable (input, required)

### `get_companies`
**Nome:** Get companies
**Descricao:** Get a list of companies and their data.
**Parametros:**
- `session`: Session (input, required)
- `skip`: Skip (input, optional)
- `limit`: Companies limit (input, optional)
- `result`: Assign result to variable (input, required)

### `upload_documents`
**Nome:** Upload documents
**Descricao:** Upload one or more documents to the Invofox platform. Use one of the two upload methods: File or Folder.
**Parametros:**
- `session`: Session (input, required)
- `path_file`: File (file_select, optional)
- `path_folder`: Files (folder_select, optional)
- `type_document`: Document type (select, required)
- `id_company`: Company ID (input, required)
- `id_load_batch`: Load batch ID (input, optional)
- `close_batch`: Close batch (checkbox, optional)
- `additional_data`: Additional data (textarea, optional)
- `result`: Assign result to variable (input, required)

### `get_documents`
**Nome:** Get documents
**Descricao:** Get a list with the documents ID of a Invofox session.
**Parametros:**
- `session`: Session (input, required)
- `skip`: Skip (input, optional)
- `limit`: Documents limit (input, optional)
- `type_document`: Document type (select, optional)
- `public_state`: Public state (select, optional)
- `id_company`: Company ID (input, optional)
- `result`: Assign result to variable (input, required)

### `read_document`
**Nome:** Get document by ID
**Descricao:** Get information of a document passing its ID.
**Parametros:**
- `session`: Session (input, required)
- `id_document`: Document ID (input, required)
- `values`: Values to get (input, optional)
- `result`: Assign result to variable (input, required)

### `create_company`
**Nome:** Create company
**Descricao:** Create a company in Invofox.
**Parametros:**
- `session`: Session (input, required)
- `name`: Name (input, required)
- `tax_id`: Tax ID (input, required)
- `country_code`: Country code (input, required)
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
