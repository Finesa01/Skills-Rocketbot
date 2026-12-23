---
name: rocketbot-native-logic
description: 'Referência dos comandos nativos do grupo logic no Rocketbot Studio. Use quando o bot precisar de estruturas
  de controle de fluxo: condicionais IF/ELSE (evaluateIf), loops WHILE (evaluatewhile), iteração sobre listas FOR
  (for), interromper loops (break), capturar erros TRY/CATCH (trycatch), e agrupar comandos (group). As condições
  usam expressões Python puras. Este grupo é fundamental para toda lógica de decisão e iteração.'
---

# Comandos Nativos: Logic

Grupo: `logic` | Total: 6 comandos

Estruturas de controle de fluxo: condicionais, loops, tratamento de erros e agrupamento de comandos.

## Estrutura de Comando Nativo com Filhos

Comandos lógicos usam `children` para os comandos executados quando a condição é verdadeira, e `else` para o bloco alternativo (IF/ELSE):

```json
{
  "father": "<father_id>",
  "command": "<expressão Python ou lista iterável>",
  "group": "logic",
  "id": "<uuid>",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [ /* comandos do bloco verdadeiro/loop */ ],
  "else": [ /* comandos do bloco falso (somente IF) */ ]
}
```

---

## Comandos

### IF (Condicional)

**Father:** `evaluateIf`
**Descrição:** Executa os comandos em `children` se a expressão Python for verdadeira, e os comandos em `else` caso contrário.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Expressão Python | `command` | string | Sim | Expressão Python que retorna `True` ou `False` |

**Sintaxe de expressões:**
- Comparação simples: `"{status}" == "ativo"`
- Numérica: `int("{contador}") > 0`
- Verificar lista vazia: `len({lista}) > 0`
- Verificar substring: `"erro" in "{mensagem}".lower()`
- Múltiplas condições: `"{status}" == "ok" and int("{total}") > 0`

**Exemplo JSON:**
```json
{
  "father": "evaluateIf",
  "command": "\"{status_processamento}\" == \"sucesso\"",
  "group": "logic",
  "id": "i1j2k3l4-0001",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [
    {
      "father": "log_message",
      "command": "Processamento realizado com sucesso!",
      "options": "info",
      "group": "system",
      "id": "i1j2k3l4-0001a",
      "stop_onerror": false,
      "run_onerror": false,
      "stop_robot_onerror": false,
      "run_onerror_robot": "",
      "run_when": "True",
      "mode_live": false,
      "children": [],
      "else": []
    }
  ],
  "else": [
    {
      "father": "log_message",
      "command": "Falha no processamento: {mensagem_erro}",
      "options": "error",
      "group": "system",
      "id": "i1j2k3l4-0001b",
      "stop_onerror": false,
      "run_onerror": false,
      "stop_robot_onerror": false,
      "run_onerror_robot": "",
      "run_when": "True",
      "mode_live": false,
      "children": [],
      "else": []
    }
  ]
}
```

**⚠️ Boas práticas (docs.rocketbot.com):** o bloco `children` (IF/Então) nunca pode ficar vazio —
o Python subjacente não permite blocos vazios. O bloco `else` pode ficar vazio sem problema. Se a
lógica útil está apenas no caminho "falso", inverta a condição para que ela vá para `children`.

---

### WHILE (Loop Condicional)

**Father:** `evaluatewhile`
**Descrição:** Repete os comandos em `children` enquanto a expressão Python for verdadeira.

**⚠️ Boa prática (docs.rocketbot.com):** a condição precisa estar ligada a uma variável que muda
dentro do próprio `children` (ex: contador incrementado, flag atualizada por um comando dentro do
loop). Caso contrário, o loop nunca termina (loop infinito).

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Expressão Python | `command` | string | Sim | Condição avaliada a cada iteração |

**Exemplo JSON:**
```json
{
  "father": "evaluatewhile",
  "command": "int(\"{tentativa_atual}\") <= int(\"{max_tentativas}\")",
  "group": "logic",
  "id": "i1j2k3l4-0002",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [
    {
      "father": "log_message",
      "command": "Tentativa {tentativa_atual} de {max_tentativas}",
      "options": "info",
      "group": "system",
      "id": "i1j2k3l4-0002a",
      "stop_onerror": false,
      "run_onerror": false,
      "stop_robot_onerror": false,
      "run_onerror_robot": "",
      "run_when": "True",
      "mode_live": false,
      "children": [],
      "else": []
    }
  ],
  "else": []
}
```

---

### FOR (Loop de Iteração)

**Father:** `for`
**Descrição:** Itera sobre cada elemento de uma lista. A variável de iteração fica disponível como `{item}` ou pelo nome configurado.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Lista iterável | `command` | string | Sim | Variável contendo a lista (ex: `{lista_registros}`) |

**Exemplo JSON:**
```json
{
  "father": "for",
  "command": "{lista_arquivos}",
  "group": "logic",
  "id": "i1j2k3l4-0003",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [
    {
      "father": "log_message",
      "command": "Processando arquivo: {item}",
      "options": "info",
      "group": "system",
      "id": "i1j2k3l4-0003a",
      "stop_onerror": false,
      "run_onerror": false,
      "stop_robot_onerror": false,
      "run_onerror_robot": "",
      "run_when": "True",
      "mode_live": false,
      "children": [],
      "else": []
    }
  ],
  "else": []
}
```

---

### BREAK (Interromper Loop)

**Father:** `break`
**Descrição:** Interrompe um loop `for` ou `while` e continua a execução do robô após o bloco.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "break",
  "command": "",
  "group": "logic",
  "id": "i1j2k3l4-0004",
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

### TRY/CATCH (Tratamento de Erros)

**Father:** `trycatch`
**Descrição:** Executa o bloco `children` e, se ocorrer erro, executa o bloco `else` (catch).

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "trycatch",
  "command": "",
  "group": "logic",
  "id": "i1j2k3l4-0005",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [
    {
      "father": "readxlsx",
      "command": "C:/bot/dados/arquivo.xlsx",
      "group": "xlsx",
      "id": "i1j2k3l4-0005a",
      "stop_onerror": false,
      "run_onerror": false,
      "stop_robot_onerror": false,
      "run_onerror_robot": "",
      "run_when": "True",
      "mode_live": false,
      "children": [],
      "else": []
    }
  ],
  "else": [
    {
      "father": "log_message",
      "command": "Erro ao abrir arquivo Excel",
      "options": "error",
      "group": "system",
      "id": "i1j2k3l4-0005b",
      "stop_onerror": false,
      "run_onerror": false,
      "stop_robot_onerror": false,
      "run_onerror_robot": "",
      "run_when": "True",
      "mode_live": false,
      "children": [],
      "else": []
    }
  ]
}
```

---

### GROUP (Agrupamento)

**Father:** `group`
**Descrição:** Agrupa comandos para melhor organização visual do fluxo. Não tem lógica condicional — todos os filhos são executados em sequência.

**Parâmetros:** Nenhum (pode ter um nome/label visual)

**Exemplo JSON:**
```json
{
  "father": "group",
  "command": "Etapa 1 - Inicialização",
  "group": "logic",
  "id": "i1j2k3l4-0006",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [
    {
      "father": "log_message",
      "command": "Robô iniciado",
      "options": "info",
      "group": "system",
      "id": "i1j2k3l4-0006a",
      "stop_onerror": false,
      "run_onerror": false,
      "stop_robot_onerror": false,
      "run_onerror_robot": "",
      "run_when": "True",
      "mode_live": false,
      "children": [],
      "else": []
    }
  ],
  "else": []
}
```


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

### IF (Condicional)
- **father:** `evaluateIf`
- **Descrição:** Executa bloco se condição Python for verdadeira.
- **Parâmetros:**
  - `condition` — Expressão Python (ex: `{valor} > 10`)
  - Bloco `true` e bloco `false`

### While (Loop condicional)
- **father:** `evaluatewhile`
- **Descrição:** Executa loop enquanto condição for atendida.
- **Parâmetros:** `condition`

### Break
- **father:** `break`
- **Descrição:** Para o ciclo e continua com o restante do robô.

### For (Loop iterativo)
- **father:** `for`
- **Descrição:** Itera sobre elementos de uma lista/array.
- **Parâmetros:**
  - `list_` — Lista/array a iterar
  - `var_` — Variável de iteração (ex: `{item}`)

### Try Catch (Tratamento de erros)
- **father:** `trycatch`
- **Descrição:** Executa bloco e captura erros.
- **Parâmetros:**
  - Bloco `try`
  - Bloco `catch` (executado se houver erro)
  - `error_var` — Variável para mensagem de erro

### Grupo
- **father:** `group`
- **Descrição:** Agrupa blocos de comandos para melhor organização.
- **Parâmetros:** `name` — Nome do grupo

## Exemplo de Uso

```json
{"father":"for","command":"for","list_":"{lista_arquivos}","var_":"{arquivo}"}
{"father":"trycatch","command":"trycatch"}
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
