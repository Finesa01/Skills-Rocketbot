---
name: mcp-nexus-validacao
description: 'Validação do MCP Rocketbot Nexus: o que funciona, bugs confirmados, ausências de cobertura e recomendações
  para desenvolver apps low-code eficientemente com Claude Code/Cowork. Gerado com base em uma construção real e
  completa de app em produção (9 telas, ~20 tabelas, 9 JS Functions, 1 API Call, 1 Data Source nativa via UI web).'
metadata:
  versao: 1.0.0
  data: '2026-07-07'
---

## Compatibilidad de esta instalación con Codex

Este informe describe pruebas históricas en el entorno de su autor. Comprueba la versión, las herramientas y los resultados del entorno actual antes de aplicar sus conclusiones; no constituye una validación de esta instalación.

# Validação do MCP Rocketbot Nexus — Relatório para Desenvolvimento com Claude Code/Cowork

## 1. Visão Geral

O MCP Nexus expõe **39 ferramentas** que cobrem aplicação, telas, tabelas, linhas, queries, API
Calls, JS Functions, ações de componente e header/footer. Esta validação (v1.0.0) foi feita **ao
vivo**, construindo do zero um app real de governança RPA (9 telas, ~20 tabelas entre internas e
externas, 9 JS Functions, 1 API Call, 1 Data Source nativa) e usando o resultado em produção.

Ao contrário da validação do MCP Rocketbot (robôs RPA), esta é a **primeira rodada** de
validação do MCP Nexus — não há uma v0 anterior para comparar. Todas as tabelas abaixo refletem
comportamento observado diretamente, não inferido.

---

## 2. Resumo Executivo

| Área | Situação |
|---|---|
| Aplicação, Telas, Tabelas internas, JS Functions | ✅ Funcionam bem, com 1 bug de workaround conhecido (`create_screen`) |
| API Calls | ✅ Funciona, mas o formato de `config` não é óbvio na primeira tentativa (3 erros até acertar) |
| Data Sources (conectores nativos) | ⚠️ **Sem cobertura MCP nenhuma** — só via UI web |
| Queries / Actions | ⚠️ Schema rico e aparentemente completo, mas **não exercitado** nesta validação (app construído só com bindings diretos + Functions) |
| `update_table` (rename) | ❌ Campo `name` não refletiu mudança em teste real (tabelas internas) |
| Estabilidade geral | ⚠️ 2 timeouts pontuais (`list_tables`) durante a sessão, resolvidos no retry |

---

## 3. Catálogo Completo — 39 Ferramentas

### Aplicação
| Ferramenta | Status | Observação |
|---|---|---|
| `list_applications` | ✅ | Usado para localizar o app de trabalho |
| `get_application` | ⚠️ Não exercitado nesta validação | Schema simples (`appIdOrSlug`) |
| `create_application` | ✅ | Cria com `name` (único obrigatório) |
| `update_application` | ⚠️ Não exercitado nesta validação | Aceita `name`/`slug`/`icon`/`themeConfig`/`isPublished`/`description`/`cardBackground` |
| `delete_application` | ⚠️ Não exercitado nesta validação | Destrutivo |

### Telas (Screens)
| Ferramenta | Status | Observação |
|---|---|---|
| `list_screens` | ✅ | Retorna `content` completo de cada tela — payload pode ficar grande (>60KB) em apps com muitas telas; considerar paginar/filtrar manualmente no lado do cliente |
| `get_screen` | ✅ | |
| `create_screen` | ❌ **Bug confirmado** | Enviar `content` no `create_screen` falha com `"Invalid component tree structure"` de forma consistente, mesmo com JSON correto. Workaround: criar sem `content`, depois `update_screen` com o conteúdo completo. Ver skill `../nexus-rocketbot/SKILL.md` §3. |
| `update_screen` | ✅ (com ressalva) | Funciona bem, mas exige `data: { content, ... }` — chamar com `content` solto retorna erro de validação `"data": Required`. Shape assimétrico em relação a `create_screen` (que recebe `content` solto no schema, embora rejeite em runtime). |
| `delete_screen` | ✅ (destrutivo) | Cuidado: apagar a tela `isDefault` sem recriá-la quebra a navegação padrão do app — confirmado ao apagar por engano a tela Home nesta sessão; foi necessário recriar com novo `slug` porque o antigo ficou reservado mesmo após o delete |
| `list_component_types` | ✅ | **Não usado no início da sessão** — todas as telas foram montadas por convenção aprendida em interações anteriores, não consultando esta ferramenta. Recomendação de processo, não bug: sempre chamar antes de montar telas novas |
| `get_component_schema` | ✅ | Idem — disponível mas não usado nesta sessão |

### Tabelas e Linhas
| Ferramenta | Status | Observação |
|---|---|---|
| `list_tables` | ✅ (com hiccup) | Funcionou bem na maior parte; 2 chamadas consecutivas falharam com "Request timed out" / "Server nexus unavailable" durante a sessão, resolvidas ao tentar novamente minutos depois — parece transiente, não determinístico |
| `create_table` | ✅ | |
| `update_table` | ❌ **Bug observado** | Tentativa de renomear o campo interno `name` de uma tabela (para liberar o nome para importação de uma tabela externa de mesmo nome) não teve efeito — `list_tables` posterior mostrou `name` e `updatedAt` inalterados, sem erro reportado na chamada. Workaround usado: `delete_table` da tabela antiga + reimportar a externa. Não testado se a limitação é específica de tabelas internas ou geral. |
| `get_table_rows` | ✅ (com trap importante) | Ver §4.2 abaixo — tabelas external/live podem retornar array vazio mesmo com a Data Source corretamente configurada e testada |
| `insert_row` / `update_row` / `delete_row` | ⚠️ Não exercitado nesta validação | Usado apenas indiretamente (população inicial de tabelas fictícias foi feita por outro caminho); schema é direto (`tableId`+`data`, e `rowId`+`tableId` para update/delete) |

### Queries
| Ferramenta | Status | Observação |
|---|---|---|
| `list_queries` / `create_query` / `update_query` / `delete_query` / `execute_query` | ⚠️ **Não exercitado nesta validação** | Schema é rico: suporta SELECT/COUNT/INSERT/UPDATE/DELETE sobre AppTables internas, com `filters`/`sort`/`limit`/`offset` e placeholders `{{param}}` resolvidos via `params` de uma Action. Todo o app desta validação foi construído ligando componentes direto a tabelas (`mode: "live"`) ou a JS Functions (`mode: "static"` + `{{ $fn.x() }}`), sem usar o sistema de Queries. Recomendado testar em profundidade antes de depender dele para formulários com escrita. |

### API Calls
| Ferramenta | Status | Observação |
|---|---|---|
| `list_api_calls` | ✅ | |
| `create_api_call` | ✅ (após 2 correções) | Primeira tentativa: `headers` como objeto → UI não reconheceu (linha vazia, "Unauthorized" em teste). Segunda: campo `bodyTemplate` → erro em runtime `"template.replace is not a function"`. Terceira tentativa, com `headers` em array de `{name,value}`, `authentication: {type:"bearer",token}` e campo `body` (não `bodyTemplate`) — funcionou, confirmado com dados reais retornando da API externa |
| `update_api_call` | ✅ | Usado para corrigir a criação inicial |
| `delete_api_call` | ✅ | |

### JS Functions
| Ferramenta | Status | Observação |
|---|---|---|
| `list_functions` | ✅ | |
| `create_function` | ✅ (após 1 correção) | Primeira versão usou `fetch()` direto → erro em runtime `{"success": false, "message": "fetch is not a function"}`. Reescrita usando `api.execute("NomeDaApiCall", {})` funcionou. Runtime confirmado ter: `params`, `table.list(nome, {limit})`, `query.execute`, `api.execute`, `$user.*`, `$now`, `$var.*` |
| `update_function` | ✅ | |
| `delete_function` | ✅ | Usado para limpar uma função obsoleta após uma Data Source nativa superar a necessidade dela |

### Actions
| Ferramenta | Status | Observação |
|---|---|---|
| `create_action` / `update_action` / `delete_action` | ⚠️ **Não exercitado nesta validação** | Schema suporta `ExecuteQuery`, `ExecuteApiCall`, `Navigate`, `ShowAlert`, `SetValue`, `RunScript`, `Show`, `Hide` em triggers como `onClick`/`onLoad`/`onChange`/`onSubmit`. Necessário para qualquer app com botões que escrevem dados — não testado nesta rodada, pois o app era só leitura/dashboard |

### Header / Footer
| Ferramenta | Status | Observação |
|---|---|---|
| `get_header_config` / `update_header_config` | ⚠️ Não exercitado | Nota da própria tool: `menuItems[].link` para `linkType:"screen"` deve ser o **UUID** da tela, nunca o slug — risco documentado de dropdown vazio na UI se for passado slug |
| `get_footer_config` / `update_footer_config` | ⚠️ Não exercitado | Nota da própria tool: `htmlContent` aceita `style=""` inline, mas `class=""` é ignorada em runtime |

---

## 4. Bugs e Comportamentos Confirmados em Detalhe

### 4.1 `create_screen` rejeita `content`, `update_screen` aceita o mesmo payload

Reproduzido de forma consistente ao longo de toda a sessão (9 telas criadas, todas pelo mesmo
workaround). Ver skill `../nexus-rocketbot/SKILL.md` §3 para o padrão de duas chamadas.

### 4.2 Tabelas "ao vivo" de Data Source podem retornar 0 linhas silenciosamente

Ao conectar a Data Source nativa "Rocketbot Orchestrator" (via UI web — MCP não cobre Data
Sources, ver §5), o teste de conexão reportou sucesso ("8 projetos encontrados") e 10 tabelas
foram importadas com sucesso (`Projects`, `Processes`, `Instances`, `Assets`, `Forms`, `Form
Data`, `Licenses`, `Users`, `Robots`, `Robot Logs`). No entanto, ao chamar `get_table_rows` em
`Robots` e `Robot Logs`, ambas retornaram vazio (`Robot Logs` retornou uma única linha placeholder
com todos os campos em branco) — enquanto tabelas irmãs da mesma fonte (`Processes`, `Projects`,
`Instances`) retornaram dados completos e ricos.

**Causa provável**: os endpoints específicos por trás de `Robots`/`Licenses`/`Robot Logs` nesta
conta piloto não têm registros nesse nível (robôs existem apenas aninhados dentro de
`Processes[].last_robot`, não como entidade de topo consultável isoladamente). Não é
necessariamente um bug do conector — mas o comportamento (conexão "ok" + tabela "importada com
sucesso" + 0 linhas, sem qualquer aviso) é uma armadilha real para quem está construindo o app:
fácil assumir "está conectado" == "tem dado", quando não é o caso.

**Recomendação de processo**: sempre chamar `get_table_rows` em cada tabela importada de uma
Data Source antes de vinculá-la a uma tela, mesmo que o teste de conexão tenha sido bem-sucedido.

### 4.3 `update_table` não renomeia o campo interno `name`

Tentativa de usar `update_table({ tableId, data: { name: "novo_nome" } })` para liberar um nome
de tabela interna (necessário para poder importar uma tabela externa de mesmo nome) retornou
aparente sucesso, mas `list_tables` subsequente mostrou o `name` e `updatedAt` inalterados. Não
foi possível confirmar se a limitação é específica de algum tipo de tabela ou geral — workaround
usado foi `delete_table` seguido de reimportação.

### 4.4 Estabilidade — timeouts pontuais em `list_tables`

Duas chamadas consecutivas a `list_tables` no mesmo app falharam (`Request timed out` / `Server
nexus unavailable`) em um momento da sessão; uma nova tentativa minutos depois funcionou
normalmente e retornou os dados corretos. Não determinístico — registrado para o caso de se
repetir em outras sessões, mas não bloqueou o trabalho.

---

## 5. Ausência de Cobertura — Data Sources

**Não existe nenhuma ferramenta MCP** para gerenciar Data Sources (fontes de dados nativas):
não há `create_data_source`, `list_data_sources`, `test_data_source_connection`,
`import_data_source_table` nem equivalentes. Todo o processo de:

1. Criar a Data Source (escolher tipo: Rocketbot Orchestrator, PostgreSQL, MySQL, Google Sheets,
   Supabase, S3, Saturn Studio, Gateway On-Premises, Banco interno)
2. Preencher URL base + credenciais
3. Testar a conexão
4. Selecionar e importar tabelas específicas (checkbox por tabela + "Generate N Table(s)")

... teve que ser feito **manualmente pela UI web**, usando automação de navegador (Claude in
Chrome) como alternativa, já que não há caminho programático via MCP.

Isso é o maior gap de cobertura encontrado nesta validação — qualquer app que precise de uma
fonte de dados nativa depende de alguém com acesso ao navegador (humano ou agente com Claude in
Chrome) para essa etapa específica, mesmo que todo o resto do app seja construído 100% via MCP.

---

## 6. O Que Ainda Pode Melhorar no MCP (Recomendações Abertas)

| # | Recomendação | Impacto | Prioridade |
|---|---|---|---|
| R1 | Adicionar ferramentas MCP para Data Sources (`create_data_source`, `list_data_sources`, `test_data_source_connection`, `import_data_source_table`) | Elimina a única etapa do fluxo Nexus que hoje depende obrigatoriamente da UI web/automação de navegador | Alta |
| R2 | Corrigir `create_screen` para aceitar `content` diretamente (ou documentar o workaround no schema/descrição da própria tool) | Elimina uma chamada redundante em toda criação de tela e a confusão de um erro genérico ("Invalid component tree structure") que não indica a causa real | Alta |
| R3 | Uniformizar o shape de parâmetros entre `create_*` e `update_*` (hoje `create_screen` recebe campos soltos e `update_screen` exige envelope `data`) | Reduz erros de schema por inconsistência entre tools irmãs | Média |
| R4 | `get_table_rows` (ou `list_tables`) poderia expor um contador de linhas / timestamp de última sincronização por tabela externa, visível sem precisar chamar `get_table_rows` tabela por tabela | Evita a armadilha descrita em §4.2 (conexão "ok" ≠ tabela tem dado) | Média |
| R5 | Investigar por que `update_table` não persiste mudança de `name` | Hoje força usar `delete_table` + recriar como workaround para liberar nomes | Média |
| R6 | Expor no schema/descrição das JS Functions a lista de helpers disponíveis (`table.list`, `query.execute`, `api.execute`, `$user`, `$now`, `$var`) e deixar explícito que `fetch()` não existe | Evita o ciclo de erro-correção observado nesta sessão (função reescrita após descobrir a limitação por tentativa e erro) | Média |
| R7 | Investigar os 2 timeouts pontuais em `list_tables` | Não bloqueou o trabalho, mas vale monitorar se vira padrão | Baixa |

---

## 7. Workflow Recomendado (ver também `../nexus-rocketbot/SKILL.md` §7)

```
1. PLANEJAMENTO — o que é real vs ilustrativo, definido com o usuário desde o início

2. DESCOBERTA DE COMPONENTES
   list_component_types → get_component_schema (sempre antes de montar telas)

3. DATA SOURCES (se necessário)
   → Avisar o usuário que essa etapa é manual (UI) ou usar Claude in Chrome
   → Testar conexão e importar tabelas necessárias

4. TABELAS
   list_tables → get_table_rows (SEMPRE conferir linhas reais antes de assumir "conectado")
   create_table (para complementos fictícios/internos, se necessário)

5. LÓGICA
   create_function (nunca fetch — usar table.list/query.execute/api.execute)
   create_api_call (formato exato: headers array, body não bodyTemplate, authentication.token)

6. TELAS
   create_screen (sem content) → update_screen (com content dentro de "data")

7. VERIFICAÇÃO
   Rodar cada Function isoladamente antes de vincular
   Abrir a tela no editor/preview e conferir que bindings resolveram (não aparecem {{ }} literais)

8. TRANSPARÊNCIA
   Marcar real vs ilustrativo dentro do próprio app (Alert) + relatório de status ao usuário
```

---

## 8. Referências

- Skill de uso/construção: `../nexus-rocketbot/SKILL.md` (pasta `18-Rocketbot-Nexus`)
- Skill de documentação de robôs (referência de estrutura, adaptável para apps Nexus): `../rocketbot-doc/SKILL.md`
- Validação equivalente do MCP Rocketbot (robôs RPA): `../mcp-rocketbot-validacao/SKILL.md`
- Skill LGPD: `../lgpd-compliance/SKILL.md`
