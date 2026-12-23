---
name: rocketbot-terminal-emulator
description: Terminal emulator actions - connect, send text/keys, move cursor, get text, wait, disconnect and end
  session. Use ao automatizar com o módulo Terminal_emulator no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Terminal_emulator

> **Versao:** 2.2.11
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/Terminal_emulator
> **Market:** https://market.rocketbot.com/module/Terminal_emulator

## Descricao
Terminal emulator actions - connect, send text/keys, move cursor, get text, wait, disconnect and end session.

## Comandos Disponiveis

### `connect`
**Nome:** Connect
**Descricao:** Connect to terminal
**Parametros:**
- `id`: Session name (input, required)
- `host`: Host (input, required)
- `port`: Port (input, required)
- `type`: Terminal type (select, required)
- `model`: Terminal Model (select, optional)
- `protocol`: Safety protocol (select, optional)
- `codePage`: Code Page (input, optional)
- `show`: Show terminal (checkbox, optional)
- `workstation_id`: Workstation ID (input, optional)
- `config`: Configuration file (file_select, optional)
- `result`: Variable where to save the result (input, optional)

### `send_text`
**Nome:** Send Text
**Descricao:** Send text to the terminal
**Parametros:**
- `id`: Session name (input, required)
- `text`: Text (input, required)

### `send_key`
**Nome:** Send Key
**Descricao:** Send a key or a secuence of keys to Terminal
**Parametros:**
- `id`: Session name (input, required)
- `keys`: Keys (input, optional)
- `key`: Keys (select, optional)
- `q`: Quantity (input, optional)
- `only_PF`: Send F key without PA command (checkbox, optional)

### `move_cursor`
**Nome:** Move Cursor
**Descricao:** Move cursor to specific position on Terminal
**Parametros:**
- `id`: Session name (input, required)
- `position`: Move to position (input, optional)
- `direction`: Direction (select, optional)
- `q`: Quantity (input, optional)

### `get_text`
**Nome:** Get Text
**Descricao:** Get text from Terminal
**Parametros:**
- `id`: Session name (input, required)
- `result`: Variable where to save the result (input, optional)

### `wait`
**Nome:** Wait
**Descricao:** Wait for text on terminal by specific condition
**Parametros:**
- `id`: Session name (input, required)
- `time`: Wait time (input, required)
- `condition`: Wait by (select, required)
- `text`: Text (input, optional)
- `result`: Variable where to save the result (input, optional)

### `disconnect`
**Nome:** Disconnect
**Descricao:** Disconnect terminal
**Parametros:**
- `id`: Session name (input, required)

### `end_session`
**Nome:** End Session
**Descricao:** Finish terminal session
**Parametros:**
- `id`: Session name (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
