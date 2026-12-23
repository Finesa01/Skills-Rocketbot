---
name: rocketbot-hashicorpvault
description: HashiCorp Vault secrets Use ao automatizar com o módulo HashiCorpVault no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - HashiCorpVault

> **Versao:** 0.1.0
> **Autor:** Caleb Cipra
> **Repositorio:** https://github.com/rocketbot-cl/HashiCorpVault
> **Market:** https://market.rocketbot.com/module/HashiCorpVault

## Descricao
HashiCorp Vault secrets

## Comandos Disponiveis

### `connectToVault`
**Nome:** Connects to HashiCorp Vault
**Descricao:** Connects to HashiCorp Vault to interact with
**Parametros:**
- `url`: URL (input, required)
- `token`: Token (input, required)
- `namespace`: Namespace (input, optional)
- `whereToStore`: Assign result to variable (input, required)

### `read_secret`
**Nome:** Read Secrets
**Descricao:** Send a request for read secrets stored in HashiCorp Vault
**Parametros:**
- `path`: Path (input, required)
- `mount_point`: Mount Point (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `create_or_update_secret`
**Nome:** Create or Update Secrets
**Descricao:** Send a request to create or update secrets stored in HashiCorp Vault
**Parametros:**
- `path`: Path (input, required)
- `mount_point`: Mount Point (input, required)
- `secret`: Secret (key-value pair) (input, required)
- `whereToStore`: Assign result to variable (input, required)

### `delete_secret`
**Nome:** Delete Secrets
**Descricao:** Send a request to delete secrets stored in HashiCorp Vault
**Parametros:**
- `path`: Path (input, required)
- `mount_point`: Mount Point (input, required)
- `whereToStore`: Assign result to variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
