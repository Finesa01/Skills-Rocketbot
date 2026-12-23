---
name: rocketbot-ocr-azure
description: 'Azure Cognitive Services OCR: extract text from images and documents. Use ao automatizar com o módulo
  OCR-Azure no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - OCR-Azure

> **Versao:** 0.2.0
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/OCR-Azure
> **Market:** https://market.rocketbot.com/module/OCR-Azure

## Descricao
Azure Cognitive Services OCR: extract text from images and documents.

## Comandos Disponiveis

### `GetOCR`
**Nome:** OCR azure convert file
**Descricao:** Extract text from file.
**Parametros:**
- `image_path`: Image: (file_select, optional)
- `api_key`: Input your key (input, optional)
- `region`: Select Region (select, optional)
- `result`: Result (input, optional)

### `GetReadOCR`
**Nome:** Computer Vision READ
**Descricao:** Extracts text from an image in a more modern and accurate way than classic OCR.
**Parametros:**
- `image_path`: Image: (file_select, optional)
- `api_key`: Input your key (input, optional)
- `region`: Select Region (select, optional)
- `language`: Language (input, optional)
- `timeout`: Timeout (input, optional)
- `poll_interval`: Poll interval (input, optional)
- `result`: Result (input, optional)

### `AnalyzeDocument`
**Nome:** Document Intelligence
**Descricao:** Analyzes complete documents.
**Parametros:**
- `source`: Document: (file_select, optional)
- `api_key`: Input your key (input, optional)
- `region`: Select Region (select, optional)
- `model_id`: Model (input, optional)
- `api_version`: API Version (input, optional)
- `pages`: Pages (input, optional)
- `locale`: Locale (input, optional)
- `timeout`: Timeout (input, optional)
- `poll_interval`: Poll interval (input, optional)
- `result`: Result (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
