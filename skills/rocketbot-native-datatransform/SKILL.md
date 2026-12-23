---
name: rocketbot-native-datatransform
description: 'Referência dos comandos nativos do grupo datatransform no Rocketbot Studio. Use quando o bot precisar
  manipular arrays e dicionários Python: adicionar/remover itens, filtrar listas, unir arrays, calcular tamanho,
  extrair trechos, substituir texto, dividir strings, reverter listas, e converter entre JSON e dicionário. `add_dict`,
  `setItem`, `length`, `deleteArray`, `replace` e `extract` são confirmados funcionando nativamente em produção
  (analisados 2321 bots reais) — use-os diretamente. Para os demais fathers do grupo (não confirmados em produção),
  prefira `execScriptPython` como alternativa segura.'
---

# Comandos Nativos: DataTransform

Grupo: `datatransform` | Total: 17 comandos declarados

Manipulação de arrays, listas e dicionários Python dentro do fluxo do robô. Inclui operações de filtragem, junção, extração, transformação de texto e conversão JSON.

> **Confirmado em produção (2321 bots analisados, 27 projetos):** `deleteArray` (952 usos), `add_dict` (180 usos), `setItem` (180 usos), `replace` (391 usos), `extract` (70 usos) e `length` (16 usos) funcionam nativamente — ver exemplos reais abaixo. Os demais fathers deste grupo (`addArray`, `getElement`, `joinArray`, `filter`, `diff_ratio`, `split`, `reverse`, `delete_dict`, `find_dict`, `json_to_dict`, `dict_to_json`) não apareceram em bots reais analisados e não foram encontrados no catálogo nativo via API — podem depender do módulo `DataTransform` instalado. Se não estiverem disponíveis no Rocketbot Studio, use as equivalências em `execScriptPython` abaixo.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "datatransform",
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

## Comandos Confirmados (nativos, uso real em produção)

### add_dict — Adicionar/Atualizar Chave em Dicionário

**Father:** `add_dict`
**Parâmetros (`command` é uma JSON string):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Dicionário | `dict` | string | Sim | Variável com o dicionário (ex: `{meu_dict}`) |
| Chave | `key` | string | Sim | Nome da chave a adicionar/atualizar |
| Valor | `value` | string | Sim | Valor da chave (string deve vir com aspas escapadas, ex: `\"texto\"`) |
| Variável resultado | `result` | string | Sim | Variável onde salvar o dicionário atualizado |

**Exemplo JSON (real de produção):**
```json
{
  "father": "add_dict",
  "command": "{\"dict\":\"{line_item}\",\"key\":\"Status_Execucao\",\"value\":\"\\\"Executado\\\"\",\"result\":\"{line_item}\"}",
  "group": "datatransform",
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

### setItem — Definir Item em Posição de Array

**Father:** `setItem`
**Parâmetros (`command` é uma JSON string):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Array | `array_` | string | Sim | Variável com o array (ex: `{df}`) |
| Posição | `position_` | string | Sim | Índice a sobrescrever (ex: `{Counter}`) |
| Valor | `value_` | string | Sim | Novo valor para a posição |
| Variável resultado | `var_` | string | Sim | Nome da variável (sem `{}`) onde salvar o array atualizado |

**Exemplo JSON (real de produção):**
```json
{
  "father": "setItem",
  "command": "{\"array_\":\"{df}\",\"position_\":\"{Counter}\",\"value_\":\"{line_item}\",\"var_\":\"df\"}",
  "group": "datatransform",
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

### length — Tamanho de Array

**Father:** `length`
**Parâmetros (`command` é uma JSON string):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Array | `array_` | string | Sim | Variável com o array/lista (ex: `{minha_lista}`) |
| Variável resultado | `var_` | string | Sim | Nome da variável (sem `{}`) onde salvar o tamanho |

**Exemplo JSON (real de produção):**
```json
{
  "father": "length",
  "command": "{\"array_\":\"{nucleos_tabela_pos_filtro}\",\"var_\":\"limite\"}",
  "group": "datatransform",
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

### deleteArray — Remover Item de Array

**Father:** `deleteArray`
**Parâmetros (`command` é uma JSON string):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Array | `array_` | string | Sim | Variável com o array (ex: `{Base_Arie}`) |
| Modo de remoção | `option_` | string | Sim | `position_` (remove por índice) ou outro modo por valor |
| Valor/posição | `value_` | string | Sim | Índice (se `option_` = `position_`) ou valor a remover |
| Variável resultado | `var_` | string | Sim | Variável onde salvar o array atualizado |

**Exemplo JSON (real de produção, 952 ocorrências analisadas):**
```json
{
  "father": "deleteArray",
  "command": "{\"array_\":\"{Base_Arie}\",\"option_\":\"position_\",\"value_\":\"0\",\"var_\":\"Base_Arie\"}",
  "group": "datatransform",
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

### replace — Substituir em String

**Father:** `replace`
**Parâmetros (`command` é uma JSON string):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto/variável | `var` | string | Sim | Variável com o texto original (ex: `{Range_xlsx}`) |
| Texto a substituir | `old` | string | Sim | Trecho a ser substituído |
| Novo texto | `new` | string | Sim | Trecho substituto |
| Variável resultado | `result` | string | Sim | Variável onde salvar o texto resultante |

**Exemplo JSON (real de produção, 391 ocorrências analisadas):**
```json
{
  "father": "replace",
  "command": "{\"var\":\"{Range_xlsx}\",\"old\":\"$1\",\"new\":\"$\",\"result\":\"Range_xlsx\"}",
  "group": "datatransform",
  "id": "b1c2d3e4-0005",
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

### extract — Extrair Substring

**Father:** `extract`
**Parâmetros (`command` é uma JSON string):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto/variável | `string` | string | Sim | Variável com o texto original |
| Início | `start` | string | Sim | Marcador/texto onde a extração começa |
| Fim | `end` | string | Sim | Marcador/texto onde a extração termina |
| Remover espaços | `strip` | bool | Não | `true` para aplicar `.strip()` no resultado |
| Remover quebras de linha | `line_break` | bool | Não | `true` para remover `\n`/`\r` do resultado |
| Variável resultado | `result` | string | Sim | Variável onde salvar o trecho extraído |

**Exemplo JSON (real de produção, 70 ocorrências analisadas):**
```json
{
  "father": "extract",
  "command": "{\"string\":\"{Parcela_Vencida}\",\"start\":\"b'\",\"end\":\"'\",\"strip\":true,\"line_break\":true,\"result\":\"Parcela_Vencida\"}",
  "group": "datatransform",
  "id": "b1c2d3e4-0006",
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

## Equivalências Python (via execScriptPython)

Para os demais fathers do grupo, ainda não confirmados em produção, use Python inline como alternativa segura:

### addArray — Adicionar Item a Array
```python
lista = GetVar("minha_lista")
if isinstance(lista, str):
    import ast; lista = ast.literal_eval(lista)
lista.append("novo_item")
SetVar("minha_lista", lista)
```

### getElement — Obter Elemento por Índice
```python
lista = GetVar("minha_lista")
if isinstance(lista, str):
    import ast; lista = ast.literal_eval(lista)
item = lista[0]
SetVar("item_obtido", item)
```

### joinArray — Unir Arrays
```python
lista1 = GetVar("lista_a")
lista2 = GetVar("lista_b")
if isinstance(lista1, str): import ast; lista1 = ast.literal_eval(lista1)
if isinstance(lista2, str): import ast; lista2 = ast.literal_eval(lista2)
resultado = lista1 + lista2
SetVar("lista_unida", resultado)
```

### filter — Filtrar Array
```python
lista = GetVar("minha_lista")
if isinstance(lista, str):
    import ast; lista = ast.literal_eval(lista)
filtrado = [x for x in lista if "ativo" in str(x)]
SetVar("lista_filtrada", filtrado)
```

### diff_ratio — Razão de Similaridade entre Strings
```python
from difflib import SequenceMatcher
a = GetVar("texto_a")
b = GetVar("texto_b")
ratio = SequenceMatcher(None, a, b).ratio()
SetVar("similaridade", ratio)
```

### split — Dividir String em Array
```python
texto = GetVar("meu_texto")
partes = texto.split(";")
SetVar("partes", partes)
```

### reverse — Reverter Array
```python
lista = GetVar("minha_lista")
if isinstance(lista, str):
    import ast; lista = ast.literal_eval(lista)
lista.reverse()
SetVar("lista_revertida", lista)
```

### delete_dict — Remover Chave de Dicionário
```python
d = GetVar("meu_dict")
if isinstance(d, str):
    import ast; d = ast.literal_eval(d)
d.pop("chave_remover", None)
SetVar("meu_dict", d)
```

### find_dict — Buscar em Dicionário
```python
d = GetVar("meu_dict")
if isinstance(d, str):
    import ast; d = ast.literal_eval(d)
valor = d.get("chave_busca", None)
SetVar("valor_encontrado", valor)
```

### json_to_dict — Converter JSON para Dicionário
```python
import json
texto_json = GetVar("meu_json")
dicionario = json.loads(texto_json)
SetVar("meu_dict", dicionario)
```

### dict_to_json — Converter Dicionário para JSON
```python
import json
d = GetVar("meu_dict")
if isinstance(d, str):
    import ast; d = ast.literal_eval(d)
texto_json = json.dumps(d, ensure_ascii=False)
SetVar("meu_json", texto_json)
```


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

### Arrays e Listas
| Comando | father | Descrição |
|---------|--------|-----------|
| Excluir dados no array | `deleteArray` ✅ confirmado nativo | Exclui item por valor ou posição |
| Adicionar dados no array | `addArray` | Adiciona item ao array, opcionalmente em posição específica |
| Modificar dado no array | `setItem` ✅ confirmado nativo | Modifica dado de um índice no array |
| Obter dado do array | `getElement` | Obtém dado de uma matriz por índice |
| Juntar dados do array | `joinArray` | Junta dados de um array com um separador |
| Filtrar | `filter` | Retorna array filtrado |
| Contagem de elementos | `length` ✅ confirmado nativo | Retorna o número de elementos |
| Converter em lista | `split` | Converte string em lista por separador |
| Inverter | `reverse` | Inverte uma string |

### Texto
| Comando | father | Descrição |
|---------|--------|-----------|
| Extrair texto | `extract` ✅ confirmado nativo | Extrai sub-cadeia entre 2 marcadores |
| Obter similaridade | `diff_ratio` | Retorna % de similaridade entre dois textos |
| Substituir caracteres | `replace` ✅ confirmado nativo | Substitui caracteres em texto |

### Dicionários / JSON
| Comando | father | Descrição |
|---------|--------|-----------|
| Adicionar elemento | `add_dict` ✅ confirmado nativo | Adiciona elemento ao dicionário |
| Excluir elemento | `delete_dict` | Exclui elemento do dicionário |
| Pesquisar elemento | `find_dict` | Encontra elemento em estrutura JSON |
| JSON para Dicionário | `json_to_dict` | Converte JSON ou string em dicionário |
| Dicionário para JSON | `dict_to_json` | Converte dicionário em string JSON |

## Exemplo de Uso

```json
{"father":"split","command":"split","text":"{csv_line}","separator":",","var_":"{campos}"}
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
