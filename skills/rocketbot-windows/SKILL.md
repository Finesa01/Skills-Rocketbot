---
name: rocketbot-windows
description: 'Module to interact with Windows OS: screen resolution, window management, user info, and Windows services.
  Use ao automatizar com o módulo Windows no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - Windows

> **Versao:** 1.3.3
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/Windows
> **Market:** https://market.rocketbot.com/module/Windows

## Descricao
Module to interact with Windows OS: screen resolution, window management, user info, and Windows services.

## Comandos Disponiveis

### `getResolution`
**Nome:** Get Resolution
**Descricao:** Get current screen resolution
**Parametros:**
- `result`: Variable to store result (input, optional)

### `getAllResolutions`
**Nome:** Get All Resolutions
**Descricao:** Get list of all available screen resolutions
**Parametros:**
- `result`: Variable to store result (input, optional)

### `resize`
**Nome:** Resize
**Descricao:** Change screen resolution
**Parametros:**
- `width`: Width (input, required)
- `height`: Height (input, required)

### `getUserName`
**Nome:** Get User Name
**Descricao:** Get the current Windows username
**Parametros:**
- `result`: Variable to store result (input, optional)

### `lockWindows`
**Nome:** Lock Windows
**Descricao:** Lock the Windows session

### `isLoggedIn`
**Nome:** Is Logged In
**Descricao:** Check if user is logged in
**Parametros:**
- `result`: Variable to store result (input, optional)

### `maximizeWindow`
**Nome:** Maximize Window
**Descricao:** Maximize a window by title
**Parametros:**
- `title`: Window title (input, required)

### `restoreWindow`
**Nome:** Restore Window
**Descricao:** Restore a window by title
**Parametros:**
- `title`: Window title (input, required)

### `minimizeWindow`
**Nome:** Minimize Window
**Descricao:** Minimize a window by title
**Parametros:**
- `title`: Window title (input, required)

### `listWindows`
**Nome:** List Windows
**Descricao:** List all open windows
**Parametros:**
- `result`: Variable to store result (input, optional)

### `setForeground`
**Nome:** Set Foreground
**Descricao:** Bring a window to the foreground
**Parametros:**
- `title`: Window title (input, required)

### `findWindow`
**Nome:** Find Window
**Descricao:** Find a window by title
**Parametros:**
- `title`: Window title (input, required)
- `result`: Variable to store result (input, optional)

### `getServiceStatus`
**Nome:** Get Service Status
**Descricao:** Get the status of a Windows service
**Parametros:**
- `service`: Service name (input, required)
- `result`: Variable to store result (input, optional)

### `startService`
**Nome:** Start Service
**Descricao:** Start a Windows service
**Parametros:**
- `service`: Service name (input, required)

### `stopService`
**Nome:** Stop Service
**Descricao:** Stop a Windows service
**Parametros:**
- `service`: Service name (input, required)

### `moveWindow`
**Nome:** Move Window
**Descricao:** Move a window to specific coordinates
**Parametros:**
- `title`: Window title (input, required)
- `x`: X position (input, required)
- `y`: Y position (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
