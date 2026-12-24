---
name: rocketbot-spreadsheet
description: Google Spreadsheet management - setup credentials, create/delete sheets, read/write cells. Use ao automatizar
  com o módulo Spreadsheet no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Spreadsheet

> **Versao:** 1.0.1
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/Spreadsheet
> **Market:** https://market.rocketbot.com/module/Spreadsheet

## Descricao
Google Spreadsheet management - setup credentials, create/delete sheets, read/write cells.

## Comandos Disponiveis

### `config`
**Nome:** Setup credentials
**Descricao:** Get permissions to handle Google Spreadsheet with Rocketbot
**Parametros:**
- `credentials_path`: Credentials file path (file_select, required)

### `CreateSheet`
**Nome:** Create Sheet
**Descricao:** Create a new sheet in Spreadsheet selected
**Parametros:**
- `ss_id`: Spreadsheet (input, required)
- `by`: Search by (select, required)
- `name`: Sheet name (input, required)
- `result`: Variable where the ID will be saved (input, optional)

### `DeleteSheet`
**Nome:** Delete Sheet
**Descricao:** Delete a sheet from Spreadsheet selected
**Parametros:**
- `ss_id`: Spreadsheet (input, required)
- `by`: Search by (select, required)
- `sheetName`: Sheet Id for delete (input, required)

### `UpdateRange`
**Nome:** Set cells
**Descricao:** Set a cell or range of cells from Spreadsheet selected
**Parametros:**
- `ss_id`: Spreadsheet (input, required)
- `by`: Search by (select, required)
- `sheetName`: Sheet (input, required)
- `range`: Enter cell (input, required)
- `text`: Text (input, required)

### `ReadCells`
**Nome:** Read cells
**Descricao:** Read a cell or range of cells from Spreadsheet selected, eg. A1 or A1:B5
**Parametros:**
- `ss_id`: Spreadsheet (input, required)
- `by`: Search by (select, required)
- `sheetName`: Sheet (input, required)
- `range`: Enter cell or range of cells (input, required)
- `result`: Result (input, optional)

### `GetSheets`
**Nome:** Get sheets
**Descricao:** Get list of sheets with your id from a Spreadsheet selected
**Parametros:**
- `ss_id`: Spreadsheet (input, required)
- `by`: Search by (select, required)
- `result`: Result (input, optional)

### `CountCells`
**Nome:** Count Cells
**Descricao:** Count rows and columns on a sheet
**Parametros:**
- `ss_id`: Spreadsheet (input, required)
- `by`: Search by (select, required)
- `sheetName`: Sheet (input, required)
- `result`: Result (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
