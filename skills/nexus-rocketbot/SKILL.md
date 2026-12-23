---
name: nexus-rocketbot
description: 'Skill para criar, editar e manipular aplicações no Rocketbot Nexus (plataforma low-code de apps internos)
  via MCP: telas (screens), tabelas de dados, fontes de dados nativas (Data Sources), queries, API Calls, JS Functions,
  ações de componentes, header e footer. Use sempre que o usuário pedir para criar um "app Nexus", "dashboard Nexus",
  "tela no Nexus", mencionar "mcp__nexus", "Rocketbot Nexus", "governança RPA" como app interno, ou pedir para conectar
  uma fonte de dados nativa (ex: Rocketbot Orchestrator, PostgreSQL, MySQL, Google Sheets, S3, Supabase) dentro
  de um app Nexus. Para robôs RPA no Rocketbot Studio local, use a skill bot-rocketbot. Para robôs cloud no Saturn
  Studio, use saturn-rocketbot. Para criar módulos do Marketplace, use rocketbot-module-dev.'
metadata:
  versao: 1.0.0
  data: '2026-07-07'
---

## Compatibilidad de esta instalación con Codex

En Codex, identifica las herramientas MCP disponibles en esta sesión y usa sus nombres y esquemas reales; ToolSearch y las rutas .claude/mcp.json que aparecen abajo son ejemplos del cliente original. La configuración MCP de Codex se gestiona con `codex mcp` y `~/.codex/config.toml`. Si falta la conexión, informa qué componente falta antes de continuar con operaciones dependientes del MCP.

# nexus-rocketbot Skill

## O que é o Rocketbot Nexus

Nexus é a plataforma **low-code de apps internos** da Rocketbot: permite montar dashboards e
telas de negócio (StatCards, tabelas, gráficos, gauges, formulários) ligados a dados reais —
tabelas internas próprias, ou fontes de dados nativas externas (Rocketbot Orchestrator, bancos
SQL, Google Sheets, S3, etc.) — sem escrever um front-end do zero. É um produto **distinto** do
Rocketbot Studio (robôs RPA locais) e do Saturn Studio (robôs RPA cloud).

## Ecossistema Rocketbot — Orientação de Skill

| Situação | Skill a usar |
|---|---|
| **App/dashboard low-code** (telas, tabelas, dados) | **Esta skill** |
| Robô no **Rocketbot local** (Studio desktop) | `bot-rocketbot` |
| Robô no **Saturn Studio** (cloud, JWT SSE) | `saturn-rocketbot` |
| Criar/documentar **módulo do Marketplace** | `rocketbot-module-dev` |

Esta validação foi feita **ao vivo**, construindo um app real (9 telas, ~20 tabelas, 9 JS
Functions, 1 API Call, 1 Data Source nativa) contra o MCP Nexus em produção. Ver
`../mcp-nexus-validacao/SKILL.md` (pasta `01-Governanca`) para o relatório completo de bugs e
recomendações abertas — esta skill foca em **como usar o que funciona hoje**.

---

## 1. Ferramentas MCP Disponíveis (39 tools)

Sempre usar `ToolSearch` com `select:mcp__nexus__<tool>` antes de invocar — a maioria vem
deferida. Agrupe várias no mesmo `ToolSearch` (aceita lista separada por vírgula).

### Aplicação
| Tool | Uso |
|---|---|
| `list_applications` | Lista apps do dono da MCP key |
| `get_application` | Detalhes de um app (por ID ou slug) |
| `create_application` | Cria app novo (`name` obrigatório) |
| `update_application` | Atualiza nome/slug/ícone/tema/publicação |
| `delete_application` | Apaga o app (destrutivo) |

### Telas (Screens)
| Tool | Uso |
|---|---|
| `list_screens` | Lista telas do app |
| `get_screen` | Retorna o `content` (árvore de componentes) de uma tela |
| `create_screen` | Cria tela nova — **ver bug crítico na seção 3** |
| `update_screen` | Atualiza `content`/`name`/`slug`/`isDefault` — **shape especial, ver seção 3** |
| `delete_screen` | Apaga a tela (destrutivo — cuidado com a tela `isDefault`) |
| `list_component_types` | Lista todos os `type` válidos de componente, com `idPrefix`, `defaultLayout`, `maxHeight` |
| `get_component_schema` | Schema completo de props (com enums) de **um** componente específico |

### Tabelas e Linhas de Dados
| Tool | Uso |
|---|---|
| `list_tables` | Lista tabelas do app (internas e externas via Data Source) |
| `create_table` | Cria tabela interna (schema de colunas) |
| `update_table` | Atualiza nome/schema de uma tabela |
| `get_table_rows` | Lê as linhas de uma tabela (interna ou live de Data Source) |
| `insert_row` / `update_row` / `delete_row` | CRUD de linhas em tabela interna |

### Queries (consultas salvas sobre AppTables internas)
| Tool | Uso |
|---|---|
| `list_queries` | Lista queries do app |
| `create_query` | Cria query (SELECT/COUNT/INSERT/UPDATE/DELETE) sobre uma tabela interna |
| `update_query` | Atualiza uma query existente |
| `delete_query` | Apaga uma query |
| `execute_query` | Executa uma query salva (com `parameters`) |

### API Calls (chamadas HTTP externas configuráveis)
| Tool | Uso |
|---|---|
| `list_api_calls` | Lista API Calls do app |
| `create_api_call` | Cria uma API Call — **ver formato exato na seção 5** |
| `update_api_call` | Atualiza método/URL/headers/auth/body |
| `delete_api_call` | Apaga |

### JS Functions
| Tool | Uso |
|---|---|
| `list_functions` | Lista funções do app |
| `create_function` | Cria função JS — **ver runtime disponível na seção 4** |
| `update_function` | Atualiza código/descrição/ativação |
| `delete_function` | Apaga |

### Ações de componente (Actions)
| Tool | Uso |
|---|---|
| `create_action` | Vincula uma ação (`ExecuteQuery`, `ExecuteApiCall`, `Navigate`, `ShowAlert`, `SetValue`, `RunScript`, `Show`, `Hide`) a um `trigger` (`onClick`, `onLoad`, `onChange`, `onSubmit`...) de um componente |
| `update_action` | Atualiza uma ação |
| `delete_action` | Apaga uma ação |

> ⚠️ **Não validado nesta rodada**: `create_action`/`update_action`/`delete_action` e
> `create_query`/`update_query`/`execute_query` têm schema rico (ver `../mcp-nexus-validacao/SKILL.md`
> §5) mas não foram exercitados em produção nesta sessão — todo o app de exemplo foi construído
> ligando `TableData`/`StatCard` diretamente a tabelas (`mode: "live"`) ou a `JS Functions`
> (`mode: "static"`, binding `{{ $fn.nome() }}`), sem passar pelo sistema de Queries/Actions.
> Se o app precisar de **botões que gravam dados** (formulários, aprovações), este é o caminho
> a explorar — testar com cautela e validar o resultado antes de generalizar.

### Header / Footer
| Tool | Uso |
|---|---|
| `get_header_config` / `update_header_config` | Logo, título, cores, menu de navegação (links para telas por **UUID**, nunca slug) |
| `get_footer_config` / `update_footer_config` | Cores, altura, HTML customizado (`style=""` funciona, `class=""` é ignorada) |

### ⚠️ Ausência notável: Data Sources não têm ferramenta MCP

**Não existe** `create_data_source` / `list_data_sources` / `update_data_source` /
`delete_data_source` / `import_data_source_table` no MCP. Conectar uma fonte de dados nativa
(Rocketbot Orchestrator, PostgreSQL, MySQL, Google Sheets, Supabase, S3, Gateway On-Premises) e
importar as tabelas dela **só é possível pela UI web** (`Data Manager → Data Sources → New
Source`). Isso é o maior buraco de cobertura do MCP hoje — ver `../mcp-nexus-validacao/SKILL.md` §4 para
o workaround (automação de navegador) e a recomendação aberta.

---

## 2. Estrutura de uma Tela (Screen)

`content` é sempre uma árvore de `ComponentDefinition`:

```json
{
  "type": "Container",
  "id": "cnt_algo_root",
  "props": { "direction": "vertical", "gap": 16, "padding": 20 },
  "layout": { "x": 0, "y": 0, "w": 12, "h": 20 },
  "children": [ /* mais componentes, recursivamente */ ]
}
```

- **Raiz sempre `Container`.** Grid de 12 colunas (`w` até 12); `y`/`h` empilham verticalmente.
- **Sempre chamar `list_component_types` antes de montar uma tela nova** — não adivinhar
  `type`/`idPrefix`. Use `get_component_schema({type})` para os `props` exatos de um componente
  específico (com `enum` de valores válidos).
- Convenções de `idPrefix` observadas na prática: `txt_` (Text), `stc_` (StatCard), `tbd_`
  (TableData), `cnt_` (Container), `alt_` (Alert), `gau_` (Gauge), `cht_` (Chart), `lst_` (List),
  `kpi_` (KPI) — confirmar sempre contra `list_component_types`, pois a lista é a fonte de
  verdade e pode ganhar novos tipos.

---

## 3. Bug Crítico Confirmado — `create_screen` com `content`

`create_screen` **aceita** `content` no schema, mas na prática **falha de forma confiável** com
`"Invalid component tree structure"` quando `content` é enviado na criação — independentemente
de o JSON estar correto. `update_screen` com o **mesmo** `content` funciona normalmente.

**Workaround obrigatório (sempre seguir esta ordem):**

```
1. create_screen({ applicationId, name, slug, isDefault })   // SEM content
   → retorna screenId

2. update_screen({ screenId, summary: "...", data: { content: {...árvore completa...} } })
   → aplica a árvore de componentes
```

### Shape assimétrico entre `create_screen` e `update_screen`

- `create_screen`: parâmetros **soltos** — `{ applicationId, name, slug, content, isDefault }`.
- `update_screen`: parâmetros **envelopados** em `data` — `{ screenId, summary?, data: { content,
  name, slug, isDefault } }`. Chamar `update_screen` com `content` solto (sem o envelope `data`)
  retorna erro de validação (`"data": Required`).

Essa assimetria já causou erro real durante o desenvolvimento — sempre revisar o schema de
`update_screen` via `ToolSearch` antes de montar a chamada se fizer tempo desde o último uso.

---

## 4. JS Functions — Runtime Disponível

Helpers confirmados dentro do código de uma `create_function`/`update_function`:

| Helper | Uso |
|---|---|
| `params.nome` | Parâmetros passados na invocação |
| `table.list("nome_interno_da_tabela", { limit })` | Lista linhas de uma tabela (interna **ou** live de Data Source). Retorna `{ data: [...] }` ou array direto — sempre tratar os dois casos: `const rows = (result && result.data) ? result.data : (Array.isArray(result) ? result : []);` |
| `query.execute("nome_da_query", { params })` | Executa uma query salva |
| `api.execute("nome_da_api_call", { params })` | Executa uma API Call salva |
| `$user.email` / `$user.name` / `$user.role` | Dados do usuário logado |
| `$now` | Timestamp atual |
| `$var.NOME_VARIAVEL` | Variável de ambiente do app |

### ⚠️ Não existe `fetch()` global

Tentar `fetch(url)` dentro de uma JS Function falha com `{"success": false, "message": "fetch is
not a function"}`. **Nunca usar `fetch` diretamente** — para chamar uma API externa, criar uma
`API Call` (seção 5) e invocá-la de dentro da Function via `api.execute("NomeDaApiCall", {})`.

### Padrão validado: derivar dados quando uma tabela "real" vem vazia

Em conectores nativos (ex: Rocketbot Orchestrator), algumas tabelas individuais podem retornar
**0 registros** para uma conta específica mesmo estando corretamente conectadas ao vivo (ver
`../mcp-nexus-validacao/SKILL.md` §4.2). Nesse caso, o padrão que funcionou foi criar uma Function que
deriva os dados de uma tabela-irmã que **tem** dados:

```javascript
// Exemplo real: tabela "robots" retornava 0 linhas, mas "processes" tinha dados
// e cada processo carrega processes[i].last_robot com os dados do robô.
const result = await table.list("processes", { limit: 200 });
const rows = (result && result.data) ? result.data : (Array.isArray(result) ? result : []);
const out = [];
for (const row of rows) {
  const d = row.data || row;              // linhas de Data Source vêm como {id, data:{...}}
  const robot = d.last_robot || {};
  out.push({ process_name: d.name, robot_name: robot.name || "", status: robot.status });
}
return out;
```

Bind no componente com `mode: "static"` e `data: "{{ $fn.nomeDaFuncao() }}"` (não `mode: "live"`
+ `tableId`, que é só para tabelas com dados diretos).

### Parsing de campos JSON-string aninhados

Colunas vindas de conectores externos frequentemente chegam como **string JSON**, não objeto —
sempre `JSON.parse` com `try/catch` antes de acessar propriedades:

```javascript
let cpuPct = null;
try {
  const c = typeof d.cpu === "string" ? JSON.parse(d.cpu) : d.cpu;
  if (c && typeof c.percent === "number") cpuPct = Math.round(c.percent);
} catch (e) {}
```

---

## 5. API Calls — Formato Exato de Configuração

Campos de `config` (não documentados de forma óbvia na primeira tentativa — validados por
tentativa e erro real em produção):

| Campo | Formato correto | Erro comum |
|---|---|---|
| `headers` | **Array** de `{name, value}` | Objeto `{"Authorization": "..."}` — a UI de headers não reconhece e mostra linha vazia |
| `authentication` | `{ "type": "bearer", "token": "..." }` | Confiar só nos headers sem preencher `authentication` — a UI pode não persistir o token corretamente sem isso |
| `body` | Chave **`body`** (string JSON) | Usar `bodyTemplate` — causa erro em runtime: `"template.replace is not a function"` |
| `responseMapping` | Dot-path (ex: `"data.items"`) ou vazio | — |

```json
{
  "authentication": { "type": "bearer", "token": "<TOKEN>" },
  "headers": [
    { "name": "Authorization", "value": "Bearer <TOKEN>" },
    { "name": "Content-Type", "value": "application/json" }
  ],
  "queryParams": [],
  "body": "{}",
  "responseMapping": ""
}
```

Depois de criar, sempre testar a API Call diretamente na UI (aba **API Calls**) antes de ligá-la
a uma Function ou tela — erros de auth/body só aparecem em execução real.

---

## 6. Bindings — Referência

| Binding | Resolve para |
|---|---|
| `{{ $fn.nomeDaFuncao(args) }}` | Retorno de uma JS Function (ex: `$fn.countRecords({tableId})` já confirmado funcionando embutido) |
| `{{ queries.nomeDaQuery.data }}` / `{{ queries.nomeDaQuery.data[0].campo }}` | Resultado de uma Query salva |
| `{{ $user.email }}` / `{{ $user.name }}` / `{{ $user.role }}` | Dados do usuário logado |
| `{{ $now }}` | Timestamp atual |
| `{{ $var.NOME }}` | Variável de ambiente do app |

Usados em qualquer prop de string de componente (`value` de `StatCard`, `data` de `TableData`
em `mode: "static"`, `message`/`title` de `Alert`, etc.).

---

## 7. Fluxo de Trabalho Recomendado

```
1. PLANEJAMENTO
   └─ Levantar com o usuário: quais indicadores, quais fontes de dado são REAIS
      vs ILUSTRATIVAS desde o início (evita retrabalho de "descobrir depois")

2. DESCOBERTA DE COMPONENTES (sempre antes de montar telas)
   ├─ list_component_types                    → tipos e idPrefix válidos
   └─ get_component_schema({type})             → props exatos de cada um usado

3. DADOS
   ├─ Se há Data Source nativa a conectar → avisar o usuário que precisa ser pela UI
   │   (ou, se houver Claude in Chrome disponível, oferecer fazer a navegação)
   ├─ list_tables                              → o que já existe (interno + externo)
   ├─ create_table                             → tabelas fictícias/complementares, se necessário
   └─ get_table_rows                           → SEMPRE conferir se uma tabela "live" tem
       linhas de fato antes de assumir que está "conectada" (ver bug §4.2 da validação)

4. LÓGICA (quando dado direto não bate com o que a tela precisa)
   ├─ create_function                          → transformar/agregar dados (table.list, nunca fetch)
   └─ create_api_call                          → só quando precisar chamar algo fora do Nexus

5. TELAS
   ├─ create_screen (SEM content)              → screenId
   └─ update_screen (COM content, dentro de "data") → aplica a árvore

6. VERIFICAÇÃO
   ├─ Rodar cada Function nova direto no painel de Functions antes de vincular a uma tela
   ├─ Abrir a tela no editor (duplo-clique no card da tela → .../screens/{id}/editor)
   └─ Conferir Preview — bindings não resolvidos aparecem como {{ $fn.x }} literal na tela

7. TRANSPARÊNCIA COM O USUÁRIO
   └─ Marcar claramente, por tela e por indicador, o que é real/ao vivo vs exemplo/ilustrativo
      — usar componente Alert para isso dentro do próprio app, não só em relatório à parte
```

---

## 8. Boas Práticas

1. **Nunca confiar que "Data Source conectada" == "tabela tem dados"** — testar `get_table_rows`
   em cada tabela importada antes de vinculá-la a uma tela.
2. **`create_screen` nunca leva `content`** — sempre o padrão create-vazio → update-com-conteúdo.
3. **Nunca usar `fetch()`** dentro de JS Functions — usar `api.execute`/`table.list`/`query.execute`.
4. **`headers` de API Call é array, nunca objeto.**
5. **Consultar `list_component_types`/`get_component_schema` antes de inventar props de
   componente** — evita retrabalho por props inexistentes silenciosamente ignoradas.
6. **Segredos (tokens de Data Source/API Call) nunca hardcoded em texto solto na conversa** —
   tratar como credencial sensível mesmo dentro do fluxo de configuração.
7. **Separar visualmente real de ilustrativo** dentro do próprio app (componente `Alert`), não
   só documentar externamente — o usuário final do dashboard não lê relatórios de skill.

---

## 9. Conformidade LGPD (obrigatório quando o app toca dados pessoais)

Sempre que o app Nexus exibir, armazenar ou consultar dados pessoais (nome, CPF, email, dados de
colaboradores, clientes, etc.) via tabelas internas, Data Sources ou API Calls, aplicar
obrigatoriamente as políticas da skill `lgpd-compliance`.

```
→ Consultar skill: lgpd-compliance
```

Pontos críticos no contexto Nexus:
- **Tokens de Data Source/API Call**: nunca expor em texto puro em telas (`Text`/`Alert`) —
  são credenciais, mesmo quando usados só para leitura.
- **Tabelas com dados de exemplo populados a partir de dados reais**: nunca usar dados reais de
  produção como "exemplo" — gerar sempre dados fictícios sintéticos.
- **Queries WRITE/DELETE**: sempre com `filters` explícitos (a própria ferramenta já exige isso
  para UPDATE/DELETE) — nunca permitir uma ação de exclusão em massa sem filtro.

---

## 10. Documentação do App (obrigatório ao finalizar)

Após o app ser criado ou significativamente editado **e o usuário aprovar o resultado**, gerar
um relatório de status (real vs ilustrativo por tela, análogo ao usado nesta validação) e
oferecer salvar como `.md`/`.docx` no diretório do projeto do usuário — seguindo o mesmo espírito
da skill `rocketbot-doc`, adaptado para apps Nexus (não há uma skill dedicada ainda; usar
`rocketbot-doc` como referência de estrutura até que uma `nexus-doc` seja criada).
