---
name: rocketbot-orchestrator-framework
description: Referência de comandos do módulo Rocketbot Orchestrator_Framework. Use quando o bot precisar se integrar
  com o Rocketbot NOC (Orchestrator) para gerenciar tarefas, transações, enviar logs, alertas e verificar sinais
  de parada do framework. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: Orchestrator_Framework

**Versão:** 1.4.4 | **Plataformas:** Windows, Mac, Linux, Docker

Trabalha com tarefas e transações, logs, alertas e sinais de parada. Integração com o Rocketbot NOC para orquestração de processos RPA.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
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
| URL Servidor | `server_url` | input | Sim | URL do servidor NOC (ex: https://roc.myrb.io/) |
| API KEY | `apikey` | input | Sim | Chave de API do NOC |
| Variável resultado | `result` | input | Sim | Variável onde salvar o resultado do login |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"Login\",\"server_url\":\"https://roc.myrb.io/\",\"apikey\":\"{noc_apikey}\",\"result\":\"noc_session\"}",
  "module": "Login",
  "group": "scripts"
}
```

---

### Obter processos

**Função:** `GetProcesses`

**Descrição:** Obtém todos os processos do NOC.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista de processos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"GetProcesses\",\"result\":\"processos\"}",
  "module": "GetProcesses",
  "group": "scripts"
}
```

---

### Obter Tarefas

**Função:** `GetTasks`

**Descrição:** Obtém tarefas de um processo específico.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Process Token | `process_token` | input | Sim | Token do processo (ex: LGPS8DYPJCAVECEF) |
| Variável resultado | `result` | input | Sim | Variável onde salvar as tarefas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"GetTasks\",\"process_token\":\"{process_token}\",\"result\":\"tarefas\"}",
  "module": "GetTasks",
  "group": "scripts"
}
```

---

### Criar Tarefa

**Função:** `AddTask`

**Descrição:** Adiciona uma nova tarefa ao processo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Process Token | `process_token` | input | Sim | Token do processo |
| Task Key | `key` | input | Sim | Chave identificadora da tarefa |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"AddTask\",\"process_token\":\"{process_token}\",\"key\":\"minha_tarefa\",\"result\":\"nova_tarefa\"}",
  "module": "AddTask",
  "group": "scripts"
}
```

---

### Estabelecer Prioridade

**Função:** `PriorityTask`

**Descrição:** Estabelece a prioridade de uma tarefa.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Process Token | `process_token` | input | Sim | Token do processo |
| Task Key | `task_key` | input | Sim | Chave da tarefa |
| Prioridade | `priority` | select | Sim | `0` (Very Low), `1` (Low), `2` (Medium), `3` (High) |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"PriorityTask\",\"process_token\":\"{process_token}\",\"task_key\":\"{task_key}\",\"priority\":2,\"result\":\"prioridade_result\"}",
  "module": "PriorityTask",
  "group": "scripts"
}
```

---

### Adicionar Transação

**Função:** `AddTransaction`

**Descrição:** Adiciona uma nova transação à tarefa.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Process Token | `process_token` | input | Sim | Token do processo |
| Task Key | `task_key` | input | Sim | Chave da tarefa |
| Transação | `transaction` | input | Sim | Dados da transação (array) |
| Tem Cabeçalhos | `headers` | checkbox | Não | Marcar se o array tem cabeçalhos |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"AddTransaction\",\"process_token\":\"{process_token}\",\"task_key\":\"{task_key}\",\"transaction\":\"[['Header1', 'Header2'],[1, 2]]\",\"headers\":true,\"result\":\"transaction_result\"}",
  "module": "AddTransaction",
  "group": "scripts"
}
```

---

### Adicionar várias Transações

**Função:** `AddTransactions`

**Descrição:** Adiciona múltiplas transações de uma vez.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Process Token | `process_token` | input | Sim | Token do processo |
| Task Key | `task_key` | input | Sim | Chave da tarefa |
| Transações | `transactions` | input | Sim | Array com múltiplas transações |
| Tem Cabeçalhos | `headers` | checkbox | Não | Marcar se tem cabeçalhos |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"AddTransactions\",\"process_token\":\"{process_token}\",\"task_key\":\"{task_key}\",\"transactions\":\"{lista_transacoes}\",\"headers\":true,\"result\":\"transactions_result\"}",
  "module": "AddTransactions",
  "group": "scripts"
}
```

---

### Obter transações não processadas

**Função:** `GetUnprocessedTransactions`

**Descrição:** Obtém todas as transações não processadas de uma tarefa.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Process Token | `process_token` | input | Sim | Token do processo |
| Task Key | `task_key` | input | Sim | Chave da tarefa |
| Variável resultado | `result` | input | Sim | Variável onde salvar as transações |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"GetUnprocessedTransactions\",\"process_token\":\"{process_token}\",\"task_key\":\"{task_key}\",\"result\":\"transacoes_pendentes\"}",
  "module": "GetUnprocessedTransactions",
  "group": "scripts"
}
```

---

### Definir estado

**Função:** `SetStatus`

**Descrição:** Altera o estado de uma transação.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Process Token | `process_token` | input | Sim | Token do processo |
| Task Key | `task_key` | input | Sim | Chave da tarefa |
| Transaction ID | `transaction_id` | input | Sim | ID da transação |
| Estado | `status_` | select | Sim | `0` (Pending), `1` (Running), `2` (Finished), `3` (Error) |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"SetStatus\",\"process_token\":\"{process_token}\",\"task_key\":\"{task_key}\",\"transaction_id\":\"{transaction_id}\",\"status_\":2,\"result\":\"status_result\"}",
  "module": "SetStatus",
  "group": "scripts"
}
```

---

### Enviar alerta

**Função:** `SendAlert`

**Descrição:** Envia uma mensagem de alerta para os e-mails definidos no processo do orquestrador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Process Token | `process_token` | input | Sim | Token do processo |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado |
| Mensagem | `message` | textarea | Sim | Mensagem de alerta |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"SendAlert\",\"process_token\":\"{process_token}\",\"result\":\"alert_result\",\"message\":\"Erro crítico detectado no processo!\"}",
  "module": "SendAlert",
  "group": "scripts"
}
```

---

### Enviar log personalizado

**Função:** `SendLog`

**Descrição:** Envia um log personalizado ao NOC.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Instância do processo | `process_instance` | input | Sim | Chave de instância do processo |
| Process Token | `process_token` | input | Sim | Token do processo |
| Mensagem | `message` | textarea | Sim | Mensagem de log |
| Tipo | `type_` | select | Sim | `info`, `warning` ou `error` |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"SendLog\",\"process_instance\":\"{instance_key}\",\"process_token\":\"{process_token}\",\"message\":\"Processando item 15 de 100\",\"type_\":\"info\"}",
  "module": "SendLog",
  "group": "scripts"
}
```

---

### Parar Framework

**Função:** `ShouldStop`

**Descrição:** Verifica se o framework deve parar (ou envia ordem de parar).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Instância do processo | `process_instance` | input | Sim | Chave de instância do processo |
| Process Token | `process_token` | input | Sim | Token do processo |
| Variável resultado | `result` | input | Sim | Variável onde salvar resultado (True/False) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Orchestrator_Framework\",\"module\":\"ShouldStop\",\"process_instance\":\"{instance_key}\",\"process_token\":\"{process_token}\",\"result\":\"deve_parar\"}",
  "module": "ShouldStop",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.4.4
- **Autor:** Juan Siro
- **Repositório:** https://github.com/rocketbot-cl/Orchestrator_Framework
- **Market:** https://market.rocketbot.com/module/Orchestrator_Framework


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
