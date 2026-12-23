---
name: rocketbot-exchange
description: Microsoft Exchange server email management Use ao automatizar com o módulo exchange no Rocketbot Studio
  via MCP.
metadata:
  origem: consolidada
---

# Skill - exchange

> **Versao:** 2.4.1
> **Autor:** Marcela Vergara
> **Repositorio:** https://github.com/rocketbot-cl/exchange
> **Market:** https://market.rocketbot.com/module/exchange

## Descricao
Microsoft Exchange server email management

## Comandos Disponiveis

### `exchange`
**Nome:** Email Configuration
**Descricao:** Enter the credentials for configuration
**Parametros:**
- `user`: User (input, required)
- `pass`: Password (input, required)
- `server`: Server (input, required)
- `address`: Mail Address (input, required)
- `result`: Variable where to store the result (input, optional)

### `send_mail`
**Nome:** Send Email
**Descricao:** Send email, before you must configurate the server
**Parametros:**
- `to`: To: (input, required)
- `cc`: Cc: (input, optional)
- `subject`: Subject: (input, required)
- `body`: Body: (input, required)
- `isHtml`: HTML (checkbox, optional)
- `attached_file`: Attached File: (file_select, optional)
- `attached_folder`: Folder (Multiple files): (folder_select, optional)

### `get_mail`
**Nome:** get all email
**Descricao:** Get ID from unread mail
**Parametros:**
- `tipo_filtro`: Type of filter (select, optional)
- `filtro`: Filter (input, optional)
- `var`: Assign to Var (input, optional)

### `get_new_mail`
**Nome:** get new email
**Descricao:** Get ID from unread mail
**Parametros:**
- `tipo_filtro`: Type of filter (select, optional)
- `filtro`: Filter (input, optional)
- `var`: Assign to Variable (input, optional)

### `read_mail`
**Nome:** Read email for id
**Descricao:** Read the content of mail for ID
**Parametros:**
- `id_mail`: Email ID (input, required)
- `var`: Assign to Variable (input, optional)
- `path`: Path for attached files (folder_select, optional)

### `move_folder`
**Nome:** Move email to folder
**Descricao:** Move email with ID to especific folder
**Parametros:**
- `id_mail`: Email ID (input, required)
- `folder_name`: Destination folder (input, required)

### `reply_email`
**Nome:** Reply email for ID
**Descricao:** Reply email for ID
**Parametros:**
- `id_`: Email ID (input, required)
- `all`: Reply all (checkbox, optional)
- `body`: Body: (input, optional)
- `attached_file`: Attached File: (file_select, optional)

### `forward`
**Nome:** Forward email for ID
**Descricao:** Forward email for ID
**Parametros:**
- `id_`: Email ID (input, required)
- `email`: Email: (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
