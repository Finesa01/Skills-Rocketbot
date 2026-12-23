---
name: rocketbot-html
description: HTML file editing Use ao automatizar com o módulo HTML no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - HTML

> **Versao:** 1.1.0
> **Autor:** Corina Suarez
> **Repositorio:** https://github.com/rocketbot-cl/HTML
> **Market:** https://market.rocketbot.com/module/HTML

## Descricao
HTML file editing

## Comandos Disponiveis

### `htmlsession`
**Nome:** Load HTML File
**Descricao:** Load data from an HTML file into memory
**Parametros:**
- `path`: HTML file path (file_select, optional)
- `html`: HTML as text (textarea, optional)
- `encoding`: Encoding (input, optional)
- `result`: Assign result to variable (input, required)
- `session`: Session ID (input, required)

### `addTag`
**Nome:** Insert Tag
**Descricao:** Insert tag on HTML
**Parametros:**
- `session`: Session ID (input, required)
- `tagName`: Tag name (input, required)
- `tagText`: Tag Text (input, optional)
- `attrName`: Tag Attribute (input, optional)
- `attrText`: Attribute Value (input, optional)
- `css`: Insertion location (input, required)
- `result`: Assign result to variable (input, required)

### `listToTable`
**Nome:** List to HTML Tables
**Descricao:** Convert a list to an HTML format table
**Parametros:**
- `list`: List (input, required)
- `result`: Assign result to variable (input, required)

### `tableToList`
**Nome:** HTML Tables to List
**Descricao:** Convert an HTML format table to a list
**Parametros:**
- `table`: Table (textarea, required)
- `result`: Assign result to variable (input, required)

### `savehtml`
**Nome:** Save File
**Descricao:** Save HTML File
**Parametros:**
- `pathSave`: HTML file path (file_new, required)
- `decode`: Encoding (input, optional)
- `result`: Assign result to variable (input, required)
- `session`: Session ID (input, required)

### `extractData`
**Nome:** Extract data
**Descricao:** Extract data from an HTML File
**Parametros:**
- `queries`: Data to be extracted from the HTML file (input, required)
- `html`: HTML (input, required)
- `result`: Assign result to variable (input, required)

### `htmlsessionend`
**Nome:** End Session
**Descricao:** Remove an HTML session from memory
**Parametros:**
- `session`: Session ID (input, required)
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
