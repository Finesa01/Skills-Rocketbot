---
name: rocketbot-microsoftword
description: 'Microsoft Word automation: create, edit, read and manage Word documents. Use ao automatizar com o
  módulo MicrosoftWord no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - MicrosoftWord

> **Versao:** 1.8.13
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/MicrosoftWord
> **Market:** https://market.rocketbot.com/module/MicrosoftWord

## Descricao
Microsoft Word automation: create, edit, read and manage Word documents.

## Comandos Disponiveis

### `new`
**Nome:** New Document
**Descricao:** Create a new word document
**Parametros:**
- `session`: Session (input, optional)

### `open`
**Nome:** Open Document
**Descricao:** Open a Word document.
**Parametros:**
- `path`: File: (file_select, optional)
- `no_alerts`: Open without alerts (checkbox, optional)
- `session`: Session (input, optional)

### `read`
**Nome:** Read Document
**Descricao:** Extract text from a Word document
**Parametros:**
- `result`: Result (input, optional)
- `session`: Session (input, optional)
- `details`: Add Details (checkbox, optional)

### `getParagraphs`
**Nome:** Get paragraphs
**Descricao:** Get the list of paragraphs that make up a Word document in dictionary format {number: text}.
**Parametros:**
- `session`: Session (input, optional)
- `more`: Get range (checkbox, optional)
- `result`: Result (input, optional)

### `findRange`
**Nome:** Get text range
**Descricao:** Find text in a document and get its position range.
**Parametros:**
- `text`: Text to find (input, optional)
- `session`: Session (input, optional)
- `result`: Result (input, optional)

### `write`
**Nome:** Write in Document
**Descricao:** Write in a Word document.
**Parametros:**
- `session`: Session (input, optional)
- `text`: Write text (input, optional)
- `numParagraph`: Paragraph number - Optional (input, optional)
- `insert`: Insert method - Opcional (select, optional)
- `type`: Text type (select, optional)
- `level`: Level (input, optional)
- `size`: Font size (input, optional)
- `font_name`: Font name (input, optional)
- `align`: Align (select, optional)
- `color`: Text color (select, optional)
- `bold`: Bold (checkbox, optional)
- `italic`: Italic (checkbox, optional)
- `underline`: Underline (checkbox, optional)

### `copyPasteText`
**Nome:** Copy and paste text
**Descricao:** Copy and paste text between ranges in a Word document and paste it in another document
**Parametros:**
- `startRange`: Start of range (input, optional)
- `endRange`: End of range (input, optional)
- `pasteType`: Paste method (select, optional)
- `session`: Session of the archive to copy (input, optional)
- `path`: File: (file_select, optional)

### `copyPasteText_2`
**Nome:** No clipboard copy/paste
**Descricao:** Copy and paste text between ranges in a Word document and paste it in another document without using OS clipboard.
**Parametros:**
- `startRangeSource`: Start of range (input, optional)
- `endRangeSource`: End of range (input, optional)
- `startRangeTarget`: Range where to paste (input, optional)
- `session`: Session of the archive to copy (input, optional)
- `path`: File: (file_select, optional)

### `copyPasteTable`
**Nome:** Copy and Paste table
**Descricao:** Select a table from a word document, copy and paste it into the same document or another one.
**Parametros:**
- `tableToCopy`: Table to copy (input, optional)
- `startRange`: Range (input, optional)
- `pasteType`: Paste method (select, optional)
- `session`: Session (input, optional)
- `path`: File: (file_select, optional)

### `copyText`
**Nome:** Copy text
**Descricao:** Copy text to clipboard between ranges in a Word document
**Parametros:**
- `startRange`: Start of range (input, optional)
- `endRange`: End of range (input, optional)
- `session`: Session (input, optional)

### `pasteText`
**Nome:** Paste text
**Descricao:** Paste text from clipboard in a Word document
**Parametros:**
- `session`: Session (input, optional)

### `countCharacters`
**Nome:** Count characters
**Descricao:** Count characters in a specific paragraph
**Parametros:**
- `session`: Session (input, optional)
- `numParagraph`: Paragraph (input, optional)
- `result`: Result (input, optional)

### `addTable`
**Nome:** Add table
**Descricao:** Add table in a Word document.
**Parametros:**
- `rows`: Number of rows (input, optional)
- `cols`: Number of columns (input, optional)
- `tableStyle`: Table style (select, optional)
- `session`: Session (input, optional)
- `None`: Border styles (html, optional)

### `addDataTable`
**Nome:** Add data to table
**Descricao:** This command allows you to add data to a table. It is necessary that the table already exists in the document and that the data provided is the size of the table.
**Parametros:**
- `session`: Session (input, optional)
- `numTable`: Table number (input, optional)
- `data`: Table data (textarea, optional)

### `addPicTable`
**Nome:** Add pic to table
**Descricao:** This command allows you to add an image to a table. It is necessary that the table already exists in the document.
**Parametros:**
- `session`: Session (input, optional)
- `table_index`: Table number (input, optional)
- `row`: Number of row (input, optional)
- `col`: Number of column (input, optional)
- `img_path`: Image: (file_select, optional)

### `readTable`
**Nome:** Read Tables
**Descricao:** Extract data from the Tables in the document
**Parametros:**
- `tableToRead`: Table to read (input, optional)
- `session`: Session (input, optional)
- `result`: Result (input, optional)

### `editTable`
**Nome:** Edit table
**Descricao:** Edit table from a Word document.
**Parametros:**
- `numTable`: Table number (input, optional)
- `session`: Session (input, optional)
- `deleteRow`: Enter the row number to delete (input, optional)
- `deleteColumn`: Enter the column number to delete (input, optional)
- `addRow`: Insert row (checkbox, optional)
- `addColumn`: Insert column (checkbox, optional)
- `columnWidth`: Column Width (input, optional)
- `rowHeight`: Row height (input, optional)

### `updateExcelChart`
**Nome:** Update linked fields
**Descricao:** Update linked fields (e.i. Excel spreadsheets)
**Parametros:**
- `numTable`: Field number (input, optional)
- `session`: Session (input, optional)

### `new_page`
**Nome:** Add Page
**Descricao:** Add a new page to the document
**Parametros:**
- `session`: Session (input, optional)

### `add_pic`
**Nome:** Add Picture
**Descricao:** Add an image to the document.
**Parametros:**
- `session`: Session (input, optional)
- `img_path`: Image path (file_select, optional)

### `to_pdf`
**Nome:** Convert to PDF
**Descricao:** Convert Word document to PDF.
**Parametros:**
- `session`: Session (input, optional)
- `to`: Save file (file_new, optional)

### `search_text`
**Nome:** Locate Text in Paragraph
**Descricao:** Locate in which paragraph there is an indicated text.
**Parametros:**
- `session`: Session (input, optional)
- `text_search`: Text to Search (input, optional)
- `variable`: variable name (input, optional)

### `count_paragraphs`
**Nome:** Count Paragraphs
**Descricao:** Count the number of paragraphs in the document. Includes table fields.
**Parametros:**
- `session`: Session (input, optional)
- `variable`: variable name (input, optional)

### `search_replace_text`
**Nome:** Replace text in paragraph
**Descricao:** Replace the text of a paragraph.
**Parametros:**
- `session`: Session (input, optional)
- `text_search`: Text to Search (input, optional)
- `text_replace`: Text to replace (input, optional)
- `numParagraphs`: Paragraph numbers (input, optional)

### `deleteParagraph`
**Nome:** Delete paragraph
**Descricao:** Delete a paragraph from the document. If tables are included, the Find Text in Paragraph command should be used to locate the paragraph to be deleted. Returns the deleted text.
**Parametros:**
- `session`: Session (input, optional)
- `numParagraph`: Paragraph number (input, optional)
- `variable`: Variable name where the deleted paragraph will be saved (input, optional)

### `addTextBookmark`
**Nome:** Add text at the end of bookmark
**Descricao:** Add text at the end of bookmark.
**Parametros:**
- `session`: Session (input, optional)
- `text`: Text to add (input, optional)
- `bookmark`: Bookmark Name (input, optional)

### `save`
**Nome:** Save document
**Descricao:** Extract text from file.
**Parametros:**
- `session`: Session (input, optional)
- `path`: Save file (file_new, optional)

### `close`
**Nome:** Close Document
**Descricao:** Close the document that is running
**Parametros:**
- `session`: Session (input, optional)

### `write_paragraph`
**Nome:** Write in Paragraph
**Descricao:** Write text in a selected paragraph. The content of the paragraph will be replaced by the text.
**Parametros:**
- `session`: Session (input, optional)
- `paragraph`: Paragraph (input, optional)
- `text`: Write text (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
