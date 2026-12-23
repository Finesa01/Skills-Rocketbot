---
name: rocketbot-aws-kms
description: Module to interact with AWS Key Management Service (KMS) for connecting, creating keys, encrypting
  and decrypting data. Use ao automatizar com o módulo AWS_KMS no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill — AWS_KMS

> **Versão:** 1.0.0  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/AWS_KMS  
> **Market:** https://market.rocketbot.com/module/AWS_KMS

## Descrição
Module to interact with AWS Key Management Service (KMS) for connecting, creating keys, encrypting and decrypting data.

## Comandos Disponíveis

### `connect`
**Nome:** Connection to Aws  
**Descrição:** Enter the data for the connection  
**Parâmetros:**
- `access_id`: Access Key Id [input] [required]
- `secret_key`: Secret Access Key [input] [required]
- `regionName`: Region [input] [required]
- `var_`: Assign result to a Variable [input] [optional]

### `createKey`
**Nome:** Generate Key ID  
**Descrição:** Use to encrypt and decrypt data  
**Parâmetros:**
- `description_`: Description [input] [optional]
- `var_`: Assign result to a Variable [input] [optional]

### `encrypt`
**Nome:** Encript  
**Descrição:** Encrypt plain text  
**Parâmetros:**
- `key_id`: Key ID [input] [required]
- `text`: Text to encrypt [textarea] [required]
- `var_`: Assign result to a Variable [input] [optional]

### `decrypt`
**Nome:** Decrypt  
**Descrição:** Decrypt encrypted text  
**Parâmetros:**
- `ciphertext_blob`: Text to decrypt [input] [required]
- `var_`: Assign result to a Variable [input] [optional]

### `list_key`
**Nome:** List Keys  
**Descrição:** List all KMS keys available in your account  
**Parâmetros:**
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
