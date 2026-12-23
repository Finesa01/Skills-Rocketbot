---
name: rocketbot-emailgpt
description: Module to connect to EmailGPT service and retrieve email processing tasks and their results. Use ao
  automatizar com o módulo EmailGPT no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill — EmailGPT

> **Versão:** 1.2.0  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/EmailGPT  
> **Market:** https://market.rocketbot.com/module/EmailGPT

## Descrição
Module to connect to EmailGPT service and retrieve email processing tasks and their results.

## Comandos Disponíveis

### `connect`
**Nome:** Connect to EmailGPT  
**Descrição:** This command allows you to connect to EmailGPT by indicating the server and the API key  
**Parâmetros:**
- `url`: EmailGPT URL [input] [required]
- `api_key`: EmailGPT API key [input] [required]
- `result`: Assign result to variable [input] [optional]

### `get_tasks_list`
**Nome:** Get tasks list  
**Descrição:** Returns the list of active or paused tasks from your EmailGPT account  
**Parâmetros:**
- `result`: Assign result to variable [input] [optional]

### `get_task_results`
**Nome:** Get task results  
**Descrição:** Returns the results of a task by its ID  
**Parâmetros:**
- `task_id`: Task ID [input] [required]
- `result`: Assign result to variable [input] [optional]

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
