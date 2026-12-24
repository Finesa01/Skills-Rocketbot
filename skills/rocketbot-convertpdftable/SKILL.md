---
name: rocketbot-convertpdftable
description: Module to extract tables from PDF files and convert them to CSV, TSV or JSON formats. Use ao automatizar
  com o módulo ConvertPDFTable no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill — ConvertPDFTable

> **Versão:** 0.3  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/ConvertPDFTable  
> **Market:** https://market.rocketbot.com/module/ConvertPDFTable

## Descrição
Module to extract tables from PDF files and convert them to CSV, TSV or JSON formats.

## Comandos Disponíveis

### `pdftocsv`
**Nome:** Pdf to CSV table  
**Descrição:** Convert a table from pdf to csv  
**Parâmetros:**
- `pdf`: PDF input file [file_select] [required]
- `path`: Path and name of the csv file [file_new] [required]
- `page`: Pages (e.g. 1,2,3) [input] [optional]

### `pdftotsv`
**Nome:** Pdf to TSV table  
**Descrição:** Convert a table from pdf to tsv  
**Parâmetros:**
- `pdf`: PDF input file [file_select] [required]
- `path`: Path and name of the TSV file [file_new] [required]
- `page`: Pages (e.g. 1,2,3) [input] [optional]

### `pdftojson`
**Nome:** Pdf to Json table  
**Descrição:** Convert a table from pdf to Json  
**Parâmetros:**
- `pdf`: PDF input file [file_select] [required]
- `path`: Path and name of the JSON file [file_new] [required]
- `page`: Pages (e.g. 1,2,3) [input] [optional]
- `_var`: Variable [input] [optional]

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
