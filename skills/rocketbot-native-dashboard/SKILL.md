---
name: rocketbot-native-dashboard
description: Referência dos comandos nativos do grupo dashboard no Rocketbot Studio. Use quando o bot precisar autenticar
  no Rocketbot Dashboard (login com token), buscar configurações armazenadas na API (getconfig), ou enviar/receber
  dados com o endpoint do Dashboard (postdata). Este grupo é exclusivo para integração com o orquestrador Rocketbot
  Dashboard — não use para APIs externas (use o grupo connect).
---

# Comandos Nativos: Dashboard

Grupo: `dashboard` | Total: 3 comandos

Integração com o Rocketbot Dashboard: autenticação, busca de configurações e envio/recebimento de dados.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "dashboard",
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

### Login no Dashboard

**Father:** `login`
**Descrição:** Autentica no Rocketbot Dashboard e armazena o token de sessão em uma variável.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL do Dashboard | `command` | string | Sim | URL base do Dashboard |
| Usuário | `command_1` | string | Sim | E-mail ou usuário |
| Senha | `command_2` | string | Sim | Senha do usuário |
| Variável resultado | `getvar` | string | Não | Token de autenticação |

**Exemplo JSON:**
```json
{
  "father": "login",
  "command": "https://dashboard.empresa.com",
  "command_1": "{usuario_dashboard}",
  "command_2": "{senha_dashboard}",
  "getvar": "{token_dashboard}",
  "group": "dashboard",
  "id": "m1n2o3p4-0001",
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

### Buscar Configurações

**Father:** `getconfig`
**Descrição:** Obtém dados de configuração armazenados no Dashboard API. Retorna configurações globais do robô.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `getvar` | string | Não | Dict com as configurações |

**Exemplo JSON:**
```json
{
  "father": "getconfig",
  "command": "",
  "getvar": "{configuracoes_bot}",
  "group": "dashboard",
  "id": "m1n2o3p4-0002",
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

### Enviar e Receber Dados

**Father:** `postdata`
**Descrição:** Envia dados para um endpoint do Dashboard API e recebe a resposta.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL do serviço | `command` | string | Sim | Endpoint da API Dashboard |
| Parâmetros | `command_1` | string | Não | Dados a enviar (JSON string) |
| Variável resultado | `getvar` | string | Não | Resposta da API |

**Exemplo JSON:**
```json
{
  "father": "postdata",
  "command": "https://dashboard.empresa.com/api/registros",
  "command_1": "{\"status\": \"concluido\", \"total\": \"{total_processado}\", \"data\": \"{data_hoje}\"}",
  "getvar": "{resposta_dashboard}",
  "group": "dashboard",
  "id": "m1n2o3p4-0003",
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

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

### Login
- **father:** `login`
- **Descrição:** Obtém sessão no Rocketbot Dashboard; pode armazenar o token em variável.
- **Parâmetros:**
  - `user` — Usuário
  - `pass_` — Senha
  - `var_` — Variável para token

### Trazer Configuração
- **father:** `getconfig`
- **Descrição:** Obtém os dados de configuração salvos na API do Dashboard.
- **Parâmetros:**
  - `var_` — Variável para armazenar a configuração

### Enviar e Receber Informação
- **father:** `postdata`
- **Descrição:** Envia e recebe informações para/da API do Dashboard.
- **Parâmetros:**
  - `data` — Dados a enviar
  - `var_` — Variável para armazenar a resposta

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
