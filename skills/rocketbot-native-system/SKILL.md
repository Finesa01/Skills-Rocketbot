---
name: rocketbot-native-system
description: Referência dos comandos nativos do grupo system no Rocketbot Studio. Use quando o bot precisar aguardar
  (wait), definir variáveis (setVar, set_multiple_vars), verificar status do último comando (last_status), listar/matar
  processos, registrar logs, lançar exceções, executar aplicativos/arquivos, e gerenciar credenciais. É o grupo
  mais fundamental do Rocketbot — presente em praticamente todo robô.
---

# Comandos Nativos: System

Grupo: `system` | Total: 12 comandos disponíveis

Operações essenciais do sistema: controle de fluxo por tempo, variáveis, processos, log, exceções e execução de aplicativos.

> ⚠️ **`setVar` — campo confirmado via teste real (v2025.10.15, 2026-06-28):** o nome da variável a
> receber o valor vai no campo **`var`** (não `result`, não `getvar`). O campo `command` é avaliado
> como **expressão Python literal** pelo engine — não use os textos `todayDD/MM/YYYY` ou
> `NOWHH-MM-SS` da tabela "Opções predefinidas" abaixo diretamente em `command`: o engine tenta
> `eval()` aquilo e quebra (ex: `todayDD/MM/YYYY` é interpretado como `todayDD / MM / YYYY`, uma
> divisão, e lança `NameError`). Para data/hora atual, use uma expressão Python real, por exemplo:
> ```json
> {"father":"setVar","command":"datetime.now().strftime('%d/%m/%Y')","var":"data_hoje","option":"","group":"system"}
> ```
> `datetime` já vem importado no escopo do engine (é a classe `datetime.datetime`, não o módulo —
> use `datetime.now()`, não `datetime.datetime.now()`).

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "system",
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

### Esperar

**Father:** `wait`
**Descrição:** Pausa a execução do robô por N segundos.

**⚠️ Boa prática (docs.rocketbot.com):** usar `wait` apenas em casos especiais — evitar esperas
fixas sempre que houver alternativa de espera condicional: em fluxos **Web**, usar `waitforobject`
(grupo `web`); em fluxos **Desktop/Virtualização**, usar `waitimage`/`existImage` (grupo `virtual`).
Espera fixa atrasa o robô em ambientes rápidos e ainda falha em ambientes lentos.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Segundos | `command` | string/int | Sim | Número de segundos a aguardar |

**Exemplo JSON:**
```json
{
  "father": "wait",
  "command": "3",
  "group": "system",
  "id": "c1d2e3f4-0001",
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

### Atribuir Variável

**Father:** `setVar`
**Descrição:** Atribui um valor a uma variável. Suporta valores predefinidos como data/hora atual.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome da variável | `command` | string | Sim | Nome da variável (sem `{}`) |
| Valor | `getvar` | string | Sim | Valor a atribuir (pode ser outra variável `{outra}`) |
| Predefinido | `options` | string | Não | Ex: `todayDD-MM-YYYY`, `NOWHH-MM-SS`, `todayYYYY-MM-DD` |

**Opções predefinidas disponíveis:**
- `yesterdayDD-MM-YYYY` — Ontem DD-MM-YYYY
- `yesterdayDD/MM/YYYY` — Ontem DD/MM/YYYY
- `todayDD-MM-YYYY` — Hoje DD-MM-YYYY
- `todayDD/MM/YYYY` — Hoje DD/MM/YYYY
- `todayYYYY-MM-DD` — Hoje YYYY-MM-DD
- `NOWHH-MM-SS` — Agora hh:mm:ss
- `todayDD-MM-YYYY_HH-MM-SS` — Agora DD-MM-YYYY hh:mm:ss

**Exemplo JSON (valor simples):**
```json
{
  "father": "setVar",
  "command": "nome_arquivo",
  "getvar": "relatorio_2024.xlsx",
  "group": "system",
  "id": "c1d2e3f4-0002",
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

**Exemplo JSON (data de hoje):**
```json
{
  "father": "setVar",
  "command": "data_hoje",
  "getvar": "",
  "options": "todayDD-MM-YYYY",
  "group": "system",
  "id": "c1d2e3f4-0003",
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

### Atribuir Múltiplas Variáveis

**Father:** `set_multiple_vars`
**Descrição:** Define várias variáveis de uma vez usando uma lista de pares `[{variable, value}]`.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Lista de variáveis | `command` | list | Sim | Lista de dicts `[{"variable": "nome", "value": "valor"}]` |

**Exemplo JSON:**
```json
{
  "father": "set_multiple_vars",
  "command": "[{\"variable\": \"status\", \"value\": \"ativo\"}, {\"variable\": \"contador\", \"value\": \"0\"}, {\"variable\": \"prefixo\", \"value\": \"BOT_\"}]",
  "group": "system",
  "id": "c1d2e3f4-0004",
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

### Último Estado

**Father:** `last_status`
**Descrição:** Obtém o status (sucesso/falha) do último comando executado e salva em variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Variável | `command` | string | Sim | Nome da variável (sem `{}`) |

**Exemplo JSON:**
```json
{
  "father": "last_status",
  "command": "status_ultimo_cmd",
  "group": "system",
  "id": "c1d2e3f4-0005",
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

### Listar Processos

**Father:** `get_processes`
**Descrição:** Obtém a lista de todos os processos em execução e salva em variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Variável | `command` | string | Sim | Nome da variável (sem `{}`) |

**Exemplo JSON:**
```json
{
  "father": "get_processes",
  "command": "lista_processos",
  "group": "system",
  "id": "c1d2e3f4-0006",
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

### Matar Processo

**Father:** `kill_process`
**Descrição:** Encerra um processo específico por nome, PID ou detectado automaticamente.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Identificador | `command` | string | Sim | Nome ou PID do processo |
| Tipo de dado | `options` | string | Sim | `auto`, `pid`, `name` |

**Exemplo JSON:**
```json
{
  "father": "kill_process",
  "command": "EXCEL.EXE",
  "options": "name",
  "group": "system",
  "id": "c1d2e3f4-0007",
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

### Mensagem de Log

**Father:** `log_message`
**Descrição:** Registra uma mensagem no diário de bordo do Rocketbot com nível específico.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Mensagem | `command` | string | Sim | Texto da mensagem de log |
| Nível | `options` | string | Sim | `trace`, `info`, `warn`, `error`, `fatal` |

**Exemplo JSON:**
```json
{
  "father": "log_message",
  "command": "Iniciando processamento do arquivo {nome_arquivo}",
  "options": "info",
  "group": "system",
  "id": "c1d2e3f4-0008",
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

### Log em Arquivo

**Father:** `log_message_file`
**Descrição:** Registra uma mensagem de log em um arquivo personalizado (Windows only).

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo de log | `log_file` | string | Sim | Caminho do arquivo onde gravar o log |
| Mensagem | `log_message` | string | Sim | Texto da mensagem |
| Nível | `log_level` | string | Não | `TRACE`, `INFO`, `WARN`, `ERROR`, `FATAL` |

**Exemplo JSON:**
```json
{
  "father": "log_message_file",
  "command": "{\"log_file\": \"C:/bot/logs/execucao.log\", \"log_message\": \"Registro processado: {id_registro}\", \"log_level\": \"INFO\"}",
  "group": "system",
  "id": "c1d2e3f4-0009",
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

### Lançar Exceção

**Father:** `raise_exception`
**Descrição:** Lança uma exceção com mensagem e tipo definidos, interrompendo o fluxo.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Mensagem | `command` | string | Sim | Texto descritivo da exceção |
| Tipo | `options` | string | Sim | `SystemError`, `RocketbotError`, `BusinessError`, `ValidationError` |

**Exemplo JSON:**
```json
{
  "father": "raise_exception",
  "command": "Arquivo não encontrado: {nome_arquivo}",
  "options": "BusinessError",
  "group": "system",
  "id": "c1d2e3f4-0010",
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

### Executar Aplicativo

**Father:** `startapp`
**Descrição:** Executa um aplicativo a partir do seu caminho.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Caminho do executável | `command` | string | Sim | Caminho completo do executável |

**Exemplo JSON:**
```json
{
  "father": "startapp",
  "command": "C:/Program Files/Notepad++/notepad++.exe",
  "group": "system",
  "id": "c1d2e3f4-0011",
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

### Abrir Arquivo com Aplicativo Padrão

**Father:** `startfile`
**Descrição:** Abre um arquivo com seu aplicativo padrão do sistema operacional.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path` | string | Sim | Caminho completo do arquivo |

**Exemplo JSON:**
```json
{
  "father": "startfile",
  "command": "{\"path\": \"C:/bot/relatorios/resultado.pdf\"}",
  "group": "system",
  "id": "c1d2e3f4-0012",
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

> **Comandos não encontrados no catálogo:** `get_password`, `set_password`, `get_all_arguments` — podem estar disponíveis como módulo separado ou em versões específicas do Rocketbot.


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

| Comando | father | Descrição |
|---------|--------|-----------|
| Esperar | `wait` | Pausa por N segundos |
| Atribuir Variável | `setVar` | Atribui dados a uma variável |
| Atribuir Múltiplas Variáveis | `set_multiple_vars` | Define várias variáveis de uma vez |
| Último Estado | `last_status` | Obtém status do último comando executado |
| Listar Processos | `get_processes` | Lista todos os processos em execução |
| Encerrar Processo | `kill_process` | Interrompe processo específico |
| Log Message | `log_message` | Escreve mensagem no log com nível específico |
| Log para Arquivo | `log_message_file` | Grava mensagem de log em arquivo |
| Lançar Exceção | `raise_exception` | Lança exceção com mensagem |
| Executar Aplicativo | `startapp` | Abre um aplicativo |
| Executar arquivo | `startfile` | Abre arquivo com app padrão |
| Obter senha | `get_password` | Obtém senha do gerenciador (Credential Manager) |
| Configurar Senha | `set_password` | Adiciona/altera senha no gerenciador |
| Parâmetros de linha | `get_all_arguments` | Retorna dicionário com parâmetros da linha de comando |
| Retornar informação | `return` | Retorna dados para robô pai |

## Exemplo de Uso

```json
{"father":"setVar","command":"setVar","name":"{data_hoje}","value":"{{datetime.date.today().strftime('%d/%m/%Y')}}"}
{"father":"log_message","command":"log_message","message":"Iniciando processamento de {total} itens","level":"INFO"}
{"father":"wait","command":"wait","time":"2"}
```

---

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.
> Ao usar comandos deste grupo, registre observações, erros encontrados e boas práticas descobertas.

### Padrões Observados
- [2026-06-28] `setVar`: campo de destino da variável é `var` (confirmado escrevendo data/hora reais e lendo de volta com `log_message`). `command` é expressão Python avaliada pelo engine, não texto livre.

### Erros Comuns e Soluções
- [2026-06-28] `setVar` com `result` ou `getvar` em vez de `var` → não lança erro, mas a variável nunca é atualizada (fica com valor default vazio) — bug silencioso, só percebido inspecionando o valor final.
- [2026-06-28] `setVar` com `command` igual aos textos da tabela de opções predefinidas (ex: `"todayDD/MM/YYYY"`) → `NameError: name 'todayDD' is not defined` (o engine faz `eval()` do texto como Python). Usar expressão Python real, ex: `datetime.now().strftime('%d/%m/%Y')`.
- [2026-06-28] `datetime.datetime.now()` dentro de `command` → `AttributeError: type object 'datetime.datetime' has no attribute 'datetime'` — o nome `datetime` já é a classe, não o módulo. Usar `datetime.now()`.

### Melhores Práticas
- [2026-06-28] Testar `setVar` isoladamente (robô de 2-3 linhas) com `execute_robot` e inspecionar o valor retornado em `vars` antes de usá-lo num robô grande — o erro de campo errado é silencioso (sem exception) e só aparece como variável vazia mais adiante.

### Histórico de Versões da Skill
- [2026-06-28] Adicionado aviso sobre o campo `var` (não `result`/`getvar`) e sobre `command` ser avaliado como Python, após validação real no projeto Cotacao_Dolar (PrimeiroTeste).
