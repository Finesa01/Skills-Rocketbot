---
name: rocketbot-strings
description: Referência de comandos do módulo Rocketbot Strings. Use quando o bot precisar manipular strings, incluindo
  cálculo de similaridade entre textos, substituição de substrings, divisão de strings em listas e inversão de strings.
  Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: Strings

**Versão:** 1.0.1 | **Plataformas:** Windows, Mac, Linux, Docker

String Module Manager. Operações de manipulação de strings como similaridade, substituição, divisão e inversão.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Strings\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Obter similaridade

**Função:** `diff_ratio`

**Descrição:** Retorna a porcentagem de similaridade entre duas strings.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto 1 | `str1` | input | Sim | Primeira string |
| Texto 2 | `str2` | input | Sim | Segunda string |
| Variável resultado | `result` | input | Sim | Variável onde salvar a porcentagem |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Strings\",\"module\":\"diff_ratio\",\"str1\":\"{texto1}\",\"str2\":\"{texto2}\",\"result\":\"similaridade\"}",
  "module": "diff_ratio",
  "group": "scripts"
}
```

---

### Substituir caracteres

**Função:** `replace`

**Descrição:** Substitui uma substring por outra em um texto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| String | `var` | input | Sim | Texto original |
| Substring | `old` | input | Sim | Texto a substituir |
| Nova Substring | `new` | input | Sim | Texto substituto |
| Variável resultado | `result` | input | Sim | Variável onde salvar o texto resultante |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Strings\",\"module\":\"replace\",\"var\":\"{texto}\",\"old\":\"antigo\",\"new\":\"novo\",\"result\":\"texto_modificado\"}",
  "module": "replace",
  "group": "scripts"
}
```

---

### Converter para lista

**Função:** `split`

**Descrição:** Divide uma string em lista de acordo com o separador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| String | `var` | input | Sim | Texto a dividir |
| Separador | `delimiter` | input | Sim | Caractere separador (ex: `;`, `,`, `|`) |
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Strings\",\"module\":\"split\",\"var\":\"{texto}\",\"delimiter\":\";\",\"result\":\"lista_resultado\"}",
  "module": "split",
  "group": "scripts"
}
```

---

### Inverter

**Função:** `reverse`

**Descrição:** Inverte uma string especificada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| String | `string` | input | Sim | Texto a inverter |
| Variável resultado | `result` | input | Sim | Variável onde salvar a string invertida |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Strings\",\"module\":\"reverse\",\"string\":\"{texto}\",\"result\":\"texto_invertido\"}",
  "module": "reverse",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.0.1
- **Autor:** Danilo Toro
- **Repositório:** https://github.com/rocketbot-cl/Strings
- **Market:** https://market.rocketbot.com/module/Strings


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
