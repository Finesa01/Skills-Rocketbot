---
name: rocketbot-clipboard
description: Interact with the clipboard - copy, get, add images, save images and clean clipboard. Use ao automatizar
  com o módulo clipboard no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - clipboard

> **Versao:** 3.2.1
> **Autor:** Marcela Vergara
> **Repositorio:** https://github.com/rocketbot-cl/clipboard
> **Market:** https://market.rocketbot.com/module/clipboard

## Descricao
Interact with the clipboard - copy, get, add images, save images and clean clipboard.

## Comandos Disponiveis

### `copyclip`
**Nome:** Copy to clipboard
**Descricao:** Copy variable value to clipboard
**Parametros:**
- `var_`: Variable (input, optional)
- `path`: Txt path to send to clipboard (file_select, optional)

### `getClipboard`
**Nome:** Get clipboard data
**Descricao:** Get data of clipboard
**Parametros:**
- `var_`: Save in Variable (input, optional)

### `copyImage`
**Nome:** Add image to clipboard
**Descricao:** Copy an image to clipboard from path
**Parametros:**
- `path`: Image path (file_select, required)

### `saveImage`
**Nome:** Save image from clipboard
**Descricao:** Save an image to path from clipbaord
**Parametros:**
- `path`: Image path (file_new, required)

### `cleanclipboard`
**Nome:** Clean clipboard
**Descricao:** Clean the value of the most recent clipboard
**Parametros:**
_(nenhum parametro)_

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
