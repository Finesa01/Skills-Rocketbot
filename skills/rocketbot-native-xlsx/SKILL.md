---
name: rocketbot-native-xlsx
description: Referência dos comandos nativos do grupo xlsx no Rocketbot Studio. Use quando o bot precisar criar,
  abrir, salvar planilhas XLSX, navegar entre planilhas e arquivos, contar linhas/colunas, ler e escrever células.
  Este é o grupo principal para operações com Excel/XLSX sem precisar do Excel instalado (usa openpyxl). Para exportar
  PDF ou executar macros VBA, use o grupo excel.
---

# Comandos Nativos: XLSX

Grupo: `xlsx` | Total: 10 comandos

Operações com planilhas Excel usando engine nativa (sem Excel instalado): criar, abrir, salvar, navegar, contar e manipular células.

> ⚠️ **`setcell` — campo confirmado via teste real (v2025.10.15, 2026-06-28):** não existem dois
> campos separados para célula e valor. O campo `command` é uma **única string no formato
> `"CELULA=VALOR"`** (ex: `"A1=Data"`, `"C{proxima_linha}={cotacao_dolar}"`). Passar célula e valor
> em campos separados (`command`/`result` ou `command`/`getvar`) causa `ValueError: substring not
> found` (o engine faz `command.split('=')` internamente).
>
> **`getrows`**: o nome da variável de destino precisa ir nos campos `command` **e** `var`
> simultaneamente (redundante, mas é o que o Studio gera ao usar o formulário). Usar só `result` ou
> só `var` deixa a variável vazia sem lançar erro.
>
> **`newxlsx`/`readxlsx`/`savexlsx`**: usam o campo `result` (confirmado funcionando) — diferente do
> padrão `var`/`getvar` usado pelos grupos `system`/`web`. **Os nomes de campo não são uniformes
> entre grupos de comando** — sempre validar abrindo o comando real no Studio antes de confiar num
> exemplo.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "xlsx",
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

---

## Comandos

### Novo XLSX

**Father:** `newxlsx`
**Descrição:** Cria um novo arquivo XLSX em memória. O identificador permite trabalhar com múltiplos arquivos simultaneamente.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Identificador | `command` | string | Não | ID único para este arquivo (vazio = `default`) |
| Variável resultado | `getvar` | string | Não | Confirmação da criação |

**Exemplo JSON:**
```json
{
  "father": "newxlsx",
  "command": "relatorio",
  "getvar": "{novo_xlsx_ok}",
  "group": "xlsx",
  "id": "f1a2b3c4-0001",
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

### Abrir XLSX

**Father:** `readxlsx`
**Descrição:** Abre (lê) um arquivo XLSX na memória para operações. Suporta identificador para múltiplos arquivos.

**⚠️ Boa prática (docs.rocketbot.com):** salve o resultado em `getvar` e valide com `evaluateIf`
antes de continuar — se o arquivo não existir ou estiver corrompido, a abertura falha silenciosamente
e os comandos seguintes (`getrows`/`getcell`) quebram o robô.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Caminho do arquivo | `command` | string | Sim | Caminho completo do arquivo `.xlsx` |
| Identificador | `getvar` | string | Não | ID para referenciar este arquivo |

**Exemplo JSON:**
```json
{
  "father": "readxlsx",
  "command": "C:/bot/dados/base_clientes.xlsx",
  "getvar": "{id_xlsx_clientes}",
  "group": "xlsx",
  "id": "f1a2b3c4-0002",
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

### Salvar XLSX

**Father:** `savexlsx`
**Descrição:** Salva o arquivo XLSX ativo no caminho indicado.

**⚠️ Boa prática (docs.rocketbot.com):** sempre use caminho absoluto, valide o `result` com
`evaluateIf` e siga o ciclo completo criar/abrir → validar → operar → salvar → fechar.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho de destino | `path` | string | Sim | Caminho onde salvar (`.xlsx`) |
| Variável resultado | `result` | string | Não | Nome sem `{}` |

**Exemplo JSON:**
```json
{
  "father": "savexlsx",
  "command": "{\"path\": \"C:/bot/output/relatorio_{data_hoje}.xlsx\", \"result\": \"salvo_ok\"}",
  "group": "xlsx",
  "id": "f1a2b3c4-0003",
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

### Obter Planilhas

**Father:** `getsheets`
**Descrição:** Obtém a lista de planilhas (abas) disponíveis no arquivo ativo.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Variável resultado | `command` | string | Sim | Nome da variável para receber a lista (sem `{}`) |

**Exemplo JSON:**
```json
{
  "father": "getsheets",
  "command": "lista_planilhas",
  "group": "xlsx",
  "id": "f1a2b3c4-0004",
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

### Mudar Planilha

**Father:** `setsheet`
**Descrição:** Muda a planilha ativa (aba) pelo nome.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Nome da planilha | `command` | string | Sim | Nome exato da aba |

**Exemplo JSON:**
```json
{
  "father": "setsheet",
  "command": "Dados Consolidados",
  "group": "xlsx",
  "id": "f1a2b3c4-0005",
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

### Mudar Arquivo Ativo

**Father:** `switchtoexcel`
**Descrição:** Alterna o arquivo ativo entre múltiplos arquivos abertos pelo identificador.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Identificador | `command` | string | Sim | ID do arquivo definido em `readxlsx` ou `newxlsx` |

**Exemplo JSON:**
```json
{
  "father": "switchtoexcel",
  "command": "relatorio",
  "group": "xlsx",
  "id": "f1a2b3c4-0006",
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

### Contar Linhas

**Father:** `getrows`
**Descrição:** Obtém o número total de linhas preenchidas na planilha ativa e salva em variável.

**⚠️ Boa prática (docs.rocketbot.com):** sempre execute `getrows` logo após abrir o arquivo (`readxlsx`)
e use a variável resultante para montar o range em `getcell` (ex: `A1:F{total_linhas}`) em vez de um
número de linha fixo — assim o robô se adapta a planilhas com quantidade de dados variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Variável | `command` | string | Sim | Nome da variável (sem `{}`) |

**Exemplo JSON:**
```json
{
  "father": "getrows",
  "command": "total_linhas",
  "group": "xlsx",
  "id": "f1a2b3c4-0007",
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

### Contar Colunas

**Father:** `getcols`
**Descrição:** Obtém o número total de colunas preenchidas na planilha ativa e salva em variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Variável | `command` | string | Sim | Nome da variável (sem `{}`) |

**Exemplo JSON:**
```json
{
  "father": "getcols",
  "command": "total_colunas",
  "group": "xlsx",
  "id": "f1a2b3c4-0008",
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

### Obter Célula(s)

**Father:** `getcell`
**Descrição:** Lê o conteúdo de uma ou várias células (ex: `A1` ou `A1:B4`) e salva em variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Referência de célula | `command` | string | Sim | Ex: `A1`, `B3`, `A1:C10` |
| Variável resultado | `getvar` | string | Não | Nome da variável para o resultado |

**Exemplo JSON (célula única):**
```json
{
  "father": "getcell",
  "command": "A1",
  "getvar": "{valor_a1}",
  "group": "xlsx",
  "id": "f1a2b3c4-0009",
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

**Exemplo JSON (intervalo — retorna matrix/lista):**
```json
{
  "father": "getcell",
  "command": "A1:D100",
  "getvar": "{dados_planilha}",
  "group": "xlsx",
  "id": "f1a2b3c4-0010",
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

### Escrever Célula

**Father:** `setcell`
**Descrição:** Escreve um dado na célula especificada da planilha ativa.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Referência de célula | `command` | string | Sim | Célula destino (ex: `A1`, `B{linha_atual}`) |

> **Nota:** O valor a escrever geralmente é passado como segundo parâmetro ou via `getvar`. Verifique o comportamento específico no Studio.

**Exemplo JSON:**
```json
{
  "father": "setcell",
  "command": "C{linha_atual}",
  "getvar": "{valor_calcular}",
  "group": "xlsx",
  "id": "f1a2b3c4-0011",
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

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

| Comando | father | Descrição |
|---------|--------|-----------|
| Novo xlsx | `newxlsx` | Cria arquivo XLSX na memória |
| Abrir xlsx | `readxlsx` | Lê planilha XLSX na memória |
| Salvar xlsx | `savexlsx` | Salva arquivo XLSX no caminho indicado |
| Obter Planilha | `getsheets` | Obtém planilhas disponíveis |
| Mudar para Planilha | `setsheet` | Muda planilha padrão |
| Mudar Arquivo | `switchtoexcel` | Altera arquivo padrão |
| Contar linhas | `getrows` | Obtém número de linhas |
| Contar Colunas | `getcols` | Obtém número de colunas |
| Obter Célula | `getcell` | Lê célula ou intervalo (ex: A1 ou A1:B4) |
| Escrever Célula | `setcell` | Escreve dado na célula especificada |

## Diferença entre xlsx e excel
- **xlsx**: usa openpyxl, funciona sem MS Excel, compatível com Linux/Docker
- **excel**: usa COM do MS Excel, requer Windows com Excel instalado, suporta macros

## Exemplo de Uso

```json
{"father":"readxlsx","command":"readxlsx","path":"C:/dados/entrada.xlsx","var_":"{wb}"}
{"father":"setsheet","command":"setsheet","sheet":"Dados"}
{"father":"getcell","command":"getcell","sheet":"Dados","cell":"A1:D100","var_":"{tabela}"}
{"father":"setcell","command":"setcell","sheet":"Resultado","cell":"A1","data":"{valor_calculado}"}
{"father":"savexlsx","command":"savexlsx","path":"C:/dados/saida.xlsx"}
```

---

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.
> Ao usar comandos deste grupo, registre observações, erros encontrados e boas práticas descobertas.

### Padrões Observados
- [2026-06-28] `setcell`: `command` = `"CELULA=VALOR"` numa string só (confirmado escrevendo cabeçalho e linhas de dados num robô real, lendo o .xlsx resultante com openpyxl depois).
- [2026-06-28] `getrows`: precisa `command` e `var` ambos = nome da variável; confirmado contando linhas existentes e usando o valor para calcular a próxima linha livre (`total_linhas` + 1).
- [2026-06-28] `newxlsx`/`readxlsx`/`savexlsx` com campo `result` funcionam sem erro (ciclo completo: criar arquivo novo com cabeçalho → reabrir → contar linhas → acrescentar linha → salvar, executado várias vezes seguidas preservando as linhas anteriores).

### Erros Comuns e Soluções
- [2026-06-28] `setcell` com `command:"A1"` + `result:"Data"` (campos separados) → `ValueError: substring not found` ao tentar escrever. Corrigir para `command:"A1=Data"`.
- [2026-06-28] `getrows` com só `result` (sem `var`) → não lança erro, mas a variável fica vazia (`''`), causando depois `ValueError: invalid literal for int() with base 10: ''` num `execScriptPython` que tenta `int(GetVar('total_linhas'))`.

### Melhores Práticas
- [2026-06-28] Padrão robusto para "append row" num Excel que pode ou não existir: `execScriptPython` com `os.path.exists` → `evaluateIf` cria arquivo + cabeçalho só se não existir → sempre `readxlsx` + `getrows` + somar 1 → `setcell` nas 3 colunas usando `"CELULA={proxima_linha}={variavel}"` → `savexlsx`. Testado com 7+ execuções seguidas sem apagar o arquivo entre elas, sempre preservando linhas anteriores.

### Histórico de Versões da Skill
- [2026-06-28] Adicionado aviso sobre o formato `"CELULA=VALOR"` do `setcell` e o campo duplo `command`+`var` do `getrows`, após validação real no projeto Cotacao_Dolar (PrimeiroTeste).
