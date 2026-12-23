---
name: rocketbot-excelonline
description: 'Module to interact with Microsoft Excel Online (OneDrive/SharePoint) via Microsoft Graph API: authenticate,
  manage workbooks and worksheets, read/write cells, write formulas and count rows. Use ao automatizar com o módulo
  ExcelOnline no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — ExcelOnline

> **Versão:** 1.5.4  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/ExcelOnline  
> **Market:** https://market.rocketbot.com/module/ExcelOnline

## Descrição
Module to interact with Microsoft Excel Online (OneDrive/SharePoint) via Microsoft Graph API: authenticate, manage workbooks and worksheets, read/write cells, write formulas and count rows.

## Comandos Disponíveis

### `getCode`
**Nome:** Get access code  
**Descrição:** Get access code to create the credentials for the API  
**Parâmetros:**
- `client_id`: client_id [input] [required]
- `client_secret`: client_secret_value [input] [required]
- `tenant`: tenant [input] [optional]

### `setCredentials_2`
**Nome:** Set credentials  
**Descrição:** Set credentials to make available the API  
**Parâmetros:**
- `code`: code [input] [required]
- `res`: Variable to assign [input] [optional]

### `get_drives`
**Nome:** Get drives  
**Descrição:** Returns a list of drives to which the account has access to  
**Parâmetros:**
- `res`: Variable to assign [input] [optional]

### `get_xlsx_files`
**Nome:** Get XLSX files  
**Descrição:** Returns a list of all the XLSX files in the root of the disk and those shared with you  
**Parâmetros:**
- `drive_id`: Shared Drive ID (Optional) [input] [optional]
- `folder_id`: Folder ID (Optional) [input] [optional]
- `res`: Variable to assign [input] [optional]

### `get_worksheets`
**Nome:** Get worksheets  
**Descrição:** Get worksheets from an excel file  
**Parâmetros:**
- `drive_id`: Shared Drive ID (Optional) [input] [optional]
- `workbook_id`: Workbook ID [input] [required]
- `res`: Variable to assign [input] [optional]

### `create_workbook`
**Nome:** Create workbook  
**Descrição:** Create a new workbook in the default location  
**Parâmetros:**
- `drive_id`: Shared Drive ID (Optional) [input] [optional]
- `workbook_name`: Workbook name [input] [required]
- `res`: Variable to assign [input] [optional]

### `add_new_worksheet`
**Nome:** Add new worksheet  
**Descrição:** Add a new worksheet to the workbook  
**Parâmetros:**
- `drive_id`: Shared Drive ID (Optional) [input] [optional]
- `workbook_id`: Workbook ID [input] [required]
- `worksheet_name`: Worksheet name [input] [required]
- `res`: Variable to assign [input] [optional]

### `get_cell`
**Nome:** Get cell  
**Descrição:** Get a cell or range values  
**Parâmetros:**
- `drive_id`: Shared Drive ID (Optional) [input] [optional]
- `workbook_id`: Workbook ID [input] [required]
- `worksheet_name`: Worksheet name [input] [required]
- `range_cell`: Cell or range [input] [required]
- `res`: Variable to assign [input] [optional]

### `update_range`
**Nome:** Write/change cell  
**Descrição:** Write/change a cell or range value  
**Parâmetros:**
- `drive_id`: Shared Drive ID (Optional) [input] [optional]
- `workbook_id`: Workbook ID [input] [required]
- `worksheet_name`: Worksheet name [input] [required]
- `range_cell`: Cell or range [input] [required]
- `value_cell`: Value cell or range [input] [required]
- `res`: Variable to assign [input] [optional]

### `write_formula`
**Nome:** Write formula  
**Descrição:** Write a formula into a cell or range  
**Parâmetros:**
- `drive_id`: Shared Drive ID (Optional) [input] [optional]
- `workbook_id`: Workbook ID [input] [required]
- `worksheet_name`: Worksheet name [input] [required]
- `range_cell`: Cell or range [input] [required]
- `formula`: Formula [input] [required]
- `res`: Variable to assign [input] [optional]

### `count_rows`
**Nome:** Count rows  
**Descrição:** Returns the number of rows in an Excel workbook  
**Parâmetros:**
- `drive_id`: Shared Drive ID (Optional) [input] [optional]
- `workbook_id`: Workbook ID [input] [required]
- `worksheet_name`: Worksheet name [input] [required]
- `res`: Variable to assign [input] [optional]

## Aprendizados e Melhorias
> Esta secao e atualizada automaticamente pelo assistente a cada execucao.

### Padroes Observados
_(vazio)_

### Erros Comuns e Solucoes
_(vazio)_

### Melhores Praticas
_(vazio)_

### Historico de Versoes da Skill
_(vazio)_
