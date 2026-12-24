---
name: rocketbot-fechas
description: Referência de comandos do módulo Rocketbot Fechas. Use quando o bot precisar manipular datas, incluindo
  formatação, cálculo de diferença entre datas, obter dia da semana, número da semana, comparar datas e calcular
  idade. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: Fechas

**Versão:** 2.8.2 | **Plataformas:** Windows

Módulo para gerenciar datas. Permite formatar, calcular, comparar e extrair informações de datas.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Formato de data

**Função:** `dateFormat`

**Descrição:** Altera o formato de uma data.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Data | `date` | input | Sim | Data a formatar (ex: 19/10/2000) |
| Resultado | `result` | input | Sim | Variável onde salvar a data formatada |
| Formato de entrada | `in` | select | Sim | Formato atual da data (`%d/%m/%Y`, `%Y-%m-%d`, etc.) ou `None` |
| Formato de saída | `out` | select | Sim | Formato desejado de saída |
| Entrada personalizada | `custom_in` | input | Não | Formato de entrada customizado (ex: `%d/%m/%y`) |
| Saída personalizada | `custom_out` | input | Não | Formato de saída customizado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"dateFormat\",\"date\":\"{data}\",\"result\":\"data_formatada\",\"in\":\"%d/%m/%Y\",\"out\":\"%Y-%m-%d\",\"custom_in\":\"\",\"custom_out\":\"\"}",
  "module": "dateFormat",
  "group": "scripts"
}
```

---

### Obter dia da semana

**Função:** `weekDay`

**Descrição:** Obtém o dia da semana da data inserida. Por padrão 0 é segunda-feira e 6 é domingo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Data | `date` | input | Sim | Data |
| Segunda a partir de 1 | `dayone` | checkbox | Não | Marcar para segunda-feira começar do 1 |
| Formato de entrada | `in` | select | Sim | Formato da data |
| Resultado | `result` | input | Sim | Variável onde salvar o dia da semana |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"weekDay\",\"date\":\"{data}\",\"dayone\":false,\"in\":\"%d/%m/%Y\",\"result\":\"dia_semana\"}",
  "module": "weekDay",
  "group": "scripts"
}
```

---

### Cálculo em datas

**Função:** `calculateDate`

**Descrição:** Adição e subtração de valores em uma data.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Data | `date` | input | Sim | Data base |
| Formato de entrada | `in` | select | Sim | Formato da data |
| Resultado | `result` | input | Sim | Variável onde salvar a data calculada |
| Quantidade | `amount` | input | Sim | Valor a somar ou subtrair (negativo para subtrair) |
| Tipo de data | `type_of_date` | select | Sim | `days`, `weeks`, `months` ou `years` |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"calculateDate\",\"date\":\"{data}\",\"in\":\"%d/%m/%Y\",\"result\":\"nova_data\",\"amount\":\"30\",\"type_of_date\":\"days\"}",
  "module": "calculateDate",
  "group": "scripts"
}
```

---

### Obter número da semana

**Função:** `weekNumber`

**Descrição:** Obtém o número da semana do ano.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Data | `date` | input | Sim | Data |
| Formato de entrada | `in` | select | Sim | Formato da data |
| Resultado | `result` | input | Sim | Variável onde salvar o número da semana |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"weekNumber\",\"date\":\"{data}\",\"in\":\"%d/%m/%Y\",\"result\":\"numero_semana\"}",
  "module": "weekNumber",
  "group": "scripts"
}
```

---

### Obter o número da semana do mês

**Função:** `weekOfMonth`

**Descrição:** Obtém o número da semana do mês inserido.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Data | `date` | input | Sim | Data |
| Formato de entrada | `in` | select | Sim | Formato da data |
| Resultado | `result` | input | Sim | Variável onde salvar o número da semana do mês |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"weekOfMonth\",\"date\":\"{data}\",\"in\":\"%d/%m/%Y\",\"result\":\"semana_do_mes\"}",
  "module": "weekOfMonth",
  "group": "scripts"
}
```

---

### Comparação de datas

**Função:** `compareDates`

**Descrição:** Compara duas datas usando operadores de comparação.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Data 1 | `date` | input | Sim | Primeira data |
| Operação | `operation` | select | Sim | `<`, `>`, `==`, `!=`, `<=`, `>=` |
| Data 2 | `date2` | input | Sim | Segunda data |
| Resultado | `result` | input | Sim | Variável onde salvar o resultado (True/False) |
| Formato de entrada | `in` | select | Sim | Formato das datas |
| Entrada personalizada | `custom_in` | input | Não | Formato customizado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"compareDates\",\"date\":\"{data1}\",\"operation\":\">\",\"date2\":\"{data2}\",\"result\":\"comparacao\",\"in\":\"%d/%m/%Y\",\"custom_in\":\"\"}",
  "module": "compareDates",
  "group": "scripts"
}
```

---

### Dias entre datas

**Função:** `daysBetweenDates`

**Descrição:** Obtém a quantidade de dias entre duas datas.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Data 1 | `date` | input | Sim | Primeira data |
| Data 2 | `date2` | input | Sim | Segunda data |
| Formato de entrada | `in` | select | Sim | Formato das datas |
| Entrada personalizada | `custom_in` | input | Não | Formato customizado |
| Resultado | `result` | input | Sim | Variável onde salvar a quantidade de dias |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"daysBetweenDates\",\"date\":\"{data1}\",\"date2\":\"{data2}\",\"in\":\"%d/%m/%Y\",\"custom_in\":\"\",\"result\":\"dias_diferenca\"}",
  "module": "daysBetweenDates",
  "group": "scripts"
}
```

---

### Obter idade a partir da data de nascimento

**Função:** `get_birth`

**Descrição:** Obtém a idade a partir da data de nascimento de uma pessoa.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Data | `date` | input | Sim | Data de nascimento no formato AAAA-MM-DD |
| Resultado | `result` | input | Sim | Variável onde salvar a idade |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Fechas\",\"module\":\"get_birth\",\"date\":\"1990-05-15\",\"result\":\"idade\"}",
  "module": "get_birth",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 2.8.2
- **Autor:** Danilo Toro
- **Repositório:** https://github.com/rocketbot-cl/Fechas
- **Market:** https://market.rocketbot.com/module/Fechas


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
