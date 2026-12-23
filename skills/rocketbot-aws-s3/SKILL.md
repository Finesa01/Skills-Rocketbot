---
name: rocketbot-aws-s3
description: 'Module to interact with Amazon S3 cloud storage: connect, list buckets and objects, upload and download
  files. Use ao automatizar com o módulo AWS_S3 no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — AWS_S3

> **Versão:** 1.3.2  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/AWS_S3  
> **Market:** https://market.rocketbot.com/module/AWS_S3

## Descrição
Module to interact with Amazon S3 cloud storage: connect, list buckets and objects, upload and download files.

## Comandos Disponíveis

### `connect`
**Nome:** Connection to Aws  
**Descrição:** This command allows you to connect to Aws  
**Parâmetros:**
- `acces_id`: Access Key Id [input] [required]
- `secret_key`: Secret Access Key [input] [required]
- `var_`: Assign result to a Variable [input] [optional]

### `getListBuckets`
**Nome:** Get list of Buckets  
**Descrição:** This command allows you to get a list of buckets in your AWS account  
**Parâmetros:**
- `var_`: Assign result to a Variable [input] [optional]

### `getListObjectsInBucket`
**Nome:** Get list of objects in a bucket  
**Descrição:** This command allows you to get a list of objects in a bucket from your AWS account  
**Parâmetros:**
- `bucketName`: Bucket name [input] [required]
- `var_`: Assign result to a Variable [input] [optional]

### `uploadFileInBucket`
**Nome:** Upload File  
**Descrição:** This command allows you to upload a file to a bucket  
**Parâmetros:**
- `fileName`: File [file_select] [required]
- `newFileName`: Name with which the file will be uploaded [input] [optional]
- `bucketName`: Bucket name [input] [required]
- `var_`: Assign result to a Variable [input] [optional]

### `downloadFileFromBucket`
**Nome:** Download File  
**Descrição:** This command allows you to download a file from a Bucket to a local folder  
**Parâmetros:**
- `objectName`: Object Name [input] [required]
- `bucketName`: Bucket Name [input] [required]
- `filePath`: File Path [folder_select] [required]
- `var_`: Assign result to a Variable [input] [optional]

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.

### Padrões Observados
_(vazio — será preenchido com o uso)_

### Erros Comuns e Soluções
_(vazio — será preenchido com o uso)_

### Melhores Práticas
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
_(vazio — será preenchido com o uso)_
