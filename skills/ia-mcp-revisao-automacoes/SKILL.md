---
name: ia-mcp-revisao-automacoes
description: 'Revisao/auditoria de automacoes Rocketbot existentes via MCP: aderencia a boas praticas, seguranca,
  robustez e performance. Use quando pedirem para revisar/analisar/melhorar um robo.'
metadata:
  origem: consolidacao-oficial
---

# IA + MCP — Revisao de Automacoes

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


## Checklist de Revisao
### Estrutura
- [ ] Variaveis declaradas com defaults e nomes padronizados (snake_case/PascalCase no robo).
- [ ] Modularizacao (sub-robos) para fluxos longos.
### Robustez
- [ ] `trycatch` em pontos de falha (rede, arquivo, login).
- [ ] Validacao com IF apos cada operacao com retorno.
- [ ] Retentativas para operacoes idempotentes; fechamento garantido de recursos.
### Seguranca / LGPD
- [ ] Sem credenciais hardcoded (usar WindowsCredentialManager/credentials_/Vault).
- [ ] Logs sem PII; HTTPS em endpoints com dados pessoais.
### Performance
- [ ] Sem `sleep` fixo — usar "Esperar por Objeto/Imagem".
- [ ] Sem navegadores/conexoes ociosos.
### Saida
Gerar relatorio com: problemas encontrados (severidade), recomendacao e trecho JSON sugerido.

