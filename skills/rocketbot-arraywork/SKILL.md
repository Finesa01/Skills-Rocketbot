---
name: rocketbot-arraywork
description: Referência de comandos do módulo Rocketbot ArrayWork. Use quando o bot precisar manipular arrays e
  tabelas, incluindo busca de elementos, adição, remoção, filtragem e contagem de elementos em arrays/listas. Inclui
  todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: ArrayWork

**Versão:** 3.1.3 | **Plataformas:** Windows, Mac, Linux, Docker

Módulo para trabalhar com arrays e tablas. Permite buscar, adicionar, remover e filtrar elementos em arrays simples e arrays de arrays (tabelas).

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ArrayWork\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Buscar elemento em uma tabela

**Função:** `searchInArray`

**Descrição:** Obtém a posição de um elemento em uma tabela (Array de arrays).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Valor a buscar | `varSearchValue` | input | Sim | Valor que se deseja encontrar |
| Onde buscar | `varArrayToSearch` | input | Sim | Array onde buscar, ex: [[1,2,3],[4,5,6]] |
| Variável resultado | `varSelectedForResult` | input | Sim | Variável onde salvar a posição encontrada |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ArrayWork\",\"module\":\"searchInArray\",\"varSearchValue\":\"{valor}\",\"varArrayToSearch\":\"{minha_tabela}\",\"varSelectedForResult\":\"posicao\"}",
  "module": "searchInArray",
  "group": "scripts"
}
```

---

### Eliminar dado em array

**Função:** `deleteArray`

**Descrição:** Elimina um dado em array por valor ou posição.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Array | `array_` | input | Sim | Array de onde remover o dado |
| Opção | `option_` | select | Sim | `value_` para por valor, `position_` para por posição |
| Valor ou Posição | `value_` | input | Sim | O valor ou índice a eliminar |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o array resultante |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ArrayWork\",\"module\":\"deleteArray\",\"array_\":\"{meu_array}\",\"option_\":\"value_\",\"value_\":\"item_a_remover\",\"var_\":\"array_resultado\"}",
  "module": "deleteArray",
  "group": "scripts"
}
```

---

### Agregar dado em array

**Função:** `addArray`

**Descrição:** Adicionar um dado em array, podendo indicar posição se for um único valor.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Array | `array_` | input | Sim | Array onde adicionar o dado |
| Posição | `position_` | input | Não | Posição onde inserir (opcional) |
| Valor a agregar | `value_` | input | Sim | Valor a ser adicionado |
| Agregar como número | `num` | checkbox | Não | Marcar para adicionar como número |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o array resultante |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ArrayWork\",\"module\":\"addArray\",\"array_\":\"{meu_array}\",\"position_\":\"\",\"value_\":\"novo_item\",\"num\":false,\"var_\":\"array_resultado\"}",
  "module": "addArray",
  "group": "scripts"
}
```

---

### Filtrar

**Função:** `filter`

**Descrição:** Compara um array com um dado e retorna um array com os elementos que cumpram a condição.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Array | `array_` | input | Sim | Array a filtrar |
| Condição | `condition` | select | Sim | `==`, `<`, `<=`, `>`, `>=`, `!=` |
| Dado | `data` | input | Sim | Valor de comparação |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o array filtrado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ArrayWork\",\"module\":\"filter\",\"array_\":\"{meu_array}\",\"condition\":\">\",\"data\":\"10\",\"var_\":\"array_filtrado\"}",
  "module": "filter",
  "group": "scripts"
}
```

---

### Contar elementos

**Função:** `length`

**Descrição:** Retorna o número de elementos no array.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Array | `array_` | input | Sim | Array a contar |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a contagem |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ArrayWork\",\"module\":\"length\",\"array_\":\"{meu_array}\",\"var_\":\"total_elementos\"}",
  "module": "length",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 3.1.3
- **Autor:** Rocketbot
- **Repositório:** https://github.com/rocketbot-cl/ArrayWork
- **Market:** https://market.rocketbot.com/module/ArrayWork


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
