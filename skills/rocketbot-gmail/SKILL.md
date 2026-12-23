---
name: rocketbot-gmail
description: Referência de comandos do módulo Rocketbot gmail_. Use quando o bot precisar automatizar o Gmail via
  IMAP/SMTP, incluindo configurar servidor, enviar e-mails, listar todos ou não lidos, listar etiquetas (labels),
  ler e-mails por ID, extrair tabelas de e-mails, responder, criar labels, mover, marcar como não lido, encaminhar
  e baixar anexos. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: gmail_

**Versão:** 1.13.17 | **Plataformas:** Windows, Mac, Linux, Docker

Módulo para realizar ações no Gmail. Automação completa do Gmail via IMAP/SMTP.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Configuração do servidor

**Função:** `conf_mail`

**Descrição:** Habilita a execução dos outros comandos, configurando o servidor com o e-mail e senha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Usuário | `from` | input | Sim | Endereço Gmail (ex: user@gmail.com) |
| Senha | `password` | input | Sim | Senha do Gmail (ou senha de app) |
| Conexão SSL | `ssl` | checkbox | Não | Usar SSL (recomendado) |
| Variável resultado | `var_` | input | Sim | Variável onde salvar resultado da conexão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"conf_mail\",\"from\":\"{gmail_email}\",\"password\":\"{gmail_senha}\",\"ssl\":true,\"var_\":\"gmail_conn\"}",
  "module": "conf_mail",
  "group": "scripts"
}
```

---

### Enviar email

**Função:** `send_mail`

**Descrição:** Envia um e-mail via Gmail. Deve configurar o servidor antes.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| De | `from_name` | input | Não | Nome do remetente |
| Para | `to` | input | Sim | Destinatário(s) separados por vírgula |
| Cópia | `cc` | input | Não | Cópia |
| Cópia Oculta | `bcc` | input | Não | Cópia oculta |
| Assunto | `subject` | input | Sim | Assunto do e-mail |
| Corpo | `body` | textarea | Sim | Corpo do e-mail (suporta HTML) |
| Arquivo Anexo | `attached_file` | file_select | Não | Arquivo a anexar |
| Pasta de Anexos | `attached_folder` | folder_select | Não | Pasta com múltiplos arquivos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"send_mail\",\"from_name\":\"Bot Rocketbot\",\"to\":\"dest@email.com\",\"cc\":\"\",\"bcc\":\"\",\"subject\":\"Relatório Automático\",\"body\":\"Segue o relatório em anexo.\",\"attached_file\":\"C:/relatorio.pdf\",\"attached_folder\":\"\"}",
  "module": "send_mail",
  "group": "scripts"
}
```

---

### Listar todos os e-mails

**Função:** `get_mail`

**Descrição:** Lista todos os e-mails, podendo especificar um filtro.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Filtro | `filtro` | input | Não | Filtro IMAP (ex: SUBJECT "Example text") |
| Pasta | `folder` | input | Não | Label/pasta Gmail |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a lista de IDs |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"get_mail\",\"filtro\":\"SUBJECT \\\"Relatório\\\"\",\"folder\":\"inbox\",\"var_\":\"lista_emails\"}",
  "module": "get_mail",
  "group": "scripts"
}
```

---

### Listar e-mails não lidos

**Função:** `get_unread`

**Descrição:** Lista todos os e-mails não lidos, podendo especificar um filtro.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Filtro | `filtro` | input | Não | Filtro IMAP |
| Label | `folder` | input | Não | Label Gmail (ex: [Gmail]/All) |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"get_unread\",\"filtro\":\"\",\"folder\":\"inbox\",\"var_\":\"emails_nao_lidos\"}",
  "module": "get_unread",
  "group": "scripts"
}
```

---

### Listar etiquetas

**Função:** `list_all_labels`

**Descrição:** Lista todas as etiquetas (labels) na conta do Gmail.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `var_` | input | Sim | Variável onde salvar a lista de labels |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"list_all_labels\",\"var_\":\"labels_gmail\"}",
  "module": "list_all_labels",
  "group": "scripts"
}
```

---

### Ler e-mail por ID

**Função:** `read_mail`

**Descrição:** Lê um e-mail pelo ID e obtém todos os dados, corpo da mensagem e anexos.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail |
| Label | `folder` | input | Não | Label/pasta do Gmail |
| Variável resultado | `var_` | input | Sim | Variável onde salvar os dados |
| Pasta para anexos | `att_folder` | folder_select | Não | Pasta para baixar os anexos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"read_mail\",\"id_\":\"{email_id}\",\"folder\":\"inbox\",\"var_\":\"dados_email\",\"att_folder\":\"C:/Anexos\"}",
  "module": "read_mail",
  "group": "scripts"
}
```

---

### Obter dados da tabela do e-mail por ID

**Função:** `get_tables`

**Descrição:** Lê um e-mail por ID e retorna uma lista dos dados das tabelas do corpo do e-mail.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail |
| Variável resultado | `var_` | input | Sim | Variável onde salvar as tabelas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"get_tables\",\"id_\":\"{email_id}\",\"var_\":\"tabelas_email\"}",
  "module": "get_tables",
  "group": "scripts"
}
```

---

### Responder e-mail para ID

**Função:** `reply_email`

**Descrição:** Responde a um e-mail pelo seu ID.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail a responder |
| Pasta | `folder` | input | Não | Label/pasta do Gmail |
| Corpo | `body` | input | Sim | Mensagem de resposta |
| Arquivo Anexo | `attached_file` | file_select | Não | Arquivo a anexar |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"reply_email\",\"id_\":\"{email_id}\",\"folder\":\"inbox\",\"body\":\"Obrigado pelo contato!\",\"attached_file\":\"\"}",
  "module": "reply_email",
  "group": "scripts"
}
```

---

### Criar etiqueta

**Função:** `create_folder`

**Descrição:** Cria uma etiqueta (label) no Gmail.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome da etiqueta | `folder_name` | input | Sim | Nome da nova etiqueta |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"create_folder\",\"folder_name\":\"Processados\"}",
  "module": "create_folder",
  "group": "scripts"
}
```

---

### Mover e-mail para etiqueta

**Função:** `move_mail`

**Descrição:** Move um e-mail para uma etiqueta. Requer o ID do e-mail e o nome da etiqueta.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail |
| Nome da etiqueta | `label_` | input | Sim | Nome da etiqueta de destino |
| Variável resultado | `var` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"move_mail\",\"id_\":\"{email_id}\",\"label_\":\"Processados\",\"var\":\"move_result\"}",
  "module": "move_mail",
  "group": "scripts"
}
```

---

### Marcar e-mail como não lido

**Função:** `markAsUnread`

**Descrição:** Marca um e-mail como não lido pelo ID.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail |
| Pasta | `folder` | input | Não | Label/pasta do e-mail |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"markAsUnread\",\"id_\":\"{email_id}\",\"folder\":\"inbox\"}",
  "module": "markAsUnread",
  "group": "scripts"
}
```

---

### Reenviar e-mail para ID

**Função:** `forward`

**Descrição:** Reencaminha um e-mail pelo ID para o(s) destinatário(s) indicados.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail |
| Email | `email` | input | Sim | E-mail de destino |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"forward\",\"id_\":\"{email_id}\",\"email\":\"outro@email.com\"}",
  "module": "forward",
  "group": "scripts"
}
```

---

### Baixar anexos para ID

**Função:** `get_attachments`

**Descrição:** Baixa os anexos de um e-mail e os salva em uma pasta.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail |
| Label | `folder` | input | Não | Label Gmail |
| Extensões | `extensions` | input | Não | Extensões a filtrar (ex: pdf,jpg,xlsx) |
| Pasta para anexos | `att_folder` | folder_select | Sim | Pasta onde salvar os anexos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"get_attachments\",\"id_\":\"{email_id}\",\"folder\":\"inbox\",\"extensions\":\"pdf,xlsx\",\"att_folder\":\"C:/Anexos\"}",
  "module": "get_attachments",
  "group": "scripts"
}
```

---

### Fechar conexão

**Função:** `close`

**Descrição:** Fecha a conexão com o servidor Gmail.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"gmail_\",\"module\":\"close\"}",
  "module": "close",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.13.17
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/gmail_
- **Market:** https://market.rocketbot.com/module/gmail_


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
