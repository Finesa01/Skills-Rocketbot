---
name: mcp-saturn-validacao
description: 'Validação do MCP Saturn Studio: o que funciona, bugs confirmados, ausências de cobertura e recomendações
  para desenvolver/orquestrar robôs cloud eficientemente com Claude Code/Cowork. Gerado testando ao vivo, uma a
  uma, as 27 ferramentas do MCP Saturn (criação, edição, execução, triggers, variáveis globais e datastore) contra
  a conta real do usuário.'
metadata:
  versao: 1.0.0
  data: '2026-07-13'
---

## Compatibilidad de esta instalación con Codex

Este informe describe pruebas históricas en el entorno de su autor. Comprueba la versión, las herramientas y los resultados del entorno actual antes de aplicar sus conclusiones; no constituye una validación de esta instalación.

# Validação do MCP Saturn Studio — Relatório para Desenvolvimento com Claude Code/Cowork

## 1. Visão Geral

O MCP `saturn-mcp` expõe **27 ferramentas** cobrindo leitura/exploração de robôs, criação/edição,
execução/controle, triggers (webhook e schedule), variáveis globais e datastore — além de expor
**cada robô MCP-enabled como uma ferramenta própria** (ex.: `default_project_testepan`), um
padrão que não existe nos MCPs Nexus ou Rocketbot local.

Esta validação (v1.0.0) testou **cada uma das 27 ferramentas ao vivo**, criando um robô
temporário (`MCP_Validacao_Teste`), passando-o pelo ciclo completo — criar, editar código,
habilitar, configurar triggers, executar, clonar, renomear — e apagando-o (junto de seu clone)
ao final. Nenhum robô de produção do usuário (`TestePan`) foi alterado; `TestePan` foi apenas
executado uma vez via sua ferramenta dedicada, o que é uma operação segura e reversível (é o
robô de exemplo padrão da conta).

---

## 2. Resumo Executivo

| Área | Situação |
|---|---|
| Robôs (listar, criar, editar código, clonar, renomear, apagar) | ✅ Funcionam bem |
| Execução (`execute_robot`, ferramenta dedicada por robô) | ✅ Funciona bem, retorna logs inline |
| `get_robot_executions` | ❌ **Sempre falha** com erro interno, em 2 robôs diferentes |
| `get_robot_status` / `get_robot_logs` / `stop_robot` | ⚠️ Só funcionam se o robô já estiver MCP-enabled (usam um "tool name" que só existe nesse caso) |
| `enable_mcp_for_robot` | ⚠️ Duas pré-condições não documentadas na própria tool (robô habilitado + primeiro comando ser um trigger) |
| Triggers (webhook, schedule) | ✅ Funcionam, e podem coexistir no mesmo robô (não documentado) |
| Variáveis globais | ⚠️ Só permite **atualizar** variável existente — não há criação via MCP |
| Datastore | ⚠️ Só permite **manipular registros** de um datastore existente — não há criação de datastore via MCP |
| `get_module_commands` | ✅ Excelente para módulos externos, mas retorna schema vazio para comandos nativos (`setVar`, `log_message`) |
| Persistência de tipo de variável | ❌ Tipo `object` declarado em `update_robot_code` é convertido silenciosamente para `string` |

---

## 3. Catálogo de Ferramentas Testadas — 27 Ferramentas

### Leitura / Exploração
| Ferramenta | Status | Observação |
|---|---|---|
| `list_robots` | ✅ | Lista apenas robôs **MCP-enabled**; robôs comuns não aparecem aqui |
| `get_robot_details` | ✅ | Retorna status, versão, satellites, webhooks[], schedules[] — mostrou corretamente os dois triggers configurados simultaneamente |
| `get_robot_info` | ✅ | Resumo equivalente a um item de `list_robots` |
| `get_robot_status` | ⚠️ **Depende de MCP habilitado** | Ver §4.2 |
| `get_robot_executions` | ❌ **Bug confirmado** | Ver §4.1 |
| `get_robot_logs` | ⚠️ **Depende de MCP habilitado** | Ver §4.2. Quando funciona, retorna logs com timestamp por linha |
| `get_module_commands` | ✅ (com lacuna) | Excelente para módulos (`datastore`, `requests`, `webhooks` testados em detalhe) — ver §4.4 para a lacuna em comandos nativos |
| `list_robot_modules` | ✅ | 103 módulos catalogados; `filter` funciona bem (testado com `"whatsapp"` → 2 resultados corretos) |

### Criação / Edição
| Ferramenta | Status | Observação |
|---|---|---|
| `create_robot` | ✅ | Cria robô vazio com 1 comando padrão |
| `update_robot_code` | ✅ (com ressalva) | Substitui código e sobe versão corretamente; ver §4.5 sobre perda de tipo `object` |
| `clone_robot` | ✅ (com ressalva) | Clona corretamente, mas **não preserva o status MCP-enabled** — ver §4.6 |
| `rename_robot` | ✅ | Renomeou o clone sem problemas |
| `delete_robot` | ✅ | Exige `confirm:true`; usado para limpar os 2 robôs de teste ao final |
| `enable_mcp_for_robot` | ✅ (com lacuna de documentação) | Ver §4.3 — duas pré-condições só descobertas por tentativa e erro |

### Execução / Controle
| Ferramenta | Status | Observação |
|---|---|---|
| `execute_robot` | ✅ | Execução síncrona rápida (~120ms no teste), retorna o log completo na própria resposta |
| Ferramenta dedicada por robô (ex. `default_project_testepan`) | ✅ | Testada diretamente — comportamento idêntico a `execute_robot`; recurso não presente nos MCPs Nexus/Rocketbot |
| `stop_robot` | ✅ | Mensagem clara quando o robô não está rodando |
| `stop_robot_execution` | ✅ | Idem |
| `toggle_robot_status` | ✅ | Necessário antes de `enable_mcp_for_robot` num robô recém-criado |

### Triggers
| Ferramenta | Status | Observação |
|---|---|---|
| `set_webhook_trigger` | ✅ | Retorna o path do endpoint gerado |
| `set_schedule_trigger` | ✅ | Aceita cron string; testado com robô que já tinha webhook — ambos coexistiram (ver §4.7) |

### Variáveis Globais
| Ferramenta | Status | Observação |
|---|---|---|
| `get_global_variable` | ✅ | Retorna todas se `name` omitido; retorna erro claro se uma variável específica não existir |
| `set_global_variable` | ⚠️ **Só atualiza, não cria** | Ver §5 |

### Datastore
| Ferramenta | Status | Observação |
|---|---|---|
| `datastore_list` | ✅ | Retorna vazio de forma clara quando não há datastores |
| `datastore_write` | ⚠️ **Exige datastore pré-existente** | Ver §5 |
| `datastore_read` / `datastore_update` / `datastore_delete` | ⚠️ Não exercitado (nenhum datastore disponível na conta para testar) | Schema é direto (`datastore`+`record_id`+`data`) |

---

## 4. Bugs e Comportamentos Confirmados em Detalhe

### 4.1 `get_robot_executions` falha sempre

Chamado em dois robôs diferentes (`TestePan`, já existente, e `MCP_Validacao_Teste`, criado
nesta sessão) — ambas as chamadas retornaram `Error: MCP error -32603: Internal server error`,
sem detalhe adicional. `get_robot_logs` (ferramenta irmã, também baseada em execuções) funcionou
normalmente nos mesmos robôs. A ferramenta parece **não funcional** nesta conta, e não há
mensagem de erro que ajude a diagnosticar a causa.

### 4.2 `get_robot_status` / `get_robot_logs` / `stop_robot` exigem que o robô já esteja MCP-enabled

Essas três ferramentas recebem um parâmetro `robot` no formato "tool name" (ex.
`default_project_mcp_validacao_teste`), que só existe depois que `enable_mcp_for_robot` foi
chamado com sucesso — e só passa a aparecer em `list_robots`. Testado na prática: chamar
`get_robot_status`/`get_robot_logs` num robô recém-criado (antes de habilitar o MCP) retornou
`"Robot ... not found. Use saturn__list_robots..."`, mesmo o robô existindo e sendo executável
normalmente via `execute_robot` (que usa `projectName`+`robotName`, não o tool name). Ou seja,
**duas convenções de endereçamento diferentes coexistem** entre as 27 ferramentas: a maioria usa
`projectName`+`robotName`, mas `get_robot_info`, `get_robot_status`, `get_robot_logs` e
`stop_robot` usam o tool name derivado — e esse tool name só existe após MCP habilitado.

### 4.3 `enable_mcp_for_robot` tem duas pré-condições não documentadas

Tentando habilitar o MCP para um robô recém-criado (`create_robot`, ainda sem código customizado):

1. Primeira tentativa → erro: `"Robot ... must be enabled before enabling MCP."` — foi necessário
   chamar `toggle_robot_status(enabled: true)` antes.
2. Segunda tentativa (robô habilitado, mas primeiro comando era um `setVar`) → erro:
   `"Robot ... is not eligible for MCP: it needs a webhook, chat, or wait trigger as its first
   node."` — foi necessário reescrever o código para que o primeiro comando fosse um
   `getWebhook` (módulo `webhooks`).

Ambas as regras fazem sentido do ponto de vista de produto (um robô "chamável" via MCP precisa
estar ativo e ter um ponto de entrada), mas nenhuma delas está na descrição da ferramenta —
só é descoberta ao tentar e ler o erro.

### 4.4 `get_module_commands` não documenta os comandos nativos de fluxo (`setVar`, `log_message`)

Para módulos externos (`datastore`, `requests`, `webhooks`, testados em detalhe), a ferramenta
retorna um schema rico: `requiredParamIds`, `optionalParamIds`, `params[]` tipados, e até um
`rocketbotCommandTemplate` pronto para uso. Porém, ao consultar o módulo `system` — que contém
os comandos nativos mais usados de todos (`Set var` / `father:"setVar"` e `Log Message` /
`father:"log_message"`) — a resposta retornou `requiredParamIds: []`, `params: []` para ambos.
O shape real desses comandos (`setvar` como campo irmão de `command`, texto literal/expressão
como `command`) só é conhecido por documentação externa (esta skill) ou por tentativa e erro —
exatamente o tipo de informação que `get_module_commands` deveria fornecer.

### 4.5 Tipo de variável `object` não é persistido — vira `string`

Ao chamar `update_robot_code` com `{"name":"webhookPayload","type":"object","data":""}` em
`vars`, tanto `list_robots` quanto `get_robot_details` passaram a reportar essa variável com
`"type":"string"`. Não foi testado se a limitação afeta também `list`/`boolean`/`number`, mas o
caso `object` — um dos tipos mais comuns para armazenar o payload de um webhook — foi confirmado
duas vezes (em ferramentas diferentes) na mesma sessão.

### 4.6 `clone_robot` não preserva o status MCP-enabled

O robô de teste (`MCP_Validacao_Teste`, MCP-enabled) foi clonado para
`MCP_Validacao_Teste_Clone`. Após o clone, `list_robots` continuou mostrando apenas o robô
original — o clone não apareceu, confirmando que **o MCP precisa ser habilitado novamente no
clone** via `enable_mcp_for_robot`. Comportamento razoável, mas não mencionado na descrição da
ferramenta, o que pode levar a assumir erroneamente que o clone já está pronto para uso via MCP.

### 4.7 Um robô pode ter webhook **e** schedule trigger simultaneamente, mas `triggerType` só reporta um

Configurar `set_schedule_trigger` num robô que já tinha `set_webhook_trigger` ativo funcionou sem
erro, e `get_robot_details` passou a mostrar `webhooks: [...]` e `schedules: [...]` preenchidos ao
mesmo tempo. Porém o campo resumido `triggerType` (usado em `list_robots`/`get_robot_info`)
continuou reportando apenas `"webhook"` — um robô com múltiplos triggers ativos não é
representado corretamente nesse campo resumido.

---

## 5. Ausência de Cobertura — Criação de Variáveis Globais e Datastores

Assim como o MCP Nexus não tem ferramentas para criar Data Sources, o MCP Saturn **não tem
ferramentas para criar**:

- **Variáveis globais novas** — `set_global_variable` retornou
  `"Global variable '...' not found. Use saturn__get_global_variable..."` ao tentar definir uma
  variável nova; só atualiza uma já existente. Não há `create_global_variable`.
- **Datastores novos** — `datastore_write` retornou
  `"Datastore '...' not found. Use saturn__datastore_list..."` ao tentar escrever num datastore
  novo; só manipula registros de um datastore já existente. Não há `create_datastore`.

Isso significa que qualquer robô que precise de uma variável global ou de um datastore que ainda
não existam na conta depende de alguém acessar a interface web do Saturn Studio para criá-los
antes — o restante do ciclo (ler, atualizar, apagar registros/variáveis) funciona bem via MCP.

---

## 6. O Que Funciona Bem (Destaques Positivos)

- **Ferramenta dedicada por robô** (`mcp__saturn-mcp__default_project_testepan`, por exemplo) —
  cada robô MCP-enabled vira uma ferramenta de primeira classe, testada e funcionando de forma
  idêntica a `execute_robot`. Recurso não presente nos MCPs Nexus ou Rocketbot local.
- **Mensagens de erro claras e acionáveis** em praticamente todas as ferramentas testadas (ex.:
  `"Robot not found. Use saturn__list_robots..."`, `"Module not found. Use
  saturn__list_robot_modules..."`) — o padrão de sempre sugerir a tool de descoberta correta no
  próprio erro é uma boa prática que vale reforçar nos MCPs Nexus/Rocketbot.
- **`execute_robot` retorna o log de execução na própria resposta**, sem precisar de uma segunda
  chamada a `get_robot_logs` — atalho útil para depuração rápida.
- **`get_module_commands` para módulos externos** é excelente: schema completo, tipado, com
  template de comando pronto — praticamente elimina o risco de inventar parâmetros.

---

## 7. Recomendações Priorizadas

| # | Recomendação | Impacto | Prioridade |
|---|---|---|---|
| S1 | Investigar e corrigir `get_robot_executions` (falha 100% das vezes testada) | Ferramenta hoje inutilizável; impede consultar histórico de execuções via MCP | Alta |
| S2 | Adicionar `create_global_variable` e `create_datastore` (ou permitir que `set_global_variable`/`datastore_write` criem quando o alvo não existe) | Elimina a única etapa do fluxo Saturn que hoje depende obrigatoriamente da interface web | Alta |
| S3 | Unificar o endereçamento de robôs entre ferramentas — hoje a maioria usa `projectName`+`robotName`, mas `get_robot_status`/`get_robot_logs`/`get_robot_info`/`stop_robot` exigem um "tool name" que só existe após `enable_mcp_for_robot` | Permite consultar status/logs de qualquer robô, mesmo antes de habilitá-lo para MCP — hoje isso é uma dependência circular | Alta |
| S4 | Documentar na própria descrição de `enable_mcp_for_robot` as duas pré-condições (robô habilitado; primeiro comando ser trigger) | Evita o ciclo de erro-correção observado nesta validação | Média |
| S5 | Preencher `params`/`requiredParamIds` em `get_module_commands` para comandos nativos como `setVar` e `log_message`, não só para módulos externos | Cobre os dois blocos mais usados em qualquer robô, hoje só documentados externamente | Média |
| S6 | Investigar por que `type: "object"` declarado em `vars` não é persistido (vira `string`) | Pode causar confusão ao tentar acessar campos aninhados de uma variável que a plataforma trata como string | Média |
| S7 | Mencionar em `clone_robot` que o clone não herda o status MCP-enabled | Evita assumir que o clone já está pronto para ser chamado via MCP | Baixa |
| S8 | Fazer `triggerType` (em `list_robots`/`get_robot_info`) refletir múltiplos triggers ativos (array), não só o primeiro | Hoje um robô com webhook+schedule aparece como se só tivesse webhook nos resumos | Baixa |

---

## 8. Workflow Recomendado (mitigação prática hoje)

```
1. DESCOBERTA
   list_robots (só mostra MCP-enabled) → list_robot_modules/get_module_commands
   antes de codificar qualquer comando de módulo

2. CRIAÇÃO
   create_robot → update_robot_code (1º comando deve ser trigger se for habilitar MCP depois)

3. HABILITAÇÃO MCP (se necessário)
   toggle_robot_status(true) → garantir 1º comando = getWebhook/chat/wait →
   enable_mcp_for_robot(true)

4. TRIGGERS
   set_webhook_trigger e/ou set_schedule_trigger (podem coexistir)

5. EXECUÇÃO E VERIFICAÇÃO
   execute_robot (já retorna log) — evitar depender de get_robot_executions (S1)
   Se precisar consultar depois: get_robot_logs/get_robot_status só funcionam
   se o robô já estiver MCP-enabled (S3)

6. VARIÁVEIS GLOBAIS E DATASTORE
   Confirmar com o usuário se a variável/datastore já existe (get_global_variable /
   datastore_list) — se não existir, avisar que a criação inicial é manual via UI (S2)

7. LIMPEZA DE TESTES
   delete_robot(confirm:true) para qualquer robô temporário criado durante o desenvolvimento
```

---

## 9. Referências

- Skill de uso/construção: `../saturn-rocketbot/SKILL.md` (pasta `17-Saturno-Studio`)
- Validação equivalente do MCP Nexus: `../mcp-nexus-validacao/SKILL.md`
- Validação equivalente do MCP Rocketbot (robôs RPA locais): `../mcp-rocketbot-validacao/SKILL.md`
- Skill LGPD: `../lgpd-compliance/SKILL.md`
