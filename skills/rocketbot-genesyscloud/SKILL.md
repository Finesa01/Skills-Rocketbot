---
name: rocketbot-genesyscloud
description: Genesys Cloud functionalities Use ao automatizar com o módulo genesysCloud no Rocketbot Studio via
  MCP.
metadata:
  origem: consolidada
---

# Skill - genesysCloud

> **Versao:** 1.0.1
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/genesysCloud
> **Market:** https://market.rocketbot.com/module/genesysCloud

## Descricao
Genesys Cloud functionalities

## Comandos Disponiveis

### `setCredentials`
**Nome:** Set credentials
**Descricao:** Set credentials to make available the API
**Parametros:**
- `client_id`: client_id: (input, required)
- `client_secret`: client_secret: (input, required)
- `redirect_uri`: redirect_uri (input, required)
- `auth_code`: auth code (input, required)

### `getAllConversations`
**Nome:** Get all active chats
**Descricao:** Get all conversations
**Parametros:**
- `result`: Result (input, optional)

### `getAllCalls`
**Nome:** Get all active calls
**Descricao:** Get all calls
**Parametros:**
- `result`: Result (input, optional)

### `getConversationByID`
**Nome:** Get chat by ID
**Descricao:** Get conversation by ID
**Parametros:**
- `id`: ID (input, required)
- `result`: Result (input, optional)

### `getCallByID`
**Nome:** Get call by ID
**Descricao:** Get call by ID
**Parametros:**
- `id`: ID (input, required)
- `result`: Result (input, optional)

### `call_history`
**Nome:** Call History
**Descricao:** Get all calls in history
**Parametros:**
- `var`: Result: (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
