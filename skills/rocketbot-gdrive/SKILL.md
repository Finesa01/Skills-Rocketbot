---
name: rocketbot-gdrive
description: Referência de comandos do módulo Rocketbot gdrive. Use quando o bot precisar conectar ao Google Drive
  via API G-Suite, listar arquivos e drives compartilhados, baixar/fazer upload de arquivos e pastas, exportar,
  copiar, mover, excluir, compartilhar arquivos e gerenciar permissões. Inclui todos os parâmetros e estrutura JSON
  de cada comando.
---

# Módulo: gdrive

**Versão:** 3.10.18 | **Plataformas:** Windows, Mac, Linux, Docker

Conectar ao Google Drive e gerenciar arquivos. Integração completa com a API Google Drive V3.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Configurar credenciais do G-Suite

**Função:** `GoogleSuite`

**Descrição:** Configura as credenciais do Google Drive usando arquivo JSON de credenciais OAuth2.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho de credenciais | `credentials_path` | file_select | Sim | Caminho do arquivo credentials.json |
| Porta | `port` | input | Não | Porta para autenticação OAuth (ex: 8080) |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"GoogleSuite\",\"credentials_path\":\"C:/credentials.json\",\"port\":\"8080\",\"session\":\"gdrive1\"}",
  "module": "GoogleSuite",
  "group": "scripts"
}
```

---

### Login sem arquivo json

**Função:** `GoogleSuiteWithoutJSON`

**Descrição:** Faz login no Google Drive sem arquivo JSON, usando Client ID e Client Secret.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Client ID | `client_id` | input | Sim | ID do cliente OAuth2 |
| Client Secret | `client_secret` | input | Sim | Secret do cliente OAuth2 |
| Porta | `port` | input | Não | Porta para autenticação |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"GoogleSuiteWithoutJSON\",\"client_id\":\"{client_id}\",\"client_secret\":\"{client_secret}\",\"port\":\"8080\",\"session\":\"gdrive1\"}",
  "module": "GoogleSuiteWithoutJSON",
  "group": "scripts"
}
```

---

### Listar arquivos no Drive

**Função:** `ListFiles`

**Descrição:** Lista arquivos do Google Drive com opções de filtro, ordenação e arquivos próprios/compartilhados.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Filtro | `filter` | input | Não | Filtro de busca (ex: mimeType = 'application/vnd.google-apps.folder' and trashed = false) |
| Somente arquivos próprios | `mine` | checkbox | Não | Filtrar apenas arquivos do próprio usuário |
| Somente compartilhados | `shared` | checkbox | Não | Filtrar apenas arquivos compartilhados comigo |
| Mais dados | `more_data` | checkbox | Não | Retornar dados adicionais |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var_file_list` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"ListFiles\",\"filter\":\"trashed = false\",\"mine\":false,\"shared\":false,\"more_data\":false,\"session\":\"gdrive1\",\"var_file_list\":\"lista_arquivos\"}",
  "module": "ListFiles",
  "group": "scripts"
}
```

---

### Listar unidades compartilhadas

**Função:** `ListSharedDrives`

**Descrição:** Lista as unidades compartilhadas (Shared Drives) disponíveis.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var_drives_list` | input | Sim | Variável onde salvar a lista de drives |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"ListSharedDrives\",\"session\":\"gdrive1\",\"var_drives_list\":\"shared_drives\"}",
  "module": "ListSharedDrives",
  "group": "scripts"
}
```

---

### Listar arquivos na unidade compartilhada

**Função:** `ListFilesInDrive`

**Descrição:** Lista os arquivos dentro de uma unidade compartilhada específica usando driveId.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do drive | `drive_id` | input | Sim | ID do Shared Drive (ex: 0A...) |
| Filtro | `filter` | input | Não | Filtro de busca |
| Mais dados | `more_data` | checkbox | Não | Retornar dados adicionais |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var_file_list` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"ListFilesInDrive\",\"drive_id\":\"{drive_id}\",\"filter\":\"trashed = false\",\"more_data\":false,\"session\":\"gdrive1\",\"var_file_list\":\"arquivos_drive\"}",
  "module": "ListFilesInDrive",
  "group": "scripts"
}
```

---

### Baixar arquivo

**Função:** `DownloadFile`

**Descrição:** Baixa um arquivo do Google Drive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `drive_id` | input | Sim | ID do arquivo no Drive |
| Pasta de destino | `path_to_file` | folder_select | Sim | Pasta onde salvar o arquivo |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"DownloadFile\",\"drive_id\":\"{file_id}\",\"path_to_file\":\"C:/Downloads\",\"session\":\"gdrive1\",\"var_\":\"download_result\"}",
  "module": "DownloadFile",
  "group": "scripts"
}
```

---

### Baixar pasta

**Função:** `DownloadFolder`

**Descrição:** Baixa uma pasta completa do Google Drive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da pasta | `folder_id` | input | Sim | ID da pasta no Drive |
| Pasta de destino | `download_path` | folder_select | Sim | Pasta local onde salvar |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"DownloadFolder\",\"folder_id\":\"{folder_id}\",\"download_path\":\"C:/Downloads\",\"session\":\"gdrive1\",\"var_\":\"download_folder_result\"}",
  "module": "DownloadFolder",
  "group": "scripts"
}
```

---

### Exportar arquivo

**Função:** `ExportFile`

**Descrição:** Exporta um arquivo do Drive para o formato solicitado (Google Docs → DOCX, Google Sheets → XLSX, etc.).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `drive_id` | input | Sim | ID do arquivo no Drive |
| Formato | `format` | select | Sim | Formato de exportação (ex: Microsoft Excel (.xlsx), PDF (.pdf), etc.) |
| Pasta de destino | `path_to_file` | folder_select | Sim | Pasta onde salvar |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"ExportFile\",\"drive_id\":\"{file_id}\",\"format\":\"Microsoft Excel (.xlsx)\",\"path_to_file\":\"C:/Downloads\",\"session\":\"gdrive1\"}",
  "module": "ExportFile",
  "group": "scripts"
}
```

---

### Criar pasta

**Função:** `CreateFolder`

**Descrição:** Cria uma pasta no Google Drive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da pasta pai | `parent_id` | input | Sim | ID da pasta onde criar a nova |
| Nome da pasta | `folder_name` | input | Sim | Nome da nova pasta |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var` | input | Não | Variável para salvar o ID da pasta criada |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"CreateFolder\",\"parent_id\":\"{parent_folder_id}\",\"folder_name\":\"Nova Pasta 2024\",\"session\":\"gdrive1\",\"var\":\"new_folder_id\"}",
  "module": "CreateFolder",
  "group": "scripts"
}
```

---

### Copiar ou mover arquivo

**Função:** `CopyMoveFile`

**Descrição:** Copia ou move um arquivo para outra pasta no Drive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `file_id` | input | Sim | ID do arquivo |
| ID da pasta destino | `folder_id` | input | Sim | ID da pasta de destino |
| Mover ou Copiar | `options` | select | Sim | `copy` ou `move` |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"CopyMoveFile\",\"file_id\":\"{file_id}\",\"folder_id\":\"{dest_folder_id}\",\"options\":\"move\",\"session\":\"gdrive1\",\"var\":\"move_result\"}",
  "module": "CopyMoveFile",
  "group": "scripts"
}
```

---

### Subir arquivo

**Função:** `UploadFile`

**Descrição:** Faz upload de um arquivo para o Google Drive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `file_path` | file_select | Sim | Arquivo local a fazer upload |
| Novo nome | `new_name` | input | Não | Novo nome para o arquivo no Drive |
| ID da pasta | `folder` | input | Não | ID da pasta onde salvar (opcional) |
| Converter para Google | `convert` | checkbox | Não | Converter para formato Google (Docs, Sheets, etc.) |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var` | input | Não | Variável para salvar o ID do arquivo carregado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"UploadFile\",\"file_path\":\"C:/relatorio.xlsx\",\"new_name\":\"\",\"folder\":\"{folder_id}\",\"convert\":false,\"session\":\"gdrive1\",\"var\":\"uploaded_file_id\"}",
  "module": "UploadFile",
  "group": "scripts"
}
```

---

### Subir pasta

**Função:** `UploadFolder`

**Descrição:** Faz upload de uma pasta para o Google Drive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho da pasta | `folder_path` | folder_select | Sim | Pasta local a fazer upload |
| ID da pasta destino | `folder` | input | Não | ID da pasta no Drive onde salvar |
| Novo nome | `new_folder_name` | input | Não | Novo nome para a pasta no Drive |
| Converter para Google | `convert` | checkbox | Não | Converter arquivos para formato Google |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"UploadFolder\",\"folder_path\":\"C:/pasta_relatorios\",\"folder\":\"{dest_folder_id}\",\"new_folder_name\":\"\",\"convert\":false,\"session\":\"gdrive1\",\"var\":\"upload_folder_result\"}",
  "module": "UploadFolder",
  "group": "scripts"
}
```

---

### Excluir um arquivo ou pasta

**Função:** `DeleteFile`

**Descrição:** Exclui um arquivo ou pasta do Google Drive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `file_id` | input | Sim | ID do arquivo ou pasta a excluir |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"DeleteFile\",\"file_id\":\"{file_id}\",\"session\":\"gdrive1\",\"result\":\"delete_result\"}",
  "module": "DeleteFile",
  "group": "scripts"
}
```

---

### Compartilhar arquivo

**Função:** `ShareFile`

**Descrição:** Compartilha um arquivo no Drive com usuários, grupos, domínios ou qualquer pessoa.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `file_id` | input | Sim | ID do arquivo a compartilhar |
| Tipo | `type` | select | Sim | `user`, `group`, `domain` ou `anyone` |
| Papel | `role` | select | Sim | `owner`, `organizer`, `fileOrganizer`, `writer`, `commenter`, `reader` |
| Email ou Domínio | `target` | input | Não | E-mail ou domínio do destinatário |
| Enviar notificação | `email_notification` | checkbox | Não | Enviar e-mail de notificação |
| Transferir propriedade | `transfer_owner` | checkbox | Não | Transferir a propriedade do arquivo |
| Mover para raiz | `transfer_to_root` | checkbox | Não | Mover arquivo para pasta raiz do novo proprietário |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"ShareFile\",\"file_id\":\"{file_id}\",\"type\":\"user\",\"role\":\"reader\",\"target\":\"colega@email.com\",\"email_notification\":true,\"transfer_owner\":false,\"transfer_to_root\":false,\"session\":\"gdrive1\",\"result\":\"share_result\"}",
  "module": "ShareFile",
  "group": "scripts"
}
```

---

### Gerenciar permissoes da pasta

**Função:** `ManageFolderPermissions`

**Descrição:** Cria, atualiza ou exclui permissões de uma pasta no Drive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da pasta | `folder_id` | input | Sim | ID da pasta |
| Ação | `action` | select | Sim | `create`, `delete` ou `update` |
| Tipo de Acesso | `type` | select | Sim | `user`, `group`, `domain` ou `anyone` |
| Papel | `role` | select | Sim | `owner`, `writer`, `commenter` ou `reader` |
| Email ou Domínio | `target` | input | Não | E-mail, domínio ou PermissionID |
| Enviar notificação | `email_notification` | checkbox | Não | Enviar e-mail de notificação |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"ManageFolderPermissions\",\"folder_id\":\"{folder_id}\",\"action\":\"create\",\"type\":\"user\",\"role\":\"writer\",\"target\":\"usuario@email.com\",\"email_notification\":false,\"session\":\"gdrive1\",\"result\":\"perm_result\"}",
  "module": "ManageFolderPermissions",
  "group": "scripts"
}
```

---

### Listar permissões

**Função:** `PermissionList`

**Descrição:** Obtém a lista de permissões de um arquivo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `file_id` | input | Sim | ID do arquivo |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"PermissionList\",\"file_id\":\"{file_id}\",\"session\":\"gdrive1\",\"result\":\"permissoes\"}",
  "module": "PermissionList",
  "group": "scripts"
}
```

---

### Excluir permissão

**Função:** `DeletePermission`

**Descrição:** Exclui uma permissão específica de um arquivo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `file_id` | input | Sim | ID do arquivo |
| ID da permissão | `permission_id` | input | Sim | ID da permissão a excluir |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gdrive\",\"module\":\"DeletePermission\",\"file_id\":\"{file_id}\",\"permission_id\":\"{permission_id}\",\"session\":\"gdrive1\",\"result\":\"delete_perm_result\"}",
  "module": "DeletePermission",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 3.10.18
- **Autor:** Jose Gonzalez
- **Repositório:** https://github.com/rocketbot-cl/gdrive
- **Market:** https://market.rocketbot.com/module/gdrive


## 🧠 Aprendizados e Melhorias
> Seção atualizada continuamente pelo assistente conforme o módulo é usado em automações reais.

### Padrões Observados
_(vazio — preencher com o uso)_

### Erros Comuns e Soluções
_(vazio — preencher com o uso)_

### Melhores Práticas
_(vazio — preencher com o uso)_

### Histórico de Versões da Skill
_(vazio — preencher com o uso)_
