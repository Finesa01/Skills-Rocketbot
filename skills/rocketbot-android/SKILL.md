---
name: rocketbot-android
description: Control Android devices via ADB - unlock, start apps, shell commands, touch, write, swipe, events and
  list devices. Use ao automatizar com o módulo android no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - android

> **Versao:** 0.1
> **Autor:** David Cuello
> **Repositorio:** https://github.com/rocketbot-cl/android
> **Market:** https://market.rocketbot.com/module/android

## Descricao
Control Android devices via ADB - unlock, start apps, shell commands, touch, write, swipe, events and list devices.

## Comandos Disponiveis

### `unlock`
**Nome:** Unlock
**Descricao:** Unlock Device
**Parametros:**
- `pin`: PIN (input, optional)
- `type`: Unlock type (select, required)
- `wake`: Wake screen (checkbox, optional)

### `start`
**Nome:** Start App
**Descricao:** Start a app
**Parametros:**
- `app`: App (input, required)

### `shell`
**Nome:** Shell
**Descricao:** Send command from shell
**Parametros:**
- `shell`: Commands (input, required)
- `result`: Result (input, optional)

### `touch`
**Nome:** Touch
**Descricao:** Send touch event
**Parametros:**
- `x`: X (input, required)
- `y`: Y (input, required)

### `write`
**Nome:** Write
**Descricao:** Send text
**Parametros:**
- `text`: Text (input, required)

### `swipe`
**Nome:** Swipe
**Descricao:** Send Swipe event
**Parametros:**
- `start`: Starting position (input, required)
- `end`: End position (input, required)
- `duration`: Duration (ms) (input, optional)

### `sendKeyEvent`
**Nome:** Event
**Descricao:** Send Event
**Parametros:**
- `event`: Select event (select, required)

### `devices`
**Nome:** List devices
**Descricao:** list connected devices
**Parametros:**
- `result`: Result (input, optional)
- `long_output`: Long output (checkbox, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
