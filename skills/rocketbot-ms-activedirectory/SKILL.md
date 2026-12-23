---
name: rocketbot-ms-activedirectory
description: 'Microsoft Active Directory management: users, queries, passwords. Use ao automatizar com o módulo
  MS_ActiveDirectory no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - MS_ActiveDirectory

> **Versao:** 1.2.2
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/MS_ActiveDirectory
> **Market:** https://market.rocketbot.com/module/MS_ActiveDirectory

## Descricao
Microsoft Active Directory management: users, queries, passwords.

## Comandos Disponiveis

### `connect`
**Nome:** Connect
**Descricao:** Connect to Microsoft Active Directory
**Parametros:**
- `domain`: Active Directory Domain (input, optional)
- `base`: User group or search base (input, optional)
- `username`: User with read permissions (input, optional)
- `password`: Password (input, optional)
- `var_`: Indicate the name of the variable where to store the response (input, optional)

### `run_query`
**Nome:** Run query
**Descricao:** Run query in Microsoft Active Directory
**Parametros:**
- `query`: Query (input, optional)
- `response`: Attributes (input, optional)
- `var_`: Indicate the name of the variable where to store the response (input, optional)

### `enable_disable_user`
**Nome:** Enable/Disable User
**Descricao:** Enables or disables a user in Microsoft Active Directory
**Parametros:**
- `username`: Username (DN or principal name) (input, optional)
- `action`: Action (select, optional)

### `unlock_user`
**Nome:** Unlock User
**Descricao:** Unlock a suspended or locked user in Microsoft Active Directory
**Parametros:**
- `username`: Username (DN or principal name) (input, optional)

### `change_password`
**Nome:** Change User Password
**Descricao:** Change the password of a user in Microsoft Active Directory
**Parametros:**
- `username`: User with admin permissions (input, optional)
- `password`: Password (input, optional)
- `server`: Server (input, optional)
- `user`: Username (DN or principal name) (input, optional)
- `new_password`: New Password (input, optional)

### `next_login_change_password`
**Nome:** Change Password at next login
**Descricao:** Make a user change its password at the next login in Microsoft Active Directory
**Parametros:**
- `username`: Username (DN or principal name) (input, optional)

### `create_user`
**Nome:** Create User
**Descricao:** Create a user from Microsoft Active Directory
**Parametros:**
- `user_dn`: User DN (input, optional)
- `classes`: Classes (input, optional)
- `attributes`: Attributes (input, optional)

### `delete_user`
**Nome:** Delete User
**Descricao:** Delete a user from Microsoft Active Directory
**Parametros:**
- `username`: Username (DN or principal name) (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
