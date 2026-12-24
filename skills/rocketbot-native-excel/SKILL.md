---
name: rocketbot-native-excel
description: Referência dos comandos nativos do grupo excel no Rocketbot Studio. Use quando o bot precisar criar/abrir/salvar
  planilhas XLSX, ler e escrever células, navegar entre planilhas, executar macros VBA, exportar para PDF, exportar
  gráficos e fechar o Excel. Este grupo usa a engine nativa do Rocketbot (openpyxl/xlrd). Para operações adicionais
  como contar colunas, prefira o grupo xlsx que é mais completo.
---

# Comandos Nativos: Excel

Grupo: `excel` | Total: 13 comandos

Criação, leitura, escrita e gerenciamento de arquivos XLSX. Inclui operações com planilhas, células, macros VBA, exportação para PDF e gráficos.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "excel",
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

> **Nota:** Os comandos `newxlsx`, `readxlsx`, `savexlsx`, `getsheets`, `setsheet`, `switchtoexcel`, `getrows`, `getcell` e `setcell` pertencem ao grupo `xlsx` mas também aparecem neste grupo. Ver `../rocketbot-native-xlsx/SKILL.md` para detalhes completos.

---

## Comandos

### Exportar para PDF

**Father:** `exportpdf`
**Descrição:** Exporta a planilha ativa do arquivo Excel ativo para PDF.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do PDF | `file_path` | string | Sim | Caminho onde o PDF será salvo (`.pdf`) |

**Exemplo JSON:**
```json
{
  "father": "exportpdf",
  "command": "{\"file_path\": \"C:/bot/relatorios/relatorio_mensal.pdf\"}",
  "group": "excel",
  "id": "b1c2d3e4-0001",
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

### Executar Macro VBA

**Father:** `runmacro`
**Descrição:** Executa uma macro VBA salva no arquivo Excel ativo.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Nome da macro | `command` | string | Sim | Nome exato da macro VBA |
| Variável resultado | `getvar` | string | Não | Nome da variável para o retorno |

**Exemplo JSON:**
```json
{
  "father": "runmacro",
  "command": "AtualizarTabelas",
  "getvar": "{resultado_macro}",
  "group": "excel",
  "id": "b1c2d3e4-0002",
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

### Exportar Gráfico (novo)

**Father:** `export_chart`
**Descrição:** Exporta um gráfico da planilha Excel ativa por seu índice para uma imagem.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path` | string | Sim | Caminho de destino (`.png`) |
| Índice do gráfico | `index` | int | Sim | Índice numérico (Gráfico 1 = index 1) |
| Variável resultado | `result` | string | Não | Nome sem `{}` |

**Exemplo JSON:**
```json
{
  "father": "export_chart",
  "command": "{\"path\": \"C:/bot/graficos/grafico_vendas.png\", \"index\": 1, \"result\": \"caminho_grafico\"}",
  "group": "excel",
  "id": "b1c2d3e4-0003",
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

### Fechar Excel

**Father:** `quitexcel`
**Descrição:** Fecha o Microsoft Excel (encerra o processo).

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "quitexcel",
  "command": "",
  "group": "excel",
  "id": "b1c2d3e4-0004",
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

> Para os demais comandos do grupo Excel (newxlsx, readxlsx, savexlsx, getsheets, setsheet, switchtoexcel, getrows, getcell, setcell), consulte `../rocketbot-native-xlsx/SKILL.md` pois compartilham os mesmos fathers.


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

| Comando | father | Descrição |
|---------|--------|-----------|
| Livro Novo | `newxlsx` | Cria novo arquivo Excel |
| Abrir arquivo | `readxlsx` | Abre arquivo Excel existente |
| Salvar Arquivo | `savexlsx` | Salva arquivo Excel no caminho especificado |
| Exportar para PDF | `exportpdf` | Exporta planilha ativa para PDF |
| Obter Planilhas | `getsheets` | Retorna lista de nomes das planilhas |
| Alterar planilha | `setsheet` | Muda a planilha ativa |
| Alterar arquivo | `switchtoexcel` | Muda o arquivo padrão de trabalho |
| Contar Linhas | `getrows` | Obtém número de linhas |
| Obter célula | `getcell` | Lê dados de célula ou intervalo (ex: A1 ou A1:B4) |
| Escrever Célula | `setcell` | Escreve dado em célula |
| Executar Macro | `runmacro` | Executa macro VBA salva no arquivo |
| Exportar Gráfico | `export_chart` | Exporta gráfico por índice |
| Fechar Excel | `quitexcel` | Fecha o MS Excel |

## Parâmetros Comuns
- `path` — Caminho do arquivo .xlsx
- `sheet` — Nome da planilha
- `cell` — Referência de célula (ex: `A1`, `A1:C10`)
- `data` — Valor a escrever
- `var_` — Variável para resultado

## Exemplo de Uso

```json
{"father":"readxlsx","command":"readxlsx","path":"C:/dados/planilha.xlsx"}
{"father":"getcell","command":"getcell","sheet":"Plan1","cell":"A1:C100","var_":"{dados}"}
{"father":"setcell","command":"setcell","sheet":"Plan1","cell":"D1","data":"Processado"}
{"father":"savexlsx","command":"savexlsx","path":"C:/dados/planilha_editada.xlsx"}
{"father":"quitexcel","command":"quitexcel"}
```

---

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.
> Ao usar comandos deste grupo, registre observações, erros encontrados e boas práticas descobertas.

### Padrões Observados
<!-- [DATA] - [Observação sobre comportamento ou padrão de uso] -->
_(vazio — será preenchido com o uso)_

### Erros Comuns e Soluções
<!-- [DATA] - [Erro] → [Solução] -->
_(vazio — será preenchido com o uso)_

### Melhores Práticas
<!-- [DATA] - [Dica ou boa prática descoberta] -->
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
<!-- [DATA] - [O que mudou nesta skill] -->
_(vazio — será preenchido com o uso)_
