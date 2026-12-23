---
name: rocketbot-cyberark
description: 'Module to interact with CyberArk Privileged Access Management: configure credentials, manage safes
  and accounts, generate passwords and retrieve secrets. Use ao automatizar com o módulo Cyberark no Rocketbot Studio
  via MCP.'
metadata:
  origem: consolidada
---

# Skill — Cyberark

> **Versão:** 1.1.1  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/Cyberark  
> **Market:** https://market.rocketbot.com/module/Cyberark

## Descrição
Module to interact with CyberArk Privileged Access Management: configure credentials, manage safes and accounts, generate passwords and retrieve secrets.

## Comandos Disponíveis

### `config`
**Nome:** Configure Cyberark credentials  
**Descrição:** Configure credentials to connect to the Cyberark API  
**Parâmetros:**
- `user`: User [input] [required]
- `password`: Password [input] [required]
- `url`: URL [input] [required]
- `result`: Assign result to variable [input] [optional]

### `get_all_safes`
**Nome:** Get all Safes  
**Descrição:** Get all Safes from the CyberArk Vault  
**Parâmetros:**
- `search`: Filter by name [input] [optional]
- `limit`: Number of results [input] [optional]
- `result`: Assign result to variable [input] [optional]

### `get_safe`
**Nome:** Get Safe  
**Descrição:** Get information about a specific Safe in the Vault  
**Parâmetros:**
- `safe_url_id`: Safe ID [input] [required]
- `result`: Assign result to variable [input] [optional]

### `add_safe`
**Nome:** Add Safe  
**Descrição:** Adds a new Safe to the Vault  
**Parâmetros:**
- `safe_name`: Safe Name [input] [required]
- `safe_description`: Safe Description [input] [optional]
- `safe_location`: Safe Location [input] [optional]
- `result`: Assign result to variable [input] [optional]

### `update_safe`
**Nome:** Update Safe  
**Descrição:** Update a single Safe in the Vault from CyberArk  
**Parâmetros:**
- `safe_url_id`: Safe ID [input] [required]
- `safe_name`: New Safe name [input] [optional]
- `safe_description`: New Safe description [input] [optional]
- `safe_location`: New Safe location [input] [optional]
- `result`: Assign result to variable [input] [optional]

### `delete_safe`
**Nome:** Delete Safe  
**Descrição:** Delete Safe from the Vault  
**Parâmetros:**
- `safe_url_id`: Safe ID [input] [required]
- `result`: Assign result to variable [input] [optional]

### `get_all_accounts`
**Nome:** Get all Accounts  
**Descrição:** Get a list of all the accounts in the Vault  
**Parâmetros:**
- `search`: Filter by name [input] [optional]
- `limit`: Number of results [input] [optional]
- `result`: Assign result to variable [input] [optional]

### `get_account`
**Nome:** Get Account  
**Descrição:** Get information about an account identified by its ID  
**Parâmetros:**
- `account_id`: Account ID [input] [required]
- `result`: Assign result to variable [input] [optional]

### `add_account`
**Nome:** Add Account  
**Descrição:** Add a new privileged account or SSH key to the Vault  
**Parâmetros:**
- `name`: Account name [input] [required]
- `platform_id`: PlatformId [input] [required]
- `safe`: Safe name [input] [required]
- `secret_type`: Secret type (SSH Key/Password) [select] [required]
- `secret`: Secret [input] [required]
- `result`: Assign result to variable [input] [optional]

### `delete_account`
**Nome:** Delete Account  
**Descrição:** Delete an account from the Vault  
**Parâmetros:**
- `account_id`: Account ID [input] [required]
- `result`: Assign result to variable [input] [optional]

### `generate_password`
**Nome:** Generate password  
**Descrição:** Generate a new password for an existing account  
**Parâmetros:**
- `account_id`: Account ID [input] [required]
- `result`: Assign result to variable [input] [optional]

### `get_password`
**Nome:** Get password value  
**Descrição:** Retrieve the password or SSH key of an existing account  
**Parâmetros:**
- `account_id`: Account ID [input] [required]
- `result`: Assign result to variable [input] [optional]

### `get_password_ccp`
**Nome:** Get password from Central Credential Provider  
**Descrição:** Enable applications to retrieve secrets from the Central Credential Provider  
**Parâmetros:**
- `host`: Host [input] [required]
- `port`: Port [input] [required]
- `app_id`: AppID [input] [required]
- `safe`: Safe name [input] [required]
- `folder`: Folder [input] [optional]
- `object_`: Object [input] [optional]
- `username`: User Name [input] [optional]
- `result`: Assign result to variable [input] [optional]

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
