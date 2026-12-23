---
name: rocketbot-rocketlog
description: Referência de comandos do módulo Rocketbot RocketLog. Use quando o bot precisar enviar logs e alertas
  para o Rocketbot Orchestrator via arquivo .ini de configuração. Inclui todos os parâmetros e estrutura JSON de
  cada comando.
---

# Módulo: RocketLog

**Versão:** 1.3.0 | **Plataformas:** Windows, Mac, Linux, Docker

Module to send logs to Rocketbot Orchestrator and alerts to emails. Permite enviar logs e alertas ao NOC usando arquivo de configuração .ini.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"RocketLog\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Login NOC

**Função:** `Login`

**Descrição:** Faz login no NOC usando arquivo .ini de configuração.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo .ini | `ruta_` | file_select | Sim | Caminho para o arquivo de configuração .ini do NOC |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"RocketLog\",\"module\":\"Login\",\"ruta_\":\"C:/Rocketbot/noc.ini\"}",
  "module": "Login",
  "group": "scripts"
}
```

---

### Enviar log

**Função:** `SendLog`

**Descrição:** Envia um log personalizado ao NOC.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Token do processo | `token` | input | Sim | Token do processo no NOC |
| Mensagem | `log_` | input | Sim | Mensagem de log a enviar |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"RocketLog\",\"module\":\"SendLog\",\"token\":\"{process_token}\",\"log_\":\"Processando registro 15 de 100\"}",
  "module": "SendLog",
  "group": "scripts"
}
```

---

### Enviar Alerta

**Função:** `SendAlert`

**Descrição:** Envia um alerta para o e-mail configurado no processo do NOC.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Token do processo | `token` | input | Sim | Token do processo no NOC |
| Mensagem de alerta | `log_` | input | Sim | Mensagem de alerta |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"RocketLog\",\"module\":\"SendAlert\",\"token\":\"{process_token}\",\"log_\":\"Erro crítico: arquivo não encontrado!\"}",
  "module": "SendAlert",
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
