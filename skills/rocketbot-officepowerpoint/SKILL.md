---
name: rocketbot-officepowerpoint
description: 'PowerPoint automation: create, edit, and manage presentations. Use ao automatizar com o módulo OfficePowerPoint
  no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - OfficePowerPoint

> **Versao:** 0.1
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/OfficePowerPoint
> **Market:** https://market.rocketbot.com/module/OfficePowerPoint

## Descricao
PowerPoint automation: create, edit, and manage presentations.

## Comandos Disponiveis

### `new`
**Nome:** New presentation
**Descricao:** Create a new Power Point presentation
**Parametros:**

### `open`
**Nome:** Open Presentation
**Descricao:** Open a Power Point presentation.
**Parametros:**
- `path`: File: (file_select, optional)

### `save`
**Nome:** Save presentation
**Descricao:** Save a opened Power Point presentation
**Parametros:**
- `path`: Save file (file_new, optional)

### `get_slides_types`
**Nome:** Get slide types
**Descricao:** Get slide types
**Parametros:**
- `res`: Resultt (input, optional)

### `new_slide`
**Nome:** Add Slide
**Descricao:** Add a new slide to the presentation
**Parametros:**
- `type`: Type (select, optional)

### `write`
**Nome:** Write in presentation
**Descricao:** Write in a Power Point presentation.
**Parametros:**
- `slide_index`: Slide (input, optional)
- `type`: Id or name object where will write (input, optional)
- `size`: Font size (select, optional)
- `align`: Align (select, optional)
- `bold`: Bold (checkbox, optional)
- `italic`: Italic (checkbox, optional)
- `underline`: Underline (checkbox, optional)
- `text`: Write text (textarea, optional)

### `close`
**Nome:** Close presentation
**Descricao:** Close the presentation that is running
**Parametros:**

### `add_pic`
**Nome:** Add Picture
**Descricao:** Add an image to the presentation.
**Parametros:**
- `img_path`: Image path (file_select, optional)
- `slide`: Slide (input, optional)
- `position`: Position (input, optional)
- `height`: Height (input, optional)

### `addTextbox`
**Nome:** Add textbox
**Descricao:** Add a textbox to the presentation.
**Parametros:**
- `text`: Text (textarea, optional)
- `position`: Position (input, optional)
- `size`: size (input, optional)

### `editText`
**Nome:** Edit text
**Descricao:** Modify text of existed slide.
**Parametros:**
- `slide`: Slide (input, optional)
- `shape`: Shape: (input, optional)
- `size`: Font size (select, optional)
- `align`: Align (select, optional)
- `bold`: Bold (checkbox, optional)
- `italic`: Italic (checkbox, optional)
- `underline`: Underline (checkbox, optional)
- `text`: Text (textarea, optional)

### `listSlides`
**Nome:** Get elements slides
**Descricao:** Get elements slides
**Parametros:**
- `slide_index`: Slide index (input, optional)
- `res`: Save result (input, optional)

### `editElement`
**Nome:** Edit element properties
**Descricao:** Edit a element from a slide
**Parametros:**
- `slide_index`: Slide index (input, optional)
- `type`: Id or name of the element (input, optional)
- `position`: Position (input, optional)
- `size`: size (input, optional)
- `rotation`: Rotation (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
