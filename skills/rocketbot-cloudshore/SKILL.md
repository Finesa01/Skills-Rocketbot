---
name: rocketbot-cloudshore
description: Module to configure and execute CloudShore services (Matt, Bill, Fiorella) for SAP integration and
  Excel file generation. Use ao automatizar com o módulo CloudShore no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill — CloudShore

> **Versão:** 1.0.0  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/CloudShore  
> **Market:** https://market.rocketbot.com/module/CloudShore

## Descrição
Module to configure and execute CloudShore services (Matt, Bill, Fiorella) for SAP integration and Excel file generation.

## Comandos Disponíveis

### `config`
**Nome:** Setup  
**Descrição:** Configure the service to be used  
**Parâmetros:**
- `url`: URL [input] [required]
- `service`: Select the service (Matt/Bill/Fiorella) [select] [required]
- `session`: Identifier (optional) [input] [optional]
- `result`: Assign result to the variable [input] [optional]

### `execute_service`
**Nome:** Execute service  
**Descrição:** Consume service selected in the previous command  
**Parâmetros:**
- `variable`: Variable name where the result will be saved [input] [optional]
- `username`: SAP Username [input] [optional]
- `password`: SAP Password [input] [optional]
- `excelFileOutput`: Excel file output [checkbox] [optional]
- `excelFile`: Select excel file [file_select] [optional]
- `settingFile`: Select setting file [file_select] [optional]
- `folder`: Folder where the files will be saved [folder_select] [optional]

## Aprendizados e Melhorias
> Esta secao e atualizada automaticamente pelo assistente a cada execucao.

### Padroes Observados
_(vazio)_

### Erros Comuns e Solucoes
_(vazio)_

### Melhores Praticas
_(vazio)_

### Historico de Versoes da Skill
_(vazio)_
