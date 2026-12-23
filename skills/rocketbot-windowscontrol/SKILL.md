---
name: rocketbot-windowscontrol
description: Referência de comandos do módulo Rocketbot WindowsControl. Use quando o bot precisar automatizar aplicações
  desktop Windows via UI Automation, incluindo conectar janelas, clicar elementos, ler/escrever texto, selecionar
  combos, extrair tabelas, aguardar objetos, arrastar e soltar, e obter posições de elementos por seletor XML/JSON.
  Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: WindowsControl

**Versão:** 6.5.1 | **Plataformas:** Windows (GetHandle: todas)

Módulo para controlar aplicativos do MS Windows. Automação de desktop via UI Automation usando seletores XML ou JSON.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Conectar janela

**Função:** `WindowScope`

**Descrição:** Conecta a uma janela já aberta e executa várias ações dentro dela.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | textarea | Sim | Seletor XML da janela (ex: `<wnd app='calc.exe' title='Calculadora' />`) |
| Timeout (segundos) | `TimeoutMS` | input | Não | Tempo máximo de espera |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"WindowScope\",\"Selector\":\"<wnd app='notepad.exe' title='Sem título - Bloco de notas' />\",\"TimeoutMS\":\"30\",\"result\":\"janela_handle\"}",
  "module": "WindowScope",
  "group": "scripts"
}
```

---

### Captura de tela do elemento

**Função:** `Screenshot`

**Descrição:** Tira uma captura de tela de um elemento específico.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | textarea | Sim | Seletor do elemento |
| Caminho da captura | `path_screenshot` | file_new | Sim | Caminho onde salvar a captura |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"Screenshot\",\"Selector\":\"<wnd app='calc.exe' />\",\"path_screenshot\":\"C:/captura.png\"}",
  "module": "Screenshot",
  "group": "scripts"
}
```

---

### Click

**Função:** `Click`

**Descrição:** Clica em um elemento UI especificado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | textarea | Sim | Seletor do elemento |
| Tipo de Click | `ClickType` | select | Sim | `CLICK_SINGLE`, `CLICK_DOUBLE`, `CLICK_DOWN`, `CLICK_UP` |
| Botão do Mouse | `MouseButton` | select | Sim | `BTN_LEFT`, `BTN_RIGHT`, `BTN_MIDDLE` |
| Simular Click | `SimulateClick` | checkbox | Não | Usar simulação de click |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"Click\",\"Selector\":\"{seletor}\",\"ClickType\":\"CLICK_SINGLE\",\"MouseButton\":\"BTN_LEFT\",\"SimulateClick\":false,\"result\":\"click_result\"}",
  "module": "Click",
  "group": "scripts"
}
```

---

### Click relativo

**Função:** `Relative_click`

**Descrição:** Clica com coordenadas relativas a um elemento UI.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor do elemento base |
| Coordenada X | `x_coord` | input | Sim | Coordenada X relativa |
| Coordenada Y | `y_coord` | input | Sim | Coordenada Y relativa |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"Relative_click\",\"Selector\":\"{seletor}\",\"x_coord\":\"150\",\"y_coord\":\"100\"}",
  "module": "Relative_click",
  "group": "scripts"
}
```

---

### Obter texto

**Função:** `GetValue`

**Descrição:** Extrai um valor de texto de um elemento UI.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor do elemento |
| Resultado | `result` | input | Sim | Variável onde salvar o texto |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"GetValue\",\"Selector\":\"{seletor}\",\"result\":\"texto_lido\"}",
  "module": "GetValue",
  "group": "scripts"
}
```

---

### Enviar Texto

**Função:** `SetValue`

**Descrição:** Escreve uma string no atributo Text de um elemento UI.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor do elemento |
| Limpar | `Clean` | checkbox | Não | Marcar para limpar antes de escrever |
| Texto | `Text` | input | Sim | Texto a escrever |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"SetValue\",\"Selector\":\"{seletor}\",\"Clean\":true,\"Text\":\"Meu texto aqui\",\"result\":\"set_result\"}",
  "module": "SetValue",
  "group": "scripts"
}
```

---

### Enviar Tecla

**Função:** `SendKeys`

**Descrição:** Envia teclas para um elemento UI especificado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor do elemento |
| Texto | `Text` | input | Sim | Texto a enviar |
| Adicionar delay | `delay` | checkbox | Não | Adicionar pequeno delay entre teclas |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"SendKeys\",\"Selector\":\"{seletor}\",\"Text\":\"texto digitado\",\"delay\":false,\"result\":\"keys_result\"}",
  "module": "SendKeys",
  "group": "scripts"
}
```

---

### ComboBox

**Função:** `SelectItem`

**Descrição:** Seleciona um item de uma ComboBox ou lista de itens.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor da ComboBox |
| Item | `Item` | input | Sim | Item a selecionar |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"SelectItem\",\"Selector\":\"{seletor}\",\"Item\":\"Opção 1\",\"result\":\"select_result\"}",
  "module": "SelectItem",
  "group": "scripts"
}
```

---

### Wheel

**Função:** `Wheel`

**Descrição:** Simula o movimento da roda do mouse em um elemento.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor do elemento |
| Voltas | `times` | input | Sim | Número de giros da roda |
| Direção | `type` | select | Sim | `up` ou `down` |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"Wheel\",\"Selector\":\"{seletor}\",\"times\":\"3\",\"type\":\"down\",\"result\":\"wheel_result\"}",
  "module": "Wheel",
  "group": "scripts"
}
```

---

### Extrair tabela

**Função:** `ExtractTable`

**Descrição:** Extrai o valor das células de uma tabela UI.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor da tabela |
| Linha | `row_index` | input | Não | Índice da linha |
| Coluna | `col_index` | input | Não | Índice da coluna |
| Resultado | `result` | input | Sim | Variável onde salvar os dados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"ExtractTable\",\"Selector\":\"{seletor}\",\"row_index\":\"\",\"col_index\":\"\",\"result\":\"dados_tabela\"}",
  "module": "ExtractTable",
  "group": "scripts"
}
```

---

### Esperar objeto

**Função:** `waitObject`

**Descrição:** Aguarda até que um objeto apareça ou desapareça na tela.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor do elemento |
| Timeout (segundos) | `TimeoutMS` | input | Não | Tempo máximo de espera |
| Ação | `type` | select | Sim | `exists` ou `disappears` |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"waitObject\",\"Selector\":\"{seletor}\",\"TimeoutMS\":\"30\",\"type\":\"exists\",\"result\":\"wait_result\"}",
  "module": "waitObject",
  "group": "scripts"
}
```

---

### Obter Handle de janelas abertas

**Função:** `GetHandle`

**Descrição:** Retorna uma lista com tuplas contendo o nome e handle das janelas abertas.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Filtro | `filter` | input | Não | Filtro pelo nome da janela (ex: *Notepad) |
| Variável | `var` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"GetHandle\",\"filter\":\"*Excel\",\"var\":\"janelas_excel\"}",
  "module": "GetHandle",
  "group": "scripts"
}
```

---

### Ler Lista

**Função:** `ReadList`

**Descrição:** Extrai o valor das células de uma lista de um elemento UI.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor da lista |
| Resultado | `result` | input | Sim | Variável onde salvar os dados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"ReadList\",\"Selector\":\"{seletor}\",\"result\":\"itens_lista\"}",
  "module": "ReadList",
  "group": "scripts"
}
```

---

### Localizar seletor filho por

**Função:** `findChildren`

**Descrição:** Encontra todos os filhos de um elemento por alguma propriedade e retorna seus seletores.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor do elemento pai |
| Data a buscar | `data` | input | Sim | Valor da propriedade a buscar |
| Buscar por | `findBy` | select | Sim | `AutomationId` (ctrlid), `ClassName` (cls), `Name` (title), `ControlTypeName` (ctrltype) |
| Resultado | `result` | input | Sim | Variável onde salvar os seletores encontrados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"findChildren\",\"Selector\":\"{seletor_pai}\",\"data\":\"labelClass1\",\"findBy\":\"ClassName\",\"result\":\"filhos_encontrados\"}",
  "module": "findChildren",
  "group": "scripts"
}
```

---

### Obter status da checkbox

**Função:** `readCheckbox`

**Descrição:** Obtém o estado de uma checkbox (marcada ou desmarcada).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor da checkbox |
| Obter Valor | `variant` | checkbox | Não | Marcar para obter o valor em vez da ação padrão |
| Resultado | `result` | input | Sim | Variável onde salvar o estado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"readCheckbox\",\"Selector\":\"{seletor}\",\"variant\":false,\"result\":\"estado_checkbox\"}",
  "module": "readCheckbox",
  "group": "scripts"
}
```

---

### Objeto ativado

**Função:** `isEnable`

**Descrição:** Retorna verdadeiro ou falso se o objeto estiver habilitado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `Selector` | input | Sim | Seletor do elemento |
| Resultado | `result` | input | Sim | Variável onde salvar True ou False |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"isEnable\",\"Selector\":\"{seletor}\",\"result\":\"objeto_habilitado\"}",
  "module": "isEnable",
  "group": "scripts"
}
```

---

### Arrastar y soltar

**Função:** `DragAndDrop`

**Descrição:** Arraste e solte um objeto usando coordenadas ou seletores.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector de origem | `source_selector` | input | Não | Seletor do elemento de origem |
| Selector de destino | `destination_selector` | input | Não | Seletor do elemento de destino |
| Coordenada de origem | `source_coordinates` | input | Não | Coordenadas X,Y de origem |
| Coordenada de destino | `destination_coordinates` | input | Não | Coordenadas X,Y de destino |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"DragAndDrop\",\"source_selector\":\"\",\"destination_selector\":\"\",\"source_coordinates\":\"136,200\",\"destination_coordinates\":\"500,200\",\"result\":\"drag_result\"}",
  "module": "DragAndDrop",
  "group": "scripts"
}
```

---

### Obter posição

**Função:** `GetPosition`

**Descrição:** Retorna as coordenadas do elemento especificado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector de origem | `source_selector` | input | Sim | Seletor do elemento |
| Mover mouse | `move` | checkbox | Não | Marcar para mover o mouse para a posição |
| Resultado | `result` | input | Sim | Variável onde salvar as coordenadas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WindowsControl\",\"module\":\"GetPosition\",\"source_selector\":\"{seletor}\",\"move\":false,\"result\":\"posicao_elemento\"}",
  "module": "GetPosition",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 6.5.1
- **Autor:** David Cuello
- **Repositório:** https://github.com/rocketbot-cl/WindowsControl
- **Market:** https://market.rocketbot.com/module/WindowsControl


## 🧠 Aprendizados e Melhorias
> Seção atualizada continuamente pelo assistente conforme o módulo é usado em automações reais.

### Padrões Observados
_(vazio — preencher com o uso)_

### Erros Comuns e Soluções
_(vazio — preencher com o uso)_

### Melhores Práticas
_(vazio — preencher com o uso)_

### Histórico de Versões da Skill
_(vazio — preencher com o uso)_
