---
name: rocketbot-native-windows
description: 'Referência dos comandos nativos do grupo windows no Rocketbot Studio. Use quando o bot precisar automatizar
  aplicativos Windows desktop usando seletores XML (UIA/WinAPI): conectar a uma janela, clicar, clicar relativamente,
  ler texto, escrever texto, scroll, selecionar item em combobox. Todos os comandos são exclusivos para Windows
  (não funcionam em Linux/Mac/Docker). Use o grupo desktop para interações genéricas sem selector.'
---

# Comandos Nativos: Windows

Grupo: `windows` | Total: 8 comandos

Automação de aplicativos desktop Windows via seletores XML/UIA. Requer conexão prévia com `connect_app`.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<JSON string com selector e parâmetros>",
  "group": "windows",
  "id": "<uuid>",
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

## Formato do Selector

O `selector` é um fragmento XML que identifica o elemento da UI:
```xml
<wnd app='notepad.exe' class_name='Notepad' title='Sem título - Bloco de Notas' />
```

---

## Comandos

### Conectar com Aplicativo

**Father:** `connect_app`
**Descrição:** Conecta ao aplicativo em execução e assume controle da janela. Deve ser o primeiro comando do grupo.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `selector` | string/XML | Sim | Seletor XML da janela |
| Timeout | `timeout` | int | Não | Segundos máximos de espera (padrão: 30) |
| Trazer ao foco | `set_focus` | bool | Não | Traz a janela para o primeiro plano |
| Variável resultado | `result` | string | Não | Nome sem `{}` |
| Identificador | `session` | string | Não | ID para múltiplas janelas (padrão: `DEFAULT`) |

**Exemplo JSON:**
```json
{
  "father": "connect_app",
  "command": "{\"selector\": \"<wnd app='sap.exe' title='SAP Easy Access' />\", \"timeout\": 30, \"set_focus\": true, \"result\": \"conectado_sap\", \"session\": \"DEFAULT\"}",
  "group": "windows",
  "id": "h1i2j3k4-0001",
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

---

### Clicar em Objeto

**Father:** `click`
**Descrição:** Clica em um elemento da UI identificado pelo selector.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `selector` | string/XML | Sim | Seletor XML do elemento |
| Timeout | `timeout` | int | Não | Segundos máximos de espera |
| Tipo de clique | `click_type` | string | Não | `CLICK_SINGLE`, `CLICK_DOUBLE`, `CLICK_DOWN`, `CLICK_UP` |
| Botão | `button` | string | Não | `left`, `right`, `middle` |
| Identificador janela | `session` | string | Não | `DEFAULT` ou ID customizado |

**Exemplo JSON:**
```json
{
  "father": "click",
  "command": "{\"selector\": \"<wnd app='notepad.exe' class_name='Button' title='OK' />\", \"timeout\": 10, \"click_type\": \"CLICK_SINGLE\", \"button\": \"left\", \"session\": \"DEFAULT\"}",
  "group": "windows",
  "id": "h1i2j3k4-0002",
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

---

### Clique Relativo

**Father:** `relative_click`
**Descrição:** Clica usando coordenadas relativas ao elemento mais próximo identificado. Útil para elementos sem ID próprio.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `selector` | dict | Sim | Seletor XML do elemento de referência |
| Timeout | `timeout` | int | Não | Segundos máximos de espera |
| Tipo de clique | `click_type` | string | Não | `CLICK_SINGLE`, `CLICK_DOUBLE`, `CLICK_DOWN`, `CLICK_UP` |
| Botão | `button` | string | Não | `left`, `right`, `middle` |
| Identificador janela | `session` | string | Não | `DEFAULT` |

**Exemplo JSON:**
```json
{
  "father": "relative_click",
  "command": "{\"selector\": \"<wnd app='sistema.exe' class_name='Edit' automationid='txtCodigo' />\", \"timeout\": 15, \"click_type\": \"CLICK_SINGLE\", \"button\": \"left\", \"session\": \"DEFAULT\"}",
  "group": "windows",
  "id": "h1i2j3k4-0003",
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

---

### Obter Texto

**Father:** `get_text`
**Descrição:** Lê o texto de um elemento UI e salva em variável.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `selector` | string/XML | Sim | Seletor XML do elemento |
| Identificador janela | `session` | string | Não | `DEFAULT` |
| Variável resultado | `result` | string | Não | Nome sem `{}` |

**Exemplo JSON:**
```json
{
  "father": "get_text",
  "command": "{\"selector\": \"<wnd app='sistema.exe' class_name='Edit' automationid='txtSaldo' />\", \"session\": \"DEFAULT\", \"result\": \"saldo_conta\"}",
  "group": "windows",
  "id": "h1i2j3k4-0004",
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

---

### Escrever Texto

**Father:** `set_text`
**Descrição:** Escreve texto em um campo editável da UI. Suporta teclas especiais.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `selector` | string/XML | Sim | Seletor XML do campo |
| Identificador janela | `session` | string | Não | `DEFAULT` |
| Texto | `text` | string | Sim | Texto a escrever no campo |

**Exemplo JSON:**
```json
{
  "father": "set_text",
  "command": "{\"selector\": \"<wnd app='sistema.exe' class_name='Edit' automationid='txtCPF' />\", \"session\": \"DEFAULT\", \"text\": \"{cpf_cliente}\"}",
  "group": "windows",
  "id": "h1i2j3k4-0005",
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

---

### Scroll em Objeto

**Father:** `wheel`
**Descrição:** Simula o movimento da roda do mouse em um elemento específico da UI.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `selector` | string/XML | Sim | Seletor XML do elemento |
| Direção | `direction` | string | Não | `up`, `down`, `right`, `left` |
| Quantidade | `count` | int | Não | Número de voltas do scroll |
| Identificador janela | `session` | string | Não | `DEFAULT` |

**Exemplo JSON:**
```json
{
  "father": "wheel",
  "command": "{\"selector\": \"<wnd app='sistema.exe' class_name='List' title='lstRegistros' />\", \"direction\": \"down\", \"count\": 5, \"session\": \"DEFAULT\"}",
  "group": "windows",
  "id": "h1i2j3k4-0006",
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

---

### Selecionar Item

**Father:** `select_item`
**Descrição:** Seleciona um item em uma listbox ou combobox pelo texto do item.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `selector` | string/XML | Sim | Seletor XML do combobox/lista |
| Identificador janela | `session` | string | Não | `DEFAULT` |
| Item a selecionar | `text` | string | Sim | Texto do item |
| Simular tecla | `from_keys` | bool | Não | Simular envio de teclado ao selecionar |

**Exemplo JSON:**
```json
{
  "father": "select_item",
  "command": "{\"selector\": \"<wnd app='sistema.exe' class_name='ComboBox' automationid='cmbEstado' />\", \"session\": \"DEFAULT\", \"text\": \"{estado_selecionado}\", \"from_keys\": false}",
  "group": "windows",
  "id": "h1i2j3k4-0007",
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

---

> **Comando não encontrado:** `getclipboard` — pode estar disponível em versão mais recente ou módulo separado.


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponiveis

### `getResolution`
**Nome:** Get Resolution
**Descricao:** Get current screen resolution
**Parametros:**
- `result`: Variable to store result (input, optional)

### `getAllResolutions`
**Nome:** Get All Resolutions
**Descricao:** Get list of all available screen resolutions
**Parametros:**
- `result`: Variable to store result (input, optional)

### `resize`
**Nome:** Resize
**Descricao:** Change screen resolution
**Parametros:**
- `width`: Width (input, required)
- `height`: Height (input, required)

### `getUserName`
**Nome:** Get User Name
**Descricao:** Get the current Windows username
**Parametros:**
- `result`: Variable to store result (input, optional)

### `lockWindows`
**Nome:** Lock Windows
**Descricao:** Lock the Windows session

### `isLoggedIn`
**Nome:** Is Logged In
**Descricao:** Check if user is logged in
**Parametros:**
- `result`: Variable to store result (input, optional)

### `maximizeWindow`
**Nome:** Maximize Window
**Descricao:** Maximize a window by title
**Parametros:**
- `title`: Window title (input, required)

### `restoreWindow`
**Nome:** Restore Window
**Descricao:** Restore a window by title
**Parametros:**
- `title`: Window title (input, required)

### `minimizeWindow`
**Nome:** Minimize Window
**Descricao:** Minimize a window by title
**Parametros:**
- `title`: Window title (input, required)

### `listWindows`
**Nome:** List Windows
**Descricao:** List all open windows
**Parametros:**
- `result`: Variable to store result (input, optional)

### `setForeground`
**Nome:** Set Foreground
**Descricao:** Bring a window to the foreground
**Parametros:**
- `title`: Window title (input, required)

### `findWindow`
**Nome:** Find Window
**Descricao:** Find a window by title
**Parametros:**
- `title`: Window title (input, required)
- `result`: Variable to store result (input, optional)

### `getServiceStatus`
**Nome:** Get Service Status
**Descricao:** Get the status of a Windows service
**Parametros:**
- `service`: Service name (input, required)
- `result`: Variable to store result (input, optional)

### `startService`
**Nome:** Start Service
**Descricao:** Start a Windows service
**Parametros:**
- `service`: Service name (input, required)

### `stopService`
**Nome:** Stop Service
**Descricao:** Stop a Windows service
**Parametros:**
- `service`: Service name (input, required)

### `moveWindow`
**Nome:** Move Window
**Descricao:** Move a window to specific coordinates
**Parametros:**
- `title`: Window title (input, required)
- `x`: X position (input, required)
- `y`: Y position (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
