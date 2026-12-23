---
name: bot-rocketbot
description: Skill para criar, editar, executar e depurar robôs RPA no Rocketbot Studio local via MCP. Use sempre
  que o usuário pedir para construir um robô Rocketbot, adicionar comandos, usar módulos do Marketplace, fazer chamadas
  HTTP nativas, processar Excel/PDF, manipular DOM web, executar scripts Python dentro de um robô, criar variáveis,
  estruturar fluxos com IF/FOR/TryCatch, ou depurar erros de execução no ambiente local do Rocketbot. Também usar
  quando o usuário mostrar um JSON de robô e pedir qualquer tipo de edição ou quando mencionar comandos como execScriptPython,
  request, getWebhook, AdvancedExcel. Para robôs no Rocketbot Cloud (Saturn Studio), use a skill saturn-rocketbot.
  Para criar módulos externos do Marketplace, use a skill rocketbot-module-dev.
---

## Rutas portables

`{ROCKETBOT_ROOT}` representa la carpeta real de Rocketbot que se haya verificado en el entorno de destino. Sustitúyelo antes de usar los ejemplos. La estructura mostrada procede del documento original y puede variar entre versiones; el marcador no confirma una ruta actual.

## Compatibilidad de esta instalación con Codex

En Codex, identifica las herramientas MCP disponibles en esta sesión y usa sus nombres y esquemas reales; ToolSearch y las rutas .claude/mcp.json que aparecen abajo son ejemplos del cliente original. La configuración MCP de Codex se gestiona con `codex mcp` y `~/.codex/config.toml`. Si falta la conexión, informa qué componente falta antes de continuar con operaciones dependientes del MCP.

# bot-rocketbot Skill

## Ecossistema Rocketbot — Orientação de Skill

| Situação | Skill a usar |
|---|---|
| **Antes** de criar/alterar um robô — planejar processo, telas, variáveis, riscos | `rocketbot-dev-planning` |
| Robô no **Rocketbot local** (Studio desktop) | **Esta skill** |
| Robô no **Saturn Studio** (cloud, JWT SSE) | `saturn-rocketbot` |
| Criar/documentar **módulo do Marketplace** | `rocketbot-module-dev` |
| Validar/entender o MCP Rocketbot — ferramentas disponíveis, problemas conhecidos, workflow recomendado | `mcp-rocketbot-validacao` |

---

## ⛔ Regra #0 — NUNCA inventar comandos

Antes de usar qualquer `father` de comando built-in, **sempre verificar**:

```text
mcp__rocketbot__list_commands      → catálogo completo de built-ins
mcp__rocketbot__get_command_schema → schema e group correto de um comando
mcp__rocketbot__list_modules       → módulos extras instalados
mcp__rocketbot__get_module_schema  → comandos e parâmetros de um módulo
```

Um comando inventado aparece como **"Command not found"** no Studio. Jamais assuma que um `father` ou `group` existe sem verificar.

## ⚠️ Regra #0.1 — Nomes de campo do JSON não são uniformes entre grupos

`get_command_schema` confirma o `father`/`group` corretos, mas **não confirma os nomes exatos dos
campos de valor/resultado** — eles variam por grupo e às vezes contradizem os exemplos dos arquivos
`native-*.md` (validado na instalação v2025.10.15, 2026-06-28, projeto Cotacao_Dolar).

> Desde a atualização do MCP (`../mcp-rocketbot-validacao/SKILL.md` v2.0.0), `get_command_schema` retorna
> também um campo `output_var_note` por comando. Para alguns (ex: `valueobject`, que tem
> `getResult:true`) ele já indica o campo provável (`getvar`). Para a maioria, porém, o texto é um
> aviso genérico pedindo verificação empírica — **não substitui** a tabela validada abaixo nem a
> disciplina de testar com `execute_robot` + `get_execution_status` + `get_last_logs`.

| Grupo/Comando | Campo de resultado real |
|---|---|
| `system` → `setVar` | `var` (não `result`/`getvar`) — `command` é expressão Python avaliada (`eval`), não texto livre |
| `web` → `waitforobject`/`valueobject`/`textObject` | `getvar` |
| `web` → `openbrowser` | navegador no `option`; `command` é JSON `{"url":"","id_driver":"","profile":""}` |
| `xlsx` → `setcell` | sem campo de valor separado — `command` é `"CELULA=VALOR"` numa string só |
| `xlsx` → `getrows` | `command` **e** `var` ambos = nome da variável |
| `xlsx` → `newxlsx`/`readxlsx`/`savexlsx` | `result` |

Muitos desses erros são **silenciosos** (sem exception) — a variável simplesmente nunca é
preenchida e o robô continua rodando com valor vazio, só explodindo bem mais adiante (ex: `int('')`
num `execScriptPython` três passos depois). Por isso, ao criar um robô novo com comandos pouco
testados: **validar incrementalmente** com `execute_robot` + `get_last_logs`, inspecionando o valor
real das variáveis no resultado — não confiar em "rodou sem erro" como sinal de sucesso. Como
alternativa mais rápida, usar o picker visual do Studio (duplo-clique no comando → preencher
formulário → "Salvar") e depois ler o JSON gerado via `get_robot` para copiar o formato certo.

Ver `../rocketbot-native-web/SKILL.md`, `../rocketbot-native-system/SKILL.md`, `../rocketbot-native-xlsx/SKILL.md` e `../rocketbot-chrome-undetected/SKILL.md` para os detalhes
completos e exemplos corrigidos.

## 🤖 Detecção de bot em sites com proteção anti-automação (ex: Google)

`openbrowser`/`killdriver` nativos usam Selenium puro, que é **detectável** por sistemas anti-bot —
confirmado com `google.com`: em sessão anônima, ~50% das execuções retornavam uma página de
reCAPTCHA ("tráfego incomum") em vez do resultado da busca, de forma intermitente e sem relação
com `wait_time`. Para qualquer fluxo que acesse Google ou sites com proteção similar, usar o módulo
`chrome_undetected` (`open_browser`/`wait_for_object`/`close_browser`) em vez dos comandos nativos de
navegador — os demais comandos do grupo `web` (`click_web`, `valueobject`, etc.) continuam funcionando
normalmente sobre o mesmo driver. Ver `../rocketbot-chrome-undetected/SKILL.md`.

**Módulos instalados têm prioridade.** Só buscar no Marketplace (`search_marketplace_modules`) se o módulo necessário não estiver em `list_modules`.

---

## Princípios de Design do Rocketbot

1. **Estrutura Baseada em Comandos**: O robô é um array de `commands`. Cada comando tem `father` (tipo), `command` (parâmetros), `group`, e campos de controle de erro.
2. **Variáveis Globais (`vars`)**: Todas as variáveis devem ser pré-declaradas com `name`, `data` (valor default) e `type`.
3. **Módulos**: Comandos nativos têm estrutura direta. Módulos extras usam `father: "module"` com um JSON stringificado em `command` contendo `module_name` e `module`.
4. **Interpolação**: Rocketbot usa `{NomeVariavel}` para interpolar variáveis em strings de command — similar a f-string Python.

---

## Ferramentas MCP (Rocketbot Server) — 29 tools (validado em `../mcp-rocketbot-validacao/SKILL.md` v2.0.0)

Sempre usar `ToolSearch` com `select:mcp__rocketbot__<tool>` antes de invocar.

### Exploração e Esquemas

| Tool | Uso |
|---|---|
| `mcp__rocketbot__list_robots` | Lista robôs (`compact=true` para só nome+data, `db=` para path alternativo) |
| `mcp__rocketbot__get_robot` | Retorna JSON completo do robô (vars + commands) |
| `mcp__rocketbot__get_robot_history` | Histórico de versões do robô |
| `mcp__rocketbot__get_robot_version` | Versão específica do robô |
| `mcp__rocketbot__list_commands` | Comandos nativos (132). Usar `compact=true` para navegar e `group=` para filtrar categoria |
| `mcp__rocketbot__list_command_options` | Opções/enumeradores válidos (23 comandos com parâmetros restritos) |
| `mcp__rocketbot__get_command_schema` | Schema de um comando — inclui `usage_note` (como montar, mesmo se `command_available:false`) e `output_var_note` (onde vai o resultado) |
| `mcp__rocketbot__get_tool_schema` | Schema de uma tool do próprio MCP |
| `mcp__rocketbot__list_modules` | Módulos extras (193). `compact=true` retorna só name/title/version |
| `mcp__rocketbot__get_module_schema` | Schema de módulo. `command=` busca só 1 função (evita overflow em módulos grandes); `compact=true` lista todas resumidas |
| `mcp__rocketbot__get_license_status` | Status da licença — checar `max_executions` antes de rodadas de teste intensas |
| `mcp__rocketbot__get_mcp_metrics` | Métricas do servidor MCP (`days=` para período) |

### Criação e Edição

| Tool | Uso |
|---|---|
| `mcp__rocketbot__create_robot` | Cria robô. **Auto-completa** `id`/`group`/`index`/`line` e **auto-declara** variáveis referenciadas em `{var}`/`var`/`getvar` ausentes de `vars` — não inventar esses campos manualmente |
| `mcp__rocketbot__update_robot` | Mesma auto-completude; cria nova versão (history track) |
| `mcp__rocketbot__diff_robot_versions` | Compara duas versões (`version_a`/`version_b`) — ids de comando adicionados/removidos |

### Execução e Logs (⚠️ execução é ASSÍNCRONA)

| Tool | Uso |
|---|---|
| `mcp__rocketbot__execute_robot` | Inicia o robô e retorna **imediatamente** `{execution_id, status:"running"}` — não espera terminar |
| `mcp__rocketbot__get_execution_status` | Poll com `execution_id` até `status` sair de `"running"` (`finished`+`result` ou `error`+`error`) |
| `mcp__rocketbot__get_last_logs` | Logs da última execução (`lines=`, default 100) |

### Inspeção ao Vivo (sem executar robô — novo)

| Tool | Uso |
|---|---|
| `mcp__rocketbot__open_browser` | Abre sessão de navegador viva (`driver_id`) para reconhecer seletores antes de codificar |
| `mcp__rocketbot__get_page_html` | HTML real da sessão aberta (`max_chars` para truncar) |
| `mcp__rocketbot__get_page_screenshot` | Screenshot da viewport atual |
| `mcp__rocketbot__navigate_browser` | Navega a sessão aberta para nova URL |
| `mcp__rocketbot__close_browser` | Fecha a sessão — sempre chamar ao terminar a inspeção |
| `mcp__rocketbot__get_desktop_screenshot` | Screenshot da tela inteira (independente de navegador) |
| `mcp__rocketbot__list_desktop_windows` | Janelas abertas no desktop (Windows only) |

### Marketplace

| Tool | Uso |
|---|---|
| `mcp__rocketbot__search_marketplace_modules` | Busca módulos no Marketplace por termo |
| `mcp__rocketbot__get_marketplace_module_schema` | Schema de um módulo do Marketplace |
| `mcp__rocketbot__install_module` | Instala módulo (pedir autorização ao usuário antes) |

> **Antes de instalar qualquer módulo**: confirmar com o usuário explicitamente.

---

## Fluxo de Trabalho Recomendado

1. **`list_robots`** — verificar se o robô existe e sua versão atual
2. **Reconhecimento** (se o robô envolve web/desktop) — `open_browser`/`get_page_html`/`get_desktop_screenshot` para confirmar seletores/estado real **antes** de escrever comandos
3. **`list_commands`** e **`list_modules`** — entender o que está disponível
4. **`get_command_schema`** / **`get_module_schema`** — validar parâmetros obrigatórios e ler `usage_note`/`output_var_note` antes de codificar
5. **Construir o JSON** seguindo os padrões desta skill
6. **`create_robot`** ou **`update_robot`** — enviar a estrutura (campos estruturais são auto-completados pelo servidor)
7. **`execute_robot`** → **`get_execution_status`** (poll) → **`get_last_logs`** — testar e depurar (ciclo assíncrono, ver §"Execução e Logs" acima)

---

## Estrutura do Comando (esqueleto base)

```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"clickPro\",\"data\":\"idDaDiv\",\"data_type\":\"id\",\"wait\":\"1\"}",
  "module": "clickPro",
  "group": "scripts",
  "id": "uuid-gerado-aqui",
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

## Sub-Skills de Comandos Nativos

Cada grupo de comandos nativos tem uma sub-skill dedicada com **todos os parâmetros, schemas e exemplos JSON**. Antes de usar qualquer comando nativo, leia a sub-skill do grupo correspondente.

| Grupo | Sub-Skill | Qtd | O que cobre |
| ----- | --------- | --- | ----------- |
| `web` | `bot-rocketbot/native-web` | 41 | Navegador Selenium: abrir, clicar, extrair, iframes, janelas, esperar objeto |
| `datatransform` | `bot-rocketbot/native-datatransform` | 17 | Arrays, dicionários, split, replace, filter, JSON↔Dict |
| `excel` | `bot-rocketbot/native-excel` | 14 | Excel nativo: abrir, ler, escrever célula, macro, exportar PDF |
| `system` | `bot-rocketbot/native-system` | 14 | Variáveis, processos, logs, wait, senhas, argumentos CLI |
| `file` | `bot-rocketbot/native-file` | 12 | Arquivos e pastas: mover, copiar, deletar, zip, listar |
| `scripts` | `bot-rocketbot/native-scripts` | 10 | Python inline/arquivo, PowerShell, VBA, sub-robôs, stop, return |
| `xlsx` | `bot-rocketbot/native-xlsx` | 10 | Excel (versão nova): abrir, ler, escrever, contar linhas/colunas |
| `desktop` | `bot-rocketbot/native-desktop` | 9 | Mouse, teclado, screenshot, alert, notify |
| `windows` | `bot-rocketbot/native-windows` | 9 | Controle Win32: conectar app, click, get/set text, scroll |
| `logic` | `bot-rocketbot/native-logic` | 6 | IF, While, For, Break, TryCatch, Group |
| `virtual` | `bot-rocketbot/native-virtual` | 6 | Automação por imagem: click/OCR/wait/exist image |
| `email` | `bot-rocketbot/native-email` | 5 | SMTP/IMAP nativo: configurar, enviar, listar, ler |
| `pdf` | `bot-rocketbot/native-pdf` | 3 | Extrair texto, converter imagem, adicionar imagem |
| `dashboard` | `bot-rocketbot/native-dashboard` | 3 | Login, config e postdata do Rocketbot Dashboard |
| `db` | `bot-rocketbot/native-db` | 2 | MySQL nativo (connect + query) |
| `connect` | `bot-rocketbot/native-connect` | 2 | HTTP: GET simples e request avançado (REST) |
| `frameworks` | `bot-rocketbot/native-frameworks` | 1 | RTFramework (Transaction Framework nativo) |

> **Regra:** antes de usar qualquer comando nativo, consulte a sub-skill do grupo para confirmar o `father`, `group`, campos do `command` e se o resultado fica em `getvar` ou em outro campo.

---

### Grupos corretos dos comandos built-in mais usados

O campo `group` vem do schema do comando — **não inventar**. Os mais comuns:

| Father | Group | Descrição |
| --- | --- | --- |
| `trycatch` | `logic` | Bloco try/catch |
| `evaluateIf` | `logic` | Condicional if/else |
| `evaluatewhile` | `logic` | Loop while |
| `for` | `logic` | Loop for |
| `break` | `logic` | Quebrar loop |
| `group` | `logic` | Agrupar comandos |
| `execScriptPython` | `scripts` | Código Python inline |
| `stop` | `scripts` | Parar o robô |
| `stop_all` | `scripts` | Parar tudo |
| `log_message` | `system` | Log com nível (info/warn/error/fatal/trace) |
| `log_message_file` | `system` | Log em arquivo |
| `return` | `scripts` | Retornar valor |
| `request` | `connect` | Chamada HTTP |

> **Erro frequente:** usar `group: "logic"` em `execScriptPython` e `stop`. O correto é `group: "scripts"`.

### Preferir `log_message` a `execScriptPython` para logging simples

```json
{
  "father": "log_message",
  "command": "SUCESSO - Arquivo baixado: {NomeArquivo}",
  "options": "info",
  "group": "system",
  "id": "uuid"
}
```

Opções de nível: `trace`, `info`, `warn`, `error`, `fatal`. Reserve `execScriptPython` para lógica real — não para prints.

### Comandos de Lógica (IF / FOR / TryCatch)

```json
{
  "father": "evaluateIf",
  "command": "'{Var1}' == 'Valor'",
  "group": "logic",
  "id": "uuid",
  "children": [ ],
  "else":     [ ]
}
```

> **Atenção — `evaluateIf` avalia como Python:** variáveis string interpoladas sem aspas causam `NameError`. Use sempre aspas simples ao redor de variáveis texto: `"'{LogStatus}' == 'LOGIN_PAGE'"`. Para numéricas, casting é suficiente: `"int({QtdCards}) == 0"`.

```json
{
  "father": "trycatch",
  "group": "logic",
  "children": [ /* bloco try */ ],
  "else":     [ /* bloco catch */ ]
}
```

---

## Requisições HTTP Nativas (`request`)

Para chamadas REST use o comando nativo `request` — **não use módulos externos**.

```json
{
  "father": "request",
  "command": "{\"method\":\"post\",\"header\":\"{\\\"Authorization\\\":\\\"Bearer {token}\\\",\\\"Content-Type\\\":\\\"application/json\\\"}\",\"url\":\"http://host/api/recurso\",\"json\":\"{payload_json}\",\"params\":\"\",\"form\":\"\",\"proxy\":\"\",\"file\":\"\"}",
  "getvar": "http_response",
  "group": "connect",
  "id": "uuid-unico",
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

### Campos do `command` (todos obrigatórios, vazios quando não usados)

| Campo | Uso |
|---|---|
| `method` | `"get"`, `"post"`, `"put"`, `"delete"` |
| `header` | Headers como objeto JSON string: `"{\"Content-Type\":\"application/json\"}"` |
| `url` | URL completa; variáveis Rocketbot com `{var}` |
| `json` | Body JSON (POST/PUT) |
| `params` | Query params adicionais |
| `form` | Form data |
| `proxy` | Proxy (vazio se não usar) |
| `file` | Upload de arquivo (vazio se não usar) |

### Validação do response (padrão obrigatório)

O comando `request` **não expõe status HTTP separadamente**. Sempre validar via `execScriptPython`:

```python
import json, traceback
try:
    resp = json.loads('{http_response}')
    valor = resp.get('campo_esperado', '')
    if not valor:
        raise Exception('Campo ausente na resposta: ' + str(resp))
    SetVar('minha_var', valor)
except Exception as e:
    SetVar('erro_msg', 'ERRO: ' + traceback.format_exc())
    SetVar('minha_var', '')
```

---

## Sub-Skills de Módulos Instalados

Cada módulo instalado tem uma sub-skill dedicada com **todos os comandos, parâmetros e exemplos JSON**. Antes de usar qualquer módulo, leia a sub-skill correspondente.

| Módulo | Sub-Skill | O que faz |
| ------ | --------- | --------- |
| 2Captcha | `bot-rocketbot/2Captcha` | Resolver reCAPTCHA via API 2Captcha |
| AdvancedExcel | `bot-rocketbot/AdvancedExcel` | Filtros, formatação, planilhas, exportação Excel (84 cmds) |
| ArrayWork | `bot-rocketbot/ArrayWork` | Operações com arrays e tabelas |
| Base64Converter | `bot-rocketbot/Base64Converter` | Encode/decode de arquivos para Base64 |
| CSV | `bot-rocketbot/CSV` | Leitura, escrita e gestão de arquivos CSV |
| DocReader | `bot-rocketbot/DocReader` | Extração de dados de PDF e XPS |
| DownloadWait | `bot-rocketbot/DownloadWait` | Aguardar término de download do navegador |
| Fechas | `bot-rocketbot/Fechas` | Manipulação e formatação de datas |
| Files | `bot-rocketbot/Files` | Gestão de arquivos e pastas (criar, copiar, mover, ler) |
| Keyboard_ | `bot-rocketbot/Keyboard_` | Ações de teclado (digitar, atalhos, hotkeys) |
| O365 | `bot-rocketbot/O365` | Outlook e SharePoint via Microsoft Graph API |
| OCR-Google | `bot-rocketbot/OCR-Google` | OCR em imagens/web via Google Vision API |
| OCRSpace | `bot-rocketbot/OCRSpace` | OCR em imagens e PDFs via API OCR.space |
| OCR_Tesseract | `bot-rocketbot/OCR_Tesseract` | OCR offline com Tesseract (sem internet) |
| OneDrive | `bot-rocketbot/OneDrive` | Gerenciar arquivos e pastas no OneDrive |
| Orchestrator_Framework | `bot-rocketbot/Orchestrator_Framework` | Tarefas, transações, logs, alertas e controle de framework |
| Outlook365 | `bot-rocketbot/Outlook365` | Enviar, ler e responder e-mails Outlook |
| PDF | `bot-rocketbot/PDF` | Mesclar, dividir, preencher formulários PDF |
| Playwright | `bot-rocketbot/Playwright` | Automação web avançada com Playwright |
| RocketLog | `bot-rocketbot/RocketLog` | Logs para Orchestrator e alertas por e-mail |
| SAPObjetos | `bot-rocketbot/SAPObjetos` | Automação de SAP R3 e SAP Hana |
| SQLServer_ | `bot-rocketbot/SQLServer_` | Conexão SQL Server, queries, stored procedures |
| Strings | `bot-rocketbot/Strings` | Manipulação de strings (split, replace, trim, etc.) |
| System++ | `bot-rocketbot/System++` | Operações de sistema, variáveis de ambiente, .txt |
| WhatsappBusiness | `bot-rocketbot/WhatsappBusiness` | Enviar mensagens via API WhatsApp Business |
| WindowsControl | `bot-rocketbot/WindowsControl` | Controle de aplicações Windows (janelas, controles UI) |
| Xperience | `bot-rocketbot/Xperience` | Formulários do Rocketbot Xperience |
| assets_noc | `bot-rocketbot/assets_noc` | Recuperar assets e credenciais do Rocketbot NOC |
| chrome_undetected | `bot-rocketbot/chrome_undetected` | Chrome no modo undetected (bypass anti-bot) |
| downloaded_file | `bot-rocketbot/downloaded_file` | Obter caminho do último arquivo baixado |
| emailAdvanced | `bot-rocketbot/emailAdvanced` | E-mail avançado (IMAP/SMTP com anexos) |
| ftp_ | `bot-rocketbot/ftp_` | Conexão e gestão de servidor FTP |
| gdrive | `bot-rocketbot/gdrive` | Google Drive — upload, download, pastas |
| gmail_ | `bot-rocketbot/gmail_` | Gmail — enviar, ler, filtrar e-mails |
| readXML | `bot-rocketbot/readXML` | Extrair tags de arquivos XML / NF-e |
| regex | `bot-rocketbot/regex` | Busca e extração com expressões regulares |
| sftp_ | `bot-rocketbot/sftp_` | Conexão e gestão de servidor SFTP |
| webpro | `bot-rocketbot/webpro` | Web Pro — clicks, esperas, JS, scraping avançado (47 cmds) |

> **Regra:** antes de escrever qualquer comando de módulo, ler a sub-skill do módulo para confirmar o `module` (função), `module_name` (dir) e os IDs corretos dos parâmetros. Nunca adivinhar.

---

## Módulos do Marketplace

Antes de buscar no Marketplace, checar o que já está instalado com `mcp__rocketbot__list_modules`.

Para buscar módulos:
```
ToolSearch → mcp__rocketbot__search_marketplace_modules
```

Como fallback (quando MCP não retornar resultados), o script abaixo faz a busca direta:
```bash
python .agent/skills/bot-rocketbot/scripts/search_marketplace.py "Termo (ex: SAP, Excel)"
```

---

## ⚠️ Escopo de Funções no execScriptPython e execPython

O `execScriptPython` (inline) e o `execPython` (arquivo `.py`) executam em um **escopo especial**, equivalente a `exec(codigo, globals_dict, locals_dict)` com dicts de globals e locals diferentes. Isso afeta **qualquer nome definido no nível superior do script** que seja referenciado de dentro de uma função (`def`) — não só imports, mas também variáveis (`var = valor`) e outras funções (`def outra(): ...`) criadas pelo próprio script. Código no nível superior (fora de qualquer `def`) não sofre esse problema.

**Caso 1 — imports não visíveis dentro de função:**
```python
# ❌ ERRADO
import pandas as pd
def clean_valor(val):
    if pd.isna(val):   # NameError: 'pd' is not defined
        return ""

# ✅ CORRETO — reimportar dentro da função
def clean_valor(val):
    import pandas as pd
    if pd.isna(val):
        return ""

# ✅ MELHOR — usar Python nativo (sem dependência de biblioteca)
def clean_valor(val):
    if val is None or (isinstance(val, float) and val != val):
        return ""
```

**Caso 2 — variáveis e funções do próprio script não visíveis dentro de outra função** (validado em robô real com `execPython` + Selenium, projeto FasiTransportes/eFornecedores):
```python
# ❌ ERRADO — NameError ao chamar enviar_alerta() dentro de processar()
limite = float(GetVar("limite"))
def enviar_alerta(msg):
    print(msg)
def processar(valor):
    if valor > limite:                       # NameError: name 'limite' is not defined
        enviar_alerta("acima do limite")     # NameError: name 'enviar_alerta' is not defined

# ✅ CORRETO — vincular como parâmetro com valor padrão na própria definição
limite = float(GetVar("limite"))
def enviar_alerta(msg):
    print(msg)
def processar(valor, limite=limite, enviar_alerta=enviar_alerta):
    if valor > limite:
        enviar_alerta("acima do limite")
```

Valores-padrão de parâmetro são avaliados **uma única vez**, no momento em que a instrução `def` é executada — nesse ponto a variável ainda é visível normalmente. O valor fica "congelado" no objeto função, eliminando qualquer dependência de lookup de escopo em tempo de chamada. Use esse padrão sempre que uma função (`def`) no script precisar de uma variável de configuração (`GetVar`) ou de outra função auxiliar do mesmo arquivo. Detalhes adicionais e mais exemplos em `../rocketbot-native-scripts/SKILL.md` (seção do comando `execPython`).

**Caso 3 — classes de exceção importadas usadas em `except` dentro de uma função:**
```python
# ❌ ERRADO — NameError so na primeira vez que validar_pagina() e chamada
from selenium.common.exceptions import NoSuchElementException
def validar_pagina(driver):
    try:
        driver.find_element("id", "x")
    except NoSuchElementException:        # NameError: name 'NoSuchElementException' is not defined
        return False
    return True

# ✅ CORRETO
from selenium.common.exceptions import NoSuchElementException
def validar_pagina(driver, NoSuchElementException=NoSuchElementException):
    try:
        driver.find_element("id", "x")
    except NoSuchElementException:
        return False
    return True
```
Esse caso é especialmente traiçoeiro porque o erro só aparece quando o caminho de código que usa a exceção é **de fato executado** — um teste superficial pode passar mesmo com o bug presente. Trate qualquer nome do topo do arquivo (variável, função, ou classe importada) referenciado dentro de uma função como suspeito até prová-lo testado dentro daquela função especificamente.

> **Robustez adicional para robôs Selenium de longa duração:** mesmo corrigindo o escopo, exceções transitórias do Selenium (`TimeoutException`, `InvalidSessionIdException` por sessão de navegador perdida, etc.) podem ocorrer naturalmente durante uma automação web longa. Se o loop principal do robô não tiver um `try/except` próprio, essa exceção propaga até o handler de mais alto nível do script (que tipicamente faz `print(erro); raise`) e **encerra o processo inteiro**. Para um robô que deve continuar tentando até concluir o trabalho, envolva o corpo do loop principal em seu próprio `try/except`, capturando qualquer exceção, logando, e reiniciando o ciclo (ex.: novo login) em vez de deixar propagar.

**Caso 4 — list/dict/set comprehensions no nível superior do script (sem nenhuma `def`):**
```python
# ❌ ERRADO — NameError mesmo sem nenhuma funcao def envolvida
limite = float(GetVar("limite"))
valores = [10, 20, 30]
valores_ok = [v for v in valores if v < limite]   # NameError: name 'limite' is not defined

# ✅ CORRETO — for explicito, sem escopo implicito
limite = float(GetVar("limite"))
valores = [10, 20, 30]
valores_ok = []
for v in valores:
    if v < limite:
        valores_ok.append(v)
```
Em Python 3, toda comprehension (list/dict/set) e generator expression cria um **escopo de função implícito**, mesmo quando escrita direto no corpo do script, fora de qualquer `def`. Por isso ela sofre a mesma separação `globals`/`locals` do `execPython` que afeta funções explícitas. **Se uma comprehension no nível superior do script referencia uma variável "externa" (não o próprio item do loop), reescreva como `for` explícito.** Comprehensions dentro de uma função real (`def`) que referenciam parâmetros/locais dessa função não têm esse problema — ali a comprehension fecha sobre a função-mãe via cell variables, que funcionam normalmente.

**Caso 5 — módulos importados dentro de uma função, de forma imprevisível:**
```python
# Em uma funcao real, foi observado:
import csv
def salvar_log(caminho, linha):
    with open(caminho, 'a') as f:
        csv.writer(f).writerow(linha)   # NameError: name 'csv' is not defined

# mesmo que, na MESMA funcao, chamadas a outros imports do topo do arquivo
# (By, WebDriverWait, EC, sleep, random) funcionem sem erro nenhum.
```
```python
# ✅ CORRETO
import csv
def salvar_log(caminho, linha, csv=csv):
    with open(caminho, 'a') as f:
        csv.writer(f).writerow(linha)
```
Esse caso é o mais traiçoeiro de todos porque **não há garantia de quais nomes vão falhar** — em um teste real, `csv` falhou dentro de uma função enquanto vários outros imports do topo do arquivo, usados na mesma função, funcionaram normalmente. Não dá para prever isso por inspeção de código; só testando o caminho de execução específico. **A defesa robusta é: em toda função nova, passe como parâmetro com valor padrão TODO nome usado que vem do topo do arquivo — variável, função, classe de exceção, ou módulo importado — sem assumir que "esse aqui com certeza funciona" só porque outro funcionou ao lado.**

---

## ⚠️ Bibliotecas Externas no execScriptPython

O Rocketbot instala dependências dos módulos em `{ROCKETBOT_ROOT}/modules/libs/`. Essas **não ficam disponíveis automaticamente** — adicionar o path manualmente:

```python
import sys
sys.path.insert(0, r"{ROCKETBOT_ROOT}/modules/libs")
import pandas as pd   # ex: pandas 0.25.3 do AdvancedExcel
```

> Verificar versões disponíveis com `mcp__rocketbot__get_module_schema` no módulo instalado.

---

## ⚠️ Serialização de Variáveis no execScriptPython

Quando um módulo (ex: `AdvancedExcel ReadCells`) armazena lista/dict via `SetVar`, o Rocketbot pode serializar como string internamente.

```python
# ✅ SEMPRE usar ast.literal_eval como fallback para listas/dicts de módulos
import ast

raw = GetVar("minha_var")
if isinstance(raw, str):
    dados = ast.literal_eval(raw)
elif isinstance(raw, (list, tuple, dict)):
    dados = raw
else:
    raise Exception("Formato inesperado: " + type(raw).__name__)
```

| Situação | Tratamento |
|---|---|
| `SetVar` com `str` | Direto |
| `SetVar` com `int/float` | `int(GetVar(...))` |
| `SetVar` com `list/dict` | `ast.literal_eval` se `str` |
| `ReadCells` AdvancedExcel | `ast.literal_eval` obrigatório |

---

## ⚠️ Armadilhas ao declarar `vars` (tipo de variável)

Ao declarar variáveis do robô (`vars=[...]` em `create_robot`/`update_robot`), o campo `type` importa
além do óbvio:

| Situação | Regra |
|---|---|
| Senha, token, secret | Declarar com `type:"password"` (nunca `type:"string"`) — Rocketbot mascara o valor no painel de variáveis e em volcados/logs. O usuário associado (ex: login) pode continuar como `string`. |
| Lista/array | **Nunca declarar como `type:"list"`** — quebra o editor de variáveis do Studio (o campo de input da data some, tanto com `data:""` quanto `data:"[]"`). Declarar como `type:"string"` com `data:""`; um `SetVar(nome, lista_python)` grava o `repr()` da lista como string e funciona normalmente no resto do fluxo. |
| Ler uma variável que guarda lista | `GetVar(nome)` retorna a **representação em string** da lista (`"['a', 'b']"`), não uma lista Python. Para contar itens ou montar um CSV (ex: para `msg_log`), calcular no mesmo `execScriptPython` que monta a lista, salvando em variáveis auxiliares string: |

```python
SetVar('itens', lista)                     # lista (grava como repr string)
SetVar('itens_count', str(len(lista)))     # auxiliar string — não usar GetVar('itens') depois
SetVar('itens_csv', ', '.join(lista))      # auxiliar string
```

---

## ⚠️ Posicionamento de validação pós-comando (`res`/`validate_res`)

Quando o robô usa um bot auxiliar tipo `validate_res` (ou um `IF` equivalente) para checar o
resultado de uma operação anterior, ele deve vir **imediatamente após o comando/bot que retorna
em `res`**, dentro do bot filho — nunca como último passo de `main`. Em `main` normalmente não há
um comando que deixe um `res` significativo (cada filho já valida internamente o seu), então validar
ali checaria um valor desatualizado ou arbitrário. `main` deve apenas orquestrar a sequência de
bots filhos (ex: `config → login → extract_data → killdriver`), delegando a validação a cada filho.

---

## ⚠️ Playwright — `domcontentloaded` em vez de `networkidle` no goto

Páginas com polling/WebSocket contínuo (ex: Mercado Livre, dashboards SPA) **nunca atingem** `networkidle` e causam timeout no `goto`. Use sempre:

```json
{ "wait_until": "domcontentloaded" }
```

Depois, adicione um `wait_for_load_state` separado com `"load_state": "networkidle"` e `stop_onerror: false` para aguardar sem travar o robô se o idle não vier.

---

## Conformidade LGPD (obrigatório quando o robô toca dados pessoais)

Sempre que o robô manipular, trafegar, logar ou armazenar dados pessoais (nome, CPF, email,
endereço, login, senha, IP, dados de saúde, biométricos, etc.), aplicar obrigatoriamente
as políticas da skill `lgpd-compliance`.

```
→ Consultar skill: lgpd-compliance
```

Regras críticas no contexto Rocketbot:

- **Credenciais**: nunca hardcode em `command` JSON — usar `vars` do robô ou Variáveis Globais
- **Logs**: `log_message` nunca deve interpolar variáveis com PII (senhas, CPF, email)
- **`request`**: sempre `https://` em endpoints com dados pessoais; nunca desabilitar SSL
- **`execScriptPython`**: nunca `print()` com PII — logar apenas IDs e status
- **SQLite (`.db`)**: não armazenar senhas/tokens em texto claro
- **Finalização**: zerar variáveis com PII via `SetVar` com `""` e deletar arquivos temporários

---

## Documentação do Robô (obrigatório ao finalizar)

Após o robô ser criado ou significativamente editado **e o usuário aprovar o resultado**,
invocar a skill `rocketbot-doc` para gerar o arquivo Markdown de documentação.

```
→ Invocar skill: rocketbot-doc
```

A skill `rocketbot-doc` irá:
1. Sugerir um nome de arquivo descritivo (ex: `Consulta_CNPJ.md`)
2. Confirmar com o usuário o nome e o diretório de destino
3. Gerar o `.md` com descrição, passo a passo, variáveis e integrações
4. Salvar no mesmo diretório do arquivo do robô
