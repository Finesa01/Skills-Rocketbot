---
name: rocketbot-email-advanced
description: Referência de comandos do módulo Rocketbot emailAdvanced. Use quando o bot precisar de funcionalidades
  avançadas de e-mail via IMAP/SMTP genérico, incluindo envio com HTML e múltiplos anexos, mover e-mails, ler todos
  os dados, marcar como não lido, listar pastas, conectar manualmente via IMAP/SMTP, validar endereços e reencaminhar
  e-mails. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: emailAdvanced

**Versão:** 3.5.5 | **Plataformas:** Windows, Mac, Linux, Docker

Módulo com opções avançadas para manipulação de emails. Conecta a qualquer servidor IMAP/SMTP com suporte a HTML, múltiplos anexos e validação.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Enviar email avançado

**Função:** `sendEmail`

**Descrição:** Envia e-mail com formato HTML, CC e múltiplos arquivos.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Para | `to` | input | Sim | Destinatário(s) separados por vírgula |
| Cc | `cc` | input | Não | Cópia |
| Remetente | `from` | input | Não | Endereço do remetente |
| Cópia oculta | `bcc` | input | Não | Cópia oculta |
| Assunto | `subject` | input | Sim | Assunto do e-mail |
| Mensagem | `msg` | textarea | Sim | Corpo do e-mail (suporta HTML) |
| Anexo | `path` | file_select | Não | Arquivo a anexar |
| Múltiplos anexos | `folder` | folder_select | Não | Pasta com vários arquivos a anexar |
| Timeout | `timeout` | input | Não | Tempo limite de envio |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"sendEmail\",\"to\":\"dest@email.com\",\"cc\":\"\",\"from\":\"\",\"bcc\":\"\",\"subject\":\"Relatório Diário\",\"msg\":\"<h1>Olá!</h1><p>Segue o relatório.</p>\",\"path\":\"C:/relatorio.pdf\",\"folder\":\"\",\"timeout\":\"\"}",
  "module": "sendEmail",
  "group": "scripts"
}
```

---

### Mover email de pasta

**Função:** `MoveMail`

**Descrição:** Move um e-mail para outra pasta.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail |
| Pasta de origem | `from_` | input | Sim | Pasta de origem |
| Pasta de destino | `folder` | input | Sim | Pasta de destino |
| Variável resultado | `var` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"MoveMail\",\"id_\":\"{email_id}\",\"from_\":\"inbox\",\"folder\":\"Processados\",\"var\":\"move_result\"}",
  "module": "MoveMail",
  "group": "scripts"
}
```

---

### Obter todos os emails

**Função:** `getEmails`

**Descrição:** Obtém todos os e-mails de uma pasta com opção de filtro.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Filtro | `filter` | input | Não | Filtro IMAP (ex: SUBJECT "Test") |
| Pasta | `folder` | input | Não | Nome da pasta (ex: inbox) |
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista de IDs |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"getEmails\",\"filter\":\"SUBJECT \\\"Relatório\\\"\",\"folder\":\"inbox\",\"result\":\"lista_emails\"}",
  "module": "getEmails",
  "group": "scripts"
}
```

---

### Leia todos os dados do email

**Função:** `LeerTodo`

**Descrição:** Lê todos os dados de um e-mail (metadados, corpo e baixa anexos).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_correo` | input | Sim | ID do e-mail |
| Pasta | `folder` | input | Não | Pasta do e-mail |
| Variável resultado | `result` | input | Sim | Variável onde salvar os dados |
| Pasta salvar e-mail | `path_mail` | folder_select | Não | Pasta para salvar o arquivo .eml |
| Pasta anexos | `path_attachment` | folder_select | Não | Pasta para salvar os anexos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"LeerTodo\",\"id_correo\":\"{email_id}\",\"folder\":\"inbox\",\"result\":\"dados_email\",\"path_mail\":\"C:/Emails\",\"path_attachment\":\"C:/Anexos\"}",
  "module": "LeerTodo",
  "group": "scripts"
}
```

---

### Marcar email como não lido

**Função:** `MarkUnread`

**Descrição:** Marca um e-mail como não lido pelo ID.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_correo` | input | Sim | ID do e-mail |
| Pasta | `folder` | input | Não | Pasta do e-mail |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"MarkUnread\",\"id_correo\":\"{email_id}\",\"folder\":\"inbox\"}",
  "module": "MarkUnread",
  "group": "scripts"
}
```

---

### Listar pastas

**Função:** `ListFolder`

**Descrição:** Lista todas as pastas do servidor de e-mails.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista de pastas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"ListFolder\",\"result\":\"pastas_email\"}",
  "module": "ListFolder",
  "group": "scripts"
}
```

---

### Conectar Imap

**Função:** `ConnectImap`

**Descrição:** Conecta ao servidor IMAP (usar apenas se o comando nativo não funcionar).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Usuário | `user` | input | Sim | Endereço de e-mail |
| Senha | `pass` | input | Sim | Senha |
| Servidor | `host` | input | Sim | Host IMAP |
| Porta | `port` | input | Sim | Porta IMAP |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado |
| Conexão SSL | `ssl` | checkbox | Não | Usar SSL |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"ConnectImap\",\"user\":\"{email}\",\"pass\":\"{senha}\",\"host\":\"imap.gmail.com\",\"port\":\"993\",\"result\":\"imap_conn\",\"ssl\":true}",
  "module": "ConnectImap",
  "group": "scripts"
}
```

---

### Conectar SMTP

**Função:** `ConnectSmtp`

**Descrição:** Conecta ao servidor SMTP (usar apenas se o comando nativo não funcionar).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Usuário | `user` | input | Sim | Endereço de e-mail |
| Senha | `pass` | input | Sim | Senha |
| Servidor | `host` | input | Sim | Host SMTP |
| Porta | `port` | input | Sim | Porta SMTP |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado |
| Conexão SSL | `ssl` | checkbox | Não | Usar SSL |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"ConnectSmtp\",\"user\":\"{email}\",\"pass\":\"{senha}\",\"host\":\"smtp.gmail.com\",\"port\":\"587\",\"result\":\"smtp_conn\",\"ssl\":true}",
  "module": "ConnectSmtp",
  "group": "scripts"
}
```

---

### Validar email

**Função:** `validate_email`

**Descrição:** Valida se um e-mail tem formato válido.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Email | `email` | input | Sim | Endereço de e-mail a validar |
| Variável resultado | `result` | input | Sim | Variável onde salvar True ou False |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"validate_email\",\"email\":\"{endereco_email}\",\"result\":\"email_valido\"}",
  "module": "validate_email",
  "group": "scripts"
}
```

---

### Reenviar email por ID

**Função:** `forward`

**Descrição:** Reencaminha um e-mail pelo ID.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `id_` | input | Sim | ID do e-mail a reencaminhar |
| Pasta | `folder` | input | Não | Pasta onde está o e-mail |
| Email destino | `email` | input | Sim | Endereço de destino |
| Assunto | `subject` | input | Não | Assunto (opcional) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"emailAdvanced\",\"module\":\"forward\",\"id_\":\"{email_id}\",\"folder\":\"inbox\",\"email\":\"outro@email.com\",\"subject\":\"Fwd: Assunto\"}",
  "module": "forward",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 3.5.5
- **Autor:** Jose Gonzalez
- **Repositório:** https://github.com/rocketbot-cl/emailAdvanced
- **Market:** https://market.rocketbot.com/module/emailAdvanced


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
