---
name: rocketbot-native-file
description: Referência dos comandos nativos do grupo file no Rocketbot Studio. Use quando o bot precisar criar,
  mover, copiar, deletar, listar arquivos/pastas, enviar para lixeira, compactar em ZIP ou descompactar arquivos.
  Este é o grupo correto para operações de sistema de arquivos — não use módulos externos quando estes comandos
  nativos forem suficientes.
---

# Comandos Nativos: File

Grupo: `file` | Total: 11 comandos

Operações completas com sistema de arquivos: criação, movimentação, cópia, exclusão, listagem, compactação e descompactação.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "file",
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

### Salvar Texto em Arquivo

**Father:** `savedatafile`
**Descrição:** Cria um arquivo ou edita um arquivo existente escrevendo dados nele. É o comando de arquivo mais usado em produção.

**Parâmetros (`command` é uma JSON string, não um caminho simples):**
| Parâmetro | ID (dentro do JSON em `command`) | Tipo | Obrigatório | Descrição |
|-----------|----------------------------------|------|-------------|-----------|
| Caminho do arquivo | `file_name` | string | Sim | Caminho completo do arquivo destino |
| Tipo de escrita | `type` | string | Sim | `add` (acrescenta ao final) ou `overwrite` (sobrescreve o conteúdo) — ⚠️ ver nota abaixo |
| Nova linha | `new_line` | bool | Não | `true` para adicionar quebra de linha após o conteúdo escrito |
| Conteúdo a escrever | `file_data` | string | Sim | Texto a gravar no arquivo (pode conter variáveis `{var}` ou `%var%`) |

**Exemplo JSON (real de produção):**
```json
{
  "father": "savedatafile",
  "command": "{\"file_name\":\"C:/bot/output/log.txt\",\"type\":\"add\",\"new_line\":true,\"file_data\":\"%date% - Iniciando automação.\"}",
  "group": "file",
  "id": "d1e2f3a4-0001",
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

> ⚠️ **Divergência de fonte sobre `type` em `savedatafile`** — esta página documenta `add`/`overwrite`
> (confirmado em uso). Já um material de referência de outro time (kit `rocketbot-dev-iterative`)
> registra `new` (sobrescreve) / `add` (acrescenta) e afirma que `"overwrite"` **não existe** e causa
> erro silencioso (arquivo fica stale/duplicado). Antes de usar `savedatafile` pela primeira vez num
> projeto novo, **validar empiricamente** com `execute_robot` + leitura do arquivo gerado, em vez de
> assumir um dos dois comportamentos.

---

### Mover ou Renomear Arquivo

**Father:** `movefile`
**Descrição:** Move ou renomeia um arquivo de um caminho para outro.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Origem | `command` | string | Sim | Caminho original do arquivo |
| Destino | `command_1` | string | Sim | Novo caminho ou nome |
| Variável resultado | `getvar` | string | Não | Resultado da operação |

**Exemplo JSON:**
```json
{
  "father": "movefile",
  "command": "C:/bot/temp/relatorio.xlsx",
  "command_1": "C:/bot/processados/relatorio_{data_hoje}.xlsx",
  "getvar": "{moveu_ok}",
  "group": "file",
  "id": "d1e2f3a4-0002",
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

### Copiar Arquivo

**Father:** `copyfile`
**Descrição:** Copia um arquivo de um local para outro.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Origem | `command` | string | Sim | Caminho original do arquivo |
| Destino | `command_1` | string | Sim | Caminho de destino da cópia |
| Variável resultado | `getvar` | string | Não | Resultado da operação |

**Exemplo JSON:**
```json
{
  "father": "copyfile",
  "command": "C:/bot/templates/template_base.xlsx",
  "command_1": "C:/bot/output/relatorio_{data_hoje}.xlsx",
  "getvar": "{copiou_ok}",
  "group": "file",
  "id": "d1e2f3a4-0003",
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

### Deletar Arquivo

**Father:** `deletefile`
**Descrição:** Exclui permanentemente um arquivo do sistema.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Nome do arquivo | `command` | string | Sim | Caminho completo do arquivo |
| Variável resultado | `getvar` | string | Não | Resultado da operação |

**Exemplo JSON:**
```json
{
  "father": "deletefile",
  "command": "C:/bot/temp/arquivo_temporario.txt",
  "getvar": "{deletou_ok}",
  "group": "file",
  "id": "d1e2f3a4-0004",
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

### Listar Arquivos (novo)

**Father:** `listfiles`
**Descrição:** Lista todos os arquivos de uma pasta e salva em variável como array.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta | `path` | string | Sim | Caminho da pasta |
| Variável resultado | `result` | string | Não | Nome sem `{}` |

**Exemplo JSON:**
```json
{
  "father": "listfiles",
  "command": "{\"path\": \"C:/bot/entrada\", \"result\": \"arquivos_entrada\"}",
  "group": "file",
  "id": "d1e2f3a4-0005",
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

### Listar Pastas (novo)

**Father:** `listfolders`
**Descrição:** Lista todas as subpastas de uma pasta e salva em variável como array.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta | `path` | string | Sim | Caminho da pasta pai |
| Variável resultado | `result` | string | Não | Nome sem `{}` |

**Exemplo JSON:**
```json
{
  "father": "listfolders",
  "command": "{\"path\": \"C:/bot/clientes\", \"result\": \"lista_clientes\"}",
  "group": "file",
  "id": "d1e2f3a4-0006",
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

### Enviar para Lixeira

**Father:** `trashfile`
**Descrição:** Move um arquivo para a lixeira do sistema (recuperável).

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo | `path` | string | Sim | Caminho do arquivo |
| Variável resultado | `result` | string | Não | Nome sem `{}` |

**Exemplo JSON:**
```json
{
  "father": "trashfile",
  "command": "{\"path\": \"C:/bot/temp/arquivo_lixo.txt\", \"result\": \"lixeira_ok\"}",
  "group": "file",
  "id": "d1e2f3a4-0007",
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

### Compactar em ZIP

**Father:** `zipfile`
**Descrição:** Compacta um arquivo ou pasta em um arquivo ZIP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo/pasta origem | `command` | string | Sim | Caminho do que será compactado |
| ZIP de destino | `command_1` | string | Sim | Caminho do arquivo ZIP resultante |
| Variável resultado | `getvar` | string | Não | Resultado da operação |

**Exemplo JSON:**
```json
{
  "father": "zipfile",
  "command": "C:/bot/relatorios",
  "command_1": "C:/bot/backup/relatorios_{data_hoje}.zip",
  "getvar": "{zip_ok}",
  "group": "file",
  "id": "d1e2f3a4-0008",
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

### Descompactar ZIP

**Father:** `unzipfile`
**Descrição:** Extrai o conteúdo de um arquivo ZIP para uma pasta de destino.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo ZIP | `command` | string | Sim | Caminho do arquivo ZIP |
| Pasta de destino | `command_1` | string | Sim | Pasta onde extrair os arquivos |
| Variável resultado | `getvar` | string | Não | Resultado da operação |

**Exemplo JSON:**
```json
{
  "father": "unzipfile",
  "command": "C:/bot/downloads/pacote.zip",
  "command_1": "C:/bot/extraido",
  "getvar": "{unzip_ok}",
  "group": "file",
  "id": "d1e2f3a4-0009",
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
| Salvar texto em arquivo | `savedatafile` | Cria ou edita arquivo com dados de texto |
| Mover ou renomear arquivo | `movefile` | Move ou renomeia arquivo |
| Copiar arquivo | `copyfile` | Copia arquivo para outro local |
| Deletar arquivo | `deletefile` | Exclui arquivo |
| Listar arquivos | `files` | Lista arquivos de uma pasta |
| Listar Pastas | `folders` | Lista subpastas de uma pasta |
| Enviar para lixeira | `trashfile` | Envia arquivo para lixeira |
| Compactar em ZIP | `zipfile` | Compacta arquivo ou pasta em ZIP |
| Descompactar ZIP | `unzipfile` | Descompacta arquivo ZIP |

## Parâmetros Comuns
- `path` / `origin` / `dest` — Caminhos de origem e destino
- `data` — Conteúdo a salvar (para `savedatafile`)
- `var_` — Variável para resultado/lista

## Exemplo de Uso

```json
{"father":"savedatafile","command":"savedatafile","path":"C:/logs/log.txt","data":"{log_text}","append":true}
{"father":"files","command":"files","path":"C:/entrada","filter":"*.xlsx","var_":"{lista_arquivos}"}
{"father":"zipfile","command":"zipfile","origin":"C:/relatorios","dest":"C:/backup/relatorios.zip"}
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
