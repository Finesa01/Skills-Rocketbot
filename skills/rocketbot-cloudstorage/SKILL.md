---
name: rocketbot-cloudstorage
description: 'Module to interact with Google Cloud Storage: configure credentials and upload files to buckets. Use
  ao automatizar com o módulo CloudStorage no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — CloudStorage

> **Versão:** 1.1.3  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/CloudStorage  
> **Market:** https://market.rocketbot.com/module/CloudStorage

## Descrição
Module to interact with Google Cloud Storage: configure credentials and upload files to buckets.

## Comandos Disponíveis

### `setCredentials`
**Nome:** Setup Google Cloud Storage credentials  
**Descrição:** Configure Cloud Storage credentials  
**Parâmetros:**
- `credentials_path`: Credentials file path [file_select] [required]

### `uploadFile`
**Nome:** Upload file  
**Descrição:** Upload a file to Google Cloud Storage  
**Parâmetros:**
- `file_path`: File path [file_select] [required]
- `bucket_name`: Bucket name [input] [required]
- `destination_blob_name`: Blob name [input] [required]
- `file_name`: File name [input] [optional]
- `timeout`: Timeout [input] [optional]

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
