---
name: rocketbot-regex
description: Referência de comandos do módulo Rocketbot regex. Use quando o bot precisar trabalhar com expressões
  regulares para detectar padrões em textos, incluindo verificar início de strings, buscar substrings, extrair datas,
  telefones, e-mails e validar padrões customizados. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: regex

**Versão:** 1.2.1 | **Plataformas:** Windows, Mac, Linux, Docker

Trabalhar com padrões fixos ou complexos através de Regex. Extração e validação de dados em textos usando expressões regulares.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"regex\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Comece com

**Função:** `start_with`

**Descrição:** Detecta sequências de texto que começam com uma letra ou número específico.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Dado | `data` | input | Sim | Letra ou número com que deve começar |
| Texto | `text` | textarea | Sim | Texto a verificar |
| Variável resultado | `result` | input | Sim | Variável onde salvar True ou False |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"regex\",\"module\":\"start_with\",\"data\":\"A\",\"text\":\"{texto}\",\"result\":\"comeca_com_a\"}",
  "module": "start_with",
  "group": "scripts"
}
```

---

### Contém

**Função:** `contains`

**Descrição:** Verifica se o texto contém a substring indicada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Dado | `data` | input | Sim | Substring a buscar |
| Texto | `text` | textarea | Sim | Texto onde buscar |
| Variável resultado | `result` | input | Sim | Variável onde salvar True ou correspondências |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"regex\",\"module\":\"contains\",\"data\":\"Rocketbot\",\"text\":\"{texto}\",\"result\":\"contem_rocketbot\"}",
  "module": "contains",
  "group": "scripts"
}
```

---

### Obter datas

**Função:** `get_dates`

**Descrição:** Obtém todas as datas do texto inserido.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto | `text` | textarea | Sim | Texto onde buscar datas |
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista de datas encontradas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"regex\",\"module\":\"get_dates\",\"text\":\"{texto}\",\"result\":\"datas_encontradas\"}",
  "module": "get_dates",
  "group": "scripts"
}
```

---

### Obter telefone

**Função:** `get_phone`

**Descrição:** Obtém números de telefone de um texto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto | `text` | textarea | Sim | Texto onde buscar telefones |
| Variável resultado | `result` | input | Sim | Variável onde salvar os telefones encontrados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"regex\",\"module\":\"get_phone\",\"text\":\"{texto}\",\"result\":\"telefones_encontrados\"}",
  "module": "get_phone",
  "group": "scripts"
}
```

---

### Obter e-mail

**Função:** `get_email`

**Descrição:** Obtém todos os e-mails em um texto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto | `text` | textarea | Sim | Texto onde buscar e-mails |
| Variável resultado | `result` | input | Sim | Variável onde salvar os e-mails encontrados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"regex\",\"module\":\"get_email\",\"text\":\"{texto}\",\"result\":\"emails_encontrados\"}",
  "module": "get_email",
  "group": "scripts"
}
```

---

### Validar padrão

**Função:** `validate_pattern`

**Descrição:** Valida um padrão regex customizado no texto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto | `text` | textarea | Sim | Texto onde validar o padrão |
| Padrão | `pattern` | input | Sim | Expressão regular a validar |
| Variável resultado | `result` | input | Sim | Variável onde salvar as correspondências |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"regex\",\"module\":\"validate_pattern\",\"text\":\"{texto}\",\"pattern\":\"\\\\d{3}\\\\.\\\\d{3}\\\\.\\\\d{3}-\\\\d{2}\",\"result\":\"cpfs_encontrados\"}",
  "module": "validate_pattern",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.2.1
- **Autor:** Belkis Guanipa
- **Repositório:** https://github.com/rocketbot-cl/regex
- **Market:** https://market.rocketbot.com/module/regex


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
