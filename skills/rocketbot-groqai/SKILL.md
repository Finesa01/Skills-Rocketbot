---
name: rocketbot-groqai
description: Groq AI models Use ao automatizar com o módulo GroqAI no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - GroqAI

> **Versao:** 1.0.0
> **Autor:** Pedro Dresch
> **Repositorio:** https://github.com/rocketbot-cl/GroqAI
> **Market:** https://market.rocketbot.com/module/GroqAI

## Descricao
Groq AI models

## Comandos Disponiveis

### `connect`
**Nome:** Connect to Groq AI
**Descricao:** Establish connection to Groq AI
**Parametros:**
- `api_key`: API Key (input, required)
- `result_var`: Assign to variable (input, required)

### `get_models`
**Nome:** Get Models
**Descricao:** Retrieve available models from GroqAI
**Parametros:**
- `result_var`: Assign to variable (input, required)

### `generate_text`
**Nome:** Generate Text
**Descricao:** Generate text using GroqAI
**Parametros:**
- `prompt`: Prompt (textarea, required)
- `model`: Model (input, required)
- `temperature`: Temperature (input, optional)
- `max_tokens`: Maximum tokens (input, optional)
- `stop_sequence`: Stop sequence (input, optional)
- `result_var`: Assign to variable (input, required)

### `ocr_document`
**Nome:** OCR to Image
**Descricao:** Process an image with GroqAI OCR
**Parametros:**
- `model`: Model (input, required)
- `file_path`: File or URL (file_select, required)
- `message`: Message (textarea, optional)
- `temperature`: Temperature (input, optional)
- `result_var`: Assign to variable (input, required)

### `audio_transcribe`
**Nome:** Audio Transcription
**Descricao:** Transcribe audio files using GroqAI Speech-to-Text
**Parametros:**
- `model`: Model (input, required)
- `file_path`: File or URL (file_select, required)
- `language`: Language (input, optional)
- `temperature`: Temperature (input, optional)
- `result_var`: Assign to variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
