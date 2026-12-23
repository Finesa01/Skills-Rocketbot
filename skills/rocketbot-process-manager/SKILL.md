---
name: rocketbot-process-manager
description: 'BPMS process management: open/close sessions, start/abort processes, assume/finish tasks, get/set
  attributes. Use ao automatizar com o módulo Process_Manager no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - Process_Manager

> **Versao:** 1.1.0
> **Autor:** Rocketbot
> **Repositorio:** https://github.com/rocketbot-cl/Process_Manager
> **Market:** https://market.rocketbot.com/module/Process_Manager

## Descricao
BPMS process management: open/close sessions, start/abort processes, assume/finish tasks, get/set attributes.

## Comandos Disponiveis

### `open_session`
**Nome:** Open Session
**Descricao:** Open a new session
**Parametros:**
- `url`: Server URL (input, required)
- `contract`: Contract (input, required)
- `service`: Service (input, required)
- `application`: Application (input, required)
- `secret`: Secret (input, required)
- `task`: Task (input, required)
- `user`: User (input, required)
- `result`: Assign result to variable (input, optional)

### `abort_instance`
**Nome:** Abort instance
**Descricao:** Abort the instance of a process
**Parametros:**
- `serial`: Serial (input, required)
- `reason`: Reason (input, required)

### `start_process`
**Nome:** Start Process
**Descricao:** Starts a Process
**Parametros:**
- `mnemonic`: Mnemonic (input, required)
- `name`: Name (input, required)
- `result`: Assign result to variable (input, optional)

### `start_process_attribute`
**Nome:** Start Process with attributes
**Descricao:** Starts a Process with attributes sent by parameter
**Parametros:**
- `mnemonic`: Mnemonic (input, required)
- `name`: Name (input, required)
- `attribute`: Name and value of the attribute (input, required)
- `result`: Assign result to variable (input, optional)

### `assume_task`
**Nome:** Assume task
**Descricao:** Take responsibility for a task.
**Parametros:**
- `task`: Task (input, required)
- `user`: User (input, required)

### `finish_task`
**Nome:** Finish task
**Descricao:** Finish a task
**Parametros:**
- `task`: Task (input, required)
- `result`: Assign result to variable (input, optional)

### `get_attribute`
**Nome:** Get attribute
**Descricao:** Returns the value (or values) of the attribute of a process
**Parametros:**
- `process`: Process (input, required)
- `name`: Name (input, required)
- `result`: Assign result to variable (input, optional)

### `set_attribute`
**Nome:** Set attribute
**Descricao:** Change the attribute value of a process
**Parametros:**
- `process`: Process (input, required)
- `name`: Name (input, required)
- `value`: Value (input, required)

### `close_session`
**Nome:** Close Session
**Descricao:** Close the current session
**Parametros:** (none)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
