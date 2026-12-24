---
name: rocketbot-controlini
description: 'Module to create, read and manipulate INI configuration files: create, read, get, edit and add data
  entries. Use ao automatizar com o módulo ControlIni no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — ControlIni

> **Versão:** 1.3.7  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/ControlIni  
> **Market:** https://market.rocketbot.com/module/ControlIni

## Descrição
Module to create, read and manipulate INI configuration files: create, read, get, edit and add data entries.

## Comandos Disponíveis

### `nuevoIni`
**Nome:** New Ini  
**Descrição:** This commands creates a new ini file in the specified path  
**Parâmetros:**
- `content`: Path where the file will be located [folder_select] [required]
- `idnombreini`: Name Ini file [input] [required]

### `leerIni`
**Nome:** Read Ini  
**Descrição:** This command opens and reads the ini file from the specified path  
**Parâmetros:**
- `content`: Path of the ini file [file_select] [required]
- `variable`: Variable [input] [optional]

### `obtenerDato`
**Nome:** Get Data  
**Descrição:** This command gets the data from the section and store it in a Rocketbot variable  
**Parâmetros:**
- `idseccion`: Section [input] [required]
- `iddato`: Data [input] [required]
- `idvar`: Variable [input] [optional]

### `obtenerTodosDatos`
**Nome:** Get All Data  
**Descrição:** This command gets all data from the selected section and stores it in a Rocketbot variable in dictionary format  
**Parâmetros:**
- `idseccion`: Section [input] [required]
- `idvar`: Variable [input] [optional]

### `modificaDato`
**Nome:** Edit Data  
**Descrição:** This command allows you to modify the data of the open ini  
**Parâmetros:**
- `idseccion`: Section [input] [required]
- `iddato`: Data [input] [required]
- `idcontent`: Content [input] [required]

### `anadirDato`
**Nome:** Add Data  
**Descrição:** This command adds a data in a section indicated  
**Parâmetros:**
- `idseccion`: Section [input] [required]
- `iddato`: Data [input] [required]
- `idcontent`: Content [input] [required]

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
