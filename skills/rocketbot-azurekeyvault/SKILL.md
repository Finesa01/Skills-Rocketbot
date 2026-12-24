---
name: rocketbot-azurekeyvault
description: 'Module to interact with Azure Key Vault: connect, get, create/update, update properties and delete
  secrets. Use ao automatizar com o módulo AzureKeyVault no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — AzureKeyVault

> **Versão:** 1.1.2  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/AzureKeyVault  
> **Market:** https://market.rocketbot.com/module/AzureKeyVault

## Descrição
Module to interact with Azure Key Vault: connect, get, create/update, update properties and delete secrets.

## Comandos Disponíveis

### `connect`
**Nome:** Connect key vault  
**Descrição:** With this command you can connect to the Azure key vault  
**Parâmetros:**
- `url`: url of your key vault [input] [required]
- `tenant-id`: Tenant ID [input] [required]
- `client-id`: Client ID [input] [required]
- `client-secret`: Secret client value [input] [required]
- `variable`: Name of the variable where to assign the result [input] [optional]

### `get-secret`
**Nome:** Get secret  
**Descrição:** With this command you can get a secret from Azure Key Vault  
**Parâmetros:**
- `secret-name`: Write the name of your secret [input] [required]
- `variable`: Name of the variable where to assign the result [input] [optional]

### `set-secret`
**Nome:** Create or update secret  
**Descrição:** With this command you can create or modify a secret in Azure Key Vault  
**Parâmetros:**
- `secret-name`: Write the name of your secret [input] [required]
- `secret-value`: Secret value [input] [required]

### `update-property-secret`
**Nome:** Update property of secret  
**Descrição:** With this command you can update the property of the secret (content type, enabled/disabled)  
**Parâmetros:**
- `secret-name`: Write the name of your secret [input] [required]
- `enable`: Enable/Disable [select] [required]
- `content-type`: Type of secret content (Optional) [input] [optional]

### `delete-secret`
**Nome:** Delete secret  
**Descrição:** With this command you can delete a secret  
**Parâmetros:**
- `secret-name`: Type the name of the secret you want to delete [input] [required]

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
