---
name: saturn-rocketbot
description: Skill para criar, editar, orquestrar e monitorar robôs RPA no Saturn Studio (Rocketbot Cloud) via MCP
  SSE com autenticação JWT. Use sempre que o usuário pedir para criar ou editar robôs no Saturn, configurar webhooks
  ou agendamentos no Saturn, ler logs ou execuções de robôs cloud, usar o datastore do Saturn, gerenciar variáveis
  globais cloud, ou interagir com qualquer recurso do Saturn Studio via Claude Code. Também usar quando o usuário
  mencionar "robô cloud", "Saturn MCP", "JWT Bearer no MCP", "saturn__list_robots" ou mostrar uma URL de domínio
  Saturn. Para robôs no Rocketbot Studio local, use a skill bot-rocketbot. Para criar módulos do Marketplace, use
  a skill rocketbot-module-dev.
---

## Compatibilidad de esta instalación con Codex

En Codex, identifica las herramientas MCP disponibles en esta sesión y usa sus nombres y esquemas reales; ToolSearch y las rutas .claude/mcp.json que aparecen abajo son ejemplos del cliente original. La configuración MCP de Codex se gestiona con `codex mcp` y `~/.codex/config.toml`. Si falta la conexión, informa qué componente falta antes de continuar con operaciones dependientes del MCP.

# saturn-rocketbot Skill

## Ecossistema Rocketbot — Orientação de Skill

| Situação | Skill a usar |
|---|---|
| Robô no **Saturn Studio** (cloud, JWT SSE) | **Esta skill** |
| Robô no **Rocketbot local** (Studio desktop) | `bot-rocketbot` |
| Criar/documentar **módulo do Marketplace** | `rocketbot-module-dev` |

### Quando usar Saturn vs Rocketbot local?

| Critério | Saturn Studio | Rocketbot Local |
|---|---|---|
| Onde roda | Nuvem (servidores Saturn) | Máquina local |
| Acesso MCP | SSE via JWT Bearer | stdio bridge local |
| Ideal para | APIs, webhooks, integrações headless | Automação desktop, UI, scraping |
| Trigger | Webhook, cron schedule | Manual, agendador local |
| Datastore | Sim (nativo) | SQLite local |

---

## 1. Configuração do MCP Saturn Studio

### 1.1 Entrada no `mcp.json`

Adicionar em `C:\Users\<user>\.claude\mcp.json`:

```json
{
  "mcpServers": {
    "saturn-mcp": {
      "type": "sse",
      "url": "https://<DOMINIO>/mcp/sse",
      "headers": {
        "Authorization": "Bearer <JWT_TOKEN>"
      }
    }
  }
}
```

> O tipo **obrigatório** é `"sse"`. Usar `stdio` ou HTTP POST direto retorna **HTTP 405**. Reiniciar o Claude Code após alterar o `mcp.json`.

### 1.2 Verificação de Conexão

Após reiniciar, confirmar com:

```
ToolSearch → select:mcp__saturn-mcp__saturn__list_robots
```

Se as tools não aparecerem, o Claude Code ainda não recarregou o MCP. Reiniciar a sessão.

---

## 2. Ferramentas MCP Disponíveis

Sempre usar `ToolSearch` com `select:mcp__saturn-mcp__saturn__<tool>` antes de invocar.

### Leitura / Exploração

| Tool | Uso |
|---|---|
| `saturn__list_robots` | Lista todos os robôs MCP-enabled com vars e trigger |
| `saturn__get_robot_details` | Detalhes completos: status, versão, webhooks, schedules |
| `saturn__get_robot_info` | Info resumida de um robô |
| `saturn__get_robot_status` | Status de execução atual |
| `saturn__get_robot_executions` | Histórico de execuções |
| `saturn__get_robot_logs` | Logs da última execução |
| `saturn__get_module_commands` | Schema completo de um módulo (parâmetros obrigatórios/opcionais) |
| `saturn__list_robot_modules` | Módulos instalados no robô |

### Criação / Edição

| Tool | Uso |
|---|---|
| `saturn__create_robot` | Cria novo robô |
| `saturn__update_robot_code` | Substitui código completo do robô (vars + commands) |
| `saturn__clone_robot` | Clona um robô existente |
| `saturn__rename_robot` | Renomeia um robô |
| `saturn__delete_robot` | Deleta um robô (confirmar com usuário antes) |
| `saturn__enable_mcp_for_robot` | Habilita o MCP tool para o robô |

### Execução / Controle

| Tool | Uso |
|---|---|
| `saturn__execute_robot` | Executa o robô |
| `saturn__stop_robot` | Para o robô |
| `saturn__stop_robot_execution` | Para uma execução específica |
| `saturn__toggle_robot_status` | Ativa/desativa o robô |

### Triggers

| Tool | Uso |
|---|---|
| `saturn__set_webhook_trigger` | Configura webhook (method, mode, enabled) |
| `saturn__set_schedule_trigger` | Configura trigger por agendamento (cron) |

### Variáveis Globais

| Tool | Uso |
|---|---|
| `saturn__get_global_variable` | Lê variável global do ambiente |
| `saturn__set_global_variable` | Define variável global |

### Datastore

| Tool | Uso |
|---|---|
| `saturn__datastore_list` | Lista registros do datastore |
| `saturn__datastore_read` | Lê registro por chave |
| `saturn__datastore_write` | Escreve registro |
| `saturn__datastore_update` | Atualiza registro |
| `saturn__datastore_delete` | Deleta registro |

---

## 3. Estrutura de Código do Robô (`update_robot_code`)

### 3.1 Schema Obrigatório

```json
{
  "project": {
    "profile": { "name": "<robot_name>", "description": "" },
    "vars": [ ... ],
    "commands": [ ... ],
    "ifs": [],
    "modules": [],
    "expose": {
      "title": {"en": "", "es": "", "pr": ""},
      "description": {"en": "", "es": "", "pr": ""},
      "form": []
    }
  }
}
```

> O servidor constrói o `drawflow` automaticamente. **Nunca inventar node IDs ou conexões drawflow.**

### 3.2 Variáveis (`vars`)

```json
{ "name": "minhaVar", "type": "string|object|list|number|boolean", "data": "" }
```

### 3.3 Tipos de Comando (`father`)

| `father` | Uso | `group` |
|---|---|---|
| `"module"` | Comandos de módulos externos (webhooks, requests, etc.) | nome do módulo |
| `"setVar"` | Atribuir valor a variável | `"system"` |
| `"evaluateIf"` | Bloco IF com condição JS | `"logic"` |
| `"trycatch"` | Try/Catch para captura de erros | `"logic"` |
| `"for"` | Loop sobre lista | `"logic"` |
| `"evaluatewhile"` | Loop while com condição JS | `"logic"` |
| `"break"` | Quebra de loop | `"logic"` |
| `"group"` | Agrupamento lógico visual | `"logic"` |

---

## 4. Padrões de Comandos por Módulo

### 4.1 Webhooks — `getWebhook`

```json
{
  "father": "module",
  "group": "webhooks",
  "command": "{\"module_name\":\"webhooks\",\"module\":\"getWebhook\",\"html\":\"\",\"method\":\"POST\",\"mode\":2,\"var_\":\"webhookPayload\"}"
}
```

**Modos:**
- `0` — Responde imediatamente
- `1` — Responde após execução completa
- `2` — Controle manual via `responseWebhook` (**preferido para APIs**)

**Payload recebido em `webhookPayload`:**
```json
{
  "task_id": "abc123",
  "headers": { "authorization": "Bearer TOKEN" },
  "body": { "campo1": "valor1" }
}
```

### 4.2 Webhooks — `responseWebhook`

```json
{
  "father": "module",
  "group": "webhooks",
  "command": "{\"module_name\":\"webhooks\",\"module\":\"responseWebhook\",\"task_id\":\"{webhookTaskId}\",\"response\":\"{responsePayload}\",\"headers\":\"{\\\"Content-Type\\\":\\\"application/json\\\",\\\"X-Status-Code\\\":\\\"200\\\"}\"}"
}
```

> `headers` é uma **string JSON** com double escaping (`\\\"`) dentro do command string.

### 4.3 Requests — `request` (Call API Advanced)

```json
{
  "father": "module",
  "group": "requests",
  "command": "{\"module_name\":\"requests\",\"module\":\"request\",\"method\":\"GET\",\"url\":\"https://api.exemplo.com/recurso/{id}\",\"content_type\":\"application/json\",\"headers\":\"{\\\"accept\\\":\\\"application/json\\\",\\\"X-Api-Key\\\":\\\"{API_KEY}\\\"}\",\"ignore_ssl\":false,\"body\":\"{}\",\"proxy\":\"\",\"type\":\"json\",\"result\":\"apiResponse\"}"
}
```

> Sempre consultar `saturn__get_module_commands` antes de codificar — nunca inventar parâmetros.

### 4.4 SetVar

```json
{
  "father": "setVar",
  "group": "system",
  "command": "{webhookPayload.task_id}",
  "setvar": "webhookTaskId"
}
```

**Expressões JS válidas no `command`:**

```
{webhookPayload.body.campo}                           → acessa propriedade
{JSON.stringify({success:true, dados:apiResponse})}   → monta JSON string
{String(candidatoId)}                                 → converte para string
```

### 4.5 evaluateIf (IF)

```json
{
  "father": "evaluateIf",
  "group": "logic",
  "command": "!webhookPayload.headers || webhookPayload.headers.authorization !== (\"Bearer \" + BEARER_TOKEN)",
  "children": [ /* comandos se TRUE */ ],
  "else":     [ /* comandos se FALSE */ ]
}
```

> Para **parar o fluxo após erro**, coloque o restante do fluxo dentro do `"else"` — não após o IF. Isso garante que a execução pare após retornar o erro.

### 4.6 Try Catch

```json
{
  "father": "trycatch",
  "group": "logic",
  "children": [ /* bloco try — resposta de sucesso fica aqui */ ],
  "else":     [ /* bloco catch — executado se try falhar */ ]
}
```

---

## 5. Padrão: Webhook Middleware API

Padrão validado para robôs que recebem webhooks, validam e chamam APIs externas.

```
[1] getWebhook (POST, mode=2) → webhookPayload
[2] setVar: webhookTaskId = {webhookPayload.task_id}
[3] evaluateIf (token inválido?)
    children (TRUE → 401):
        setVar: responsePayload = JSON 401
        responseWebhook 401
    else (FALSE):
        [4] evaluateIf (body inválido?)
            children (TRUE → 400):
                setVar: responsePayload = JSON 400
                responseWebhook 400
            else (FALSE):
                [5] setVar: extrair campos do body
                [6] trycatch
                    children (try → sucesso):
                        request → apiResponse
                        setVar: responsePayload = JSON 200
                        responseWebhook 200
                    else (catch → erro externo):
                        setVar: responsePayload = JSON 502
                        responseWebhook 502
```

**Variáveis padrão deste pattern:**

| Variável | Tipo | Descrição |
|---|---|---|
| `webhookPayload` | object | Body completo do webhook (task_id, headers, body) |
| `webhookTaskId` | string | ID extraído para uso no responseWebhook |
| `responsePayload` | string | JSON serializado de resposta ao chamador |
| `apiResponse` | object | Resposta da API externa |
| `BEARER_TOKEN` | string | Token de autenticação (usar variável de robô, não hardcode) |

---

## 6. Configuração de Triggers

### Webhook

```python
saturn__set_webhook_trigger(
  projectName="Default project",
  robotName="MEU_ROBO",
  method="POST",
  mode=2,       # 0=imediato, 1=pós-execução, 2=manual
  enabled=True
)
```

### Schedule (Cron)

```python
saturn__set_schedule_trigger(
  projectName="Default project",
  robotName="MEU_ROBO",
  cron="0 8 * * 1-5",   # ex: segunda a sexta às 8h
  enabled=True
)
```

---

## 7. Fluxo de Trabalho Recomendado

1. **Entender o plano** — quais módulos e passos estão envolvidos
2. **`list_robots`** — verificar se o robô existe e seu estado atual
3. **`get_module_commands`** — para cada módulo usado, validar parâmetros obrigatórios/opcionais
4. **Construir o JSON** seguindo os padrões desta skill
5. **`update_robot_code`** — enviar o código completo
6. **`set_webhook_trigger`** ou **`set_schedule_trigger`** — configurar o trigger
7. **`get_robot_details`** — confirmar que o robô foi atualizado corretamente
8. **`execute_robot`** + **`get_robot_logs`** — testar e depurar

---

## 8. Escaping de JSON em Comandos de Módulo

O campo `command` para `father: "module"` é um **JSON stringificado**. Regra de escaping:

| Nível | Contexto | Escaping |
|---|---|---|
| 1 | String no JSON externo | `\"` para aspas |
| 2 | String dentro do command | `\\\"` para aspas |
| 3 | String dentro de campo do módulo (ex: headers) | `\\\\\"` para aspas |

**Exemplo — headers do responseWebhook:**
```
Valor desejado:  {"Content-Type":"application/json"}
No command JSON: {\"Content-Type\":\"application/json\"}
No code string:  {\\\"Content-Type\\\":\\\"application/json\\\"}
```

---

## 9. Boas Práticas

1. **Segredos como variáveis de robô** — nunca hardcode. Em produção, usar Assets do Orchestrator.
2. **mode=2 para APIs** — usar `responseWebhook` manual para controle total sobre status HTTP.
3. **Nesting de IFs para controle de fluxo** — preferir `else` aninhado a flags booleanas.
4. **Try/Catch em todas as chamadas externas** — nunca deixar `request` sem trycatch em produção.
5. **JSON.stringify para payloads** — usar `{JSON.stringify({...})}` no setVar para serialização correta.
6. **Consultar `get_module_commands` antes de codificar** — nunca inventar parâmetros.
7. **Variáveis tipadas** — declarar todas em `vars` com o tipo correto.
8. **Validação de entrada antes de qualquer I/O** — token → campos → API. Nunca inverter a ordem.

---

## 9.1 Pré-condições de `enable_mcp_for_robot` (confirmadas por teste)

Confirmado na validação `../mcp-saturn-validacao/SKILL.md` (§4.3): habilitar o MCP para um robô exige,
nesta ordem, que **ambas** as condições já estejam satisfeitas — a tool não avisa isso de
antemão, só retorna erro se faltar uma delas:

1. O robô precisa estar **habilitado** (`toggle_robot_status(enabled: true)`) antes de tentar
   `enable_mcp_for_robot`.
2. O **primeiro comando** do robô precisa ser um trigger — `getWebhook` (módulo `webhooks`),
   trigger de `chat`, ou `wait`. Um robô cujo primeiro comando é, por exemplo, `setVar` será
   rejeitado com `"is not eligible for MCP: it needs a webhook, chat, or wait trigger as its
   first node."`

Além disso: `get_robot_status`, `get_robot_logs`, `get_robot_info` e `stop_robot` só funcionam
para robôs **já MCP-enabled** (usam o "tool name" gerado, que só existe depois de habilitado).
Para um robô ainda não habilitado, use `get_robot_details`/`execute_robot`
(que aceitam `projectName`+`robotName` diretamente) para inspecionar/testar antes de habilitar o
MCP. Evite depender de `get_robot_executions` — falhou de forma consistente nesta validação.

`clone_robot` **não** preserva o status MCP-enabled do robô original — é necessário chamar
`enable_mcp_for_robot` novamente no clone.

→ Consultar skill: `../mcp-saturn-validacao/SKILL.md` (pasta `01-Governanca`) para o relatório completo.

---

## 10. Conformidade LGPD (obrigatório quando o robô toca dados pessoais)

Sempre que o robô Saturn manipular, trafegar, logar ou armazenar dados pessoais (nome, CPF,
email, endereço, login, senha, IP, dados de saúde, biométricos, etc.), aplicar obrigatoriamente
as políticas da skill `lgpd-compliance`.

```
→ Consultar skill: lgpd-compliance
```

Regras críticas no contexto Saturn:

- **Credenciais**: usar `saturn__get_global_variable` ou `vars` do robô — nunca hardcode no `command`
- **`BEARER_TOKEN`**: variável de robô — nunca valor literal no JSON (já previsto na Boa Prática #1)
- **Webhooks**: validar token antes de processar qualquer dado; nunca logar o payload cru
- **`responseWebhook`**: não incluir PII na resposta além do necessário para o chamador
- **`request` (módulo requests)**: sempre `https://`, `ignore_ssl: false` em produção
- **Datastore**: não armazenar senhas ou tokens de sessão em texto claro
- **`evaluateIf` / `setVar`**: não construir mensagens de log com PII interpolado

---

## 11. Documentação do Robô (obrigatório ao finalizar)

Após o robô ser criado ou significativamente editado **e o usuário aprovar o resultado**,
invocar a skill `rocketbot-doc` para gerar o arquivo Markdown de documentação.

```
→ Invocar skill: rocketbot-doc
```

A skill `rocketbot-doc` irá:
1. Sugerir um nome de arquivo descritivo (ex: `Webhook_Consulta_Bolsas.md`)
2. Confirmar com o usuário o nome e o diretório de destino local
3. Gerar o `.md` com descrição, passo a passo, variáveis, triggers e integrações
4. Salvar no diretório indicado pelo usuário (Saturn é cloud — confirmar pasta local do projeto)
