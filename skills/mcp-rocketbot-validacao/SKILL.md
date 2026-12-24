---
name: mcp-rocketbot-validacao
description: 'Validação completa do MCP Rocketbot: o que funciona, o que foi corrigido desde a última validação
  e recomendações para desenvolver robôs eficientemente com Claude Code. Gerado com base em testes reais ao vivo
  contra o MCP em execução, instalação v2025.10.15 (Windows).'
metadata:
  versao: 2.0.0
  data: '2026-07-11'
---

## Compatibilidad de esta instalación con Codex

Este informe describe pruebas históricas en el entorno de su autor. Comprueba la versión, las herramientas y los resultados del entorno actual antes de aplicar sus conclusiones; no constituye una validación de esta instalación.

Las referencias a securityPolice_LGPD_Brasil.md y GUIA_EQUIPO_MCP_Rocketbot.md no se incluyen en el ZIP. No supongas que esos archivos están instalados.

# Validação do MCP Rocketbot — Relatório para Desenvolvimento com Claude Code

## 1. Visão Geral

O MCP Rocketbot expõe **29 ferramentas** que permitem ao Claude Code criar, editar, executar,
inspecionar e depurar robôs sem depender exclusivamente do Studio. Esta validação (v2.0.0) foi
feita **ao vivo**, chamando cada ferramenta diretamente na instalação v2025.10.15, Windows, com
741 chamadas acumuladas desde 2026-05-29.

Esta versão substitui a validação v1.0.0 (2026-06-30, 13 ferramentas documentadas). O usuário
atualizou os arquivos que implementam a conexão MCP do Rocketbot Studio; a validação abaixo
confirma **8 problemas resolvidos**, **1 parcialmente resolvido**, **8 ferramentas novas** e
**1 mudança de comportamento que quebra compatibilidade** (execução assíncrona).

> ⚠️ **Licença no ambiente testado**: `max_executions: 2`. Isso é uma característica do ambiente,
> não do MCP — mas limita quantas execuções de teste podem ser feitas antes de esgotar a cota.
> Considerar isso ao planejar o ciclo iterativo de `execute_robot`.

---

## 2. O Que Mudou Desde a v1.0.0 (Resumo Executivo)

| # | Item | Status v1.0.0 | Status v2.0.0 | Recomendação afetada |
|---|---|---|---|---|
| 1 | `list_command_options` | ❌ Quebrado (`rocketbot.pyi not found`) | ✅ **Corrigido** — retorna 23 comandos com opções válidas | R1 |
| 2 | `get_module_schema` overflow (módulos grandes) | ⚠️ Estoura buffer (AdvancedExcel ~195K chars) | ✅ **Corrigido** — parâmetros `command` (schema de 1 função) e `compact` (nome+descrição) | R2 |
| 3 | `list_modules` overflow | ⚠️ ~79K chars, nunca cabe | ✅ **Corrigido** — parâmetro `compact` (só name/title/version) e `lang` | R3 |
| 4 | `list_commands` overflow | ⚠️ ~447K chars, nunca cabe | ✅ **Corrigido** — parâmetros `compact`, `group` (filtro por categoria) e `lang` | R3/R4 |
| 5 | `command_available: false` sem explicação | ⚠️ `trycatch`/`openbrowser` pareciam não-construíveis via MCP | ✅ **Corrigido** — `get_command_schema` agora retorna `usage_note` explicando que é só uma flag de UI do Studio e como montar o comando de qualquer forma | R5 |
| 6 | Campo de retorno inconsistente entre grupos | ⚠️ Sem documentação — precisava descobrir na prática | ⚠️ **Parcialmente corrigido** — `get_command_schema` agora retorna `output_var_note`, mas para a maioria dos comandos é um aviso genérico pedindo verificação empírica (não um valor definitivo). Ver §6 para a tabela validada manualmente. | R6 |
| 7 | `get_last_logs` linhas fixas | ⚠️ 60 linhas fixas | ✅ **Corrigido** — parâmetro `lines`, default subiu para 100 | R7 |
| 8 | `execute_robot` sem retorno de resultado | ⚠️ Só logs, sem `res` direto | ✅ **Superado** — modelo mudou para **assíncrono**: retorna `execution_id` na hora, novo tool `get_execution_status` faz polling do resultado. Ver §4. | R8 |
| 9 | `get_robot_history`/`diff_robot_versions` subutilizadas | ⚠️ Existiam mas não apareciam em skills | ✅ Endereçado nesta atualização — ver §5.4 e workflow §8 | R9 |
| 10 | Inspeção de página/desktop sem executar robô | ❌ Não existia — só via comando `getcode` dentro de um robô | ✅ **Novo** — 7 ferramentas de inspeção ao vivo (browser e desktop), independentes de robô. Ver §5.5. | — |
| 11 | `create_robot`/`update_robot` exigiam montar `id`/`group`/`index`/`vars` manualmente | ⚠️ Erro comum: campos estruturais incorretos | ✅ **Corrigido** — servidor completa `id`, `group` (a partir do `father`), `index`/`line` automaticamente; variáveis referenciadas em `{var}` ou escritas via `var`/`getvar` são auto-declaradas; `{{var}}` (chave dupla) é auto-corrigido para `{var}` | Nova |

---

## 3. Catálogo Completo — 29 Ferramentas

### Gestão de robôs
| Ferramenta | Status | Observação |
|---|---|---|
| `list_robots` | ✅ | Agora aceita `compact` (só name+created_at) e `db` (path alternativo) |
| `get_robot` | ✅ | JSON completo (vars + commands) |
| `create_robot` | ✅ | Auto-completa campos estruturais (ver item 11 da tabela acima) |
| `update_robot` | ✅ | Idem; cria nova versão (histórico preservado) |
| `delete_robot` | ✅ | Destrutivo — usar com cuidado |

### Execução e diagnóstico
| Ferramenta | Status | Observação |
|---|---|---|
| `execute_robot` | ✅ **Assíncrono (mudou)** | Retorna `execution_id` + `status: running` imediatamente. Nunca mais bloqueia esperando o robô terminar. |
| `get_execution_status` | ✅ **Novo** | Poll com `execution_id`: `running` → `finished` (+`result`) ou `error` (+`error`) |
| `get_last_logs` | ✅ | Parâmetro `lines` (default 100) |

### Versionamento
| Ferramenta | Status | Observação |
|---|---|---|
| `get_robot_history` | ✅ | Lista versões com timestamp e tamanho |
| `get_robot_version` | ✅ | Recupera versão específica |
| `diff_robot_versions` | ✅ | Compara `version_a`/`version_b` — retorna ids de comando adicionados/removidos |

### Descoberta de comandos e módulos
| Ferramenta | Status | Observação |
|---|---|---|
| `list_commands` | ✅ | 132 comandos nativos. Usar `compact=true` para navegar (father/title/description/group), depois `get_command_schema` para o comando específico. Filtro `group` disponível. |
| `get_command_schema` | ✅ | Agora inclui `usage_note` e `output_var_note` (ver §2, itens 5 e 6) |
| `list_command_options` | ✅ **Corrigido** | 23 comandos com valores enumerados válidos (ex: `openbrowser.option`, `send_keys.key`) |
| `list_modules` | ✅ | 193 módulos instalados. `compact=true` retorna só name/title/version |
| `get_module_schema` | ✅ | Parâmetro `command` busca só uma função do módulo; `compact` lista nome+descrição de todas |
| `get_tool_schema` | ✅ | Schema de qualquer tool do próprio MCP (usado para gerar esta validação) |

### Marketplace
| Ferramenta | Status | Observação |
|---|---|---|
| `search_marketplace_modules` | ✅ | Busca por termo |
| `get_marketplace_module_schema` | ✅ | Schema antes de instalar |
| `install_module` | ✅ | Sempre confirmar com o usuário antes |

### Inspeção ao vivo — Browser (novas, independentes de robô)
| Ferramenta | Status | Observação |
|---|---|---|
| `open_browser` | ✅ **Novo** | Abre sessão viva (`driver_id`), sem precisar de um robô. Primeiro passo recomendado para reconhecimento de seletores. |
| `get_page_html` | ✅ **Novo** | HTML real da sessão aberta (`max_chars` para truncar) |
| `get_page_screenshot` | ✅ **Novo** | Screenshot PNG da viewport atual |
| `navigate_browser` | ✅ **Novo** | Navega a sessão aberta para nova URL |
| `close_browser` | ✅ **Novo** | Fecha a sessão — sempre chamar ao terminar a inspeção |

### Inspeção ao vivo — Desktop (novas)
| Ferramenta | Status | Observação |
|---|---|---|
| `get_desktop_screenshot` | ✅ **Novo** | Screenshot PNG da tela inteira |
| `list_desktop_windows` | ✅ **Novo** | Janelas abertas (título, classe, PID) — Windows only; em macOS/Linux retorna aviso informativo, não erro |

### Estado do ambiente
| Ferramenta | Status | Observação |
|---|---|---|
| `get_license_status` | ✅ | Versão, plataforma, validade, `max_executions` |
| `get_mcp_metrics` | ✅ | Parâmetro `days` (default 30) para o histórico diário |

---

## 4. Novo Modelo de Execução Assíncrona (Mudança de Comportamento — Ação Necessária)

Esta é a mudança mais importante desta atualização. Skills que assumem `execute_robot` **síncrono**
(retorna resultado final direto) estão desatualizadas e precisam do padrão de polling abaixo.

```
1. execute_robot(name="MeuRobo")
   → retorna imediatamente: { "execution_id": "...", "status": "running" }

2. get_execution_status(execution_id="...")
   → poll até status != "running":
      - "finished" + campo "result"  → sucesso, ler resultado
      - "error" + campo "error"      → falhou, ler mensagem

3. get_last_logs(lines=100)
   → detalhar a causa raiz se "error"
```

**Por que mudou**: evita que robôs longos estourem o timeout da requisição do cliente MCP.
**Impacto em skills existentes**: qualquer trecho que diga "`execute_robot` executa e retorna o
resultado" (ex: `../bot-rocketbot/SKILL.md`, `../rocketbot-builder-boas-praticas/SKILL.md`) precisa ser atualizado
para o ciclo de 3 passos acima — **já aplicado nesta rodada de atualização**.

---

## 5. O Que Funciona Bem

### 5.1 Ciclo Criar → Executar (assíncrono) → Verificar

```
create_robot / update_robot
    ↓
execute_robot                → execution_id
    ↓
get_execution_status (poll)  → finished/error
    ↓
get_last_logs                → diagnóstico detalhado se necessário
```

### 5.2 Auto-completude em `create_robot`/`update_robot`

O servidor agora resolve automaticamente:
- `id` de cada comando (sempre gerado, nunca enviar um seu)
- `group` a partir do `father` (falha com erro claro se o `father` não existir no catálogo)
- `index`/`line` (calculados pela posição no array)
- Variáveis referenciadas via `{var_name}` ou escritas via `var`/`getvar` que não estão em `vars`
  são **auto-declaradas** — não é mais obrigatório listar manualmente cada variável usada
- `{{var_name}}` (chave dupla, hábito comum de f-string/Jinja2) é auto-corrigido para `{var_name}`
  (chave única) — mas **escrever sempre com chave única desde o início**

Isso reduz significativamente os erros de "Command not found"/estrutura malformada que exigiam
copiar JSON de robôs existentes.

### 5.3 `usage_note` resolve o mistério de `command_available: false`

Confirmado em `trycatch` e `openbrowser`: o campo `command_available: false` é **apenas uma flag
da UI do Studio** (se a caixa de texto livre legada aparece no editor visual) — não indica que o
comando é inconstruível via MCP. `get_command_schema` agora devolve `usage_note` com a receita
exata para montar o comando "do zero":

- `trycatch`: sem `command`/`option`; bloco try vai em `children`, bloco catch vai em `else`
- `openbrowser`: `option` no nível superior (`chrome`/`firefox`/`ie`/`safari`/`edge`), demais
  parâmetros (`url`, `id_driver`, `profile`) dentro de `command` como JSON stringificado

### 5.4 Versionamento subutilizado, mas funcional

`get_robot_history`, `get_robot_version` e `diff_robot_versions` continuam funcionando bem e
seguem pouco usados nas métricas (`get_robot_history`: 4 chamadas). Recomendado usar
`diff_robot_versions` sempre que uma correção não resolver o problema esperado, para confirmar
exatamente o que mudou entre a versão que funcionava e a atual.

### 5.5 Inspeção ao vivo elimina a necessidade de "rodar o robô para ver a tela"

As novas ferramentas de browser e desktop tornam a fase de **reconhecimento de seletores**
(antes só possível rodando um robô com `getcode` e exportando HTML) independente de qualquer
robô:

```
open_browser(url="https://sistema-alvo.com")
    ↓
get_page_html() / get_page_screenshot()   → identificar seletores reais, sem adivinhar
    ↓
navigate_browser(url="...")                → repetir para cada tela do fluxo
    ↓
close_browser()                            → sempre ao terminar
```

Isso é especialmente valioso para **processos críticos de produção** (ver `GUIA_EQUIPO_MCP_Rocketbot.md`
§4): a fase de reconhecimento de HTML não precisa mais executar nenhuma ação real no sistema-alvo.
Equivalente para desktop: `get_desktop_screenshot` + `list_desktop_windows` antes de montar comandos
`windows`/`virtual`.

---

## 6. Campo de Retorno por Grupo — Tabela Validada (ainda necessária, complementa `output_var_note`)

O `output_var_note` do MCP é honesto: para a maioria dos comandos ele avisa "verificar empiricamente"
em vez de garantir um campo. A tabela abaixo continua sendo a referência de fato, validada em robôs
reais (ver `../bot-rocketbot/SKILL.md`, Regra #0.1):

| Grupo/Comando | Campo de resultado real |
|---|---|
| `system` → `setVar` | `var` |
| `web` → `waitforobject`/`valueobject`/`textObject` | `getvar` |
| `xlsx` → `setcell` | sem campo separado — `command` é `"CELULA=VALOR"` |
| `xlsx` → `getrows` | `command` **e** `var` ambos = nome da variável |
| `xlsx` → `newxlsx`/`readxlsx`/`savexlsx` | `result` |
| `scripts` → `execScriptPython` | nenhum — retorno só via `SetVar()` dentro do script |

**Ação recomendada**: sempre que `get_command_schema` retornar `output_var_note` com o aviso
genérico ("Output-variable mechanism not individually verified..."), tratar como **não confiável**
e validar via `execute_robot` + `get_execution_status` + `get_last_logs` antes de assumir o campo.

---

## 7. O Que Ainda Pode Melhorar no MCP (Recomendações Abertas)

| # | Recomendação | Impacto | Prioridade |
|---|---|---|---|
| R6b | Substituir o aviso genérico do `output_var_note` por um mapeamento definitivo (mesmo que gerado automaticamente a partir do código-fonte de cada comando) | Eliminaria a necessidade da tabela manual em `../bot-rocketbot/SKILL.md` §0.1 | Média |
| R10 | `get_execution_status` poderia aceitar `timeout`/`wait` opcional para bloquear até terminar em robôs curtos, evitando polling manual repetido | Reduz round-trips em robôs rápidos (a maioria dos testes de desenvolvimento) | Baixa |
| R11 | Documentar `max_executions` da licença de forma mais visível (ex: aviso quando `execute_robot` está perto do limite) | Evita esgotar a cota no meio de um ciclo de depuração | Baixa |
| R12 | `list_desktop_windows` no Linux/macOS — hoje retorna aviso informativo; poderia usar uma lib cross-platform (ex: `pywinctl`) para paridade de funcionalidade | Paridade de plataforma para automação desktop | Baixa |

---

## 8. Workflow Recomendado para Claude Code (Atualizado)

```
1. PLANEJAMENTO (../rocketbot-dev-planning/SKILL.md)
   └─ Definir estrutura, variáveis, módulos necessários

2. RECONHECIMENTO (quando envolver web/desktop) — NOVO, sem executar robô
   ├─ open_browser / get_page_html / get_page_screenshot (web)
   ├─ get_desktop_screenshot / list_desktop_windows (desktop)
   └─ close_browser ao terminar

3. CONSULTA DE SCHEMAS (antes de escrever qualquer comando)
   ├─ get_command_schema para built-ins — ler usage_note e output_var_note
   ├─ get_module_schema(compact=true) para navegar, depois com command= para o schema completo
   └─ list_command_options para valores enumerados válidos

4. CRIAÇÃO DO ROBÔ
   └─ create_robot — variáveis usadas são auto-declaradas; não inventar id/group manualmente

5. CICLO DE VALIDAÇÃO INCREMENTAL (assíncrono)
   ├─ execute_robot                 → execution_id
   ├─ get_execution_status (poll)   → finished/error
   ├─ get_last_logs                 → diagnóstico se necessário
   └─ update_robot com correções

6. EM CASO DE REGRESSÃO
   └─ get_robot_history + diff_robot_versions antes de tentar corrigir às cegas

7. VALIDAÇÃO FINAL
   └─ Executar fluxo completo e confirmar resultado com o usuário
```

---

## 9. Bugs de Runtime Ainda Válidos (não são do MCP, são do motor Rocketbot/Python)

Estes continuam confirmados e não têm relação com a atualização do MCP — permanecem válidos:

| Comportamento | Comando | Detalhes |
|---|---|---|
| `execScriptPython` sem acesso a escopo externo | `execScriptPython` | Ver `../bot-rocketbot/SKILL.md` seção de escopo — imports, closures e comprehensions no nível superior falham dentro de `def`/comprehension |
| `type:"list"` quebra o editor de variáveis do Studio | `vars` (declaração) | Declarar como `type:"string"`, gerenciar via `SetVar()` |
| `evaluateIf` com variável de lista | `evaluateIf` | `GetVar()` de lista retorna repr string, não lista Python |

---

## 10. Referências

- Skill de desenvolvimento: `../rocketbot-builder-boas-praticas/SKILL.md`
- Skill de planejamento: `../rocketbot-dev-planning/SKILL.md`
- Referência geral e Regra #0.1 (tabela de campos de retorno): `../bot-rocketbot/SKILL.md`
- Guia da equipe (VS Code/Copilot): `kit_rocketbot_equipo_marce/GUIA_EQUIPO_MCP_Rocketbot.md`
- Referência de comandos nativos web: `../rocketbot-native-web/SKILL.md`
- Referência de comandos nativos arquivo: `../rocketbot-native-file/SKILL.md`
