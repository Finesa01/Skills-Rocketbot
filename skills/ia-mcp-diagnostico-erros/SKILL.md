---
name: ia-mcp-diagnostico-erros
description: Diagnostico de falhas de execucao de robos Rocketbot via MCP, analisando logs e versao do robo. Use
  quando um robo falhar ou apresentar comportamento inesperado.
metadata:
  origem: consolidacao-oficial
---

## Rutas portables

`{ROCKETBOT_ROOT}` representa la carpeta real de Rocketbot que se haya verificado en el entorno de destino. Sustitúyelo antes de usar los ejemplos. La estructura mostrada procede del documento original y puede variar entre versiones; el marcador no confirma una ruta actual.

## Compatibilidad de esta instalación con Codex

Para diagnosticar, revisa primero la licencia con `get_license_status`, lee el robot con `get_robot` y los registros con `get_last_logs`, si esas herramientas están disponibles. Propón la corrección. No apliques cambios ni reejecutes el robot sin confirmación del usuario.

# IA + MCP — Diagnostico de Erros

## Ferramentas MCP do Rocketbot (referencia)
| Tool | Uso |
|---|---|
| `mcp__rocketbot__list_robots` | Lista robos do ambiente |
| `mcp__rocketbot__get_robot` | JSON completo (vars + commands) |
| `mcp__rocketbot__get_robot_history` / `get_robot_version` | Versoes |
| `mcp__rocketbot__list_commands` / `get_command_schema` | Comandos nativos e schemas |
| `mcp__rocketbot__list_modules` / `get_module_schema` | Modulos instalados e schemas |
| `mcp__rocketbot__create_robot` / `update_robot` | Criar / atualizar (nova versao) |
| `mcp__rocketbot__diff_robot_versions` | Comparar versoes |
| `mcp__rocketbot__execute_robot` / `get_last_logs` | Executar e depurar |

> Regra #0 (herdada de bot-rocketbot): NUNCA inventar `father`/`group`. Sempre validar com `list_commands`/`get_command_schema` e `list_modules`/`get_module_schema` antes de gerar JSON.


## Fluxo de Diagnostico
1. `get_last_logs` — identificar comando/linha e mensagem de erro.
2. `get_robot` — inspecionar o comando que falhou e suas `vars`.
3. `diff_robot_versions` — se a falha e nova, comparar com versao anterior estavel.
4. Classificar a causa: schema invalido, `group` errado, variavel nao interpolada, dependencia ausente, timeout, seletor web quebrado.
5. Propor correcao + JSON corrigido; reexecutar com `execute_robot`.

## Erros frequentes (herdado de bot-rocketbot)
| Sintoma | Causa provavel | Correcao |
|---|---|---|
| "Command not found" | `father`/`group` inventado | validar via schema |
| `NameError` no IF | variavel string sem aspas | `'{Var}' == 'x'` |
| timeout no goto | `networkidle` em SPA | `domcontentloaded` |
| import some dentro de funcao | escopo do execScriptPython | reimportar na funcao |
| lib externa nao acha | path de libs | `sys.path.insert(0, r"{ROCKETBOT_ROOT}/modules/libs")` |

