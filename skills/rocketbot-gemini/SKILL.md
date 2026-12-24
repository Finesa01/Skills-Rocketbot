---
name: rocketbot-gemini
description: Google Gemini AI API Use ao automatizar com o módulo Gemini no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Gemini

> **Versao:** 1.1.4
> **Autor:** Nicolas Garcia
> **Repositorio:** https://github.com/rocketbot-cl/Gemini
> **Market:** https://market.rocketbot.com/module/Gemini

## Descricao
Google Gemini AI API

## Comandos Disponiveis

### `connect`
**Nome:** Connect to Gemini
**Descricao:** Connect to the Google Gemini API
**Parametros:**
- `api_key`: API Key (input, required)
- `model_name`: Model (input, required)
- `result`: Assign result to variable (input, required)

### `generate_content`
**Nome:** Generate Content
**Descricao:** Generate content by providing a prompt of the information you want
**Parametros:**
- `prompt`: Prompt (textarea, required)
- `schema`: Response schema (textarea, optional)
- `is_list`: Return list of items (checkbox, optional)
- `timeout`: Timeout (seconds) (input, optional)
- `result`: Assign result to variable (input, required)

### `generate_content_from_image`
**Nome:** Read Image
**Descricao:** Generate content by providing a prompt with a file route you want
**Parametros:**
- `prompt`: Prompt (textarea, required)
- `image`: Image (file_select, required)
- `schema`: Response schema (textarea, optional)
- `is_list`: Return list of items (checkbox, optional)
- `timeout`: Timeout (seconds) (input, optional)
- `result`: Assign result to variable (input, required)

### `generate_content_from_txt`
**Nome:** Generate Content From txt
**Descricao:** Generate content by providing a .txt file of the information you want
**Parametros:**
- `prompt`: Prompt (textarea, required)
- `file`: File (file_select, required)
- `schema`: Response schema (textarea, optional)
- `is_list`: Return list of items (checkbox, optional)
- `timeout`: Timeout (seconds) (input, optional)
- `result`: Assign result to variable (input, required)

### `generate_content_from_pdf`
**Nome:** Generate Content From pdf
**Descricao:** Generate content by providing a .pdf file of the information you want
**Parametros:**
- `prompt`: Prompt (textarea, required)
- `file`: File (file_select, required)
- `schema`: Response schema (textarea, optional)
- `is_list`: Return list of items (checkbox, optional)
- `timeout`: Timeout (seconds) (input, optional)
- `result`: Assign result to variable (input, required)

### `generate_content_from_audio`
**Nome:** Generate Content From Audio
**Descricao:** Generate content by providing an audio file of the information you want
**Parametros:**
- `prompt`: Prompt (textarea, required)
- `file`: File (file_select, required)
- `schema`: Response schema (textarea, optional)
- `is_list`: Return list of items (checkbox, optional)
- `timeout`: Timeout (seconds) (input, optional)
- `result`: Assign result to variable (input, required)

### `generate_content_from_video`
**Nome:** Generate Content From Video
**Descricao:** Generate content by providing a video file of your desired information
**Parametros:**
- `prompt`: Prompt (textarea, required)
- `file`: File (file_select, required)
- `schema`: Response schema (textarea, optional)
- `is_list`: Return list of items (checkbox, optional)
- `timeout`: Timeout (seconds) (input, optional)
- `result`: Assign result to variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
