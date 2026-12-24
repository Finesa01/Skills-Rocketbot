---
name: rocketbot-xml
description: Read XML files and get data - load, insert, get, update, delete nodes, save files and convert dictionaries
  to XML. Use ao automatizar com o módulo XML no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - XML

> **Versao:** 1.1.1
> **Autor:** David Cuello
> **Repositorio:** https://github.com/rocketbot-cl/XML
> **Market:** https://market.rocketbot.com/module/XML

## Descricao
Read XML files and get data - load, insert, get, update, delete nodes, save files and convert dictionaries to XML.

## Comandos Disponiveis

### `xmlsession`
**Nome:** Load XML File
**Descricao:** Load data from an XML file into memory
**Parametros:**
- `path`: XML file path (file_select, optional)
- `xml`: XML as text (textarea, optional)
- `encoding`: Encoding (input, optional)
- `result`: Assign result to variable (input, optional)
- `session`: Session ID (input, optional)

### `xmlinsertnode`
**Nome:** Insert Node
**Descricao:** Insert node on XML
**Parametros:**
- `session`: Session ID (input, optional)
- `xpath`: Xpath expression (input, required)
- `node`: Node name (input, required)
- `value`: Node data (textarea, required)
- `if_exist`: If node name present then (select, required)
- `location`: Insertion location (select, required)
- `specified`: Specified child node name (input, optional)
- `namespaces`: Namespaces (input, optional)
- `result`: Assign result to variable (input, optional)

### `xmlgetnode`
**Nome:** Get Node
**Descricao:** Obtain node data
**Parametros:**
- `session`: Session ID (input, optional)
- `multiple`: Multiple nodes? (checkbox, optional)
- `xpath`: Xpath expression (input, required)
- `attribute`: Attribute (input, optional)
- `namespaces`: Namespaces (input, optional)
- `result`: Assign result to variable (input, optional)

### `xmlupdatenode`
**Nome:** Update Node
**Descricao:** Update node on XML
**Parametros:**
- `session`: Session ID (input, optional)
- `xpath`: Xpath expression (input, required)
- `data`: New Value (input, required)
- `attr`: Attribute(s) (textarea, optional)
- `namespaces`: Namespaces (input, optional)
- `result`: Assign result to variable (input, optional)

### `xmldeletenode`
**Nome:** Delete Node
**Descricao:** Delete node by XPath
**Parametros:**
- `session`: Session ID (input, optional)
- `xpath`: Xpath expression (input, required)
- `namespaces`: Namespaces (input, optional)
- `result`: Assign result to variable (input, optional)

### `xmlsave`
**Nome:** Save XML File
**Descricao:** Save XML File
**Parametros:**
- `path`: XML file path (file_new, required)
- `result`: Assign result to variable (input, optional)
- `session`: Session ID (input, optional)

### `xmlsessionend`
**Nome:** End XML Session
**Descricao:** Remove an xml session from memory
**Parametros:**
- `session`: Session ID (input, optional)

### `dicttoxml`
**Nome:** Dictionary to XML File
**Descricao:** Convert a python dictionary into a XML file
**Parametros:**
- `dict`: Dictionary (input, required)
- `path`: XML file path (file_select, required)
- `encoding`: Encoding (input, optional)
- `result`: Assign result to variable (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
