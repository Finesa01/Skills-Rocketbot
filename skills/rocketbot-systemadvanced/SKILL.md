---
name: rocketbot-systemadvanced
description: Extended system commands - export variables, set multiple variables, backup, clean vars by category,
  random, foreground app, timer, arguments and initialize variables. Use ao automatizar com o módulo SystemAdvanced
  no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - SystemAdvanced

> **Versao:** 2.9
> **Autor:** Jose Gonzalez
> **Repositorio:** https://github.com/rocketbot-cl/SystemAdvanced
> **Market:** https://market.rocketbot.com/module/SystemAdvanced

## Descricao
Extended system commands - export variables, set multiple variables, backup, clean vars by category, random, foreground app, timer, arguments and initialize variables.

## Comandos Disponiveis

### `export`
**Nome:** Export variables to a file
**Descricao:** Export all Rocketbot variables to a files
**Parametros:**
- `path`: File path (file_new, required)

### `setVariable`
**Nome:** Set Multiple Variable
**Descricao:** Set multiple variables from an iterable object
**Parametros:**
- `data`: Data (input, required)
- `vars`: Set variables (input, required)

### `backup`
**Nome:** Run Backup
**Descricao:** Make a new backup
**Parametros:**
_(nenhum parametro)_

### `cleanVars`
**Nome:** Clean var(s)
**Descricao:** Enter the variables to be cleaned separated by a comma
**Parametros:**
- `vars`: Variables (input, required)

### `cleanVarsByCategory`
**Nome:** Clean var(s) by category
**Descricao:** Enter the category of variables to clean
**Parametros:**
- `categoria`: Category (input, required)

### `random_`
**Nome:** Random
**Descricao:** Use random library
**Parametros:**
- `option`: Select method (select, required)
- `value`: Value (input, required)
- `var`: Variable (input, required)

### `App_Foreground`
**Nome:** Foreground App
**Descricao:** App to the foreground
**Parametros:**
- `app_name`: Application name (input, required)

### `GetHandle`
**Nome:** Get Handle from Open windows
**Descricao:** return and array with name and handle tuple from Open Window
**Parametros:**
- `var`: Variable (input, required)

### `timer`
**Nome:** Timer
**Descricao:** Get time number
**Parametros:**
- `var`: Variable (input, required)

### `getArguments`
**Nome:** Get Arguments
**Descricao:** Gets the arguments that were passed when Rocketbot started.
**Parametros:**
- `argumentsNeeded`: Required arguments (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `initializeVariables`
**Nome:** Initialize variable(s) to 0
**Descricao:** Enter the variables to be initialized to 0, separated by commas.
**Parametros:**
- `vars`: Variables (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
