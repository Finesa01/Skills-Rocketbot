---
name: rocketbot-personaltelegram
description: 'Personal Telegram bot integration: connect with API credentials, list chat IDs, send and read messages.
  Use ao automatizar com o módulo PersonalTelegram no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - PersonalTelegram

> **Versao:** 1.0.0
> **Autor:** Nicolas Liendro
> **Repositorio:** https://github.com/rocketbot-cl/PersonalTelegram
> **Market:** https://market.rocketbot.com/module/PersonalTelegram

## Descricao
Personal Telegram bot integration: connect with API credentials, list chat IDs, send and read messages.

## Comandos Disponiveis

### `connect`
**Nome:** Connect
**Descricao:** Connect Telegram with Rocketbot
**Parametros:**
- `api_id`: API ID (input, required)
- `api_hash`: API hash (input, required)
- `phone_number`: Phone number (input, required)

### `get_chats_ids`
**Nome:** Get chats IDs
**Descricao:** Print a list of the IDs
**Parametros:**
- `result`: Assign result to variable (input, required)

### `send_message`
**Nome:** Send Message
**Descricao:** Send a message to a chat
**Parametros:**
- `msg`: Message (input, required)
- `chat_id`: Chat id (input, required)

### `read_message`
**Nome:** Read Messages
**Descricao:** Read messages from a chat
**Parametros:**
- `channel_id`: Chat ID (input, required)
- `res`: Result (input, required)
- `option_`: Download (select, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
