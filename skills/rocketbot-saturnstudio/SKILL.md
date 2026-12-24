---
name: rocketbot-saturnstudio
description: Saturn Studio workflow management - connect, execute workflows, manage file storage, robots and data
  stores. Use ao automatizar com o módulo SaturnStudio no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - SaturnStudio

> **Versao:** 1.3.1
> **Autor:** Nicolas Garcia
> **Repositorio:** https://github.com/rocketbot-cl/SaturnStudio
> **Market:** https://market.rocketbot.com/module/SaturnStudio

## Descricao
Saturn Studio workflow management - connect, execute workflows, manage file storage, robots and data stores.

## Comandos Disponiveis

### `connect`
**Nome:** Connect
**Descricao:** Connect your account of Saturn Studio using your API Key.
**Parametros:**
- `apikey`: API Key (input, required)
- `result`: Assign result to variable (input, optional)

### `execute_flow`
**Nome:** Execute workflow
**Descricao:** Execute a workflow from your Saturn Studio account.
**Parametros:**
- `workflow_url`: Workflow URL (input, required)
- `result`: Assign result to variable (input, optional)

### `upload_file`
**Nome:** Upload file to File Storage
**Descricao:** Upload a file to the File Storage of your Saturn Studio account.
**Parametros:**
- `file`: File Path (file_select, required)
- `result`: Assign result to variable (input, optional)

### `list_files`
**Nome:** List all files in File Storage
**Descricao:** Return a list of all files from the File Storage of your Saturn Studio account.
**Parametros:**
- `result`: Assign result to variable (input, optional)

### `delete_file`
**Nome:** Delete a file from File Storage
**Descricao:** Delete a file from the File Storage of your Saturn Studio account.
**Parametros:**
- `file_id`: File ID (input, required)
- `result`: Assign result to variable (input, optional)

### `list_robots`
**Nome:** List all robots in Saturn Studio
**Descricao:** Return a list of all robots of your Saturn Studio account.
**Parametros:**
- `result`: Assign result to variable (input, optional)
- `actives`: Filter active robots (checkbox, optional)

### `stop_all_robots`
**Nome:** Stop all running robots
**Descricao:** Stops all running robots in your Saturn Studio account.
**Parametros:**
- `result`: Assign result to variable (input, optional)

### `listDataStores`
**Nome:** List Data Stores
**Descricao:** This command allows you to retrieve all Data Stores from your Saturn Studio account
**Parametros:**
- `result`: Assign result to variable (input, optional)

### `searchDataStore`
**Nome:** Search Data Store
**Descricao:** This command allows you to retrieve a Data Store using its ID or Name from your Saturn Studio account
**Parametros:**
- `search_type`: Type of data to search (select, required)
- `search_value`: Data Store Name or ID (input, required)
- `result`: Assign result to variable (input, optional)

### `createDataStore`
**Nome:** Create data store
**Descricao:** This command allows you to create a Data Store in your Saturn Studio account
**Parametros:**
- `name`: Data Store name (input, required)
- `description`: Data Store description (textarea, optional)
- `result`: Assign result to variable (input, optional)

### `addRecordToDataStore`
**Nome:** Add record to Data Store
**Descricao:** This command allows you to add a record to a Data Store in your Saturn Studio account
**Parametros:**
- `data_store_id`: Data Store ID (input, required)
- `record`: Record to add in JSON format (textarea, required)
- `result`: Assign result to variable (input, optional)

### `getRecordsFromDataStore`
**Nome:** Get records from Data Store
**Descricao:** This command allows you to get records from a Data Store in your Saturn Studio account
**Parametros:**
- `data_store_id`: Data Store ID (input, required)
- `custom_filter`: Custom Filter (input, optional)
- `result`: Assign result to variable (input, optional)

### `list_shared_robots`
**Nome:** List shared robots
**Descricao:** Return a list of robots shared with you in Saturn Studio.
**Parametros:**
- `result`: Assign result to variable (input, optional)

### `execute_shared_robot`
**Nome:** Execute shared robot
**Descricao:** Execute a shared robot by project ID and robot ID.
**Parametros:**
- `project_id`: Team ID (input, required)
- `robot_id`: Robot ID (input, required)
- `result`: Assign result to variable (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
