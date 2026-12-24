---
name: rocketbot-slack
description: Slack messaging - connect, send messages, list channels, upload files and manage users. Use ao automatizar
  com o módulo Slack no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Slack

> **Versao:** 1.1.1
> **Autor:** Nicolas Liendro
> **Repositorio:** https://github.com/rocketbot-cl/Slack
> **Market:** https://market.rocketbot.com/module/Slack

## Descricao
Slack messaging - connect, send messages, list channels, upload files and manage users.

## Comandos Disponiveis

### `connect`
**Nome:** Connect with Slack
**Descricao:** Connect to your Slack App using your Bot Token
**Parametros:**
- `slack_token`: Token (input, required)
- `res`: Result (input, optional)

### `send_message`
**Nome:** Send message
**Descricao:** Send a message to a channel
**Parametros:**
- `channel_id`: Channel ID (input, required)
- `message`: Message (input, required)
- `res`: Result (input, optional)

### `list_channels`
**Nome:** List channels
**Descricao:** List all the channels with id and name
**Parametros:**
- `res`: Result (input, optional)

### `listen_channel`
**Nome:** Listen channels
**Descricao:** Listen for all channel and wait a response
**Parametros:**
- `res`: Result (input, optional)

### `upload_file`
**Nome:** Upload file
**Descricao:** Upload a file to a channel with a message
**Parametros:**
- `channel_id`: Channel ID (input, required)
- `message`: Message (input, required)
- `image`: Select a file (file_select, required)
- `res`: Result (input, optional)

### `inviteUsers`
**Nome:** Invite User
**Descricao:** Invite user to a channel
**Parametros:**
- `channel_id1`: Channel ID (input, required)
- `users`: User ID (input, required)
- `res1`: Result (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
