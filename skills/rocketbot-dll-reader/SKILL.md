---
name: rocketbot-dll-reader
description: Read and call functions from DLL files. Use ao automatizar com o módulo dll_reader no Rocketbot Studio
  via MCP.
metadata:
  origem: consolidada
---

# Skill - dll_reader

> **Versao:** 2.0.3
> **Autor:** Juan Siro
> **Repositorio:** https://github.com/rocketbot-cl/dll_reader
> **Market:** https://market.rocketbot.com/module/dll_reader

## Descricao
Read and call functions from DLL files.

## Comandos Disponiveis

### `get_functions`
**Nome:** Get functions from dll file
**Descricao:** Get the available functions of a dll file.
**Parametros:**
- `dll_path`: Path to dll file (file_select, required)
- `result`: Assign result to variable (input, optional)

### `execute_function`
**Nome:** Execute function
**Descricao:** Execute a function from a dll file.
**Parametros:**
- `dll_path`: Path to dll file (file_select, required)
- `function`: Function (input, required)
- `parameters`: Parameters (input, optional)
- `restype`: Result type (select, required)
- `result`: Assign result to variable (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
