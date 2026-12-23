---
name: rocketbot-encriptador
description: 'Module for symmetric encryption using key files: create keys, encrypt/decrypt variables and encrypt/decrypt
  files. Use ao automatizar com o módulo Encriptador no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — Encriptador

> **Versão:** 0.2.2  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/Encriptador  
> **Market:** https://market.rocketbot.com/module/Encriptador

## Descrição
Module for symmetric encryption using key files: create keys, encrypt/decrypt variables and encrypt/decrypt files.

## Comandos Disponíveis

### `nuevoKey`
**Nome:** Create Key  
**Descrição:** Create the new key file  
**Parâmetros:**
- `content`: Key file path [folder_select] [required]
- `idnombrekey`: Name file path [input] [required]

### `encriptarVar`
**Nome:** Encrypt variable  
**Descrição:** Encrypt variable content  
**Parâmetros:**
- `content`: Key file path [file_select] [required]
- `idVar`: Variable to encrypt [input] [required]
- `idVarEncript`: Assign result to a variable [input] [optional]

### `decriptarVar`
**Nome:** Decrypt variable  
**Descrição:** Decrypt variable content  
**Parâmetros:**
- `content`: Key file path [file_select] [required]
- `idVar`: Variable to decrypt [input] [required]
- `idVarDecript`: Assign result to a variable [input] [optional]

### `encriptarArchivo`
**Nome:** Encrypt file  
**Descrição:** Encrypt file content  
**Parâmetros:**
- `content`: Key file path [file_select] [required]
- `file`: File to encrypt path [file_select] [required]
- `fileEnc`: Encrypted file path [folder_select] [required]
- `filename`: Name file path [input] [required]
- `res`: Assign result to a variable [input] [optional]

### `desencriptarArchivo`
**Nome:** Decrypt file  
**Descrição:** Decrypt file content  
**Parâmetros:**
- `content`: Key file path [file_select] [required]
- `fileEnc`: Encrypted file path [file_select] [required]
- `file`: Decrypted file path [folder_select] [required]
- `filename`: Name file path [input] [required]
- `res`: Assign result to a variable [input] [optional]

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
