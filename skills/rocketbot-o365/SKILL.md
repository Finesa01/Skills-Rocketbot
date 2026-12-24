---
name: rocketbot-o365
description: Referência de comandos do módulo Rocketbot O365. Use quando o bot precisar conectar à conta do Outlook
  e SharePoint via Microsoft Graph API (OAuth2), gerenciar e-mails (listar, ler, enviar, responder, encaminhar,
  mover, baixar anexos), gerenciar pastas, grupos, sites SharePoint, listas SharePoint, itens de lista e documentos.
  Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: O365

**Versão:** 2.7.21 | **Plataformas:** Windows, Mac, Linux, Docker

Conecte-se à conta do Outlook e SharePoint via Microsoft Graph API. Gerencia e-mails e recursos SharePoint com autenticação OAuth2 (client_id, client_secret, tenant).

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Conectar a O365

**Função:** `connect`

**Descrição:** Conecta-se à instância do aplicativo O365 via Microsoft Graph API.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| client_id | `client_id` | input | Sim | ID do cliente Azure AD |
| client_secret | `client_secret` | input | Sim | Secret do cliente |
| tenant_id | `tenant` | input | Sim | ID do tenant Azure |
| session | `session` | input | Não | Nome da sessão |
| Variável resultado | `var_` | input | Sim | Variável onde salvar resultado da conexão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"connect\",\"client_id\":\"{client_id}\",\"client_secret\":\"{client_secret}\",\"tenant\":\"{tenant_id}\",\"session\":\"o365\",\"var_\":\"o365_conn\"}",
  "module": "connect",
  "group": "scripts"
}
```

---

### Listar todos os e-mails

**Função:** `getAllEmails`

**Descrição:** Lista todos os e-mails da caixa de entrada com filtros opcionais.

**Parâmetros:** client_id, client_secret, tenant, session, filtros (assunto, remetente, pasta), variável resultado.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"getAllEmails\",\"session\":\"o365\",\"var_\":\"lista_emails\"}",
  "module": "getAllEmails",
  "group": "scripts"
}
```

---

### Listar e-mails não lidos

**Função:** `getUnreadEmails`

**Descrição:** Lista os e-mails não lidos.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"getUnreadEmails\",\"session\":\"o365\",\"var_\":\"emails_nao_lidos\"}",
  "module": "getUnreadEmails",
  "group": "scripts"
}
```

---

### Ler e-mail para identificação

**Função:** `readEmail`

**Descrição:** Lê um e-mail pelo ID e obtém todos os dados.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"readEmail\",\"id_\":\"{email_id}\",\"session\":\"o365\",\"var_\":\"dados_email\"}",
  "module": "readEmail",
  "group": "scripts"
}
```

---

### Enviar Email

**Função:** `sendEmail`

**Descrição:** Envia um e-mail via O365.

**⚠️ Parâmetro real confirmado em produção (258 ocorrências) é `to_`, não `to`. Também aceita `cc` (opcional) e `attached_file` (opcional, caminho do anexo):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Destinatário | `to_` | input | Sim | E-mail do destinatário |
| Assunto | `subject` | input | Sim | Assunto do e-mail |
| Corpo | `body` | input | Sim | Mensagem do e-mail |
| Sessão | `session` | input | Sim | Nome da sessão O365 autenticada |
| Cópia | `cc` | input | Não | E-mail(s) em cópia |
| Anexo | `attached_file` | input | Não | Caminho do arquivo a anexar |

**Exemplo JSON (real de produção):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"sendEmail\",\"to_\":\"dest@email.com\",\"subject\":\"Assunto\",\"body\":\"Mensagem\",\"session\":\"o365\"}",
  "module": "sendEmail",
  "group": "scripts"
}
```

---

### Responder Email

**Função:** `replyEmail`

**Descrição:** Responde a um e-mail pelo ID.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"replyEmail\",\"id_\":\"{email_id}\",\"body\":\"Resposta\",\"session\":\"o365\"}",
  "module": "replyEmail",
  "group": "scripts"
}
```

---

### Reenviar um e-mail

**Função:** `forwardEmail`

**Descrição:** Reencaminha um e-mail para outro destinatário.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"forwardEmail\",\"id_\":\"{email_id}\",\"to\":\"dest@email.com\",\"session\":\"o365\"}",
  "module": "forwardEmail",
  "group": "scripts"
}
```

---

### Baixar anexos

**Função:** `downAtt`

**Descrição:** Baixa os anexos de um e-mail.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"downAtt\",\"id_\":\"{email_id}\",\"folder\":\"C:/Anexos\",\"session\":\"o365\"}",
  "module": "downAtt",
  "group": "scripts"
}
```

---

### Marcar como não lido

**Função:** `markUnread`

**Descrição:** Marca um e-mail como não lido.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"markUnread\",\"id_\":\"{email_id}\",\"session\":\"o365\"}",
  "module": "markUnread",
  "group": "scripts"
}
```

---

### Baixar .eml

**Função:** `downloadEML`

**Descrição:** Baixa o e-mail no formato .eml.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"downloadEML\",\"id_\":\"{email_id}\",\"path\":\"C:/Emails\",\"session\":\"o365\"}",
  "module": "downloadEML",
  "group": "scripts"
}
```

---

### Lista de pastas de e-mail

**Função:** `getFolders`

**Descrição:** Lista todas as pastas de e-mail do Outlook.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"getFolders\",\"session\":\"o365\",\"var_\":\"pastas\"}",
  "module": "getFolders",
  "group": "scripts"
}
```

---

### Mover e-mail

**Função:** `moveEmail`

**Descrição:** Move um e-mail para outra pasta.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"moveEmail\",\"id_\":\"{email_id}\",\"folder\":\"Processados\",\"session\":\"o365\"}",
  "module": "moveEmail",
  "group": "scripts"
}
```

---

### Criar pasta

**Função:** `newFolder`

**Descrição:** Cria uma nova pasta no Outlook.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"newFolder\",\"folder_name\":\"Processados\",\"session\":\"o365\"}",
  "module": "newFolder",
  "group": "scripts"
}
```

---

### Obter Grupos

**Função:** `listGroups`

**Descrição:** Obtém os grupos do Microsoft 365.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"listGroups\",\"session\":\"o365\",\"var_\":\"grupos\"}",
  "module": "listGroups",
  "group": "scripts"
}
```

---

### Obter Grupos (alternativo)

**Função:** `group`

**Descrição:** Obtém grupos do SharePoint/O365.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"group\",\"session\":\"o365\",\"var_\":\"grupos\"}",
  "module": "group",
  "group": "scripts"
}
```

---

### Obter site

**Função:** `site`

**Descrição:** Obtém um site do SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"site\",\"site_url\":\"{site_url}\",\"session\":\"o365\",\"var_\":\"site_info\"}",
  "module": "site",
  "group": "scripts"
}
```

---

### Obter listas

**Função:** `siteLists`

**Descrição:** Obtém as listas de um site SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"siteLists\",\"site_id\":\"{site_id}\",\"session\":\"o365\",\"var_\":\"listas_site\"}",
  "module": "siteLists",
  "group": "scripts"
}
```

---

### Obter listas por ID do Sítio

**Função:** `getListsBySiteId`

**Descrição:** Obtém as listas de um site SharePoint pelo ID do site.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"getListsBySiteId\",\"site_id\":\"{site_id}\",\"session\":\"o365\",\"var_\":\"listas\"}",
  "module": "getListsBySiteId",
  "group": "scripts"
}
```

---

### Obter colunas da lista

**Função:** `getListColumns`

**Descrição:** Obtém as colunas de uma lista SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"getListColumns\",\"list_id\":\"{list_id}\",\"session\":\"o365\",\"var_\":\"colunas\"}",
  "module": "getListColumns",
  "group": "scripts"
}
```

---

### Criar List

**Função:** `createList`

**Descrição:** Cria uma nova lista no SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"createList\",\"site_id\":\"{site_id}\",\"list_name\":\"MinhaLista\",\"session\":\"o365\",\"var_\":\"nova_lista\"}",
  "module": "createList",
  "group": "scripts"
}
```

---

### Obter itens da lista

**Função:** `listItems`

**Descrição:** Obtém os itens de uma lista SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"listItems\",\"list_id\":\"{list_id}\",\"session\":\"o365\",\"var_\":\"itens_lista\"}",
  "module": "listItems",
  "group": "scripts"
}
```

---

### Obter Item

**Função:** `getItem`

**Descrição:** Obtém um item específico de uma lista SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"getItem\",\"list_id\":\"{list_id}\",\"item_id\":\"{item_id}\",\"session\":\"o365\",\"var_\":\"item\"}",
  "module": "getItem",
  "group": "scripts"
}
```

---

### Criar Item

**Função:** `createItem`

**Descrição:** Cria um novo item em uma lista SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"createItem\",\"list_id\":\"{list_id}\",\"data\":\"{dados_item}\",\"session\":\"o365\",\"var_\":\"novo_item\"}",
  "module": "createItem",
  "group": "scripts"
}
```

---

### Excluir Item

**Função:** `deleteItem`

**Descrição:** Exclui um item de uma lista SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"deleteItem\",\"list_id\":\"{list_id}\",\"item_id\":\"{item_id}\",\"session\":\"o365\"}",
  "module": "deleteItem",
  "group": "scripts"
}
```

---

### Actualizar Item

**Função:** `updateItem`

**Descrição:** Atualiza um item em uma lista SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"updateItem\",\"list_id\":\"{list_id}\",\"item_id\":\"{item_id}\",\"data\":\"{dados}\",\"session\":\"o365\",\"var_\":\"update_result\"}",
  "module": "updateItem",
  "group": "scripts"
}
```

---

### Obter bibliotecas de documentos

**Função:** `getDocumentLibraries`

**Descrição:** Obtém as bibliotecas de documentos de um site SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"getDocumentLibraries\",\"site_id\":\"{site_id}\",\"session\":\"o365\",\"var_\":\"bibliotecas\"}",
  "module": "getDocumentLibraries",
  "group": "scripts"
}
```

---

### Obter documentos

**Função:** `documentsList`

**Descrição:** Obtém a lista de documentos de uma biblioteca SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"documentsList\",\"library_id\":\"{library_id}\",\"session\":\"o365\",\"var_\":\"documentos\"}",
  "module": "documentsList",
  "group": "scripts"
}
```

---

### Carregar documentos

**Função:** `upload_item`

**Descrição:** Faz upload de um documento para uma biblioteca SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"upload_item\",\"file_path\":\"C:/arquivo.pdf\",\"library_id\":\"{library_id}\",\"session\":\"o365\",\"var_\":\"upload_result\"}",
  "module": "upload_item",
  "group": "scripts"
}
```

---

### Baixe ou modifique o documento

**Função:** `modify_item`

**Descrição:** Baixa ou modifica um documento na biblioteca SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"modify_item\",\"item_id\":\"{item_id}\",\"session\":\"o365\",\"var_\":\"doc_result\"}",
  "module": "modify_item",
  "group": "scripts"
}
```

---

### Criar pasta do SharePoint

**Função:** `createFolderSharepoint`

**Descrição:** Cria uma pasta em uma biblioteca do SharePoint.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"O365\",\"module\":\"createFolderSharepoint\",\"library_id\":\"{library_id}\",\"folder_name\":\"Nova Pasta\",\"session\":\"o365\",\"var_\":\"nova_pasta\"}",
  "module": "createFolderSharepoint",
  "group": "scripts"
}
```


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
