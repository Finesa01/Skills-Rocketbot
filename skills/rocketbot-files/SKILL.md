---
name: rocketbot-files
description: Referência de comandos do módulo Rocketbot Files. Use quando o bot precisar gerenciar arquivos e pastas
  no sistema operacional, incluindo abrir, criar, excluir, copiar, mover, listar, ler e buscar arquivos e diretórios.
  Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: Files

**Versão:** 7.7.3 | **Plataformas:** Windows (alguns: Linux, Mac, Docker)

Gerencie seus arquivos e pastas. Módulo completo para operações do sistema de arquivos.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Abrir Pasta

**Função:** `openFolder`

**Descrição:** Abre a pasta que contém um arquivo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho da pasta | `path` | folder_select | Sim | Caminho da pasta |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"openFolder\",\"path\":\"C:/Users/User/Desktop\",\"var_\":\"resultado\"}",
  "module": "openFolder",
  "group": "scripts"
}
```

---

### Abrir Arquivo

**Função:** `openFile`

**Descrição:** Abre um arquivo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path` | file_select | Sim | Caminho completo do arquivo |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"openFile\",\"path\":\"C:/Users/User/Desktop/arquivo.xlsx\",\"var_\":\"resultado\"}",
  "module": "openFile",
  "group": "scripts"
}
```

---

### Selecione o arquivo

**Função:** `getFile`

**Descrição:** Pede ao usuário para selecionar um arquivo e obtém o caminho.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `result` | input | Sim | Variável onde salvar o caminho selecionado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"getFile\",\"result\":\"caminho_arquivo\"}",
  "module": "getFile",
  "group": "scripts"
}
```

---

### Selecionar Pasta

**Função:** `getFolder`

**Descrição:** Pede ao usuário para selecionar uma pasta.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `result` | input | Sim | Variável onde salvar o caminho selecionado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"getFolder\",\"result\":\"caminho_pasta\"}",
  "module": "getFolder",
  "group": "scripts"
}
```

---

### Renomear pasta

**Função:** `renameFolder`

**Descrição:** Pede ao usuário para selecionar uma pasta para renomear.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta a renomear | `path` | folder_select | Sim | Caminho da pasta a renomear |
| Novo nome | `newFoldersName` | input | Sim | Novo nome da pasta |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"renameFolder\",\"path\":\"C:/Users/User/pasta_antiga\",\"newFoldersName\":\"pasta_nova\",\"var_\":\"resultado\"}",
  "module": "renameFolder",
  "group": "scripts"
}
```

---

### Ler arquivo

**Função:** `readFile`

**Descrição:** Lê um arquivo de texto simples e salva seu conteúdo em uma variável.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `file_` | file_select | Sim | Caminho do arquivo de texto |
| Codificação | `encoding` | input | Não | Codificação (ex: latin-1, utf-8) |
| Separar cada linha | `split` | checkbox | Não | Marcar para separar linhas em lista |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o conteúdo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"readFile\",\"file_\":\"C:/Users/User/arquivo.txt\",\"encoding\":\"utf-8\",\"split\":true,\"var_\":\"conteudo\"}",
  "module": "readFile",
  "group": "scripts"
}
```

---

### Excluir pasta

**Função:** `delete`

**Descrição:** Exclui uma pasta com todos os seus arquivos.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho da pasta | `path` | folder_select | Sim | Caminho da pasta a excluir |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"delete\",\"path\":\"C:/Users/User/pasta_temp\",\"var_\":\"resultado\"}",
  "module": "delete",
  "group": "scripts"
}
```

---

### Excluir um arquivo

**Função:** `deleteFile`

**Descrição:** Exclui um arquivo indicando sua extensão e seu nome ou parte do nome.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho da pasta | `path` | folder_select | Sim | Pasta onde está o arquivo |
| Tipo de arquivo | `name` | input | Sim | Nome/padrão do arquivo (ex: `nome*.pdf`) |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"deleteFile\",\"path\":\"C:/Users/User/Downloads\",\"name\":\"relatorio*.pdf\",\"var_\":\"resultado\"}",
  "module": "deleteFile",
  "group": "scripts"
}
```

---

### Criar Pasta

**Função:** `createFolder`

**Descrição:** Cria uma nova pasta no caminho indicado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho e nome | `path` | input | Sim | Caminho completo incluindo nome da nova pasta |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"createFolder\",\"path\":\"C:/Users/User/Desktop/nova_pasta\",\"var_\":\"resultado\"}",
  "module": "createFolder",
  "group": "scripts"
}
```

---

### Provar a existência

**Função:** `exists`

**Descrição:** Verifica se existe um arquivo ou pasta.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho | `path` | folder_select | Sim | Caminho do arquivo ou pasta |
| Variável resultado | `var_` | input | Sim | Variável onde salvar True ou False |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"exists\",\"path\":\"C:/Users/User/arquivo.pdf\",\"var_\":\"arquivo_existe\"}",
  "module": "exists",
  "group": "scripts"
}
```

---

### Listar arquivos ordenados

**Função:** `listFiles`

**Descrição:** Lista arquivos em uma pasta com opção de ordenação.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho da pasta | `path` | folder_select | Sim | Pasta a listar |
| Ordenar por | `option` | select | Sim | `name`, `date` ou `type` |
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"listFiles\",\"path\":\"C:/Users/User/Downloads\",\"option\":\"date\",\"result\":\"lista_arquivos\"}",
  "module": "listFiles",
  "group": "scripts"
}
```

---

### Achar arquivo

**Função:** `search_match`

**Descrição:** Retorna uma lista com correspondências de arquivos que correspondem ao filtro.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho da pasta | `path` | folder_select | Sim | Pasta onde buscar |
| Filtrar por extensão | `ext_` | input | Não | Extensão do arquivo (ex: `.pdf`) |
| Palavra a buscar | `match` | input | Não | Palavra a buscar no nome do arquivo |
| Variável resultado | `result_` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"search_match\",\"path\":\"C:/Users/User/Downloads\",\"ext_\":\".xlsx\",\"match\":\"relatorio\",\"result_\":\"arquivos_encontrados\"}",
  "module": "search_match",
  "group": "scripts"
}
```

---

### Obter metadados

**Função:** `get_metadata`

**Descrição:** Obtém metadados do arquivo como: Nome, data de modificação, data de criação e peso do arquivo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho | `path` | folder_select | Sim | Caminho da pasta ou arquivo |
| Selecionar Metadato | `option` | select | Sim | `all`, `nameFile`, `weight`, `date_creation`, `date_modification` |
| Selecionar unidade | `option_unit` | select | Sim | `KB`, `MB` ou `GB` |
| Filtrar por nome | `file_name` | input | Não | Filtrar por nome de arquivo |
| Filtrar por extensão | `ext` | input | Não | Filtrar por extensão |
| Variável resultado | `result_` | input | Sim | Variável onde salvar os metadados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"get_metadata\",\"path\":\"C:/Users/User/Downloads\",\"option\":\"all\",\"option_unit\":\"MB\",\"file_name\":\"\",\"ext\":\".pdf\",\"result_\":\"metadados\"}",
  "module": "get_metadata",
  "group": "scripts"
}
```

---

### Excluir conteúdo da pasta

**Função:** `delete_folder_content`

**Descrição:** Exclui todo o conteúdo de uma pasta (sem excluir a pasta em si).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho da pasta | `path` | folder_select | Sim | Pasta cujo conteúdo será excluído |
| Variável resultado | `result_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"delete_folder_content\",\"path\":\"C:/Users/User/pasta_temp\",\"result_\":\"resultado\"}",
  "module": "delete_folder_content",
  "group": "scripts"
}
```

---

### Copiar/Pegar pasta

**Função:** `copy_folder`

**Descrição:** Copia a pasta incluindo todo o seu conteúdo para outro local.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta a copiar | `path` | folder_select | Sim | Caminho da pasta de origem |
| Pasta de destino | `path2` | folder_select | Sim | Caminho onde colar |
| Variável resultado | `result_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"copy_folder\",\"path\":\"C:/Users/User/pasta_origem\",\"path2\":\"C:/Users/User/pasta_destino\",\"result_\":\"resultado\"}",
  "module": "copy_folder",
  "group": "scripts"
}
```

---

### Copiar/Pegar conteúdo

**Função:** `copy_content_folder`

**Descrição:** Copia todo o conteúdo de uma pasta sem a pasta raiz.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta a copiar | `path` | folder_select | Sim | Caminho da pasta de origem |
| Pasta de destino | `path2` | folder_select | Sim | Caminho onde colar o conteúdo |
| Variável resultado | `result_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Files\",\"module\":\"copy_content_folder\",\"path\":\"C:/Users/User/pasta_origem\",\"path2\":\"C:/Users/User/pasta_destino\",\"result_\":\"resultado\"}",
  "module": "copy_content_folder",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 7.7.3
- **Autor:** Danilo Toro
- **Repositório:** https://github.com/rocketbot-cl/Files
- **Market:** https://market.rocketbot.com/module/Files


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
