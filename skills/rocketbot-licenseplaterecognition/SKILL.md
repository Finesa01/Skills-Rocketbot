---
name: rocketbot-licenseplaterecognition
description: License plate recognition using CarCheck and Plate Recognizer APIs. Use ao automatizar com o módulo
  LicensePlateRecognition no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - LicensePlateRecognition

> **Versao:** 1.1.0
> **Autor:** Caleb Cipra
> **Repositorio:** https://github.com/rocketbot-cl/LicensePlateRecognition
> **Market:** https://market.rocketbot.com/module/LicensePlateRecognition

## Descricao
License plate recognition using CarCheck and Plate Recognizer APIs.

## Comandos Disponiveis

### `connectToCarCheck`
**Nome:** Connect to CarCheck
**Descricao:** Connects to CarCheck to be able to interact with API.
**Parametros:**
- `secretKey`: secretKey: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `recognizeLicensePlate`
**Nome:** CarCheck | Upload image to analyze
**Descricao:** Upload an image of a license plate to analyze and get the data from CarCheck
**Parametros:**
- `country`: Country: (input, optional)
- `pathToLicense`: Path to license plate image: (file_select, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `sendLicensePlate`
**Nome:** Plate Recognizer | Upload image to analyze
**Descricao:** Upload an image to analyze in Plate Recognizer
**Parametros:**
- `apiToken`: Token: (input, optional)
- `nameToUpload`: Name to upload with: (input, optional)
- `pathToFile`: Select a file: (file_select, optional)
- `whereToStore`: Assign result to variable: (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
