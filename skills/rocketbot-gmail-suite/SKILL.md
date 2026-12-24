---
name: rocketbot-gmail-suite
description: Gmail via Google API Use ao automatizar com o módulo gmail_suite no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - gmail_suite

> **Versao:** 3.7.15
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/gmail_suite
> **Market:** https://market.rocketbot.com/module/gmail_suite

## Descricao
Gmail via Google API

## Comandos Disponiveis

### `conf_mail`
**Nome:** Server Configuration
**Descricao:** Configure the mail server to be used
**Parametros:**
- `path`: Credentials: (file_select, required)
- `port`: Port (Optional) (input, optional)
- `from`: User: (input, required)
- `session`: Session: (input, optional)
- `var_`: Assign result to Variable: (input, optional)

### `send_mail`
**Nome:** Send Email
**Descricao:** Send an email, you must first configure the server
**Parametros:**
- `session`: Session: (input, optional)
- `to`: To: (input, required)
- `cc`: Cc: (input, optional)
- `bcc`: Bcc: (input, optional)
- `subject`: Subject: (input, required)
- `body`: Body: (textarea, required)
- `attached_file`: Attached File: (file_select, optional)
- `attached_folder`: Folder (Multiple files): (folder_select, optional)
- `var_`: Assign result to a Variable: (input, optional)

### `get_mail`
**Nome:** List all email
**Descricao:** List all email, you can specify a filter
**Parametros:**
- `filtro`: Filter: (input, optional)
- `count`: Number of emails to obtain: (input, optional)
- `label_id`: Folder: (input, optional)
- `order_by`: Order by (select, optional)
- `thread`: Thread ID (checkbox, optional)
- `session`: Session: (input, optional)
- `var_`: Asign to var: (input, optional)

### `get_unread`
**Nome:** List unread emails
**Descricao:** List unread emails, you can specify a filter
**Parametros:**
- `filtro`: Filter: (input, optional)
- `folder`: Folder (input, optional)
- `session`: Session: (input, optional)
- `order_by`: Order by (select, optional)
- `var_`: Asign to var: (input, optional)

### `read_mail`
**Nome:** Read email for ID
**Descricao:** You can specify the ID of an email to read it
**Parametros:**
- `id_`: Email ID: (input, required)
- `session`: Session: (input, optional)
- `var_`: Asign to var: (input, optional)
- `att_folder`: Path for download attachment: (folder_select, optional)

### `mail_thread`
**Nome:** Get thread by ID
**Descricao:** Get the whole thread of an email by ID
**Parametros:**
- `id_`: Thread ID: (input, required)
- `format`: Format (select, optional)
- `session`: Session: (input, optional)
- `var_`: Asign to var: (input, optional)

### `create_folder`
**Nome:** Create Label
**Descricao:** You can create a label with the name you want
**Parametros:**
- `folder_name`: Label Name: (input, required)
- `session`: Session: (input, optional)

### `move_mail`
**Nome:** Move email to label
**Descricao:** Move email from one label to another
**Parametros:**
- `id_`: Email ID: (input, required)
- `label_`: Label Name: (input, required)
- `label_remove`: Label Name to remove: (input, optional)
- `session`: Session: (input, optional)
- `var`: Asign result to var: (input, optional)

### `markAsUnread`
**Nome:** Mark email as unread
**Descricao:** Any previously opened email can be marked as unread
**Parametros:**
- `id_`: Email ID: (input, required)
- `session`: Session: (input, optional)

### `listLabels`
**Nome:** List all labels
**Descricao:** Get a list of all mail labels and store them in a variable
**Parametros:**
- `session`: Session: (input, optional)
- `full_data`: List all data (checkbox, optional)
- `var_`: Asign to var: (input, optional)

### `forward`
**Nome:** Forward
**Descricao:** Forward an email
**Parametros:**
- `session`: Session: (input, optional)
- `id_mail`: ID Mail: (input, required)
- `to`: To: (input, required)
- `cc`: Cc: (input, optional)
- `bcc`: Bcc: (input, optional)
- `subject`: Subject: (input, optional)

### `respond`
**Nome:** Reply email
**Descricao:** This command allows you to reply to an email by its ID
**Parametros:**
- `session`: Session: (input, optional)
- `id_mail`: ID Mail: (input, required)
- `to`: To: (input, required)
- `cc`: Cc: (input, optional)
- `bcc`: Bcc: (input, optional)
- `subject`: Subject: (input, optional)
- `body`: Body: (textarea, optional)
- `attached_file`: Attached File: (file_select, optional)
- `attached_folder`: Folder (Multiple files): (folder_select, optional)
- `selected_files`: File List (optional): (input, optional)

### `get_attachments`
**Nome:** Download attachments for ID
**Descricao:** Downloads email attachments and saves them in a folder
**Parametros:**
- `id_`: Email ID: (input, required)
- `session`: Session (input, optional)
- `att_folder`: Path for download attachment: (folder_select, required)

### `close`
**Nome:** Close Server
**Descricao:** Close server connection
**Parametros:**
- `session`: Session: (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
