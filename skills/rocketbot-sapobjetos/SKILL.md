---
name: rocketbot-sapobjetos
description: Referência de comandos do módulo Rocketbot SAPObjetos. Use quando o bot precisar automatizar SAP R3
  ou SAP Hana via GUI Scripting, incluindo login, conectar à instância aberta, executar ações em objetos SAP, extrair
  texto, marcar checkboxes, extrair células de tabelas, enviar teclas, obter propriedades, aguardar objetos, exportar
  arquivos e executar scripts VBS. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: SAPObjetos

**Versão:** 12.13.31 | **Plataformas:** Windows, Docker

Automatize SAP R3 e Hana. Controle o SAP via GUI Scripting usando IDs de objeto SAP (ex: wnd[0]/tbar[0]/okcd).

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### LoginSap

**Função:** `LoginSap`

**Descrição:** Abre o aplicativo SAP, estabelece a conexão e faz login.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho SAP | `path` | file_select | Sim | Caminho do executável saplogon.exe |
| Nome Conexão | `conn` | input | Sim | Nome da conexão SAP (ex: Desarrollo (Directo)) |
| ID Usuário | `id_user` | input | Sim | ID do campo de usuário (ex: wnd[0]/usr/txtRSYST-BNAME) |
| Usuário | `user` | input | Sim | Nome do usuário SAP |
| ID Senha | `id_pass` | input | Sim | ID do campo de senha (ex: wnd[0]/usr/pwdRSYST-BCODE) |
| Senha | `password` | input | Sim | Senha do usuário |
| Modo síncrono | `sync_sap` | checkbox | Não | Usar modo síncrono |
| Timeout | `timeout` | input | Não | Tempo limite em segundos |
| Modo assíncrono | `async_sap` | checkbox | Não | Usar modo assíncrono |
| Resultado | `result` | input | Não | Variável para salvar resultado da conexão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"LoginSap\",\"path\":\"C:/Program Files (x86)/SAP/FrontEnd/SAPgui/saplogon.exe\",\"conn\":\"Producao\",\"id_user\":\"wnd[0]/usr/txtRSYST-BNAME\",\"user\":\"{sap_user}\",\"id_pass\":\"wnd[0]/usr/pwdRSYST-BCODE\",\"password\":\"{sap_pass}\",\"sync_sap\":false,\"timeout\":\"10\",\"async_sap\":false,\"result\":\"sap_conn\"}",
  "module": "LoginSap",
  "group": "scripts"
}
```

---

### Complete Login SAP

**Função:** `CompleteLogin`

**Descrição:** Completa o login em uma conexão SAP já aberta (sem abrir o saplogon.exe).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Usuário | `id_user` | input | Sim | ID do campo de usuário |
| Usuário | `user` | input | Sim | Nome do usuário SAP |
| ID Senha | `id_pass` | input | Sim | ID do campo de senha |
| Senha | `password` | input | Sim | Senha |
| ID Botão Login | `id_btn` | input | Sim | ID do botão de login (ex: wnd[0]/tbar[1]/btn[0]) |
| Resultado | `variable` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"CompleteLogin\",\"id_user\":\"wnd[0]/usr/txtRSYST-BNAME\",\"user\":\"{sap_user}\",\"id_pass\":\"wnd[0]/usr/pwdRSYST-BCODE\",\"password\":\"{sap_pass}\",\"id_btn\":\"wnd[0]/tbar[1]/btn[0]\",\"variable\":\"login_result\"}",
  "module": "CompleteLogin",
  "group": "scripts"
}
```

---

### Conectar

**Função:** `Connect`

**Descrição:** Conecta a um aplicativo SAP já aberto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome Conexão | `conn` | input | Sim | Nome da conexão SAP |
| Resultado | `variable` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"Connect\",\"conn\":\"Producao\",\"variable\":\"sap_conn\"}",
  "module": "Connect",
  "group": "scripts"
}
```

---

### Alterar Sessão

**Função:** `ChangeSession`

**Descrição:** Altera para outra sessão de uma conexão SAP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Número da sessão | `session_num` | input | Sim | Número da sessão (ex: 2) |
| Resultado | `variable` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"ChangeSession\",\"session_num\":\"2\",\"variable\":\"session_result\"}",
  "module": "ChangeSession",
  "group": "scripts"
}
```

---

### Executar uma ação

**Função:** `ClickObjeto`

**Descrição:** Executa uma ação no SAP como selecionar, focar ou modificar o texto de um elemento através de diferentes propriedades (setFocus, text, press, select, etc.).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `id_object` | input | Sim | ID do objeto SAP (ex: wnd[0]/tbar[0]/okcd) |
| Número de fila | `row` | input | Não | Número da fila (para tabelas) |
| Nome/número da coluna | `column` | input | Não | Nome ou número da coluna |
| Valor | `input_` | input | Não | Valor a passar para a ação |
| Opção | `tipo` | select | Sim | Ação: `setFocus`, `text`, `press`, `select`, `selectAll`, `key`, `close`, `createSession`, `doubleClickNode`, `expandNode`, `pressButton`, `pressToolbarButton`, `verticalScrollbar`, `selectItem`, `modifyCell`, `ModifyCheckBox`, etc. |
| Timeout | `timeout` | input | Não | Tempo limite |
| Modo assíncrono | `async_sap` | checkbox | Não | Modo assíncrono |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"ClickObjeto\",\"id_object\":\"wnd[0]/tbar[0]/okcd\",\"row\":\"\",\"column\":\"\",\"input_\":\"MM60\",\"tipo\":\"text\",\"timeout\":\"10\",\"async_sap\":false}",
  "module": "ClickObjeto",
  "group": "scripts"
}
```

---

### Extrair Texto

**Função:** `ExtraerTexto`

**Descrição:** Extrai o texto de um objeto no SAP usando a propriedade text.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `id_object` | input | Sim | ID do objeto SAP |
| Opções | `tipo` | select | Não | `GetItemText`, `TreeObject.GetItemText`, `TreeObject.GetNodeTextByKey`, `TreeObject.GetNodeTextByPath` |
| Valor | `input_` | input | Não | Valor adicional para a operação |
| Titulo | `caption` | checkbox | Não | Marcar para obter o título |
| Timeout | `timeout` | input | Não | Tempo limite |
| Variável resultado | `var` | input | Sim | Variável onde salvar o texto |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"ExtraerTexto\",\"id_object\":\"wnd[0]/usr/txtField1\",\"tipo\":\"\",\"input_\":\"\",\"caption\":false,\"timeout\":\"10\",\"var\":\"texto_sap\"}",
  "module": "ExtraerTexto",
  "group": "scripts"
}
```

---

### Extraia o texto de ajuda

**Função:** `ExtraerTextoAyuda`

**Descrição:** Extrai o texto do tooltip/ajuda de um objeto no SAP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `id_object` | input | Sim | ID do objeto SAP |
| Timeout | `timeout` | input | Não | Tempo limite |
| Variável resultado | `var` | input | Sim | Variável onde salvar o texto |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"ExtraerTextoAyuda\",\"id_object\":\"wnd[0]/usr/txtField1\",\"timeout\":\"10\",\"var\":\"texto_ajuda\"}",
  "module": "ExtraerTextoAyuda",
  "group": "scripts"
}
```

---

### Marque / desmarque

**Função:** `click_check`

**Descrição:** Marca ou desmarca um checkbox no SAP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Opção | `tipo` | select | Sim | `marca_` (Check) ou `desmarca_` (Uncheck) |
| absoluteRow | `absolute` | checkbox | Não | Marcar individual com absoluteRow |
| Marcar todos | `todo` | checkbox | Não | Marcar/desmarcar todos |
| Absolute Row | `absoluteRow` | input | Não | Linha absoluta |
| ID Objeto | `id_object` | input | Sim | ID do checkbox SAP |
| Timeout | `timeout` | input | Não | Tempo limite |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"click_check\",\"tipo\":\"marca_\",\"absolute\":false,\"todo\":false,\"absoluteRow\":\"\",\"id_object\":\"wnd[0]/usr/chkField1\",\"timeout\":\"10\"}",
  "module": "click_check",
  "group": "scripts"
}
```

---

### Extrair célula

**Função:** `ExtractCell`

**Descrição:** Extrai o texto em uma célula de tabela SAP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `id_object` | input | Sim | ID da tabela SAP |
| Número de fila | `row` | input | Sim | Número da linha (índice) |
| Nome da coluna | `column` | input | Sim | Nome da coluna |
| Opção | `tipo` | select | Sim | `GetItemText` ou `GetCellValue` |
| Timeout | `timeout` | input | Não | Tempo limite |
| Variável resultado | `var` | input | Sim | Variável onde salvar o valor |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"ExtractCell\",\"id_object\":\"wnd[0]/usr/tblTable1\",\"row\":\"0\",\"column\":\"TYPE_DOC\",\"tipo\":\"GetCellValue\",\"timeout\":\"10\",\"var\":\"valor_celula\"}",
  "module": "ExtractCell",
  "group": "scripts"
}
```

---

### Clique em célula

**Função:** `ClickCell`

**Descrição:** Clica em uma célula de tabela SAP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `id_object` | input | Sim | ID da tabela SAP |
| Número de fila | `row` | input | Sim | Número da linha |
| Nome da coluna | `column` | input | Sim | Nome da coluna |
| Tipo de click | `type` | select | Sim | `clickCurrentCell`, `setCurrentCell`, `doubleClickCurrentCell`, `doubleClickNode` |
| Timeout | `timeout` | input | Não | Tempo limite |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"ClickCell\",\"id_object\":\"wnd[0]/usr/tblTable1\",\"row\":\"5\",\"column\":\"TYPE_DOC\",\"type\":\"clickCurrentCell\",\"timeout\":\"10\"}",
  "module": "ClickCell",
  "group": "scripts"
}
```

---

### Execute Script

**Função:** `runVBA`

**Descrição:** Executa um script VBS gravado com o SAP Script Recorder.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho VBA Script | `path` | file_select | Sim | Caminho do arquivo .vbs |
| Script predefinido | `example` | select | Não | `ExportExcelButton.vbs` |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"runVBA\",\"path\":\"C:/scripts/exportar.vbs\",\"example\":\"\"}",
  "module": "runVBA",
  "group": "scripts"
}
```

---

### Obtener estado de checkbox

**Função:** `checkbox`

**Descrição:** Retorna True se o checkbox estiver marcado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `id_object` | input | Sim | ID do checkbox SAP |
| Timeout | `timeout` | input | Não | Tempo limite |
| Variável resultado | `var` | input | Sim | Variável onde salvar True ou False |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"checkbox\",\"id_object\":\"wnd[0]/usr/chkField1\",\"timeout\":\"10\",\"var\":\"checkbox_marcado\"}",
  "module": "checkbox",
  "group": "scripts"
}
```

---

### Envio de tecla

**Função:** `sendKey`

**Descrição:** Replica o evento enviar tecla no SAP (F1-F12, Enter, Ctrl+C, etc.).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `id_object` | input | Sim | ID do objeto SAP |
| Valor | `Value` | input | Não | Valor adicional |
| Fila (Opcional) | `row` | input | Não | Número da fila |
| Coluna (Opcional) | `column` | input | Não | Nome da coluna |
| Tecla | `key` | select | Sim | `0` (Enter), `2`-`12` (F2-F12), `28` (Shift+F4), `86` (Print), `92` (Ctrl+C), `93` (Ctrl+V), `81` (Page Up), `82` (Page Down) |
| Timeout | `timeout` | input | Não | Tempo limite |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"sendKey\",\"id_object\":\"wnd[0]\",\"Value\":\"\",\"row\":\"\",\"column\":\"\",\"key\":\"0\",\"timeout\":\"10\"}",
  "module": "sendKey",
  "group": "scripts"
}
```

---

### Obter propriedade

**Função:** `GetProperty`

**Descrição:** Obtém uma propriedade do objeto SAP especificado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `id_object` | input | Sim | ID do objeto SAP |
| Valor | `input_` | input | Não | Valor adicional |
| Propriedade | `property` | select | Sim | `Height`, `Highlighted`, `Name`, `Required`, `Text`, `Width`, `ChildrenCount`, `RowCount` |
| Timeout | `timeout` | input | Não | Tempo limite |
| Variável resultado | `result` | input | Sim | Variável onde salvar a propriedade |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"GetProperty\",\"id_object\":\"wnd[0]/usr/tblTable1\",\"input_\":\"\",\"property\":\"RowCount\",\"timeout\":\"10\",\"result\":\"total_linhas\"}",
  "module": "GetProperty",
  "group": "scripts"
}
```

---

### Esperar objeto

**Função:** `wait_object`

**Descrição:** Espera a que um objeto seja visível no SAP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Objeto | `item` | input | Sim | ID do objeto SAP |
| Timeout | `timeout` | input | Não | Tempo máximo de espera |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"wait_object\",\"item\":\"wnd[0]/usr/tblTable1\",\"timeout\":\"30\",\"result\":\"obj_visivel\"}",
  "module": "wait_object",
  "group": "scripts"
}
```

---

### Exportar arquivo

**Função:** `ExportFile`

**Descrição:** Exporta um arquivo do SAP (preenche a janela de exportação e confirma).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID Pasta | `path_id` | input | Sim | ID do campo de caminho da pasta (ex: wnd[1]/usr/ctxtDY_PATH) |
| Caminho da pasta | `path` | input | Sim | Caminho local onde salvar |
| ID de nome de arquivo | `filename_id` | input | Sim | ID do campo de nome do arquivo (ex: wnd[1]/usr/ctxtDY_FILENAME) |
| Nome de arquivo | `filename` | input | Sim | Nome do arquivo de saída |
| ID botão | `button` | input | Sim | ID do botão de confirmação (ex: wnd[1]/tbar[0]/btn[11]) |
| Timeout | `timeout` | input | Não | Tempo limite |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SAPObjetos\",\"module\":\"ExportFile\",\"path_id\":\"wnd[1]/usr/ctxtDY_PATH\",\"path\":\"C:/SAP_Exports\",\"filename_id\":\"wnd[1]/usr/ctxtDY_FILENAME\",\"filename\":\"exportacao.xlsx\",\"button\":\"wnd[1]/tbar[0]/btn[11]\",\"timeout\":\"10\"}",
  "module": "ExportFile",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 12.13.31
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/SAPObjetos
- **Market:** https://market.rocketbot.com/module/SAPObjetos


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
