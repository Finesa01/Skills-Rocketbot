---
name: rocketbot-native-email
description: Referência dos comandos nativos do grupo email no Rocketbot Studio. Use quando o bot precisar enviar
  e-mails via SMTP, listar/ler e-mails via IMAP (todos ou não lidos), e ler e-mail por ID com download de anexos.
  Requer configuração prévia do servidor com configemail. Para Office 365 ou Exchange com OAuth, verifique módulos
  adicionais.
---

# Comandos Nativos: Email

Grupo: `email` | Total: 5 comandos

Envio e recebimento de e-mails via SMTP/IMAP com suporte a SSL.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor ou JSON string>",
  "group": "email",
  "id": "<uuid>",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

## Comandos

### Configurar Servidor de E-mail

**Father:** `configemail`
**Descrição:** Configura o servidor SMTP (envio) e IMAP (recebimento) com SSL. Deve ser executado antes dos outros comandos de e-mail.

**Parâmetros:** Configurados via formulário no Studio (host SMTP, porta, usuário, senha, host IMAP).

**Exemplo JSON:**
```json
{
  "father": "configemail",
  "command": "{\"smtp_host\": \"smtp.gmail.com\", \"smtp_port\": \"587\", \"user\": \"{email_usuario}\", \"password\": \"{senha_email}\", \"imap_host\": \"imap.gmail.com\"}",
  "group": "email",
  "id": "k1l2m3n4-0001",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Enviar E-mail SMTP

**Father:** `sendemail`
**Descrição:** Envia um e-mail via SMTP. Requer configuração prévia com `configemail`.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Dados do e-mail | `command` | string JSON | Sim | JSON com `to`, `msg`, `subject` e opcionalmente `attachment` |

**Estrutura do command:**
```json
{"to": "destinatario@empresa.com", "msg": "Corpo do e-mail", "subject": "Assunto", "attachment": "C:/bot/arquivo.pdf"}
```

**Exemplo JSON:**
```json
{
  "father": "sendemail",
  "command": "{\"to\": \"{email_destinatario}\", \"msg\": \"Olá, segue o relatório do dia {data_hoje}.\", \"subject\": \"Relatório Diário - {data_hoje}\", \"attachment\": \"C:/bot/relatorios/relatorio_{data_hoje}.xlsx\"}",
  "group": "email",
  "id": "k1l2m3n4-0002",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Listar Todos os E-mails IMAP

**Father:** `getallemail`
**Descrição:** Obtém a lista de IDs de todos os e-mails via IMAP. Suporta filtros como `SUBJECT "texto"`.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Filtro | `command` | string | Não | Ex: `SUBJECT "COMPRA*"`, `FROM "remetente@empresa.com"` |
| Variável resultado | `getvar` | string | Não | Lista de IDs dos e-mails |

**Exemplo JSON:**
```json
{
  "father": "getallemail",
  "command": "SUBJECT \"Pedido\"",
  "getvar": "{lista_ids_email}",
  "group": "email",
  "id": "k1l2m3n4-0003",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Listar E-mails Não Lidos

**Father:** `getunreademail`
**Descrição:** Obtém a lista de IDs dos e-mails não lidos via IMAP. Suporta filtros adicionais.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Filtro | `command` | string | Não | Filtro IMAP adicional |
| Variável resultado | `getvar` | string | Não | Lista de IDs dos e-mails não lidos |

**Exemplo JSON:**
```json
{
  "father": "getunreademail",
  "command": "",
  "getvar": "{emails_nao_lidos}",
  "group": "email",
  "id": "k1l2m3n4-0004",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Ler E-mail por ID

**Father:** `reademail`
**Descrição:** Lê o conteúdo completo de um e-mail pelo ID IMAP e salva em variável. Faz download dos anexos.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do e-mail | `command` | string | Sim | ID IMAP do e-mail |
| Pasta de anexos | `command_2` | string | Não | Pasta local para baixar os anexos |
| Variável resultado | `getvar` | string | Não | Dict com `from`, `subject`, `body`, `attachments` |

**Exemplo JSON:**
```json
{
  "father": "reademail",
  "command": "{id_email_atual}",
  "command_2": "C:/bot/anexos",
  "getvar": "{conteudo_email}",
  "group": "email",
  "id": "k1l2m3n4-0005",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

**Padrão de uso completo (listar + iterar + ler):**
```json
// 1. configemail → configurar servidor
// 2. getunreademail → {lista_ids}
// 3. for {lista_ids} →
//    4. reademail {item} → {email_dados}
//    5. execScriptPython → processar email_dados
```


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

### Configurar servidor
- **father:** `configemail`
- **Descrição:** Configura os servidores SMTP e IMAP com SSL.
- **Parâmetros:**
  - `smtp_server`, `smtp_port` — Servidor e porta SMTP
  - `imap_server`, `imap_port` — Servidor e porta IMAP
  - `user`, `pass_` — Credenciais

### Enviar E-mail SMTP
- **father:** `sendemail`
- **Parâmetros:**
  - `to_` — Destinatário(s)
  - `subject` — Assunto
  - `body` — Corpo do e-mail
  - `attached` — Arquivo anexo (opcional)
  - `var_` — Resultado

### Listar todos os e-mails IMAP
- **father:** `getallemail`
- **Descrição:** Retorna lista de IDs de todos os e-mails.
- **Parâmetros:** `var_`

### Listar novos e-mails IMAP
- **father:** `getunreademail`
- **Descrição:** Retorna IDs de e-mails não lidos.
- **Parâmetros:** `var_`

### Ler e-mail por ID IMAP
- **father:** `reademail`
- **Descrição:** Lê e-mail por ID e salva em variável.
- **Parâmetros:**
  - `id_` — ID do e-mail
  - `att_folder` — Pasta para baixar anexos
  - `var_`

## Exemplo de Uso

```json
{"father":"configemail","command":"configemail","smtp_server":"smtp.gmail.com","smtp_port":"587","imap_server":"imap.gmail.com","imap_port":"993","user":"{email}","pass_":"{senha}"}
{"father":"sendemail","command":"sendemail","to_":"destino@exemplo.com","subject":"Relatório Automático","body":"Segue o relatório em anexo.","attached":"C:/relatorio.pdf"}
```

---

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.
> Ao usar comandos deste grupo, registre observações, erros encontrados e boas práticas descobertas.

### Padrões Observados
<!-- [DATA] - [Observação sobre comportamento ou padrão de uso] -->
_(vazio — será preenchido com o uso)_

### Erros Comuns e Soluções
<!-- [DATA] - [Erro] → [Solução] -->
_(vazio — será preenchido com o uso)_

### Melhores Práticas
<!-- [DATA] - [Dica ou boa prática descoberta] -->
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
<!-- [DATA] - [O que mudou nesta skill] -->
_(vazio — será preenchido com o uso)_
