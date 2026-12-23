---
name: rocketbot-system-plus
description: Referência de comandos do módulo Rocketbot System++. Use quando o bot precisar exportar variáveis para
  arquivo, definir múltiplas variáveis, realizar backup, limpar variáveis, gerar números aleatórios, trazer janelas
  para primeiro plano, obter handles de janelas, usar contador de tempo ou obter argumentos de inicialização. Inclui
  todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: System++

**Versão:** 2.5 | **Plataformas:** Windows, Mac, Linux, Docker (alguns: apenas Windows)

Módulo para exportar variáveis para arquivo .txt e operações de sistema. Utilitários avançados de sistema.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Exportar variáveis para arquivo

**Função:** `export`

**Descrição:** Exporta todas as variáveis do Rocketbot para um arquivo .txt.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path` | file_new | Sim | Caminho onde salvar o arquivo .txt |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"export\",\"path\":\"C:/Users/User/variaveis.txt\"}",
  "module": "export",
  "group": "scripts"
}
```

---

### Definir Múltiplas Variáveis

**Função:** `setVariable`

**Descrição:** Define múltiplas variáveis a partir de um objeto iterável.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Dado | `data` | input | Sim | Objeto iterável com os dados |
| Variáveis | `vars` | input | Sim | Nomes das variáveis separados por vírgula (ex: var1,var2,var3) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"setVariable\",\"data\":\"{meu_array}\",\"vars\":\"nome,cpf,email\"}",
  "module": "setVariable",
  "group": "scripts"
}
```

---

### Realizar Backup

**Função:** `backup`

**Descrição:** Cria um novo backup do estado do bot.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"backup\"}",
  "module": "backup",
  "group": "scripts"
}
```

---

### Limpiar variable(s)

**Função:** `cleanVars`

**Descrição:** Limpa variáveis especificadas (define como vazio).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variáveis | `vars` | input | Sim | Variáveis a limpar separadas por vírgula |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"cleanVars\",\"vars\":\"temp_var,aux_var,resultado\"}",
  "module": "cleanVars",
  "group": "scripts"
}
```

---

### Random

**Função:** `random_`

**Descrição:** Gera números aleatórios usando a biblioteca random do Python.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Método | `option` | select | Sim | `randrange`, `randint` ou `choice` |
| Valor | `value` | input | Sim | Parâmetros do método (ex: 5,9 para intervalo) |
| Variável | `var` | input | Sim | Variável onde salvar o resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"random_\",\"option\":\"randint\",\"value\":\"1,100\",\"var\":\"numero_aleatorio\"}",
  "module": "random_",
  "group": "scripts"
}
```

---

### App em Primeiro Plano

**Função:** `App_Foreground`

**Descrição:** Traz uma aplicação para o primeiro plano (foco).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome de aplicação | `app_name` | input | Sim | Nome da janela da aplicação (ex: test.xlsx - Excel) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"App_Foreground\",\"app_name\":\"Calculadora\"}",
  "module": "App_Foreground",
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
| Variável | `var` | input | Sim | Variável onde salvar a lista de handles |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"GetHandle\",\"var\":\"janelas_abertas\"}",
  "module": "GetHandle",
  "group": "scripts"
}
```

---

### Contador

**Função:** `timer`

**Descrição:** Retorna um número de contador (timestamp atual).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável | `var` | input | Sim | Variável onde salvar o valor do contador |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"timer\",\"var\":\"timestamp\"}",
  "module": "timer",
  "group": "scripts"
}
```

---

### Obter Argumentos

**Função:** `getArguments`

**Descrição:** Obtém os argumentos passados ao iniciar o Rocketbot.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Argumentos requeridos | `argumentsNeeded` | input | Sim | Lista de argumentos esperados (ex: ['-start', 'id', '-db']) |
| Variável resultado | `whereToStore` | input | Sim | Variável onde salvar os argumentos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"System++\",\"module\":\"getArguments\",\"argumentsNeeded\":\"['-start', 'id', '-db']\",\"whereToStore\":\"argumentos\"}",
  "module": "getArguments",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 2.5
- **Autor:** Jose Gonzalez
- **Repositório:** https://github.com/rocketbot-cl/System++
- **Market:** https://market.rocketbot.com/module/System++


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
