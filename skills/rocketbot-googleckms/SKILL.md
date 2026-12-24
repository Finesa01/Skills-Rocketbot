---
name: rocketbot-googleckms
description: Google CKMS Use ao automatizar com o módulo GoogleCKMS no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - GoogleCKMS

> **Versao:** 1.0.10
> **Autor:** Nicolas Garcia
> **Repositorio:** https://github.com/rocketbot-cl/GoogleCKMS
> **Market:** https://market.rocketbot.com/module/GoogleCKMS

## Descricao
Google CKMS

## Comandos Disponiveis

### `config`
**Nome:** Setup G-Suite credentials
**Descricao:** Configure credentials to connect with the Google CKMS API.
**Parametros:**
- `credentials_path`: Credentials file path (file_select, required)
- `session`: Session name (input, optional)
- `result`: Assign result to variable (input, required)

### `create_key_ring`
**Nome:** Create key ring
**Descricao:** Create a key ring in Google CKMS. The command will return the path of the key ring created.
**Parametros:**
- `project_name`: Project name (input, required)
- `location_name`: Location name (input, required)
- `key_ring_name`: Key ring name (input, required)
- `session`: Session name (input, optional)
- `result`: Assign result to variable (input, required)

### `get_all_key_rings`
**Nome:** Get all key rings
**Descricao:** Get all key rings from a project in Google CKMS. The command will return a list with the key rings.
**Parametros:**
- `project_name`: Project name (input, required)
- `location_name`: Location name (input, required)
- `session`: Session name (input, optional)
- `result`: Assign result to variable (input, required)

### `create_symmetric_key`
**Nome:** Create symmetric key
**Descricao:** Create a symmetric key in Google CKMS.
**Parametros:**
- `project_name`: Project name (input, required)
- `location_name`: Location name (input, required)
- `key_ring_name`: Key ring name (input, required)
- `key_name`: Symmetric key name (input, required)
- `session`: Session name (input, optional)
- `result`: Assign result to variable (input, required)

### `encrypt`
**Nome:** Encrypt plain text
**Descricao:** Encrypts plain text with a symmetric key in Google CKMS. The command returns the encrypted text.
**Parametros:**
- `project_name`: Project name (input, required)
- `location_name`: Location name (input, required)
- `key_ring_name`: Key ring name (input, required)
- `key_name`: Symmetric key name (input, required)
- `text`: Text to encrypt (textarea, required)
- `session`: Session name (input, optional)
- `result`: Assign result to variable (input, required)

### `decrypt`
**Nome:** Decrypt encrypted text
**Descricao:** Decrypts encrypted text with a symmetric key in Google CKMS. The command returns the plain text.
**Parametros:**
- `project_name`: Project name (input, required)
- `location_name`: Location name (input, required)
- `key_ring_name`: Key ring name (input, required)
- `key_name`: Symmetric key name (input, required)
- `text`: Encrypted text (textarea, required)
- `session`: Session name (input, optional)
- `result`: Assign result to variable (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
