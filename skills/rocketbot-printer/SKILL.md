---
name: rocketbot-printer
description: 'Printer module: list printers, set default printer, print files and folders with custom options. Use
  ao automatizar com o módulo Printer no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - Printer

> **Versao:** 1.5.0
> **Autor:** Caleb Cipra
> **Repositorio:** https://github.com/rocketbot-cl/Printer
> **Market:** https://market.rocketbot.com/module/Printer

## Descricao
Printer module: list printers, set default printer, print files and folders with custom options.

## Comandos Disponiveis

### `get_printers`
**Nome:** Get Printers
**Descricao:** Get all printer installed in the system.
**Parametros:**
- `result`: Assign to var (input, required)

### `default_printer`
**Nome:** Default printer
**Descricao:** Selects the default printer
**Parametros:**
- `html`: Select printer (html, optional)
- `printerWanted`: Variable with printer wanted (input, required)

### `print_file`
**Nome:** Print file
**Descricao:** Print a file
**Parametros:**
- `fileToPrint`: Select a file (file_select, required)
- `config`: Set custom printing (checkbox, optional)
- `printerWanted`: Printer wanted (Optional) (input, optional)
- `copies`: Number of wanted copies (Optional) (input, optional)
- `color`: Printer quality (Optional) (select, optional)
- `pages`: Range of pages to print (Optional) (select, optional)
- `from_page`: Starting page (Optional) (input, optional)
- `to_page`: Ending page (Optional) (input, optional)

### `folder_to_print`
**Nome:** Print files in folder
**Descricao:** Prints files from a folder
**Parametros:**
- `folderToPrint`: Select a Folder (folder_select, required)
- `config`: Set custom printing (checkbox, optional)
- `printerWanted`: Printer wanted (Optional) (input, optional)
- `copies`: Number of wanted copies (Optional) (input, optional)
- `color`: Printer quality (Optional) (select, optional)
- `pages`: Range of pages to print (Optional) (select, optional)
- `from_page`: Starting page (Optional) (input, optional)
- `to_page`: Ending page (Optional) (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
