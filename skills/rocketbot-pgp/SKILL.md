---
name: rocketbot-pgp
description: 'PGP encryption: create public/private key pairs, encrypt and decrypt files using GPG. Use ao automatizar
  com o módulo PGP no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - PGP

> **Versao:** 1.1.2
> **Autor:** Nicolas Liendro
> **Repositorio:** https://github.com/rocketbot-cl/PGP
> **Market:** https://market.rocketbot.com/module/PGP

## Descricao
PGP encryption: create public/private key pairs, encrypt and decrypt files using GPG.

## Comandos Disponiveis

### `create_key`
**Nome:** Create Keys
**Descricao:** Create Public and Private Key
**Parametros:**
- `recipients`: Recipient (input, required)
- `passphrase`: Passphrase (input, required)
- `path_bin`: Path to GPG binary (OPTIONAL) (file_select, optional)
- `path_folder`: Keys folder path (folder_select, required)

### `encrypt`
**Nome:** Encrypt file
**Descricao:** Encrypt file using public key
**Parametros:**
- `path_bin`: Path to GPG binary (OPTIONAL) (file_select, optional)
- `path_file`: Path to file (file_select, required)
- `recipients`: Recipient (input, required)
- `path_file_public_key`: Path to public Key (file_select, required)
- `path_folder_encrypt`: Encrypted file folder path (folder_select, required)
- `res`: Variable (input, optional)

### `decrypt`
**Nome:** Decrypt file
**Descricao:** Decrypt file using private key
**Parametros:**
- `path_bin`: Path to GPG binary (OPTIONAL) (file_select, optional)
- `passphrase`: Passphrase (input, required)
- `path_file_encrypt`: Path to encrypt file (file_select, required)
- `path_file_private_key`: Path to private Key (file_select, required)
- `path_folder`: Decrypted file folder path (folder_select, required)
- `res`: Variable (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
