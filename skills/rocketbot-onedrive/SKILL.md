---
name: rocketbot-onedrive
description: Referência de comandos do módulo Rocketbot OneDrive. Use quando o bot precisar interagir com o OneDrive
  via API Microsoft Graph, incluindo autenticação, listagem, download, upload, movimentação, cópia, exclusão e criação
  de pastas. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: OneDrive

**Versão:** 1.8.6 | **Plataformas:** Windows, Mac, Linux

Conectar à API do OneDrive, gerenciar arquivos e pastas. Suporta drives pessoais e drives compartilhados.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Definir credenciais

**Função:** `setCredentials`

**Descrição:** Define as credenciais para ter a API disponível (autenticação OAuth2).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| client_id | `client_id` | input | Sim | ID do cliente Azure AD |
| client_secret | `client_secret` | input | Sim | Secret do cliente |
| redirect_uri | `redirect_uri` | input | Sim | URI de redirecionamento (ex: http://localhost:5000) |
| code | `code` | input | Não | Código de autorização |
| tenant | `tenant` | input | Sim | ID do tenant Azure |
| Resultado | `res` | input | Sim | Variável para salvar resultado da conexão |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"setCredentials\",\"client_id\":\"{client_id}\",\"client_secret\":\"{client_secret}\",\"redirect_uri\":\"http://localhost:5000\",\"code\":\"\",\"tenant\":\"{tenant_id}\",\"res\":\"conn_onedrive\",\"session\":\"session1\"}",
  "module": "setCredentials",
  "group": "scripts"
}
```

---

### Listar itens raiz

**Função:** `getRootItems`

**Descrição:** Lista os itens na raiz do OneDrive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Resultado | `res` | input | Sim | Variável onde salvar a lista |
| Ordenar por | `order_by` | input | Não | Campo de ordenação (ex: lastModifiedDateTime desc) |
| Filtrar por | `filter_by` | input | Não | Filtro (ex: name eq 'file.txt') |
| Quantidade | `top` | input | Não | Quantidade máxima de itens |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"getRootItems\",\"res\":\"itens_raiz\",\"order_by\":\"lastModifiedDateTime desc\",\"filter_by\":\"\",\"top\":\"50\",\"session\":\"session1\"}",
  "module": "getRootItems",
  "group": "scripts"
}
```

---

### Listar itens partilhados

**Função:** `getItemsSharedWithMe`

**Descrição:** Lista os itens compartilhados comigo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Resultado | `res` | input | Sim | Variável onde salvar a lista |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"getItemsSharedWithMe\",\"res\":\"itens_compartilhados\",\"session\":\"session1\"}",
  "module": "getItemsSharedWithMe",
  "group": "scripts"
}
```

---

### Listar itens em uma pasta

**Função:** `listItems`

**Descrição:** Lista itens dentro de uma pasta específica.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da pasta | `item_id` | input | Sim | ID da pasta no OneDrive |
| ID do Drive compartilhado | `drive_id` | input | Não | ID do Shared Drive (opcional) |
| Ordenar por | `order_by` | input | Não | Campo de ordenação |
| Filtrar por | `filter_by` | input | Não | Filtro |
| Quantidade | `top` | input | Não | Quantidade máxima |
| Resultado | `res` | input | Sim | Variável onde salvar a lista |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"listItems\",\"item_id\":\"{folder_id}\",\"drive_id\":\"\",\"order_by\":\"\",\"filter_by\":\"\",\"top\":\"100\",\"res\":\"itens_pasta\",\"session\":\"session1\"}",
  "module": "listItems",
  "group": "scripts"
}
```

---

### Obter dados de uma pasta ou arquivo

**Função:** `getInfoItems`

**Descrição:** Lista informações de uma pasta ou arquivo específico (tamanho, data de criação, data de modificação).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da pasta ou arquivo | `item_id` | input | Sim | ID do item |
| ID do Drive compartilhado | `drive_id` | input | Não | ID do Shared Drive (opcional) |
| Resultado | `res` | input | Sim | Variável onde salvar as informações |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"getInfoItems\",\"item_id\":\"{item_id}\",\"drive_id\":\"\",\"res\":\"info_item\",\"session\":\"session1\"}",
  "module": "getInfoItems",
  "group": "scripts"
}
```

---

### Baixar arquivo

**Função:** `downloadItem`

**Descrição:** Baixa um arquivo do OneDrive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `item_id` | input | Sim | ID do arquivo no OneDrive |
| ID do Drive compartilhado | `drive_id` | input | Não | ID do Shared Drive (opcional) |
| Pasta destino | `folder` | folder_select | Sim | Pasta onde salvar o arquivo |
| Resultado | `download` | input | Não | Variável para salvar resultado |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"downloadItem\",\"item_id\":\"{file_id}\",\"drive_id\":\"\",\"folder\":\"C:/Users/User/Downloads\",\"download\":\"download_result\",\"session\":\"session1\"}",
  "module": "downloadItem",
  "group": "scripts"
}
```

---

### Subir arquivo

**Função:** `uploadItem`

**Descrição:** Faz upload de um arquivo para o OneDrive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Drive | `drive_id` | input | Sim | ID do drive (ex: root) |
| Caminho de salvamento | `path` | input | Sim | Caminho no OneDrive (ex: Files/Reports) |
| Resolução de conflitos | `conflict` | select | Sim | `replace`, `fail` ou `rename` |
| Arquivo | `filename` | file_select | Sim | Arquivo a fazer upload |
| Resultado | `upload` | input | Não | Variável para salvar resultado |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"uploadItem\",\"drive_id\":\"root\",\"path\":\"Reports/2024\",\"conflict\":\"replace\",\"filename\":\"C:/Users/User/relatorio.xlsx\",\"upload\":\"upload_result\",\"session\":\"session1\"}",
  "module": "uploadItem",
  "group": "scripts"
}
```

---

### Subir arquivo no drive compartilhado

**Função:** `uploadItemSharedFolder`

**Descrição:** Faz upload de um arquivo para uma pasta compartilhada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Drive | `drive_id` | input | Sim | ID do Shared Drive |
| ID da pasta | `folder_id` | input | Sim | ID da pasta de destino |
| Arquivo | `filename` | file_select | Sim | Arquivo a fazer upload |
| Resolução de conflitos | `conflict` | select | Sim | `replace`, `fail` ou `rename` |
| Resultado | `upload` | input | Não | Variável para salvar resultado |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"uploadItemSharedFolder\",\"drive_id\":\"{drive_id}\",\"folder_id\":\"{folder_id}\",\"filename\":\"C:/Users/User/arquivo.pdf\",\"conflict\":\"replace\",\"upload\":\"upload_result\",\"session\":\"session1\"}",
  "module": "uploadItemSharedFolder",
  "group": "scripts"
}
```

---

### Excluir arquivo

**Função:** `deleteItem`

**Descrição:** Exclui um arquivo do OneDrive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `item_id` | input | Sim | ID do item a excluir |
| Resultado | `delete` | input | Não | Variável para salvar resultado |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"deleteItem\",\"item_id\":\"{item_id}\",\"delete\":\"delete_result\",\"session\":\"session1\"}",
  "module": "deleteItem",
  "group": "scripts"
}
```

---

### Mover arquivo

**Função:** `moveItem`

**Descrição:** Move um arquivo para outra pasta no OneDrive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `item_id` | input | Sim | ID do arquivo |
| ID da pasta de destino | `target_id` | input | Sim | ID da pasta destino |
| Resultado | `moved` | input | Não | Variável para salvar resultado |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"moveItem\",\"item_id\":\"{file_id}\",\"target_id\":\"{dest_folder_id}\",\"moved\":\"move_result\",\"session\":\"session1\"}",
  "module": "moveItem",
  "group": "scripts"
}
```

---

### Copiar arquivo

**Função:** `copyItem`

**Descrição:** Copia um arquivo para outra pasta no OneDrive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do arquivo | `item_id` | input | Sim | ID do arquivo |
| ID da pasta de destino | `target_id` | input | Sim | ID da pasta destino |
| Resultado | `copied` | input | Não | Variável para salvar resultado |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"copyItem\",\"item_id\":\"{file_id}\",\"target_id\":\"{dest_folder_id}\",\"copied\":\"copy_result\",\"session\":\"session1\"}",
  "module": "copyItem",
  "group": "scripts"
}
```

---

### Criar pasta

**Função:** `newFolder`

**Descrição:** Cria uma pasta em onde se indique no OneDrive.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da pasta pai | `item_id` | input | Sim | ID da pasta onde criar a nova pasta |
| Nome | `name` | input | Sim | Nome da nova pasta |
| Resultado | `new` | input | Não | Variável para salvar resultado |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"newFolder\",\"item_id\":\"{parent_folder_id}\",\"name\":\"Nova Pasta\",\"new\":\"new_folder_result\",\"session\":\"session1\"}",
  "module": "newFolder",
  "group": "scripts"
}
```

---

### Criar pasta compartilhada

**Função:** `newFolderSharedFolder`

**Descrição:** Cria uma pasta em uma pasta compartilhada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da pasta | `item_id` | input | Sim | ID da pasta pai |
| ID do disco compartilhado | `drive_id` | input | Sim | ID do Shared Drive |
| Nome | `name` | input | Sim | Nome da nova pasta |
| Resultado | `new` | input | Não | Variável para salvar resultado |
| session | `session` | input | Não | Nome da sessão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OneDrive\",\"module\":\"newFolderSharedFolder\",\"item_id\":\"{parent_id}\",\"drive_id\":\"{drive_id}\",\"name\":\"Nova Pasta Compartilhada\",\"new\":\"new_folder_result\",\"session\":\"session1\"}",
  "module": "newFolderSharedFolder",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.8.6
- **Autor:** Nicolas Liendro
- **Repositório:** https://github.com/rocketbot-cl/OneDrive
- **Market:** https://market.rocketbot.com/module/OneDrive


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
