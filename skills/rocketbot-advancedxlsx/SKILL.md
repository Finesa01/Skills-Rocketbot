---
name: rocketbot-advancedxlsx
description: 'Advanced module for working with Excel XLSX/XLS files: open, read, write, format, filter, manage sheets,
  insert images, convert formats and close. Use ao automatizar com o módulo AdvancedXLSX no Rocketbot Studio via
  MCP.'
metadata:
  origem: consolidada
---

# Skill — AdvancedXLSX

> **Versão:** 5.13.5  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/AdvancedXLSX  
> **Market:** https://market.rocketbot.com/module/AdvancedXLSX

## Descrição
Advanced module for working with Excel XLSX/XLS files: open, read, write, format, filter, manage sheets, insert images, convert formats and close.

## Comandos Disponíveis

### `open_xls`
**Nome:** Open xls  
**Descrição:** Open a xls file to work with native command  
**Parâmetros:**
- `path`: Path to XLS file [file_select] [required]
- `col`: Column/s as date (optional) [input] [optional]
- `id`: Id (optional) [input] [optional]
- `encode`: Encoding [select] [optional]
- `var_`: Assign result to variable [input] [optional]

### `open_xlsx_advanced`
**Nome:** Open advanced xlsx  
**Descrição:** Open a xlsx file to work with native command  
**Parâmetros:**
- `path`: Path to XLSX file [file_select] [required]
- `read_only`: Read only [checkbox] [optional]
- `keep_vba`: Keep vba [checkbox] [optional]
- `data_only`: Data only [checkbox] [optional]
- `keep_links`: Keep links [checkbox] [optional]
- `id`: Id (optional) [input] [optional]
- `var_`: Assign result to variable [input] [optional]

### `xls_to_xlsx`
**Nome:** Convert xls to xlsx  
**Descrição:** Convert an xls format file to xlsx format  
**Parâmetros:**
- `xls_path`: Path to XLS file [file_select] [required]
- `xlsx_path`: Path to XLSX file [file_select] [required]
- `Encoding`: Encoding [select] [optional]

### `convert_to_csv`
**Nome:** Convert sheet to csv  
**Descrição:** Convert a sheet of the opened xlsx file to csv  
**Parâmetros:**
- `csv_path`: Path to CSV file [file_select] [required]
- `delimiter`: Delimiter [input] [optional]
- `date_format`: Date output format [input] [optional]
- `var_`: Assign result to variable [input] [optional]

### `write_cell`
**Nome:** Write cell  
**Descrição:** Writes a value in a specific cell. If an array is passed, writes each value vertically in the same column  
**Parâmetros:**
- `sheet`: Sheet name [input] [required]
- `cell`: Cell [input] [required]
- `value`: Value to write [input] [required]

### `readRange`
**Nome:** Read range  
**Descrição:** Returns the value of the given range  
**Parâmetros:**
- `sheet_name`: Sheet name [input] [required]
- `range`: Cell or range [input] [required]
- `var`: Assign result to variable (Column) [input] [optional]

### `renameSheet`
**Nome:** Rename sheet  
**Descrição:** Rename a sheet  
**Parâmetros:**
- `name`: Sheet name to rename [input] [required]
- `new_name`: New sheet name [input] [required]

### `format_cell`
**Nome:** Format cells  
**Descrição:** Give format to cells  
**Parâmetros:**
- `sheet`: Sheet [input] [required]
- `range`: Cells [input] [required]
- `horizontal`: Horizontal Alignment [select] [optional]
- `vertical`: Vertical Alignment [select] [optional]
- `format`: Format ID [input] [optional]
- `var_`: Assign result to variable [input] [optional]

### `createSheet`
**Nome:** Create sheet  
**Descrição:** Create a new sheet  
**Parâmetros:**
- `name`: Sheet name [input] [required]

### `protect_sheet`
**Nome:** Protect Sheet  
**Descrição:** Protect Sheet  
**Parâmetros:**
- `name`: Sheet name [input] [required]
- `password`: Password [input] [required]
- `var_`: Assign result to variable [input] [optional]

### `removeSheet`
**Nome:** Remove sheet  
**Descrição:** Remove a sheet from workbook  
**Parâmetros:**
- `name`: Sheet name [input] [required]

### `countRange`
**Nome:** Count in range  
**Descrição:** Returns the maximum number of rows and columns from a cell  
**Parâmetros:**
- `sheet_name`: Sheet name [input] [required]
- `range`: Start cell [input] [required]
- `row`: Assign result to variable (Row) [input] [optional]
- `column`: Assign result to variable (Column) [input] [optional]

### `advanceFilter`
**Nome:** Column filter  
**Descrição:** Filter by column  
**Parâmetros:**
- `userFilters`: Filters [input] [required]
- `sheetName`: Sheet's name [input] [required]
- `detailedResult`: Detailed result [checkbox] [optional]
- `whereToStoreResult`: Assign result to variable [input] [optional]

### `delete_cell`
**Nome:** Delete Row/Column  
**Descrição:** Command to delete rows or columns  
**Parâmetros:**
- `sheet_name`: Sheet name [input] [required]
- `row`: Row(s) [input] [optional]
- `column`: Column(s) [input] [optional]

### `insert_cell`
**Nome:** Insert Row/Column  
**Descrição:** Command to insert rows or columns  
**Parâmetros:**
- `sheet_name`: Sheet name [input] [required]
- `row`: Row(s) [input] [optional]
- `column`: Column(s) [input] [optional]

### `insert_image`
**Nome:** Insert image  
**Descrição:** Insert an image into a document  
**Parâmetros:**
- `path`: Image path [file_select] [required]
- `sheet`: Sheet [input] [required]
- `cell`: Cell [input] [required]

### `close_xlsx`
**Nome:** Close xlsx  
**Descrição:** Close an open xlsx file  
**Parâmetros:**
- `var_`: Assign result to variable [input] [optional]

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.

### Padrões Observados
_(vazio — será preenchido com o uso)_

### Erros Comuns e Soluções
_(vazio — será preenchido com o uso)_

### Melhores Práticas
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
_(vazio — será preenchido com o uso)_
