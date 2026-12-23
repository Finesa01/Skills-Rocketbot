---
name: rocketbot-qrreadcreate
description: 'QR code read/create: read QR from PNG, create QR code, read barcodes. Use ao automatizar com o módulo
  QRReadCreate no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - QRReadCreate

> **Versao:** 2.1.1
> **Autor:** David Cuello
> **Repositorio:** https://github.com/rocketbot-cl/QRReadCreate
> **Market:** https://market.rocketbot.com/module/QRReadCreate

## Descricao
QR code read/create: read QR from PNG, create QR code, read barcodes.

## Comandos Disponiveis

### `QRRead`
**Nome:** ReadQR
**Descricao:** Read a QR code from a PNG file
**Parametros:**
- `path`: Path of QR in PNG (file_select, required)
- `result`: Assign result to variable (input, required)

### `QRCreate`
**Nome:** CreateQR
**Descricao:** Create a QR code and save it to a PNG file
**Parametros:**
- `path`: Path where the image will be stored (file_new, required)
- `text`: Write the QR text (input, required)

### `readBarcode`
**Nome:** Barcode reader
**Descricao:** Read a barcode from a PNG or JPG file
**Parametros:**
- `path`: PNG file path (file_select, required)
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
