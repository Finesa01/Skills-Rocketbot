---
name: rocketbot-xperience
description: Referência de comandos do módulo Rocketbot Xperience. Use quando o bot precisar interagir com formulários
  do Rocketbot Xperience, incluindo login no NOC, obter filas de trabalho, ler dados de formulários, atualizar status,
  baixar arquivos enviados por usuários, retornar mensagens e buscar dados em formulários. Inclui todos os parâmetros
  e estrutura JSON de cada comando.
---

# Módulo: Xperience

**Versão:** 2.2.6 | **Plataformas:** Windows, Mac, Linux, Docker

Módulo para trabalhar com formulários do Rocketbot Xperience. Integração com filas de trabalho geradas por formulários do NOC.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Login NOC

**Função:** `Login`

**Descrição:** Faz login no NOC usando uma das opções: arquivo noc.ini, API Key ou credenciais.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL Servidor | `server_url` | input | Sim | URL do servidor NOC |
| Proxies | `proxies` | input | Não | Endereço de proxy (ex: http://00.00.000.000:0000) |
| Usuário proxy | `user_proxies` | input | Não | Usuário do proxy |
| Senha proxy | `pass_proxies` | input | Não | Senha do proxy |
| Não verificar SSL | `verify` | checkbox | Não | Marcar para não verificar certificado SSL |
| Variável resultado | `var_` | input | Sim | Variável onde salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"Login\",\"server_url\":\"https://roc.myrb.io/\",\"proxies\":\"\",\"user_proxies\":\"\",\"pass_proxies\":\"\",\"verify\":false,\"var_\":\"xp_session\"}",
  "module": "Login",
  "group": "scripts"
}
```

---

### Obter fila de trabalho de Formulários

**Função:** `GetForm`

**Descrição:** Obtém as filas de trabalho de um formulário Xperience.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Form Token | `token` | input | Sim | Token do formulário Xperience |
| Variável resultado | `result` | input | Sim | Variável onde salvar as filas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"GetForm\",\"token\":\"{form_token}\",\"result\":\"filas_trabalho\"}",
  "module": "GetForm",
  "group": "scripts"
}
```

---

### Obter fila de trabalho bloqueada de Formulários

**Função:** `GetQueuesLocked`

**Descrição:** Obtém as filas de trabalho bloqueadas de um formulário.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Form Token | `token` | input | Sim | Token do formulário |
| Variável resultado | `result` | input | Sim | Variável onde salvar as filas bloqueadas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"GetQueuesLocked\",\"token\":\"{form_token}\",\"result\":\"filas_bloqueadas\"}",
  "module": "GetQueuesLocked",
  "group": "scripts"
}
```

---

### Obter todos os dados de formulário

**Função:** `GetFormData`

**Descrição:** Obtém todos os dados de formulário da fila de trabalho. Retorna dados em formato de dicionário.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da fila | `id_` | input | Sim | ID da fila de trabalho |
| Form Token | `token_` | input | Sim | Token do formulário |
| Autocompletar variáveis | `set_var_name` | checkbox | Não | Marcar para preencher automaticamente variáveis com os nomes dos campos |
| Variável resultado | `result` | input | Sim | Variável onde salvar os dados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"GetFormData\",\"id_\":\"{queue_id}\",\"token_\":\"{form_token}\",\"set_var_name\":true,\"result\":\"dados_formulario\"}",
  "module": "GetFormData",
  "group": "scripts"
}
```

---

### Baixar arquivo

**Função:** `DownloadFile`

**Descrição:** Baixa um arquivo enviado em um formulário Xperience.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID da fila | `id_` | input | Sim | ID da fila de trabalho |
| Arquivo | `download_` | input | Sim | Caminho do arquivo no orchestrator |
| Salvar arquivo em | `save_` | file_new | Sim | Caminho local para salvar |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"DownloadFile\",\"id_\":\"{queue_id}\",\"download_\":\"orchestrator/arquivo.pdf\",\"save_\":\"C:/Downloads/arquivo.pdf\"}",
  "module": "DownloadFile",
  "group": "scripts"
}
```

---

### Atualizar estado da fila Form

**Função:** `SetStatus`

**Descrição:** Altera o estado da fila de trabalho de um formulário.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Estado | `status_` | select | Sim | `done`, `lock` ou `undone` |
| ID da fila | `id_` | input | Sim | ID da fila de trabalho |
| Variável resultado | `result_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"SetStatus\",\"status_\":\"done\",\"id_\":\"{queue_id}\",\"result_\":\"status_result\"}",
  "module": "SetStatus",
  "group": "scripts"
}
```

---

### Return Message to Xperience

**Função:** `setXperience`

**Descrição:** Retorna uma mensagem para o formulário Xperience.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Token Xperience | `xperience` | input | Sim | Token Xperience (variável {xperience}) |
| Mensagem | `extradata` | input | Sim | Mensagem a retornar ao formulário |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"setXperience\",\"xperience\":\"{xperience}\",\"extradata\":\"Processo concluído com sucesso!\"}",
  "module": "setXperience",
  "group": "scripts"
}
```

---

### Envie um arquivo para o Xperience

**Função:** `SendFile`

**Descrição:** Envia um arquivo para o formulário Xperience quando a opção SEND API do formulário estiver ativa.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Token Xperience | `xperience` | input | Sim | Token Xperience |
| Arquivo | `path` | file_select | Sim | Arquivo a enviar |
| Variável resultado | `res` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"SendFile\",\"xperience\":\"{xperience}\",\"path\":\"C:/relatorio.pdf\",\"res\":\"send_result\"}",
  "module": "SendFile",
  "group": "scripts"
}
```

---

### Pesquisar dados no formulário

**Função:** `SearchInForm`

**Descrição:** Pesquisa dados em um formulário Xperience.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Form Token | `token_` | input | Sim | Token do formulário |
| ID do input | `data_name` | input | Sim | ID do campo a buscar |
| Valor a buscar | `search_value` | input | Sim | Valor de busca |
| Autocompletar variáveis | `autocomplete` | checkbox | Não | Preencher variáveis automaticamente |
| Bloquear fila | `lock_form` | checkbox | Não | Bloquear a fila do formulário |
| Variável resultado | `result` | input | Sim | Variável onde salvar os resultados |
| ID da fila | `result_id` | input | Não | Variável onde salvar o ID da fila |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"SearchInForm\",\"token_\":\"{form_token}\",\"data_name\":\"CPF\",\"search_value\":\"{cpf_busca}\",\"autocomplete\":true,\"lock_form\":true,\"result\":\"form_result\",\"result_id\":\"queue_id\"}",
  "module": "SearchInForm",
  "group": "scripts"
}
```

---

### Obter todas as filas de trabalho

**Função:** `GetAllQueues`

**Descrição:** Obtém as filas de trabalho de todos os formulários em um intervalo de datas.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| De data | `from_` | input | Sim | Data início (formato: 2024-01-01) |
| A data | `to_` | input | Sim | Data fim (formato: 2024-01-31) |
| Variável resultado | `result` | input | Sim | Variável onde salvar as filas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Xperience\",\"module\":\"GetAllQueues\",\"from_\":\"2024-01-01\",\"to_\":\"2024-01-31\",\"result\":\"todas_filas\"}",
  "module": "GetAllQueues",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 2.2.6
- **Autor:** Jose Gonzalez
- **Repositório:** https://github.com/rocketbot-cl/Xperience
- **Market:** https://market.rocketbot.com/module/Xperience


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
