---
name: rocketbot-dev-planning
description: 'Planejamento documentado de automações Rocketbot antes de codificar no Studio. Use ANTES de criar
  ou alterar qualquer robô: analisar o processo manual, mapear telas/passos web, definir estrutura de robôs, identificar
  variáveis globais e riscos conhecidos. Gera um documento .md com matriz de robôs, tabela de variáveis e tabela
  de seletores a identificar (preenchida só na Fase 2). Não avançar para implementação sem validação explícita do
  usuário sobre este documento.'
metadata:
  origem: Adaptado do kit rocketbot-dev-planning (equipe Marce)
---

# Planejamento de Automação Rocketbot — Fase 1

## Quando usar

- **Antes** de criar ou alterar qualquer robô no Rocketbot Studio
- Automações web, desktop, de arquivos ou banco de dados
- Quando o fluxo envolve múltiplos robôs interdependentes
- Para validar viabilidade técnica antes de escrever qualquer comando

Complementa a skill `rocketbot-builder-boas-praticas` (estrutura de robôs, nomenclatura, logging) —
ler essa skill antes de iniciar o planejamento.

---

## Procedimento

### Passo 1 — Coletar informação do objetivo

Documentar:

- **Objetivo**: o que a automação faz, em 2-4 frases
- **Sistema/URL alvo**: onde a ação ocorre
- **Dados de entrada**: credenciais (baúl/arquivo), parâmetros (caminhos, nomes de arquivo, URLs),
  configuração (timeouts, tentativas, exceções esperadas)
- **Dados de saída esperados**: variável principal (nome, tipo), arquivos gerados, formato de log
- **Restrições/riscos conhecidos**: elementos dinâmicos no HTML, captcha/MFA/anti-bot, limites de
  tempo, permissões de acesso

### Passo 2 — Mapear o fluxo manual

Para cada tela/página que intervém, sem assumir seletores ainda:

```
FLUXO:
1. TelaLogin
   - Campo: Usuário (precisa de ID/seletor)
   - Campo: Senha
   - Botão: "Entrar"
   - Validação: elemento pós-login visível (ex: menu principal)
   ↓ Se login OK
2. TelaListaApps
   - Tabela: listagem (extrair: nome de cada item)
   - Paginação: existe? qual o seletor do botão "Próximo"?
   ↓ Se extração OK
3. Salvar resultado em uma variável de saída (ex: array)
```

### Passo 3 — Definir estrutura de robôs

Mínimo obrigatório (ver `../rocketbot-builder-boas-praticas/SKILL.md` seção 2.2):

| Robô (snake_case) | Tipo | Responsabilidade | Retorna em `res` |
|---|---|---|---|
| main | Base (template) | Orquestra, declara variáveis globais, limpa categorias | — |
| config | Base (template) | Carrega parâmetros do config.ini via ControlIni | True/False |
| `<funcional_1>` | Funcional | Lógica específica do processo | True/False |
| `<funcional_2>` | Funcional | Lógica específica do processo | True/False |
| write_log | Base (template) | Escreve log, decide se detém o robô | — |

> Os nomes `<funcional_*>` são placeholders — dependem do processo (ex: `login`, `extrair_dados`).
> Justificar cada robô funcional: por que é necessário? pode ser reutilizado? qual a responsabilidade única?

### Passo 4 — Definir variáveis globais

Todas declaradas **somente em `main`** (filhos herdam). Usar a tabela de variáveis-base de
`../rocketbot-builder-boas-praticas/SKILL.md` (res, path_config, path_log, type_log, msg_log, error, stop,
robot, log_date) como ponto de partida, e adicionar as específicas do projeto:

| Variável | Tipo | Categoria | Propósito |
|---|---|---|---|
| `<var_negocio>` | conforme o dado | `CONFIG DATA` ou própria | Dado próprio da automação |

> Credenciais e senhas: declarar com `type:"password"`, nunca `type:"string"` (ver `../bot-rocketbot/SKILL.md`).
> Listas/arrays: declarar como `type:"string"`, nunca `type:"list"` (quebra o editor de variáveis).

### Passo 5 — Identificar riscos e soluções

| Risco | Impacto | Solução |
|---|---|---|
| HTML com IDs dinâmicos (UUID/hash) | Seletor falha após reload | Usar CSS class ou XPath relativo |
| Página carregada via JavaScript | "Esperar por Objeto" sem conteúdo expira | Usar "Esperar Load State" ou esperar elemento específico |
| Credenciais em texto puro | Segurança | Ler de baúl (WindowsCredentialManager) ou arquivo, nunca hardcode |
| Timeout no login | Robô espera indefinidamente | Configurar "Esperar máx" em "Esperar por Objeto" |

### Passo 6 — Criar o documento de planejamento

Salvar em: `{PastaDoProjeto}/Plano_{NomeRobo}.md`, contendo:

1. Objetivo (descrição, URL, dados de entrada/saída)
2. Fluxo manual (telas, elementos, validações)
3. Estrutura de robôs (tabela com nome, responsabilidade, justificativa)
4. Variáveis globais (tabela completa, categorias, valores iniciais)
5. Riscos (tabela de identificados e soluções)
6. Tabela de seletores (a preencher na Fase 2 — inicialmente vazia)
7. Configuração esperada em config.ini (seções, chaves)

### Passo 7 — Apresentar para validação

- Compartilhar o documento com o usuário
- **Não criar robôs no Studio** até validação explícita
- Ajustar conforme o feedback recebido

---

## Proibido durante a Fase 1

- ❌ Assumir seletores HTML sem tê-los visto (extração real acontece depois)
- ❌ Hardcodear credenciais no plano
- ❌ Criar robôs no Rocketbot Studio ainda
- ❌ Executar navegação em navegador real
- ❌ Deixar variáveis compartilhadas sem marcar como globais

---

## Tabela de seletores (modelo inicial)

Preencher só após implementar e extrair HTML real do sistema-alvo:

| Elemento | Tela | Seletor (ID/XPath/Classe) | Tipo | Status |
|---|---|---|---|---|
| Campo Usuário | TelaLogin | A identificar | ID/name/XPath | ⏳ Pendente |
| Botão Entrar | TelaLogin | A identificar | ID/XPath | ⏳ Pendente |

---

## Próximo passo

Após validação do usuário, prosseguir para implementação no Studio: criar os robôs conforme a
estrutura definida, sempre validando incrementalmente com `execute_robot` + `get_last_logs` antes
de avançar para o próximo robô (ver `../bot-rocketbot/SKILL.md` — Regra #0.1 sobre campos de retorno não
uniformes entre grupos de comandos).
