---
name: rocketbot-claudeai
description: 'Module to connect and interact with Anthropic Claude AI API: connect, list models and generate text.
  Use ao automatizar com o módulo ClaudeAI no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — ClaudeAI

> **Versão:** 1.0.0  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/ClaudeAI  
> **Market:** https://market.rocketbot.com/module/ClaudeAI

## Descrição
Module to connect and interact with Anthropic Claude AI API: connect, list models and generate text.

## Comandos Disponíveis

### `connect`
**Nome:** Connect to ClaudeAI  
**Descrição:** Establish connection to ClaudeAI  
**Parâmetros:**
- `api_key`: API Key [input] [required]
- `result_var`: Assign to variable [input] [optional]

### `get_models`
**Nome:** Get Models  
**Descrição:** Retrieve available models from ClaudeAI  
**Parâmetros:**
- `result_var`: Assign to variable [input] [optional]

### `generate_text`
**Nome:** Generate Text  
**Descrição:** Generate text using ClaudeAI  
**Parâmetros:**
- `prompt`: Prompt [textarea] [required]
- `model`: Model [input] [required]
- `temperature`: Temperature (optional) [input] [optional]
- `max_tokens`: Maximum tokens (optional) [input] [optional]
- `stop_sequence`: Stop sequence (optional) [input] [optional]
- `result_var`: Assign to variable [input] [optional]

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
