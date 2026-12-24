---
name: rocketbot-googledocs
description: Google Docs Use ao automatizar com o módulo GoogleDocs no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - GoogleDocs

> **Versao:** 1.0.5
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/GoogleDocs
> **Market:** https://market.rocketbot.com/module/GoogleDocs

## Descricao
Google Docs

## Comandos Disponiveis

### `GoogleSuite`
**Nome:** Setup G-Suite credentials
**Descricao:** Get permissions to handle Google Docs with Rocketbot
**Parametros:**
- `credentials`: Credentials file path (file_select, required)
- `result`: Assign result to variable (input, required)

### `new_docs`
**Nome:** New Document
**Descricao:** Create new Google Docs document.
**Parametros:**
- `doc_name`: Document name (input, required)
- `result`: Variable where the ID will be saved (input, required)

### `write`
**Nome:** Write in document
**Descricao:** Write in Google Docs document
**Parametros:**
- `doc_id`: Document ID (input, required)
- `text`: Write text (input, required)

### `read`
**Nome:** Read document
**Descricao:** Read a Google Docs document
**Parametros:**
- `doc_id`: Document ID (input, required)
- `result`: Variable where the result will be saved (input, required)

### `add_pic`
**Nome:** Add Picture
**Descricao:** Add an image to the document.
**Parametros:**
- `doc_id`: Document ID (input, required)
- `img_path`: Image Url (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
