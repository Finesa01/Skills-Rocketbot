---
name: rocketbot-telescope
description: Rocketbot Telescope module - login, upload documents, check result status and get results. Use ao automatizar
  com o módulo Telescope no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Telescope

> **Versao:** 1.3.2
> **Autor:** Jose Gonzalez
> **Repositorio:** https://github.com/rocketbot-cl/Telescope
> **Market:** https://market.rocketbot.com/module/Telescope

## Descricao
Rocketbot Telescope module - login, upload documents, check result status and get results.

## Comandos Disponiveis

### `Login`
**Nome:** Login Telescope
**Descricao:** Command to login to Telescope
**Parametros:**
- `user_name_`: User (input, required)
- `password_`: Password (input, required)
- `server_url_`: Server URL (input, required)
- `ruta_`: Path to .ini file (file_select, optional)
- `result`: Assign result to variable (input, optional)

### `UploadDocument`
**Nome:** Upload document
**Descricao:** Upload document to get text
**Parametros:**
- `document`: Select File (file_select, required)
- `template_token`: Template token (input, required)
- `result`: Set to var (input, optional)

### `UploadFolder`
**Nome:** Upload documents
**Descricao:** Upload multiple documents to get text
**Parametros:**
- `folder`: Select Folder (folder_select, required)
- `template_token`: Template ID (input, required)
- `result`: Set to var (input, optional)

### `CheckResultStatus`
**Nome:** Check result status
**Descricao:** Returns the status of a result
**Parametros:**
- `token_`: Result Token (input, required)
- `result`: Set to var (input, optional)

### `GetResult`
**Nome:** Get result
**Descricao:** Get data from a result
**Parametros:**
- `token_`: Result token (input, required)
- `result_`: Set result to var (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
