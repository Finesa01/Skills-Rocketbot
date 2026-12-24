---
name: rocketbot-ikdata
description: Ik Data AI Use ao automatizar com o módulo IkData no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - IkData

> **Versao:** 1.2.1
> **Autor:** Caleb Cipra
> **Repositorio:** https://github.com/rocketbot-cl/IkData
> **Market:** https://market.rocketbot.com/module/IkData

## Descricao
Ik Data AI

## Comandos Disponiveis

### `connectToIkData`
**Nome:** Connect to IkData
**Descricao:** Connects to IkData for interactions
**Parametros:**
- `username`: Username (input, required)
- `password`: Password (input, required)
- `server`: Server (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `sendFileToAnalyze`
**Nome:** Upload image to analyze
**Descricao:** Upload an image to analyze
**Parametros:**
- `fileToUpload`: Select a file (file_select, required)
- `projectId`: ProjectId (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `getBatchInstances`
**Nome:** Get Batch Instances
**Descricao:** Obtains batch instances and data.
**Parametros:**
- `whereToStore`: Assign result to variable (input, required)

### `getBatchInfo`
**Nome:** Get Batch Info
**Descricao:** Obtains info about a batch.
**Parametros:**
- `idIknoPlus`: idIknoPlus (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `getBatchJson`
**Nome:** Get Batch JSON
**Descricao:** Obtains info about a batch.
**Parametros:**
- `idIknoPlus`: idIknoPlus (input, required)
- `whereToStore`: Assign result to variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
