---
name: rocketbot-googleadmin
description: Google Admin API Use ao automatizar com o módulo GoogleAdmin no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - GoogleAdmin

> **Versao:** 1.1.1
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/GoogleAdmin
> **Market:** https://market.rocketbot.com/module/GoogleAdmin

## Descricao
Google Admin API

## Comandos Disponiveis

### `config`
**Nome:** Setup G-Suite credentials
**Descricao:** Configure credentials to connect with the Google Admin API.
**Parametros:**
- `credentials_path`: Credentials file path (file_select, required)
- `result`: Assign result to variable (input, required)

### `add_user`
**Nome:** Create a new user
**Descricao:** This command creates a new user in the Google Admin. The user will be created with the specified email and password.
**Parametros:**
- `first_name`: First name (input, required)
- `last_name`: Last name (input, required)
- `email`: Email (input, required)
- `password`: Password (input, required)
- `other_params`: Aditional data (textarea, optional)
- `result`: Assign result to variable (input, required)

### `get_users`
**Nome:** Get users
**Descricao:** Get users from Google. You can add a filter to get only users with a specific email domain.
**Parametros:**
- `domain`: Domain (input, optional)
- `order_by`: Order by (select, optional)
- `sort_order`: Ascending or Descending (select, optional)
- `other_params`: Aditional data (textarea, optional)
- `result`: Variable name where to store the result (input, required)

### `delete`
**Nome:** Delete User
**Descricao:** Delete a user from Google Admin
**Parametros:**
- `user_key`: User Key (input, required)
- `other_params`: Aditional data (textarea, optional)
- `result`: Variable name where to store the result (input, required)

### `get_user`
**Nome:** Get User
**Descricao:** Get the information of a user from Google Admin
**Parametros:**
- `user_key`: User Key (input, required)
- `other_params`: Aditional data (textarea, optional)
- `result`: Variable name where to store the result (input, required)

### `update`
**Nome:** Update User
**Descricao:** Update the information of a user from Google Admin
**Parametros:**
- `user_key`: User Key (input, required)
- `email`: Email (input, optional)
- `password`: Password (input, optional)
- `other_params`: Aditional data (textarea, optional)
- `result`: Variable name where to store the result (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
