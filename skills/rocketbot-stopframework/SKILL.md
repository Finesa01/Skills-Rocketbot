---
name: rocketbot-stopframework
description: Rocketbot stop framework - login to NOC and check if a process should stop. Use ao automatizar com
  o módulo StopFramework no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - StopFramework

> **Versao:** 1.0.2
> **Autor:** Nicolas Garcia
> **Repositorio:** https://github.com/rocketbot-cl/StopFramework
> **Market:** https://market.rocketbot.com/module/StopFramework

## Descricao
Rocketbot stop framework - login to NOC and check if a process should stop.

## Comandos Disponiveis

### `Login`
**Nome:** Login NOC
**Descricao:** Login to NOC using one of the options, API Key, noc.ini file, or credentials.
**Parametros:**
- `server_url`: URL Server (input, required)
- `html`: Select a method to connect to the Orchestrator (html, required)
- `var_`: Assign result to a Variable (input, optional)

### `ShouldStop`
**Nome:** Should Stop?
**Descricao:** Check if the framework should stop
**Parametros:**
- `process_id`: ID of the process to check (input, required)
- `process_instance`: Process instance (input, required)
- `var_`: Assign result to a Variable (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
