---
name: rocketbot-microsoftteams
description: 'Microsoft Teams API: manage teams, channels, members and messages. Use ao automatizar com o módulo
  MicrosoftTeams no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill - MicrosoftTeams

> **Versao:** 1.0.6
> **Autor:** Guiredys Gomez
> **Repositorio:** https://github.com/rocketbot-cl/MicrosoftTeams
> **Market:** https://market.rocketbot.com/module/MicrosoftTeams

## Descricao
Microsoft Teams API: manage teams, channels, members and messages.

## Comandos Disponiveis

### `setCredentials`
**Nome:** Set credentials
**Descricao:** Set credentials to make available the API
**Parametros:**
- `client_id`: client_id: (input, optional)
- `client_secret`: client_secret: (input, optional)
- `redirect_uri`: redirect_uri (input, optional)
- `code`: code (input, optional)
- `tenant`: tenant (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `createTeam`
**Nome:** Create Team
**Descricao:** Create a new team
**Parametros:**
- `display_name`: Name (input, optional)
- `description`: Description (input, optional)
- `visibility`: Visibility (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `listJoinedTeams`
**Nome:** List Teams
**Descricao:** List Joined Teams
**Parametros:**
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `getTeamDetails`
**Nome:** Get Team Details
**Descricao:** Get details of a specific team
**Parametros:**
- `team_id`: Team ID (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `deleteTeam`
**Nome:** Delete Team
**Descricao:** Delete a specific team
**Parametros:**
- `team_id`: Team ID (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `listMembers`
**Nome:** List Members
**Descricao:** List Members of a specific team
**Parametros:**
- `team_id`: Team ID (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `addMember`
**Nome:** Add Member
**Descricao:** Add Member of a specific team
**Parametros:**
- `team_id`: Team (input, optional)
- `user_id`: User ID (input, optional)
- `user_principal_name`: User's email address (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `removeMember`
**Nome:** Remove Member
**Descricao:** Remove member of a specific team
**Parametros:**
- `team_id`: Team (input, optional)
- `member_id`: User ID (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `listChannels`
**Nome:** list Channels
**Descricao:** List channels within a team
**Parametros:**
- `team_id`: Team ID (input, optional)
- `order_by`: Order by (input, optional)
- `filter_by`: Filter by (input, optional)
- `top`: Quantity (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `getChannelDetails`
**Nome:** Get Channel Details
**Descricao:** Get details of a specific channel
**Parametros:**
- `team_id`: Team ID (input, optional)
- `channel_id`: Channel ID (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `createChannel`
**Nome:** Create Channel
**Descricao:** Create a new channel in a team
**Parametros:**
- `team_id`: Team ID (input, optional)
- `display_name`: Name (input, optional)
- `description`: Description (Optional) (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `deleteChannel`
**Nome:** Delete Channel
**Descricao:** Delete a channel from a team
**Parametros:**
- `team_id`: Team ID (input, optional)
- `channel_id`: Channel ID (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `listMessages`
**Nome:** list Messages
**Descricao:** List messages in a channel
**Parametros:**
- `team_id`: Team ID (input, optional)
- `channel_id`: Channel ID (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `getMessageDetails`
**Nome:** Get Message Details
**Descricao:** Get details of a specific message in a channel
**Parametros:**
- `team_id`: Team ID (input, optional)
- `channel_id`: Channel ID (input, optional)
- `message_id`: Message ID (input, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

### `sendChannelMessage`
**Nome:** Send Channel Message
**Descricao:** Send a message to a channel
**Parametros:**
- `team_id`: Team ID (input, optional)
- `channel_id`: Channel ID (input, optional)
- `content`: Message body (textarea, optional)
- `subject`: Subject (input, optional)
- `attached_file`: Attached File: (file_select, optional)
- `res`: Result (input, optional)
- `session`: session (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
