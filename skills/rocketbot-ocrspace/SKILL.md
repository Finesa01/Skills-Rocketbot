---
name: rocketbot-ocrspace
description: Referência de comandos do módulo Rocketbot OCRSpace. Use quando o bot precisar extrair texto de imagens
  ou PDFs usando a API OCR.space, com suporte a múltiplos idiomas, engines e formatos de resultado. Inclui todos
  os parâmetros e estrutura JSON de cada comando.
---

# Módulo: OCRSpace

**Versão:** 1.0.1 | **Plataformas:** Windows, Mac, Linux, Docker

Extrai texto de imagens ou PDFs usando API OCR.space. Suporta múltiplos idiomas e engines de OCR.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OCRSpace\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### OCR Space converter arquivo

**Função:** `GetOCR`

**Descrição:** Extrai texto de um arquivo (imagem ou PDF) usando a API OCR.space.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo | `File` | file_select | Sim | Arquivo de imagem ou PDF |
| Key do OCR.Space | `key` | input | Sim | Chave de API do OCR.space |
| OCR Engine | `engine` | select | Não | `1` (Engine 1) ou `2` (Engine 2) |
| Idioma | `lang` | select | Não | `spa` (Espanhol), `eng` (Inglês), `por` (Português) |
| Resultado | `result` | input | Sim | Variável onde salvar o texto extraído |
| Apresentação de resultados | `res` | select | Não | `""` (Default), `LineText`, `WordText`, `ParsedText` |
| Aplicar Escala | `scale` | checkbox | Não | Marcar para aplicar escala à imagem |
| Detecção de tabelas | `table` | checkbox | Não | Marcar para interpretar tabelas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OCRSpace\",\"module\":\"GetOCR\",\"File\":\"C:/Users/User/nota.jpg\",\"key\":\"{ocr_api_key}\",\"engine\":\"1\",\"lang\":\"por\",\"result\":\"texto_extraido\",\"res\":\"ParsedText\",\"scale\":true,\"table\":false}",
  "module": "GetOCR",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.0.1
- **Autor:** David Cuello
- **Repositório:** https://github.com/rocketbot-cl/OCRSpace
- **Market:** https://market.rocketbot.com/module/OCRSpace


## 🧠 Aprendizados e Melhorias
> Seção atualizada continuamente pelo assistente conforme o módulo é usado em automações reais.

### Padrões Observados
_(vazio — preencher com o uso)_

### Erros Comuns e Soluções
_(vazio — preencher com o uso)_

### Melhores Práticas
_(vazio — preencher com o uso)_

### Histórico de Versões da Skill
_(vazio — preencher com o uso)_
