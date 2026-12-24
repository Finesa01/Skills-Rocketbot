---
name: rocketbot-googleslides
description: Google Slides Use ao automatizar com o módulo GoogleSlides no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - GoogleSlides

> **Versao:** 1.0.2
> **Autor:** Corina Suarez
> **Repositorio:** https://github.com/rocketbot-cl/GoogleSlides
> **Market:** https://market.rocketbot.com/module/GoogleSlides

## Descricao
Google Slides

## Comandos Disponiveis

### `GoogleSuite`
**Nome:** Setup G-Suite credentials
**Descricao:** Get permissions to handle Google Slides with Rocketbot
**Parametros:**
- `credentials_path`: Path (file_select, required)
- `session`: Session (input, optional)
- `result`: Variable (input, required)

### `createPresentation`
**Nome:** New Presentation
**Descricao:** Create a new Google Slides presentation with Rocketbot
**Parametros:**
- `title`: Title of presentation (input, required)
- `result_var`: Variable (input, required)
- `session`: Session (input, optional)

### `addBlankSlide`
**Nome:** Add blank slide
**Descricao:** Add a new slide to your Google Slides presentation
**Parametros:**
- `id`: ID of presentation (input, required)
- `result`: Variable (input, required)
- `session`: Session (input, optional)

### `addLayoutSlide`
**Nome:** Add layout slide
**Descricao:** Add a new slide with title and body to your Google Slides presentation
**Parametros:**
- `id`: ID of presentation (input, required)
- `result_var`: Variable (input, required)
- `session`: Session (input, optional)

### `deletePresentation`
**Nome:** Delete Presentation
**Descricao:** Delete a selected Google Presentation
**Parametros:**
- `p_id`: Presentation ID (input, required)
- `session`: Session (input, optional)
- `result_var`: Variable (input, required)

### `deleteSlide`
**Nome:** Delete Slide
**Descricao:** Delete a slide from a selected Google Presentation
**Parametros:**
- `id`: Presentation ID (input, required)
- `slide`: Slide ID (input, required)
- `session`: Session (input, optional)
- `result_var`: Variable (input, required)

### `addText`
**Nome:** Add Text
**Descricao:** Insert a new Text in Google Slides presentation with Rocketbot. This command is used for blank slides.
**Parametros:**
- `presentation`: Presentation ID (input, required)
- `page`: Slide ID (input, required)
- `text`: Text (input, required)
- `size`: Font size (input, optional)
- `alignment_text`: Align (select, optional)
- `color`: Text color (select, optional)
- `bold`: Bold (checkbox, optional)
- `italic`: Italic (checkbox, optional)
- `underline`: Underline (checkbox, optional)
- `result_var`: Variable (input, required)
- `element_id`: Text Identifier (input, optional)
- `session`: Session (input, optional)

### `insertText`
**Nome:** Insert Text
**Descricao:** Insert text into an element already created on a specific slide of Google Slides.
**Parametros:**
- `presentation`: Presentation ID (input, required)
- `page`: Slide ID (input, required)
- `element_id`: Element ID (input, required)
- `text`: Text (input, required)
- `size`: Font size (input, optional)
- `alignment_text`: Align (select, optional)
- `color`: Text color (select, optional)
- `bold`: Bold (checkbox, optional)
- `italic`: Italic (checkbox, optional)
- `underline`: Underline (checkbox, optional)
- `result_var`: Variable (input, required)
- `session`: Session (input, optional)

### `deleteText`
**Nome:** Delete Text
**Descricao:** Remove text from an element in a Google Slides presentation with Rocketbot
**Parametros:**
- `p_id`: Presentation ID (input, required)
- `s_id`: Slide ID (input, required)
- `object_id`: Element ID of the TextBox (input, required)
- `result_var`: Variable (input, required)
- `session`: Session (input, optional)

### `downloadSlides`
**Nome:** Download Slides
**Descricao:** Download a Google Slides presentation in PP or PDF format with Rocketbot
**Parametros:**
- `p_id`: Presentation ID (input, required)
- `format`: File format (select, required)
- `path_file`: Path (folder_select, required)
- `result_var`: Variable (input, required)
- `session`: Session (input, optional)

### `getInfo`
**Nome:** Get Element ID
**Descricao:** Gets a list with the ID of each element that has the indicated Slide
**Parametros:**
- `p_id`: Presentation ID (input, required)
- `slide`: Index of the slide to obtain (input, required)
- `session`: Session (input, optional)
- `result_var`: Variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
