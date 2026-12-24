---
name: ia-mcp-gerar-fluxos
description: Geracao automatica de fluxos/robos Rocketbot via MCP a partir de um requisito em linguagem natural.
  Use quando o usuario descrever um processo e pedir que o robo seja construido.
metadata:
  origem: consolidacao-oficial
---

# IA + MCP — Geracao Automatica de Fluxos

Orienta a IA a transformar um requisito de negocio em um robo Rocketbot valido via MCP.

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


## Processo
1. **Entender o requisito** — objetivo, entradas, saidas, sistemas (Web/Excel/BD/Email/Desktop), volume, gatilho.
2. **Mapear capacidades** — `list_modules` + `list_commands`; escolher modulos das categorias oficiais (ver Guia Mestre).
3. **Validar schemas** — `get_command_schema`/`get_module_schema` para cada comando antes de codificar.
4. **Planejar estrutura** — declarar `vars` (com defaults), credenciais via baul, blocos `trycatch`, logs de inicio/fim.
5. **Construir JSON** — seguir o esqueleto de comando do bot-rocketbot; interpolar variaveis com `{var}`.
6. **Criar/atualizar** — `create_robot`/`update_robot`.
7. **Testar** — `execute_robot` + `get_last_logs`; iterar.
8. **Documentar** — invocar skill `rocketbot-doc`.

## Padroes obrigatorios
- Toda operacao que retorna resultado deve ter validacao com `evaluateIf` (ok → segue / else → log + parar).
- Sempre fechar recursos (navegador, BD, Excel, FTP) ao final, inclusive em erro.
- Aplicar `lgpd-compliance` se houver dados pessoais.

## Esqueleto base
```json
{ "father":"module","command":"{\"module_name\":\"webpro\",\"module\":\"clickPro\",...}","module":"clickPro","group":"scripts","id":"uuid","run_when":"True","children":[],"else":[] }
```

