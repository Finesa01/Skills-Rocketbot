---
name: rocketbot-module-dev
description: 'Skill para criar, documentar e melhorar módulos externos do Rocketbot — cobrindo a estrutura de diretórios,
  o package.json (comandos, inputs e campos help em 3 idiomas), os arquivos README e Manual multilíngues, e a sincronia
  entre __init__.py e package.json. Use sempre que o usuário mencionar: módulo Rocketbot, package.json de módulo,
  campos help nos comandos, documentação de módulo, criar/melhorar/auditar um módulo, adicionar help text, README
  de módulo, __init__.py de módulo, ou mostrar um diretório com package.json + __init__.py de módulo. Também usar
  quando o usuário compartilhar o caminho de uma pasta que é claramente um módulo Rocketbot e pedir qualquer tipo
  de melhoria ou documentação. Para criar robôs no Rocketbot local, use bot-rocketbot. Para robôs cloud no Saturn
  Studio, use saturn-rocketbot.'
---

## Rutas portables

`{VAULT_OBSIDIAN}` representa el destino documental elegido por el usuario. Sustituye la ruta del entorno del autor; si no se usa un vault, conserva los documentos en el proyecto acordado.

## Compatibilidad de esta instalación con Codex

En Codex, identifica las herramientas MCP disponibles en esta sesión y usa sus nombres y esquemas reales; ToolSearch y las rutas .claude/mcp.json que aparecen abajo son ejemplos del cliente original. La configuración MCP de Codex se gestiona con `codex mcp` y `~/.codex/config.toml`. Si falta la conexión, informa qué componente falta antes de continuar con operaciones dependientes del MCP.

Las rutas del vault de Obsidian y sus índices pertenecen al entorno del autor. Usa el destino documental indicado por el usuario; si no existe uno, guarda el resultado en el proyecto actual.

# Rocketbot Module Dev

## Ecossistema Rocketbot — Orientação de Skill

| Situação | Skill a usar |
|---|---|
| Criar/documentar **módulo do Marketplace** | **Esta skill** |
| Robô no **Rocketbot local** (Studio desktop) | `bot-rocketbot` |
| Robô no **Saturn Studio** (cloud, JWT SSE) | `saturn-rocketbot` |

---

## O que é um módulo Rocketbot

Um módulo externo é um pacote Python que aparece como conjunto de comandos no Rocketbot Studio. O usuário arrasta comandos para o fluxo — cada um mapeia para um `module` no `package.json` e um bloco `if module == "nome"` no `__init__.py`.

### Estrutura obrigatória

```
NomeDoModulo/
├── __init__.py          ← dispatcher de comandos (Python)
├── package.json         ← definição dos comandos para o Studio
├── README.md            ← documentação em inglês
├── README.es.md         ← documentação em espanhol
├── README.pr.md         ← documentação em português
├── docs/
│   ├── Manual_NomeModulo.md     ← manual detalhado EN
│   ├── Manual_NomeModulo.es.md  ← manual detalhado ES
│   ├── Manual_NomeModulo.pr.md  ← manual detalhado PT
│   └── imgs/            ← imagens usadas nos manuais
├── libs/                ← dependências Python instaladas aqui
└── example/             ← exemplo de uso (.json do robô)
```

---

## Etapas do processo

### 1. Exploração inicial

Antes de qualquer edição:

1. Liste todos os arquivos do módulo (`find` ou `ls -R`)
2. Leia o `__init__.py` para identificar todos os `module ==` — cada um é um comando
3. Leia o `package.json` para entender a estrutura atual dos comandos e inputs
4. Verifique se há documentação (README, docs/Manual) e qual o estado dela
5. Se disponível, use o MCP local para inspecionar o módulo instalado:

```
ToolSearch → select:mcp__rocketbot__get_module_schema
```

Se o diretório contiver subpastas com `__init__.py` e `package.json` próprios, identifique qual é o módulo real antes de prosseguir e confirme com o usuário.

---

### 2. Auditoria do package.json

Use PowerShell para auditar rapidamente quais inputs estão sem o campo `help`:

> **Encoding crítico:** NUNCA use `Get-Content` no PowerShell 5.1 — ele usa Windows-1252 por padrão e corrompe UTF-8 (ó→Ã³, ã→Ã£). Sempre use `[System.IO.File]::ReadAllText` com UTF-8 explícito.

```powershell
$content = [System.IO.File]::ReadAllText("caminho\package.json", [System.Text.Encoding]::UTF8)
$pkg = $content | ConvertFrom-Json
foreach ($cmd in $pkg.children) {
    Write-Host "CMD: $($cmd.module)"
    foreach ($inp in $cmd.form.inputs) {
        $ok = $null -ne $inp.help
        Write-Host "  [$(if($ok){'OK'}else{'NO'})] id=$($inp.id)"
    }
}
```

---

### 3. Estrutura do package.json

#### Campos raiz obrigatórios

```json
{
  "name": "NomeDoModulo",
  "version": "1.0.0",
  "author": "...",
  "description": "...",
  "description_lang": { "en": "...", "es": "...", "pr": "..." },
  "license": "MIT",
  "windows": true,
  "mac": false,
  "linux": false,
  "children": [ ... ]
}
```

#### Estrutura de um comando (child)

```json
{
  "module": "nome_do_comando",
  "module_name": "NomeDoModulo",
  "title": { "en": "...", "es": "...", "pr": "..." },
  "description": { "en": "...", "es": "...", "pr": "..." },
  "visible": true,
  "father": "module",
  "group": "scripts",
  "form": {
    "css": "modal-lg",
    "inputs": [ ... ]
  }
}
```

#### Estrutura de um input

```json
{
  "id": "session_id",
  "type": "input",
  "title": { "en": "Session ID:", "es": "...", "pr": "..." },
  "description": { "en": "...", "es": "...", "pr": "..." },
  "placeholder": { "en": "1", "es": "1", "pr": "1" },
  "help": {
    "en": "Texto exibido como tooltip no Rocketbot Studio.",
    "es": "Texto mostrado como ayuda en Rocketbot Studio.",
    "pr": "Texto exibido como dica no Rocketbot Studio."
  },
  "data_type": "str",
  "required": false,
  "default": null,
  "css": "col-md-6"
}
```

O campo `help` é o tooltip/balão de ajuda no formulário do Studio. Deve estar presente em **todos** os inputs — é a documentação inline que o usuário vê enquanto preenche o formulário.

---

### 4. Adicionando campos `help` via PowerShell

```powershell
$content = [System.IO.File]::ReadAllText("caminho\package.json", [System.Text.Encoding]::UTF8)
$pkg = $content | ConvertFrom-Json

function Set-Help($inp, $en, $es, $pr) {
    if ($null -eq $inp.help) {
        $inp | Add-Member -NotePropertyName "help" -NotePropertyValue (
            [PSCustomObject]@{ en = $en; es = $es; pr = $pr }
        ) -Force
    }
}

foreach ($cmd in $pkg.children) {
    foreach ($inp in $cmd.form.inputs) {
        switch ($inp.id) {
            "session_id"    { Set-Help $inp "Unique session ID. Allows parallel execution." "ID único de sesión. Permite ejecución en paralelo." "ID único de sessão. Permite execução em paralelo." }
            "timeout_sec"   { Set-Help $inp "Maximum wait in seconds before error. Default: 30." "Espera máxima en segundos antes de error. Por defecto: 30." "Espera máxima em segundos antes do erro. Padrão: 30." }
            "selector"      { Set-Help $inp "CSS, XPath, text or other locator for the element." "CSS, XPath, texto u otro localizador del elemento." "CSS, XPath, texto ou outro localizador do elemento." }
            "selector_type" { Set-Help $inp "Type: css, xpath, text, role, label, etc." "Tipo: css, xpath, texto, role, label, etc." "Tipo: css, xpath, texto, role, label, etc." }
            "result"        { Set-Help $inp "Variable to store the result." "Variable donde se almacena el resultado." "Variável onde o resultado será armazenado." }
        }
    }
}

$json = $pkg | ConvertTo-Json -Depth 20
[System.IO.File]::WriteAllText("caminho\package.json", $json, [System.Text.UTF8Encoding]::new($false))
```

Usar sempre `ConvertTo-Json -Depth 20` (evita truncamento) e `WriteAllText` com UTF-8 sem BOM.

Após salvar, verificar cobertura:

```powershell
$total = 0; $ok = 0
foreach ($cmd in $pkg.children) {
    foreach ($inp in $cmd.form.inputs) {
        $total++
        if ($null -ne $inp.help) { $ok++ }
    }
}
Write-Host "$ok/$total inputs com help"
```

---

### 5. Boas práticas para textos de `help`

**Genéricos** (reutilizar em todos os módulos):

| `id` | EN | ES | PT |
|---|---|---|---|
| `session_id` | "Unique session ID. Allows parallel execution without conflicts." | idem ES | idem PT |
| `timeout_sec` | "Maximum wait time in seconds before timeout error. Default: 30." | ... | ... |
| `selector` | "CSS selector, XPath, text, role or other locator for the element." | ... | ... |
| `selector_type` | "Selector type: css, xpath, text, role, label, placeholder, alt-text, title, test-id." | ... | ... |
| `result` | "Variable where the command result will be stored." | ... | ... |

**Específicos** — escrever um texto por input de cada comando, considerando:
- O que esse parâmetro faz dentro deste comando específico
- Valores aceitos / formato esperado
- Comportamento quando deixado vazio
- Exemplos concretos quando útil

O `help` deve **agregar** informação — não repetir exatamente o `description`.

---

### 6. Documentação: README e Manual

#### Padrão do README (raiz do módulo)

```markdown
# NomeDoModulo

Descrição em uma linha.

*Read this in other languages: [English](README.md), [Português](README.pr.md), [Español](README.es.md)*

## How to install this module

1. Manual: Download the .zip and extract to the modules folder.
2. Automatic: Rocketbot Studio → Addons → Install Mods → search → install.

## Overview

1. Command Name
   Short description.

---
### OS
- windows

### Dependencies
- [**library-name**](https://pypi.org/project/library-name/)

### License
![MIT](https://img.shields.io/github/license/instaloader/instaloader.svg)
[MIT](https://opensource.org/license/mit)
```

Criar `README.md` (EN), `README.es.md` (ES) e `README.pr.md` (PT).

#### Padrão do Manual (docs/)

```markdown
## Description of the commands

### Command Name

What this command does.

| Parameters | Description | example |
| --- | --- | --- |
| Param 1 | What it does | example value |
| Param 2 | What it does | example value |
```

Criar `Manual_NomeModulo.md` (EN), `.es.md` (ES) e `.pr.md` (PT) dentro de `docs/`.

---

### 7. Limpeza do diretório

Antes de editar, verificar arquivos que não pertencem ao módulo:

- Subpastas com `__init__.py` + `package.json` próprios → provavelmente módulos separados; perguntar ao usuário antes de remover
- `__pycache__/`, `*.pyc` → podem ser removidos com segurança
- Arquivos temporários, `.log`, `.tmp` → confirmar com usuário

**Nunca remover sem confirmar** quando a origem do arquivo for incerta.

---

### 8. Sincronizando __init__.py e package.json

Cada `if module == "nome_comando":` no `__init__.py` deve ter um `child` correspondente no `package.json`. Ao auditar, verificar:

1. Todos os comandos no `__init__.py` têm entrada no `package.json`?
2. Todos os `id` nos `form.inputs` do `package.json` têm `GetParams("id")` no `__init__.py`?
3. Parâmetros de resultado (`SetVar`) batem com inputs do tipo `result` no form?

Se houver divergências, listar e discutir com o usuário antes de corrigir.

---

### 9. Atualizar o Obsidian

Após concluir o trabalho no módulo, atualizar o vault em `{VAULT_OBSIDIAN}`:

1. Criar ou atualizar nota em `02-Modulos-e-APIs/` com referência dos comandos
2. Adicionar entrada no `08-Logs-de-Aprendizado/📓 Log de Aprendizado.md`
3. Atualizar `00-INDEX.md` se um arquivo novo foi criado

---

## Conformidade LGPD nos Módulos (obrigatório quando o módulo toca dados pessoais)

Se o módulo processar, trafegar ou armazenar dados pessoais (credenciais, CPF, email, dados
de saúde, etc.), aplicar as políticas da skill `lgpd-compliance` antes de finalizar.

```
→ Consultar skill: lgpd-compliance
```

Regras críticas para módulos Rocketbot:

- **Inputs do tipo senha/token**: usar `type: "password"` no form input (oculta no Studio)
- **`__init__.py`**: nunca usar `print()` com PII — logar apenas status via `rocketbot_logger`
- **Chamadas HTTP no módulo**: sempre `https://`, `verify=True` em `requests.get/post`
- **Armazenamento interno**: se o módulo gravar em arquivo/SQLite, não armazenar credenciais em texto claro
- **`help` dos inputs**: documentar claramente se o campo é sensível e como tratá-lo com segurança
- **Exemplo (`example/`)**: nunca incluir credenciais reais no JSON de exemplo do robô

---

## Checklist de entrega

- [ ] 100% dos inputs com campo `help` (verificado via script)
- [ ] `help` em 3 idiomas: `en`, `es`, `pr`
- [ ] `README.md`, `README.es.md`, `README.pr.md` atualizados
- [ ] `docs/Manual_*.md` (en/es/pr) atualizados
- [ ] Diretório limpo (sem arquivos/pastas órfãs confirmados com o usuário)
- [ ] `__init__.py` e `package.json` sincronizados (mesmos comandos e parâmetros)
- [ ] LGPD verificada: sem PII em logs, HTTPS forçado, sem credenciais hardcoded
- [ ] Obsidian atualizado
- [ ] Documentação Markdown gerada via skill `rocketbot-doc`

---

## Documentação do Módulo (obrigatório ao finalizar)

Após o módulo ser criado ou significativamente editado **e o usuário aprovar o resultado**,
invocar a skill `rocketbot-doc` para gerar o arquivo Markdown de documentação do fluxo de uso.

```
→ Invocar skill: rocketbot-doc
```

A skill `rocketbot-doc` irá:
1. Sugerir um nome de arquivo descritivo para o robô de exemplo ou caso de uso do módulo
2. Confirmar com o usuário o nome e o diretório de destino
3. Gerar o `.md` com descrição dos comandos, passo a passo de uso e exemplos
4. Salvar dentro da pasta do módulo (ao lado do `package.json`)
