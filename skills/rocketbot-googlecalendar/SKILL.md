---
name: rocketbot-googlecalendar
description: Google Calendar Use ao automatizar com o módulo GoogleCalendar no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - GoogleCalendar

> **Versao:** 1.0.4
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/GoogleCalendar
> **Market:** https://market.rocketbot.com/module/GoogleCalendar

## Descricao
Google Calendar

## Comandos Disponiveis

### `GoogleSuite`
**Nome:** Setup G-Suite credentials
**Descricao:** Get permissions to handle Google SpreadSheet with Rocketbot
**Parametros:**
- `credentials_path`: Credentials file path (file_select, required)
- `port`: Port (input, optional)
- `session`: Session (input, optional)

### `ListCalendars`
**Nome:** List Calendars
**Descricao:** List user calendars
**Parametros:**
- `result`: Result (input, required)
- `session`: Session (input, optional)

### `ListEvents`
**Nome:** List Events
**Descricao:** List events of a user's calendar
**Parametros:**
- `calendarId`: Calendar ID (input, required)
- `by_date`: Search by date (checkbox, optional)
- `start_date`: Start Date (input, optional)
- `end_date`: End Date (input, optional)
- `result`: Result (input, required)
- `session`: Session (input, optional)

### `GetEvent`
**Nome:** Get Event
**Descricao:** Get an event from a calendar
**Parametros:**
- `calendarId`: Calendar ID (input, required)
- `eventId`: Event ID (input, required)
- `result`: Result (input, required)
- `session`: Session (input, optional)

### `CreateEvent`
**Nome:** Create Event
**Descricao:** Create an event within a user's calendar
**Parametros:**
- `calendarId`: Calendar ID (input, required)
- `summary`: Title (input, required)
- `location`: Location (input, optional)
- `description`: Description (input, optional)
- `start_dateTime`: Start Date (input, required)
- `start_timeZone`: Start Timezone (input, required)
- `end_dateTime`: End Date (input, required)
- `end_timeZone`: End Timezone (input, required)
- `recurrence`: Recurrence (input, optional)
- `attendees`: Attendees (input, optional)
- `reminders`: Reminders (input, optional)
- `notify`: Send notifications (checkbox, optional)
- `result`: Result (input, required)
- `session`: Session (input, optional)

### `UpdateEvent`
**Nome:** Update Event
**Descricao:** Update an event within a user's calendar
**Parametros:**
- `body`: Data to Modify (textarea, required)
- `calendarId`: Calendar ID (input, required)
- `eventId`: Event ID (input, required)
- `notify`: Send notifications (checkbox, optional)
- `result`: Result (input, required)
- `session`: Session (input, optional)

### `UpdateAtendeesEvent`
**Nome:** Update Assistants
**Descricao:** Update attendees to an event
**Parametros:**
- `emails`: Data to Modify (textarea, required)
- `calendarId`: Calendar ID (input, required)
- `eventId`: Event ID (input, required)
- `notify`: Send notifications (checkbox, optional)
- `result`: Result (input, required)
- `session`: Session (input, optional)

### `DeleteEvent`
**Nome:** Delete Event
**Descricao:** Delete an event from a user's calendar
**Parametros:**
- `eventId`: Event ID (input, required)
- `calendarId`: Calendar ID (input, required)
- `notify`: Send notifications (checkbox, optional)
- `result`: Result (input, required)
- `session`: Session (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
