---
name: rocketbot-bigquery
description: 'Module to interact with Google Cloud BigQuery: configure credentials, run SQL queries and load data
  from CSV files. Use ao automatizar com o módulo BigQuery no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — BigQuery

> **Versão:** 1.0.0  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/BigQuery  
> **Market:** https://market.rocketbot.com/module/BigQuery

## Descrição
Module to interact with Google Cloud BigQuery: configure credentials, run SQL queries and load data from CSV files.

## Comandos Disponíveis

### `setCredentials`
**Nome:** Setup Google Cloud BigQuery credentials  
**Descrição:** Configure Cloud BigQuery credentials  
**Parâmetros:**
- `credentials_path`: Credentials file path [file_select] [required]

### `readDataFromQuery`
**Nome:** Read data from BigQuery  
**Descrição:** Run an SQL query and get results  
**Parâmetros:**
- `query_string`: Query String [input] [required]
- `project_id`: Project ID [input] [required]
- `var_`: Assign result to a Variable [input] [optional]

### `loadDataFromCSVFile`
**Nome:** Load data  
**Descrição:** Load data from CSV file  
**Parâmetros:**
- `dataset_id`: Dataset ID [input] [required]
- `table_id`: Table ID [input] [required]
- `file_path`: File path CSV [file_select] [required]
- `has_header`: Has Headers [checkbox] [optional]
- `write_disposition`: Write disposition [select] [optional]
- `schema_json`: Schema JSON [file_select] [optional]
- `project_id`: Project ID [input] [required]
- `var_`: Assign result to a Variable [input] [optional]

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
