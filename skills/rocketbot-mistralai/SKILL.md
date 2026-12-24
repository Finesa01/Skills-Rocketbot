---
name: rocketbot-mistralai
description: Interact with Mistral AI models Use ao automatizar com o módulo mistralai no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - mistralai

> **Versao:** 1.0.0
> **Autor:** Pedro Dresch
> **Repositorio:** https://github.com/rocketbot-cl/mistralai
> **Market:** https://market.rocketbot.com/module/mistralai

## Descricao
Interact with Mistral AI models

## Comandos Disponiveis

### `connect`
**Nome:** Connect to Mistral
**Descricao:** Establish connection to Mistral AI
**Parametros:**
- `api_key`: API Key: (input, required)
- `result_var`: Assign to variable: (input, optional)

### `get_models`
**Nome:** Get Models
**Descricao:** Retrieve available models from Mistral AI
**Parametros:**
- `result_var`: Assign to variable: (input, optional)

### `generate_text`
**Nome:** Generate Text
**Descricao:** Generate text using Mistral AI
**Parametros:**
- `prompt`: Prompt: (textarea, required)
- `model`: Model: (input, required)
- `result_var`: Assign to variable: (input, optional)
- `temperature`: Temperature (optional): (input, optional)
- `max_tokens`: Maximum tokens (optional): (input, optional)
- `stop_sequence`: Stop sequence (optional): (input, optional)

### `ocr_document`
**Nome:** OCR to Image/PDF
**Descricao:** Process an image or PDF with Mistral AI OCR
**Parametros:**
- `model`: Model: (input, required)
- `file_path`: File or URL: (file_select, required)
- `result_var`: Assign to variable: (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
