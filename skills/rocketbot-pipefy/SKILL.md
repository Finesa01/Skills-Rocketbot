---
name: rocketbot-pipefy
description: 'Pipefy API automation: connect, get pipes, create/update/move/delete cards, upload files. Use ao automatizar
  com o módulo Pipefy no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - Pipefy

> **Versao:** 3.1.2
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/Pipefy
> **Market:** https://market.rocketbot.com/module/Pipefy

## Descricao
Pipefy API automation: connect, get pipes, create/update/move/delete cards, upload files.

## Comandos Disponiveis

### `connect`
**Nome:** Connect to Pipefy
**Descricao:** With this command you can establish the authentication with Pipefy
**Parametros:**
- `session`: Session (input, required)
- `token`: Token (textarea, required)
- `result`: Assign result to variable (input, optional)

### `get_pipe`
**Nome:** Get Pipe by ID
**Descricao:** With this command you can obtain information about the fields of a pipe from its id
**Parametros:**
- `session`: Session (input, required)
- `pipe_id`: Pipe Id (input, required)
- `result`: Assign to Variable (input, optional)

### `create_card`
**Nome:** Create Card
**Descricao:** With this command can create a card
**Parametros:**
- `session`: Session (input, required)
- `pipe_id`: Pipe Id (input, required)
- `title`: Card Title (input, required)
- `fields_attributes`: Fields Attributes (input, optional)
- `attached_file`: Attached File (file_select, optional)
- `result`: Assign to Variable (input, optional)

### `upload_file`
**Nome:** Upload file
**Descricao:** With this command you can upload a document to the Pipefy servers, it returns the URL of the file uploaded
**Parametros:**
- `session`: Session (input, required)
- `result`: Assign to Variable (input, optional)
- `attached_file`: Attached File (file_select, required)

### `update_card`
**Nome:** Update Card
**Descricao:** With this command you can update a card
**Parametros:**
- `session`: Session (input, required)
- `card_id`: Card Id (input, required)
- `title`: New Card Title (input, optional)
- `asignee_ids`: Asignee IDs (input, optional)
- `due_date`: Due Date (input, optional)
- `label_ids`: Label IDs (input, optional)
- `result`: Assign to Variable (input, optional)

### `move_card`
**Nome:** Move card
**Descricao:** With this command you can move a card from one phase to another inside a pipe.
**Parametros:**
- `session`: Session (input, required)
- `card_id`: Card ID (input, required)
- `phase_id`: Phase ID (input, required)
- `result`: Assign to Variable (input, optional)

### `delete_card`
**Nome:** Delete card
**Descricao:** With this command you can delete a card from Pipefy
**Parametros:**
- `session`: Session (input, required)
- `card_id`: Card ID (input, required)
- `result`: Assign to Variable (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
