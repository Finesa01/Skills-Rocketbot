---
name: rocketbot-jira
description: Integration with Jira API for ticket and project management. Use ao automatizar com o módulo Jira no
  Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Jira

> **Versao:** 2.2.4
> **Autor:** Caleb Cipra
> **Repositorio:** https://github.com/rocketbot-cl/Jira
> **Market:** https://market.rocketbot.com/module/Jira

## Descricao
Integration with Jira API for ticket and project management.

## Comandos Disponiveis

### `connectToJira`
**Nome:** Connects to Jira
**Descricao:** Enable the connection to Jira
**Parametros:**
- `server`: Server: (input, optional)
- `email`: Email: (input, optional)
- `apiToken`: API Token: (input, optional)
- `session`: Session: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `obtainProjects`
**Nome:** Obtain projects
**Descricao:** Obtains the list of projects from Jira
**Parametros:**
- `session`: Session: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `obtainTickets`
**Nome:** Obtain tickets
**Descricao:** Obtains the list of tickets from Jira
**Parametros:**
- `jql`: Filters (in JQL format): (input, optional)
- `maxResults`: Number of results: (input, optional)
- `nextToken`: Pagination Token: (input, optional)
- `session`: Session: (input, optional)
- `custom_field`: Custom Field ID (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)
- `whereToStoreToken`: Get pagination token in variable: (input, optional)

### `createTicket`
**Nome:** Create a ticket
**Descricao:** Creates a ticket in Jira
**Parametros:**
- `issueDict`: Dictionary with parameters of the ticket: (input, optional)
- `session`: Session: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `moveTicket`
**Nome:** Move a ticket
**Descricao:** Moves a ticket from one column to another
**Parametros:**
- `issueId`: Id of the ticket to move: (input, optional)
- `transitionTo`: Column where to move it: (input, optional)
- `session`: Session: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `updateTicket`
**Nome:** Update a ticket
**Descricao:** Allows you to update a ticket in Jira
**Parametros:**
- `issueId`: Id of the ticket to edit: (input, optional)
- `issueDict`: Dictionary with parameters of the ticket: (input, optional)
- `session`: Session: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `addComment`
**Nome:** Add comment to a ticket
**Descricao:** Allows to add a comment to a ticket in Jira
**Parametros:**
- `issueId`: Id of the ticket to comment: (input, optional)
- `session`: Session: (input, optional)
- `comment`: Comment: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `deleteTicket`
**Nome:** Delete a ticket
**Descricao:** Allows you to delete a ticket in Jira
**Parametros:**
- `issueId`: Id of the ticket to delete: (input, optional)
- `session`: Session: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `obtainTransitions`
**Nome:** Obtain transitions
**Descricao:** Obtains the list of transitions availables of a ticket from Jira
**Parametros:**
- `issueId`: Id of the ticket to know its transitions: (input, optional)
- `session`: Session: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

### `downloadAttachments`
**Nome:** Download attachments
**Descricao:** Download the attachments of a ticket from Jira
**Parametros:**
- `id`: Id of the ticket: (input, optional)
- `path`: Download path: (folder_select, optional)
- `session`: Session: (input, optional)
- `whereToStore`: Assign result to variable: (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
