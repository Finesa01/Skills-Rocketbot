---
name: rocketbot-outlook365
description: Referência de comandos do módulo Rocketbot Outlook365. Use quando o bot precisar enviar, ler, responder,
  encaminhar ou gerenciar e-mails no Outlook via IMAP/SMTP, incluindo gerenciamento de pastas e anexos. Inclui todos
  os parâmetros e estrutura JSON de cada comando.
---

# Módulo: Outlook365

**Versão:** 1.10.2 | **Plataformas:** Windows, Mac, Linux, Docker

Envie, leia, responda e-mails e gerencie caixa de correio do Outlook. Conecta via IMAP/SMTP com suporte a HTML e anexos.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Configuração do Servidor

**Função:** `conf_mail`

**Descrição:** Configura a conexão com o servidor de e-mail Outlook.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Usuário | `from` | input | Sim | Endereço de e-mail (ex: user@example.com) |
| Timeout | `timeout` | input | Não | Tempo limite de conexão |
| Senha | `password` | input | Sim | Senha do e-mail |
| Sem conexão IMAP | `not_imap` | checkbox | Não | Marcar para não usar IMAP |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o resultado da conexão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"conf_mail\",\"from\":\"{email}\",\"timeout\":\"99\",\"password\":\"{senha}\",\"not_imap\":false,\"var_\":\"mail_conn\"}",
  "module": "conf_mail",
  "group": "scripts"
}
```

---

### Enviar Email

**Função:** `send_mail`

**Descrição:** Envia um e-mail, deve configurar o servidor antes.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Para | `to` | input | Sim | Destinatário(s), separados por vírgula |
| Cc | `cc` | input | Não | Cópia para |
| Bcc | `bcc` | input | Não | Cópia oculta |
| Assunto | `subject` | input | Sim | Assunto do e-mail |
| Corpo | `body` | textarea | Sim | Corpo do e-mail |
| Arquivo Anexo | `attached_file` | file_select | Não | Arquivo a anexar |
| Pasta de Anexos | `attached_folder` | folder_select | Não | Pasta com múltiplos anexos |
| Corpo em HTML | `has_html` | checkbox | Não | Marcar se o corpo contém HTML |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"send_mail\",\"to\":\"destinatario@email.com\",\"cc\":\"\",\"bcc\":\"\",\"subject\":\"Relatório Automático\",\"body\":\"<b>Olá!</b> Segue o relatório.\",\"attached_file\":\"C:/relatorio.pdf\",\"attached_folder\":\"\",\"has_html\":true}",
  "module": "send_mail",
  "group": "scripts"
}
```

---

### Lista todos os email

**Função:** `get_mail`

**Descrição:** Lista todos os e-mails, podendo especificar um filtro.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Filtro | `filtro` | input | Não | Filtro IMAP (ex: SUBJECT "COMPRA*") |
| Pasta | `folder` | input | Não | Nome da pasta (ex: inbox) |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a lista de IDs |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"get_mail\",\"filtro\":\"SUBJECT \\\"Relatório\\\"\",\"folder\":\"inbox\",\"var_\":\"lista_emails\"}",
  "module": "get_mail",
  "group": "scripts"
}
```

---

### Lista emails não lidos

**Função:** `get_unread`

**Descrição:** Lista e-mails não lidos, podendo especificar um filtro.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Filtro | `filtro` | input | Não | Filtro IMAP |
| Pasta | `folder` | input | Não | Nome da pasta (ex: inbox) |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"get_unread\",\"filtro\":\"\",\"folder\":\"inbox\",\"var_\":\"emails_nao_lidos\"}",
  "module": "get_unread",
  "group": "scripts"
}
```

---

### Ler email por ID

**Função:** `read_mail`

**Descrição:** Lê um e-mail pelo ID e obtém todos os dados, incluindo corpo e anexos.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do email | `id_` | input | Sim | ID do e-mail |
| Pasta | `folder` | input | Não | Pasta onde está o e-mail |
| Variável resultado | `var_` | input | Sim | Variável onde salvar os dados |
| Pasta para anexos | `att_folder` | folder_select | Não | Pasta para baixar anexos |
| Corpo em HTML | `not_parsed` | checkbox | Não | Marcar para receber corpo em HTML bruto |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"read_mail\",\"id_\":\"{email_id}\",\"folder\":\"inbox\",\"var_\":\"dados_email\",\"att_folder\":\"C:/Anexos\",\"not_parsed\":false}",
  "module": "read_mail",
  "group": "scripts"
}
```

---

### Criar Pasta

**Função:** `create_folder`

**Descrição:** Cria uma pasta na caixa de entrada do Outlook.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome da Pasta | `folder_name` | input | Sim | Nome da nova pasta |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"create_folder\",\"folder_name\":\"Processados\"}",
  "module": "create_folder",
  "group": "scripts"
}
```

---

### Mover email para pasta

**Função:** `move_mail`

**Descrição:** Move um e-mail para outra pasta.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do email | `id_` | input | Sim | ID do e-mail |
| Pasta de destino | `label_` | input | Sim | Nome da pasta destino |
| Pasta de origem | `from` | input | Não | Nome da pasta de origem |
| Variável resultado | `var` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"move_mail\",\"id_\":\"{email_id}\",\"label_\":\"Processados\",\"from\":\"inbox\",\"var\":\"move_result\"}",
  "module": "move_mail",
  "group": "scripts"
}
```

---

### Responder email por ID

**Função:** `reply_email`

**Descrição:** Responde a um e-mail pelo seu ID.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do email | `id_` | input | Sim | ID do e-mail a responder |
| Pasta | `folder` | input | Não | Pasta onde está o e-mail |
| Cc | `cc` | input | Não | Cópia para |
| Cópia oculta | `bcc` | input | Não | Cópia oculta |
| Corpo | `body` | textarea | Sim | Mensagem de resposta |
| Arquivo Anexo | `attached_file` | file_select | Não | Arquivo a anexar |
| Pasta de Anexos | `attached_folder` | folder_select | Não | Pasta com múltiplos arquivos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"reply_email\",\"id_\":\"{email_id}\",\"folder\":\"inbox\",\"cc\":\"\",\"bcc\":\"\",\"body\":\"Obrigado pelo contato!\",\"attached_file\":\"\",\"attached_folder\":\"\"}",
  "module": "reply_email",
  "group": "scripts"
}
```

---

### Encaminhar email por ID

**Função:** `forward`

**Descrição:** Encaminha um e-mail pelo seu ID.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do email | `id_` | input | Sim | ID do e-mail |
| Email | `email` | input | Sim | E-mail destino |
| Cc | `cc` | input | Não | Cópia para |
| Bcc | `bcc` | input | Não | Cópia oculta |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"forward\",\"id_\":\"{email_id}\",\"email\":\"outro@email.com\",\"cc\":\"\",\"bcc\":\"\"}",
  "module": "forward",
  "group": "scripts"
}
```

---

### Listar Pastas

**Função:** `list_folders`

**Descrição:** Retorna todas as pastas do Outlook.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `var` | input | Sim | Variável onde salvar a lista de pastas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"list_folders\",\"var\":\"pastas\"}",
  "module": "list_folders",
  "group": "scripts"
}
```

---

### Marcar email como não lido

**Função:** `markAsUnread`

**Descrição:** Marca um e-mail como não lido.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta | `folder` | input | Sim | Nome da pasta |
| ID do email | `id_` | input | Sim | ID do e-mail |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"markAsUnread\",\"folder\":\"inbox\",\"id_\":\"{email_id}\"}",
  "module": "markAsUnread",
  "group": "scripts"
}
```

---

### Baixar anexos por ID

**Função:** `get_attachments`

**Descrição:** Baixa os anexos de um e-mail pelo ID e salva na pasta especificada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do email | `id_` | input | Sim | ID do e-mail |
| Pasta | `folder` | input | Não | Pasta onde está o e-mail |
| Pasta para anexos | `att_folder` | folder_select | Sim | Pasta onde salvar os anexos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"get_attachments\",\"id_\":\"{email_id}\",\"folder\":\"inbox\",\"att_folder\":\"C:/Anexos\"}",
  "module": "get_attachments",
  "group": "scripts"
}
```

---

### Fechar Conexão

**Função:** `close`

**Descrição:** Fecha a conexão com o servidor de e-mail.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Outlook365\",\"module\":\"close\"}",
  "module": "close",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.10.2
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/Outlook365
- **Market:** https://market.rocketbot.com/module/Outlook365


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
