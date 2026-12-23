---
name: rocketbot-pdf2img
description: 'PDF to image conversion: convert PDF pages to JPG, add images to PDF, crop image from PDF coordinates.
  Use ao automatizar com o módulo Pdf2Img no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - Pdf2Img

> **Versao:** 1.4.3
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/Pdf2Img
> **Market:** https://market.rocketbot.com/module/Pdf2Img

## Descricao
PDF to image conversion: convert PDF pages to JPG, add images to PDF, crop image from PDF coordinates.

## Comandos Disponiveis

### `toJpg`
**Nome:** Convert to JPG
**Descricao:** Convert each sheet of a pdf file to jpg format
**Parametros:**
- `pdf`: Input PDF (file_select, required)
- `jpg`: Path and name of the jpg file to save (file_new, required)
- `width`: Image width (input, optional)
- `dpi`: DPI (input, optional)
- `result`: Result variable (input, optional)

### `addImage`
**Nome:** Add image to PDF
**Descricao:** Adds an image to a PDF on the page and coordinates entered.
**Parametros:**
- `pdf`: Input PDF (file_select, required)
- `jpg`: JPG file (file_select, required)
- `page`: Page (input, required)
- `coordinates`: Coordinates (input, required)
- `pdf_new`: Output PDF (file_new, required)
- `result`: Result variable (input, optional)

### `cropImage`
**Nome:** Crop image from PDF
**Descricao:** Create an image from the assigned coordinates.
**Parametros:**
- `pdf`: Input PDF (file_select, required)
- `jpg`: jpg image (file_new, required)
- `page`: Page (input, required)
- `coordinates`: Start Coordinates (input, required)
- `size`: End Coordinates (input, required)
- `dpi`: DPI (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
