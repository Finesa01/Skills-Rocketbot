---
name: rocketbot-officeword
description: 'Word document creation and editing: write, read, tables, images, paragraphs. Use ao automatizar com
  o módulo OfficeWord no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - OfficeWord

> **Versao:** 4.7.9
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/OfficeWord
> **Market:** https://market.rocketbot.com/module/OfficeWord

## Descricao
Word document creation and editing: write, read, tables, images, paragraphs.

## Comandos Disponiveis

### `new`
**Nome:** New Document
**Descricao:** Create a new word document
**Parametros:**
- `session`: session (input, optional)

### `open`
**Nome:** Open Document
**Descricao:** Open a Word document.
**Parametros:**
- `path`: File: (file_select, optional)
- `session`: session (input, optional)

### `read`
**Nome:** Read Document
**Descricao:** Extract text from a Word document
**Parametros:**
- `session`: session (input, optional)
- `result`: Result (input, optional)

### `write`
**Nome:** Write in Document
**Descricao:** Write in a Word document.
**Parametros:**
- `text`: Write text (input, optional)
- `font_name`: Text font (input, optional)
- `type`: Text type (select, optional)
- `size`: Font size (select, optional)
- `align`: Alignment (select, optional)
- `bold`: Bold (select, optional)
- `italic`: Italic (select, optional)
- `underline`: Underline (select, optional)
- `session`: session (input, optional)

### `readTable`
**Nome:** Read Table
**Descricao:** Extract table text from a Word document.
**Parametros:**
- `session`: session (input, optional)
- `result`: Result (input, optional)

### `addDataTable`
**Nome:** Add data to table
**Descricao:** Add data to a table in the document.
**Parametros:**
- `session`: Session (input, optional)
- `numTable`: Table number (input, optional)
- `data`: Table data (textarea, optional)

### `addTextBookmark`
**Nome:** Add text from bookmark
**Descricao:** Add text from a bookmark to Word document.
**Parametros:**
- `text`: Add text (input, optional)
- `Clean`: Clean (checkbox, optional)
- `bookmark`: Bookmark (input, optional)
- `session`: session (input, optional)

### `close`
**Nome:** Close document
**Descricao:** Close the document that is running
**Parametros:**
- `session`: session (input, optional)

### `new_page`
**Nome:** Add Page
**Descricao:** Add a new page to the document
**Parametros:**

### `add_pic`
**Nome:** Add Picture
**Descricao:** Add an image to the document.
**Parametros:**
- `img_path`: Image path (file_select, optional)
- `width`: Image width (input, optional)
- `height`: Image height (input, optional)
- `session`: session (input, optional)

### `search_text`
**Nome:** Locate Text in Paragraph
**Descricao:** Locate in which paragraph there is an indicated text.
**Parametros:**
- `text_search`: Text to Search (input, optional)
- `session`: session (input, optional)
- `variable`: variable name (input, optional)

### `count_paragraphs`
**Nome:** Count Paragraphs
**Descricao:** Count the number of paragraphs in the document.
**Parametros:**
- `session`: session (input, optional)
- `variable`: Variable name (input, optional)

### `getParagraphs`
**Nome:** Get Paragraphs
**Descricao:** Gets a list of paragraphs in the form of a dictionary {number: text}.
**Parametros:**
- `session`: session (input, optional)
- `result`: Result (input, optional)

### `clearParagraph`
**Nome:** Clear Paragraph
**Descricao:** Clears the content of a paragraph.
**Parametros:**
- `number`: Paragraph number (input, optional)
- `session`: session (input, optional)
- `result`: Result (input, optional)

### `addParagraph`
**Nome:** Add paragraph
**Descricao:** Add a paragraph at the desired position in a Word document.
**Parametros:**
- `text`: Write text (input, optional)
- `number`: Paragraph number (input, optional)
- `font_name`: Text font (input, optional)
- `size`: Font size (select, optional)
- `align`: Alignment (select, optional)
- `bold`: Bold (select, optional)
- `italic`: Italic (select, optional)
- `underline`: Underline (select, optional)
- `session`: session (input, optional)

### `addRun`
**Nome:** Add text to paragraph
**Descricao:** Add text to the end of a paragraph in a Word document.
**Parametros:**
- `text`: Write text (input, optional)
- `number`: Paragraph number (input, optional)
- `font_name`: Text font (input, optional)
- `size`: Font size (select, optional)
- `align`: Alignment (select, optional)
- `bold`: Bold (select, optional)
- `italic`: Italic (select, optional)
- `underline`: Underline (select, optional)
- `session`: session (input, optional)

### `search_replace_text`
**Nome:** Replace text in paragraph
**Descricao:** Replace the text of a paragraph.
**Parametros:**
- `text_search`: Text to Search (input, optional)
- `text_replace`: Text to replace (input, optional)
- `mantener_formato`: Keep Format (checkbox, optional)
- `parrafos`: Paragraph numbers (input, optional)
- `session`: session (input, optional)
- `variable`: Variable name (input, optional)

### `to_pdf`
**Nome:** Convert to PDF
**Descricao:** Convert Word document to PDF.
**Parametros:**
- `from`: Word file (file_select, optional)
- `to`: Save file (file_new, optional)

### `save`
**Nome:** Save document
**Descricao:** Save the open Word document.
**Parametros:**
- `session`: session (input, optional)
- `path`: Save file (file_new, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
