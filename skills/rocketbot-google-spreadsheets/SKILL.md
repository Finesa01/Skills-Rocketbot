---
name: rocketbot-google-spreadsheets
description: Google Spreadsheets Use ao automatizar com o módulo Google-SpreadSheets no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Google-SpreadSheets

> **Versao:** 3.8.10
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/Google-SpreadSheets
> **Market:** https://market.rocketbot.com/module/Google-SpreadSheets

## Descricao
Google Spreadsheets

## Comandos Disponiveis

### `GoogleSuite`
**Nome:** Setup G-Suite credentials
**Descricao:** Get permissions to handle Google SpreadSheet with Rocketbot
**Parametros:**
- `credentials_path`: Credentials file path (file_select, required)
- `port`: Port (input, optional)
- `session`: Session (input, optional)

### `GoogleSuiteWithoutJSON`
**Nome:** Login without json file
**Descricao:** Login to Google Drive without json file
**Parametros:**
- `client_id`: Client ID (input, required)
- `client_secret`: Client Secret (input, required)
- `port`: Port (input, optional)
- `session`: Session (input, optional)

### `CreateSpreadSheet`
**Nome:** Create SpreadSheet
**Descricao:** Create a new spreadsheet in Google SpreadSheet
**Parametros:**
- `ss_name`: SpreadSheet name (input, required)
- `result`: Variable where the ID will be saved (input, required)
- `session`: Session (input, optional)

### `CreateSheet`
**Nome:** Create Sheet
**Descricao:** Create a new sheet in selected SpreadSheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `name`: Sheet name (input, required)
- `session`: Session (input, optional)

### `UpdateSheetProperties`
**Nome:** Update Sheet properties
**Descricao:** Update a sheet properties from selected SpreadSheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Name of the sheet to update (input, required)
- `newName`: New Name (input, optional)
- `hidden`: Hide sheet (checkbox, optional)
- `session`: Session (input, optional)

### `DeleteSheet`
**Nome:** Delete Sheet
**Descricao:** Delete a sheet from selected SpreadSheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Name of the sheet to delete (input, required)
- `session`: Session (input, optional)

### `UpdateRange`
**Nome:** Write cells
**Descricao:** Write to a cell or range of cells in the selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `range`: Cell to write (input, required)
- `text`: Text (input, required)
- `sendData`: Type of data sending (select, optional)
- `session`: Session (input, optional)

### `UpdateFormat`
**Nome:** Format cells
**Descricao:** Change format of a cell or range of cells in the selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `range`: Cells to format (input, required)
- `merge`: Merge cells (checkbox, optional)
- `unmerge`: Unmerge cells (checkbox, optional)
- `resize`: Adjust columns size (checkbox, optional)
- `format`: Format type (select, optional)
- `pattern`: Format pattern (input, optional)
- `foreground`: Font color (input, optional)
- `fontFamily`: Font family (input, optional)
- `fontSize`: Font size (input, optional)
- `bold`: Bold (checkbox, optional)
- `italic`: Italic (checkbox, optional)
- `strikethrough`: Strikethrough (checkbox, optional)
- `underline`: Underline (checkbox, optional)
- `session`: Session (input, optional)

### `ReadCells`
**Nome:** Read cells
**Descricao:** Read a cell or range of cells from the selected Spreadsheet, example A1 or A1:B5
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `range`: Cell or range of cells (input, required)
- `result`: Result (input, required)
- `session`: Session (input, optional)

### `copyPaste`
**Nome:** Copy/Cut and paste
**Descricao:** Copy or cut and paste a cell or range of cells in the selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Source sheet name (input, required)
- `range`: Source cells (input, required)
- `sheetName2`: Destination sheet name (input, required)
- `range2`: Destination cells (input, required)
- `type`: Paste type (select, optional)
- `transponse`: Transponse (checkbox, optional)
- `cut`: Cut (checkbox, optional)
- `session`: Session (input, optional)

### `GetSheets`
**Nome:** Get sheets
**Descricao:** Get list of sheets with their ID of the selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `result`: Result (input, required)
- `session`: Session (input, optional)

### `CountCells`
**Nome:** Count rows and/or columns
**Descricao:** Count the used rows and/or columns of the selected sheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `range`: Range (input, optional)
- `result`: Variable where to store result of rows (input, required)
- `columns`: Variable where to store result of columns (input, optional)
- `session`: Session (input, optional)

### `AddColumn`
**Nome:** Add column
**Descricao:** Add Columns to Selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `column`: Column (input, required)
- `q`: Quantity (input, required)
- `blank`: Keep format (checkbox, optional)
- `session`: Session (input, optional)

### `AddRow`
**Nome:** Add row
**Descricao:** Add rows to the selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `row`: Row (input, required)
- `q`: Quantity (input, required)
- `blank`: Keep format (checkbox, optional)
- `session`: Session (input, optional)

### `DeleteColumn`
**Nome:** Delete column
**Descricao:** Delete a column from a selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `column`: Column/s (input, required)
- `blank`: Blank (checkbox, optional)
- `session`: Session (input, optional)

### `DeleteRow`
**Nome:** Delete row
**Descricao:** Delete a row from a selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `row`: Row (input, required)
- `blank`: Blank (checkbox, optional)
- `session`: Session (input, optional)

### `filterData`
**Nome:** Filter data
**Descricao:** Filter data in the selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `col`: Column (input, required)
- `valor_filtro`: Value (input, required)
- `session`: Session (input, optional)

### `unfilterData`
**Nome:** Unfilter data
**Descricao:** Unfilter data in the selected Spreadsheet
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `session`: Session (input, optional)

### `filterCells`
**Nome:** Get filtered cells
**Descricao:** Get the filtered cells
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `range_`: Range (input, optional)
- `row_info`: Get data with row number (checkbox, optional)
- `no_header`: Do not show header (checkbox, optional)
- `res`: Result (input, required)
- `session`: Session (input, optional)

### `CopySheet`
**Nome:** Duplicate sheet
**Descricao:** Duplicates the selected sheet to the same or another workbook
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `ss_id_2`: Spreadsheet ID destination (input, required)
- `res`: Result (input, required)
- `session`: Session (input, optional)

### `TextToColumns`
**Nome:** Text to columns
**Descricao:** Splits a column of text into multiple columns, based on a delimiter in each cell.
**Parametros:**
- `ss_id`: Spreadsheet ID (input, required)
- `sheetName`: Sheet name (input, required)
- `separator`: Separator (select, required)
- `res`: Result (input, required)
- `session`: Session (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
