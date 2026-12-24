---
name: rocketbot-openai
description: 'OpenAI API integration: connect, chat queries, audio transcription and translation. Use ao automatizar
  com o módulo OpenAI no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - OpenAI

> **Versao:** 3.0.1
> **Autor:** David Cuello
> **Repositorio:** https://github.com/rocketbot-cl/OpenAI
> **Market:** https://market.rocketbot.com/module/OpenAI

## Descricao
OpenAI API integration: connect, chat queries, audio transcription and translation.

## Comandos Disponiveis

### `Connect`
**Nome:** Connect to OpenAI
**Descricao:** This command connects to OpenAI with the specified secret API key.
**Parametros:**
- `api_key`: Secret API key (input, optional)
- `result_var`: Variable where the result of the connection will be stored (input, optional)

### `whisper`
**Nome:** Transcribe audio
**Descricao:** This command transcribes an audio to text.
**Parametros:**
- `audio_file`: Audio file (file_select, optional)
- `result_var`: Variable where the result will be stored (input, optional)

### `translate`
**Nome:** Translate audio
**Descricao:** This command translates an audio to text in English.
**Parametros:**
- `audio_file`: Audio file (file_select, optional)
- `result_var`: Variable where the result will be stored (input, optional)

### `chat`
**Nome:** Make a query in chat
**Descricao:** This command allows you to make a chat query to OpenAI.
**Parametros:**
- `messages`: Messages (textarea, optional)
- `image_path`: Image file to send to chat (optional) (file_select, optional)
- `model`: Model (input, optional)
- `temperature`: Temperature (input, optional)
- `n`: Number of responses (input, optional)
- `max_tokens`: Length of the response (input, optional)
- `stop_sequence`: Stop sequence (input, optional)
- `result_var`: Variable where to save the result of OpenAI (input, optional)
- `only_text`: Get only text from the response (checkbox, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
