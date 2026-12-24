---
name: rocketbot-advancedexcel
description: Referência de comandos do módulo Rocketbot AdvancedExcel. Use quando o bot precisar manipular planilhas
  Excel com funcionalidades avançadas como filtros automáticos/avançados, formatação de células, leitura/escrita
  de células e ranges, gerenciamento de abas, cores, fórmulas, macros, tabelas dinâmicas, exportação para CSV/JSON/PDF,
  ordenação, localização, proteção de planilhas/livros, inserção de gráficos e imagens. Inclui todos os parâmetros
  e estrutura JSON de cada comando.
---

# Módulo: AdvancedExcel

**Versão:** 34.43.43 | **Plataformas:** Windows, Mac, Docker

Aplique filtros automáticos e avançados, formate células, adicione ou exclua planilhas. Módulo mais completo para automação do Microsoft Excel.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Abrir sem alertas

**Função:** `Open`

**Descrição:** Abre um arquivo Excel sem mostrar alertas do MS Excel. Suporta senha e identificador de sessão para múltiplos arquivos.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho arquivo XLSX | `path` | file_select | Sim | Caminho do arquivo .xlsx |
| Senha | `password` | input | Não | Senha do arquivo (opcional) |
| Identificador | `id` | input | Não | ID para referenciar este arquivo |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"Open\",\"path\":\"C:/relatorio.xlsx\",\"password\":\"\",\"id\":\"excel1\",\"var_\":\"excel_result\"}",
  "module": "Open",
  "group": "scripts"
}
```

---

### Buscar e conectar

**Função:** `Opened`

**Descrição:** Busca um Excel já aberto e conecta-se a ele pelo nome do arquivo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do arquivo | `name` | input | Sim | Nome do arquivo XLSX já aberto |
| Identificador | `id` | input | Não | ID para referenciar este arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"Opened\",\"name\":\"relatorio.xlsx\",\"id\":\"excel1\"}",
  "module": "Opened",
  "group": "scripts"
}
```

---

### Maximizar

**Função:** `Maximize`

**Descrição:** Maximiza a janela do Excel.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"Maximize\"}",
  "module": "Maximize",
  "group": "scripts"
}
```

---

### Opções de cálculo

**Função:** `Calculate`

**Descrição:** Seleciona o modo de cálculo de fórmulas (automático ou manual) e opcionalmente força o cálculo imediato.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Tipo de cálculo | `calculation_type` | select | Sim | `-4105` (xlCalculationAutomatic) ou `-4135` (xlCalculationManual) |
| Calcular agora | `calculate` | checkbox | Não | Marcar para forçar cálculo imediato |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"Calculate\",\"calculation_type\":\"-4105\",\"calculate\":false}",
  "module": "Calculate",
  "group": "scripts"
}
```

---

### Ler células

**Função:** `ReadCells`

**Descrição:** Lê uma célula ou intervalo de células de uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba (ex: Sheet1) |
| Intervalo | `range` | input | Sim | Célula ou range (ex: A1 ou A1:D10) |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o conteúdo |
| Formato de data | `date_format` | select | Não | Formato para datas |
| Identificador | `id` | input | Não | ID do arquivo Excel |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"ReadCells\",\"sheet\":\"Dados\",\"range\":\"A1:E100\",\"var_\":\"dados_planilha\",\"date_format\":\"\",\"id\":\"excel1\"}",
  "module": "ReadCells",
  "group": "scripts"
}
```

---

### Converter data de série

**Função:** `ExcelDateToDate`

**Descrição:** Converte um número serial de data do Excel para formato de data.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Número serial | `serial` | input | Sim | Número serial de data do Excel |
| Formato | `format` | input | Não | Formato de saída da data |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a data |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"ExcelDateToDate\",\"serial\":\"{serial_date}\",\"format\":\"%d/%m/%Y\",\"var_\":\"data_convertida\"}",
  "module": "ExcelDateToDate",
  "group": "scripts"
}
```

---

### Contar Colunas

**Função:** `countColumns`

**Descrição:** Conta o número de colunas em uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a contagem |
| Identificador | `id` | input | Não | ID do arquivo Excel |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"countColumns\",\"sheet\":\"Sheet1\",\"var_\":\"total_colunas\",\"id\":\"excel1\"}",
  "module": "countColumns",
  "group": "scripts"
}
```

---

### Contar Linhas

**Função:** `countRows`

**Descrição:** Conta o número de linhas em uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a contagem |
| Identificador | `id` | input | Não | ID do arquivo Excel |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"countRows\",\"sheet\":\"Sheet1\",\"var_\":\"total_linhas\",\"id\":\"excel1\"}",
  "module": "countRows",
  "group": "scripts"
}
```

---

### Ocultar

**Função:** `hide`

**Descrição:** Oculta linhas ou colunas em uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Linhas/Colunas | `range` | input | Sim | Linhas ou colunas a ocultar |
| Identificador | `id` | input | Não | ID do arquivo Excel |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"hide\",\"sheet\":\"Sheet1\",\"range\":\"A:B\",\"id\":\"excel1\"}",
  "module": "hide",
  "group": "scripts"
}
```

---

### Mostrar

**Função:** `show`

**Descrição:** Mostra linhas ou colunas ocultas em uma planilha.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"show\",\"sheet\":\"Sheet1\",\"range\":\"A:B\",\"id\":\"excel1\"}",
  "module": "show",
  "group": "scripts"
}
```

---

### Cor da célula

**Função:** `CellColor`

**Descrição:** Define a cor de fundo de uma célula ou range.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Intervalo | `range` | input | Sim | Célula ou range (ex: A1:C5) |
| Cor | `color` | select | Sim | Red, Blue, Green, Yellow, Grey |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"CellColor\",\"sheet\":\"Sheet1\",\"range\":\"A1:A10\",\"color\":\"Yellow\",\"id\":\"excel1\"}",
  "module": "CellColor",
  "group": "scripts"
}
```

---

### Cor da fonte

**Função:** `FontColor`

**Descrição:** Define a cor da fonte de uma célula ou range.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"FontColor\",\"sheet\":\"Sheet1\",\"range\":\"A1\",\"color\":\"Red\",\"id\":\"excel1\"}",
  "module": "FontColor",
  "group": "scripts"
}
```

---

### Obter cor da célula

**Função:** `GetColor`

**Descrição:** Obtém a cor de fundo de uma célula.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Célula | `range` | input | Sim | Célula (ex: A1) |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a cor |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"GetColor\",\"sheet\":\"Sheet1\",\"range\":\"B5\",\"var_\":\"cor_celula\",\"id\":\"excel1\"}",
  "module": "GetColor",
  "group": "scripts"
}
```

---

### Obter formato de célula

**Função:** `GetCellFormats`

**Descrição:** Obtém os formatos (negrito, itálico, fonte, tamanho, etc.) de uma célula.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"GetCellFormats\",\"sheet\":\"Sheet1\",\"range\":\"A1\",\"var_\":\"formatos_celula\",\"id\":\"excel1\"}",
  "module": "GetCellFormats",
  "group": "scripts"
}
```

---

### Insertar Formula

**Função:** `InsertFormula`

**Descrição:** Insere uma fórmula em uma célula.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Célula | `range` | input | Sim | Célula onde inserir a fórmula |
| Fórmula | `formula` | input | Sim | Fórmula Excel (ex: =SUM(A1:A10)) |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"InsertFormula\",\"sheet\":\"Sheet1\",\"range\":\"E1\",\"formula\":\"=SUM(A1:D1)\",\"id\":\"excel1\"}",
  "module": "InsertFormula",
  "group": "scripts"
}
```

---

### Inserir Macro a Excel

**Função:** `InsertMacro`

**Descrição:** Insere e executa uma macro VBA no Excel.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho macro | `path` | file_select | Sim | Arquivo .bas com o código da macro |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"InsertMacro\",\"path\":\"C:/macro.bas\"}",
  "module": "InsertMacro",
  "group": "scripts"
}
```

---

### Selecionar e copiar Células

**Função:** `SelectCells`

**Descrição:** Seleciona e copia células de uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Intervalo | `range` | input | Sim | Range a selecionar |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"SelectCells\",\"sheet\":\"Sheet1\",\"range\":\"A1:D10\",\"id\":\"excel1\"}",
  "module": "SelectCells",
  "group": "scripts"
}
```

---

### Obter Célula Formato Moeda

**Função:** `getCurrencyValue`

**Descrição:** Obtém o valor de uma célula formatada como moeda, com precisão decimal.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"getCurrencyValue\",\"sheet\":\"Sheet1\",\"range\":\"C5\",\"var_\":\"valor_monetario\",\"id\":\"excel1\"}",
  "module": "getCurrencyValue",
  "group": "scripts"
}
```

---

### Obter Célula Formato Data

**Função:** `getDateValue`

**Descrição:** Obtém o valor de uma célula formatada como data.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"getDateValue\",\"sheet\":\"Sheet1\",\"range\":\"B3\",\"var_\":\"valor_data\",\"id\":\"excel1\"}",
  "module": "getDateValue",
  "group": "scripts"
}
```

---

### Copiar-Colar

**Função:** `copyPaste`

**Descrição:** Copia e cola células com opções de colagem especial (valores, formatos, etc.).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha origem | `sheet` | input | Sim | Aba de origem |
| Range origem | `range` | input | Sim | Range a copiar |
| Planilha destino | `sheet_dest` | input | Sim | Aba de destino |
| Célula destino | `range_dest` | input | Sim | Célula de destino |
| Tipo de colagem | `paste_type` | select | Não | All, Formulas, Values, Formats, Comments, etc. |
| Operação | `operation` | select | Não | Add, Substract, Multiply, Divide |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"copyPaste\",\"sheet\":\"Sheet1\",\"range\":\"A1:D10\",\"sheet_dest\":\"Sheet2\",\"range_dest\":\"A1\",\"paste_type\":\"Values\",\"operation\":\"\",\"id\":\"excel1\"}",
  "module": "copyPaste",
  "group": "scripts"
}
```

---

### Formatar Célula

**Função:** `formatCell`

**Descrição:** Formata células (negrito, itálico, tamanho de fonte, alinhamento, bordas, etc.).

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"formatCell\",\"sheet\":\"Sheet1\",\"range\":\"A1:E1\",\"bold\":true,\"id\":\"excel1\"}",
  "module": "formatCell",
  "group": "scripts"
}
```

---

### Limpar Célula

**Função:** `clearCell`

**Descrição:** Limpa o conteúdo de células.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Intervalo | `range` | input | Sim | Células a limpar |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"clearCell\",\"sheet\":\"Sheet1\",\"range\":\"A1:Z100\",\"id\":\"excel1\"}",
  "module": "clearCell",
  "group": "scripts"
}
```

---

### Criar Planilha

**Função:** `createSheet`

**Descrição:** Cria uma nova aba no arquivo Excel.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome da planilha | `sheet` | input | Sim | Nome da nova aba |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"createSheet\",\"sheet\":\"Nova Aba\",\"id\":\"excel1\"}",
  "module": "createSheet",
  "group": "scripts"
}
```

---

### Excluir Planilha

**Função:** `deleteSheet`

**Descrição:** Exclui uma aba do arquivo Excel.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome da planilha | `sheet` | input | Sim | Nome da aba a excluir |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"deleteSheet\",\"sheet\":\"Aba Antiga\",\"id\":\"excel1\"}",
  "module": "deleteSheet",
  "group": "scripts"
}
```

---

### Copiar para outra planilha

**Função:** `copy_other`

**Descrição:** Copia dados de um arquivo Excel para outro arquivo.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"copy_other\",\"id_source\":\"excel1\",\"id_dest\":\"excel2\",\"sheet_source\":\"Sheet1\",\"sheet_dest\":\"Sheet1\",\"range\":\"A1:D10\",\"dest_range\":\"A1\"}",
  "module": "copy_other",
  "group": "scripts"
}
```

---

### Adicionar Linha

**Função:** `addRow`

**Descrição:** Adiciona uma linha em uma posição específica da planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Linha | `row` | input | Sim | Número da linha onde inserir |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"addRow\",\"sheet\":\"Sheet1\",\"row\":\"5\",\"id\":\"excel1\"}",
  "module": "addRow",
  "group": "scripts"
}
```

---

### Adicionar Coluna

**Função:** `addCol`

**Descrição:** Adiciona uma coluna em uma posição específica da planilha.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"addCol\",\"sheet\":\"Sheet1\",\"col\":\"C\",\"id\":\"excel1\"}",
  "module": "addCol",
  "group": "scripts"
}
```

---

### CSV para XLSX

**Função:** `csvToxlsx`

**Descrição:** Converte um arquivo CSV para formato XLSX.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo CSV | `csv_path` | file_select | Sim | Caminho do arquivo CSV |
| Arquivo XLSX | `xlsx_path` | file_new | Sim | Caminho do arquivo XLSX de saída |
| Separador | `delimiter` | input | Não | Separador do CSV (ex: ,) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"csvToxlsx\",\"csv_path\":\"C:/dados.csv\",\"xlsx_path\":\"C:/dados.xlsx\",\"delimiter\":\",\"}",
  "module": "csvToxlsx",
  "group": "scripts"
}
```

---

### Exportar para JSON

**Função:** `exportToJson`

**Descrição:** Exporta uma planilha para formato JSON.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Arquivo JSON | `json_path` | file_new | Sim | Caminho do arquivo JSON de saída |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"exportToJson\",\"sheet\":\"Sheet1\",\"json_path\":\"C:/dados.json\",\"id\":\"excel1\"}",
  "module": "exportToJson",
  "group": "scripts"
}
```

---

### XLSX para CSV

**Função:** `xlsxToCsv`

**Descrição:** Converte um arquivo XLSX para CSV.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"xlsxToCsv\",\"sheet\":\"Sheet1\",\"csv_path\":\"C:/exportado.csv\",\"id\":\"excel1\"}",
  "module": "xlsxToCsv",
  "group": "scripts"
}
```

---

### XLSX para CSV (alternativo)

**Função:** `xlsx_to_csv`

**Descrição:** Converte XLSX para CSV com opções adicionais.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"xlsx_to_csv\",\"sheet\":\"Sheet1\",\"csv_path\":\"C:/exportado.csv\",\"id\":\"excel1\"}",
  "module": "xlsx_to_csv",
  "group": "scripts"
}
```

---

### XLS para XLSX

**Função:** `xlsToxlsx`

**Descrição:** Converte um arquivo XLS (antigo) para XLSX.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"xlsToxlsx\",\"xls_path\":\"C:/arquivo.xls\",\"xlsx_path\":\"C:/arquivo.xlsx\"}",
  "module": "xlsToxlsx",
  "group": "scripts"
}
```

---

### Obter célula ativa

**Função:** `getActiveCell`

**Descrição:** Obtém a referência da célula ativa (selecionada) na planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `var_` | input | Sim | Variável onde salvar a referência da célula |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"getActiveCell\",\"var_\":\"celula_ativa\",\"id\":\"excel1\"}",
  "module": "getActiveCell",
  "group": "scripts"
}
```

---

### Atualizar tabela dinâmica

**Função:** `refreshPivot`

**Descrição:** Atualiza todas as tabelas dinâmicas da planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba com a tabela dinâmica |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"refreshPivot\",\"sheet\":\"Pivot\",\"id\":\"excel1\"}",
  "module": "refreshPivot",
  "group": "scripts"
}
```

---

### Ajustar células

**Função:** `fitCells`

**Descrição:** Ajusta automaticamente a largura das colunas ao conteúdo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"fitCells\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "fitCells",
  "group": "scripts"
}
```

---

### Obter fórmula

**Função:** `getFormula`

**Descrição:** Obtém a fórmula de uma célula (não o valor calculado).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Célula | `range` | input | Sim | Célula (ex: A1) |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a fórmula |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"getFormula\",\"sheet\":\"Sheet1\",\"range\":\"E5\",\"var_\":\"formula_celula\",\"id\":\"excel1\"}",
  "module": "getFormula",
  "group": "scripts"
}
```

---

### Filtro Automático

**Função:** `AutoFilter`

**Descrição:** Aplica filtro automático em uma coluna da planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Coluna | `col` | input | Sim | Número da coluna (1 = A, 2 = B, etc.) |
| Critério | `criteria` | input | Sim | Valor para filtrar |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"AutoFilter\",\"sheet\":\"Sheet1\",\"col\":\"1\",\"criteria\":\"Ativo\",\"id\":\"excel1\"}",
  "module": "AutoFilter",
  "group": "scripts"
}
```

---

### Remover Filtro Automático

**Função:** `RemoveAutoFilter`

**Descrição:** Remove o filtro automático de uma planilha.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"RemoveAutoFilter\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "RemoveAutoFilter",
  "group": "scripts"
}
```

---

### Limpar Filtro

**Função:** `ClearFilter`

**Descrição:** Limpa o filtro aplicado mantendo o filtro automático ativo.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"ClearFilter\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "ClearFilter",
  "group": "scripts"
}
```

---

### Filtrar

**Função:** `Filter`

**Descrição:** Aplica filtro com critérios em múltiplas colunas.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"Filter\",\"sheet\":\"Sheet1\",\"col\":\"2\",\"criteria\":\"SP\",\"id\":\"excel1\"}",
  "module": "Filter",
  "group": "scripts"
}
```

---

### Filtro de Data

**Função:** `DateFilter`

**Descrição:** Aplica filtro por data em uma coluna.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"DateFilter\",\"sheet\":\"Sheet1\",\"col\":\"3\",\"date\":\"{data}\",\"id\":\"excel1\"}",
  "module": "DateFilter",
  "group": "scripts"
}
```

---

### Filtro Avançado

**Função:** `AdvancedFilter`

**Descrição:** Aplica filtro avançado com critérios complexos.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"AdvancedFilter\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "AdvancedFilter",
  "group": "scripts"
}
```

---

### Limpar Filtros

**Função:** `ClearFilters`

**Descrição:** Limpa todos os filtros aplicados na planilha.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"ClearFilters\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "ClearFilters",
  "group": "scripts"
}
```

---

### Renomear planilha

**Função:** `rename_sheet`

**Descrição:** Renomeia uma aba do arquivo Excel.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome atual | `sheet` | input | Sim | Nome atual da aba |
| Novo nome | `new_name` | input | Sim | Novo nome da aba |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"rename_sheet\",\"sheet\":\"Sheet1\",\"new_name\":\"Dados 2024\",\"id\":\"excel1\"}",
  "module": "rename_sheet",
  "group": "scripts"
}
```

---

### Formatar Texto

**Função:** `formatText`

**Descrição:** Aplica formatação de texto (negrito, itálico, sublinhado, tamanho, fonte) a um range.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"formatText\",\"sheet\":\"Sheet1\",\"range\":\"A1:E1\",\"bold\":true,\"size\":\"12\",\"id\":\"excel1\"}",
  "module": "formatText",
  "group": "scripts"
}
```

---

### Estilo de células

**Função:** `style_cells`

**Descrição:** Aplica estilo predefinido a células (bordas, alinhamento, etc.).

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"style_cells\",\"sheet\":\"Sheet1\",\"range\":\"A1:E10\",\"id\":\"excel1\"}",
  "module": "style_cells",
  "group": "scripts"
}
```

---

### Colar

**Função:** `Paste`

**Descrição:** Cola conteúdo na área de transferência em uma célula.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"Paste\",\"sheet\":\"Sheet1\",\"range\":\"A1\",\"id\":\"excel1\"}",
  "module": "Paste",
  "group": "scripts"
}
```

---

### Modo Cortar/Copiar

**Função:** `CutCopyMode`

**Descrição:** Desativa o modo de cortar/copiar (remove as linhas tracejadas).

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"CutCopyMode\",\"id\":\"excel1\"}",
  "module": "CutCopyMode",
  "group": "scripts"
}
```

---

### Remover duplicatas

**Função:** `remove_duplicate`

**Descrição:** Remove linhas duplicadas em uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Colunas | `cols` | input | Não | Colunas a considerar (opcional) |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"remove_duplicate\",\"sheet\":\"Sheet1\",\"cols\":\"\",\"id\":\"excel1\"}",
  "module": "remove_duplicate",
  "group": "scripts"
}
```

---

### Exportar para PDF

**Função:** `exportPDF`

**Descrição:** Exporta uma planilha para arquivo PDF.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Arquivo PDF | `pdf_path` | file_new | Sim | Caminho do PDF de saída |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"exportPDF\",\"sheet\":\"Sheet1\",\"pdf_path\":\"C:/relatorio.pdf\",\"id\":\"excel1\"}",
  "module": "exportPDF",
  "group": "scripts"
}
```

---

### Copiar/Mover planilha

**Função:** `copyMove`

**Descrição:** Copia ou move uma aba dentro do arquivo ou para outro arquivo Excel.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"copyMove\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "copyMove",
  "group": "scripts"
}
```

---

### Importar Formulário

**Função:** `ImportForm`

**Descrição:** Importa dados de um formulário para o Excel.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"ImportForm\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "ImportForm",
  "group": "scripts"
}
```

---

### Obter Células

**Função:** `GetCells`

**Descrição:** Obtém células filtradas por condição (ex: células não vazias, com valor específico).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Range | `range` | input | Sim | Intervalo de células |
| Variável resultado | `var_` | input | Sim | Variável onde salvar as células |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"GetCells\",\"sheet\":\"Sheet1\",\"range\":\"A:A\",\"var_\":\"celulas\",\"id\":\"excel1\"}",
  "module": "GetCells",
  "group": "scripts"
}
```

---

### Contar Células

**Função:** `GetCountCells`

**Descrição:** Conta células que atendem a uma condição.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Range | `range` | input | Sim | Intervalo de células |
| Condição | `condition` | input | Não | Condição para contar |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a contagem |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"GetCountCells\",\"sheet\":\"Sheet1\",\"range\":\"A:A\",\"condition\":\"\",\"var_\":\"contagem\",\"id\":\"excel1\"}",
  "module": "GetCountCells",
  "group": "scripts"
}
```

---

### Substituir

**Função:** `Replace`

**Descrição:** Localiza e substitui valores em uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Buscar | `find` | input | Sim | Valor a localizar |
| Substituir por | `replace` | input | Sim | Valor substituto |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"Replace\",\"sheet\":\"Sheet1\",\"find\":\"antigo\",\"replace\":\"novo\",\"id\":\"excel1\"}",
  "module": "Replace",
  "group": "scripts"
}
```

---

### Ordenar

**Função:** `Order`

**Descrição:** Ordena os dados de uma planilha por uma coluna.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Coluna | `col` | input | Sim | Coluna de referência para ordenação |
| Ordem | `order` | select | Sim | Crescente ou Decrescente |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"Order\",\"sheet\":\"Sheet1\",\"col\":\"B\",\"order\":\"asc\",\"id\":\"excel1\"}",
  "module": "Order",
  "group": "scripts"
}
```

---

### Ordenar Múltiplo

**Função:** `OrderMultiple`

**Descrição:** Ordena por múltiplas colunas.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"OrderMultiple\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "OrderMultiple",
  "group": "scripts"
}
```

---

### Atualizar Tudo

**Função:** `refreshAll`

**Descrição:** Atualiza todas as conexões e tabelas dinâmicas do arquivo.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"refreshAll\",\"id\":\"excel1\"}",
  "module": "refreshAll",
  "group": "scripts"
}
```

---

### Localizar

**Função:** `find`

**Descrição:** Localiza um valor em uma planilha e retorna a referência da célula.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Valor | `value` | input | Sim | Valor a localizar |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a referência |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"find\",\"sheet\":\"Sheet1\",\"value\":\"Total\",\"var_\":\"celula_encontrada\",\"id\":\"excel1\"}",
  "module": "find",
  "group": "scripts"
}
```

---

### Localizar com pandas

**Função:** `find_pandas`

**Descrição:** Localiza valores em uma planilha usando pandas (sem Excel aberto).

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"find_pandas\",\"path\":\"C:/dados.xlsx\",\"sheet\":\"Sheet1\",\"value\":\"Total\",\"var_\":\"celula_encontrada\"}",
  "module": "find_pandas",
  "group": "scripts"
}
```

---

### Bloquear Células

**Função:** `LockCells`

**Descrição:** Bloqueia ou desbloqueia células para proteção.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"LockCells\",\"sheet\":\"Sheet1\",\"range\":\"A1:Z100\",\"locked\":true,\"id\":\"excel1\"}",
  "module": "LockCells",
  "group": "scripts"
}
```

---

### Adicionar gráfico

**Função:** `add_chart`

**Descrição:** Adiciona um gráfico à planilha.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"add_chart\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "add_chart",
  "group": "scripts"
}
```

---

### Remover senha

**Função:** `removePass`

**Descrição:** Remove a senha de proteção do arquivo Excel.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Senha | `password` | input | Sim | Senha atual do arquivo |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"removePass\",\"password\":\"{senha}\",\"id\":\"excel1\"}",
  "module": "removePass",
  "group": "scripts"
}
```

---

### Inserir Imagem

**Função:** `insertImage`

**Descrição:** Insere uma imagem em uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Imagem | `image_path` | file_select | Sim | Caminho da imagem |
| Célula | `range` | input | Não | Célula onde posicionar |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"insertImage\",\"sheet\":\"Sheet1\",\"image_path\":\"C:/logo.png\",\"range\":\"A1\",\"id\":\"excel1\"}",
  "module": "insertImage",
  "group": "scripts"
}
```

---

### Exportar Gráfico

**Função:** `ExportChart`

**Descrição:** Exporta um gráfico do Excel como imagem.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"ExportChart\",\"sheet\":\"Sheet1\",\"chart_name\":\"Grafico1\",\"path\":\"C:/grafico.png\",\"id\":\"excel1\"}",
  "module": "ExportChart",
  "group": "scripts"
}
```

---

### Modo sem interface

**Função:** `headless`

**Descrição:** Abre o arquivo Excel em modo sem interface visual (background).

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"headless\",\"path\":\"C:/dados.xlsx\",\"id\":\"excel1\"}",
  "module": "headless",
  "group": "scripts"
}
```

---

### Escrever célula

**Função:** `write_cell`

**Descrição:** Escreve um valor em uma célula específica.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Célula | `range` | input | Sim | Referência da célula (ex: A1) |
| Valor | `value` | input | Sim | Valor a escrever |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"write_cell\",\"sheet\":\"Sheet1\",\"range\":\"B5\",\"value\":\"{meu_valor}\",\"id\":\"excel1\"}",
  "module": "write_cell",
  "group": "scripts"
}
```

---

### Copiar/Colar Formato

**Função:** `copyPasteFormat`

**Descrição:** Copia apenas o formato de uma célula e aplica a outra.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"copyPasteFormat\",\"sheet\":\"Sheet1\",\"source\":\"A1\",\"dest\":\"B1:B10\",\"id\":\"excel1\"}",
  "module": "copyPasteFormat",
  "group": "scripts"
}
```

---

### Atualizar Links

**Função:** `updateLinks`

**Descrição:** Atualiza os links externos do arquivo Excel.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"updateLinks\",\"id\":\"excel1\"}",
  "module": "updateLinks",
  "group": "scripts"
}
```

---

### Desbloquear Livro

**Função:** `unlockBook`

**Descrição:** Remove a proteção do livro Excel.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Senha | `password` | input | Não | Senha da proteção |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"unlockBook\",\"password\":\"{senha}\",\"id\":\"excel1\"}",
  "module": "unlockBook",
  "group": "scripts"
}
```

---

### Bloquear Livro

**Função:** `lockBook`

**Descrição:** Protege o livro Excel com senha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Senha | `password` | input | Sim | Nova senha de proteção |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"lockBook\",\"password\":\"minha_senha\",\"id\":\"excel1\"}",
  "module": "lockBook",
  "group": "scripts"
}
```

---

### Desbloquear Planilha

**Função:** `unlockSheet`

**Descrição:** Remove a proteção de uma aba específica.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Senha | `password` | input | Não | Senha da proteção |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"unlockSheet\",\"sheet\":\"Sheet1\",\"password\":\"{senha}\",\"id\":\"excel1\"}",
  "module": "unlockSheet",
  "group": "scripts"
}
```

---

### Bloquear Planilha

**Função:** `lockSheet`

**Descrição:** Protege uma aba com senha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Senha | `password` | input | Sim | Senha de proteção |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"lockSheet\",\"sheet\":\"Sheet1\",\"password\":\"senha123\",\"id\":\"excel1\"}",
  "module": "lockSheet",
  "group": "scripts"
}
```

---

### XLSX para TXT

**Função:** `xlsxToTxt`

**Descrição:** Converte um arquivo XLSX para formato TXT.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"xlsxToTxt\",\"sheet\":\"Sheet1\",\"txt_path\":\"C:/dados.txt\",\"id\":\"excel1\"}",
  "module": "xlsxToTxt",
  "group": "scripts"
}
```

---

### Texto em colunas

**Função:** `text2column`

**Descrição:** Divide texto em colunas usando um delimitador (equivalente ao "Texto para Colunas" do Excel).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Range | `range` | input | Sim | Células com o texto |
| Delimitador | `delimiter` | input | Sim | Caractere separador |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"text2column\",\"sheet\":\"Sheet1\",\"range\":\"A1:A100\",\"delimiter\":\";\",\"id\":\"excel1\"}",
  "module": "text2column",
  "group": "scripts"
}
```

---

### Converter tempo decimal para horas

**Função:** `convertDecimalTimeToHours`

**Descrição:** Converte um tempo em formato decimal para horas, minutos e segundos.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Valor decimal | `decimal` | input | Sim | Valor decimal de tempo |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"convertDecimalTimeToHours\",\"decimal\":\"{tempo_decimal}\",\"var_\":\"horas\"}",
  "module": "convertDecimalTimeToHours",
  "group": "scripts"
}
```

---

### Combinar

**Função:** `combine`

**Descrição:** Combina/concatena múltiplos arquivos Excel em um único arquivo.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"combine\",\"folder\":\"C:/arquivos\",\"output\":\"C:/combinado.xlsx\"}",
  "module": "combine",
  "group": "scripts"
}
```

---

### Imprimir Planilha

**Função:** `printSheet`

**Descrição:** Imprime uma planilha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba a imprimir |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"printSheet\",\"sheet\":\"Sheet1\",\"id\":\"excel1\"}",
  "module": "printSheet",
  "group": "scripts"
}
```

---

### Salvar com senha (Mac)

**Função:** `save_mac_with_password`

**Descrição:** Salva o arquivo Excel com senha (específico para Mac).

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"save_mac_with_password\",\"password\":\"senha123\",\"id\":\"excel1\"}",
  "module": "save_mac_with_password",
  "group": "scripts"
}
```

---

### Salvar (Mac)

**Função:** `save_mac`

**Descrição:** Salva o arquivo Excel (específico para Mac).

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"save_mac\",\"id\":\"excel1\"}",
  "module": "save_mac",
  "group": "scripts"
}
```

---

### Fechar Excel

**Função:** `CloseExcel`

**Descrição:** Fecha o arquivo Excel (e opcionalmente salva).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Salvar | `save` | checkbox | Não | Marcar para salvar antes de fechar |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"CloseExcel\",\"save\":true,\"id\":\"excel1\"}",
  "module": "CloseExcel",
  "group": "scripts"
}
```

---

### Excluir Estilos

**Função:** `deleteStyles`

**Descrição:** Remove estilos de células em um range.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"deleteStyles\",\"sheet\":\"Sheet1\",\"range\":\"A1:Z100\",\"id\":\"excel1\"}",
  "module": "deleteStyles",
  "group": "scripts"
}
```

---

### Inserir Link

**Função:** `insertLink`

**Descrição:** Insere um hyperlink em uma célula.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Planilha | `sheet` | input | Sim | Nome da aba |
| Célula | `range` | input | Sim | Célula onde inserir o link |
| URL | `url` | input | Sim | URL do link |
| Texto | `text` | input | Não | Texto a exibir |
| Identificador | `id` | input | Não | ID do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"insertLink\",\"sheet\":\"Sheet1\",\"range\":\"A1\",\"url\":\"https://exemplo.com\",\"text\":\"Clique aqui\",\"id\":\"excel1\"}",
  "module": "insertLink",
  "group": "scripts"
}
```

---

### Texto para célula

**Função:** `text_to_cell`

**Descrição:** Escreve texto em uma célula usando pandas (sem abrir o Excel).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path` | file_select | Sim | Caminho do arquivo XLSX |
| Planilha | `sheet` | input | Sim | Nome da aba |
| Célula | `range` | input | Sim | Referência da célula |
| Valor | `value` | input | Sim | Valor a escrever |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"AdvancedExcel\",\"module\":\"text_to_cell\",\"path\":\"C:/dados.xlsx\",\"sheet\":\"Sheet1\",\"range\":\"A1\",\"value\":\"Meu valor\"}",
  "module": "text_to_cell",
  "group": "scripts"
}
```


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
