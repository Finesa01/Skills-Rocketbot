---
name: rocketbot-native-connect
description: 'Referência dos comandos nativos do grupo connect no Rocketbot Studio. Use quando o bot precisar fazer
  chamadas HTTP/HTTPS a APIs REST externas: GET simples (geturl) ou requisições avançadas com controle total de
  método, headers, body JSON, params, proxy, upload de arquivo (request). Para integração com o Rocketbot Dashboard,
  use o grupo dashboard.'
---

# Comandos Nativos: Connect

Grupo: `connect` | Total: 2 comandos

Chamadas HTTP/HTTPS para consumo de APIs REST externas.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<JSON string com parâmetros>",
  "group": "connect",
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

### GET URL

**Father:** `geturl`
**Descrição:** Faz uma requisição GET simples a uma URL e armazena a resposta em variável.

**Parâmetros:** Configurados via formulário no Studio (URL, headers opcionais).

**Exemplo JSON:**
```json
{
  "father": "geturl",
  "command": "{\"url\": \"https://api.empresa.com/v1/status\", \"headers\": {\"Authorization\": \"Bearer {token_api}\"}}",
  "getvar": "{resposta_get}",
  "group": "connect",
  "id": "o1p2q3r4-0001",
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

### Request Avançado

**Father:** `request`
**Descrição:** Requisição HTTP avançada com controle total: método, headers, body JSON, query params, proxy, upload de arquivo. Equivale ao `requests` do Python.

**Estrutura do campo `command` (JSON string):**

| Campo | Tipo | Obrigatório | Descrição |
|-------|------|-------------|-----------|
| `method` | string | Sim | `GET`, `POST`, `PUT`, `PATCH`, `DELETE` |
| `url` | string | Sim | URL completa do endpoint |
| `header` | dict | Não | Headers HTTP (ex: Authorization, Content-Type) |
| `json` | dict | Não | Body da requisição como JSON (POST/PUT) |
| `params` | dict | Não | Query string parameters |
| `form` | dict | Não | Dados de formulário (form-data) |
| `proxy` | dict | Não | Configuração de proxy (`http`, `https`) |
| `file` | string | Não | Caminho de arquivo para upload |

**Variável resultado:** `getvar` — armazena a resposta da API (texto/JSON).

**Exemplo JSON (POST com JSON body):**
```json
{
  "father": "request",
  "command": "{\"method\": \"POST\", \"url\": \"https://api.empresa.com/v1/pedidos\", \"header\": {\"Authorization\": \"Bearer {token_api}\", \"Content-Type\": \"application/json\"}, \"json\": {\"cliente_id\": \"{id_cliente}\", \"valor\": \"{valor_pedido}\", \"data\": \"{data_hoje}\"}}",
  "getvar": "{resposta_api}",
  "group": "connect",
  "id": "o1p2q3r4-0002",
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

**Exemplo JSON (GET com query params):**
```json
{
  "father": "request",
  "command": "{\"method\": \"GET\", \"url\": \"https://api.empresa.com/v1/clientes\", \"header\": {\"Authorization\": \"Bearer {token_api}\"}, \"params\": {\"status\": \"ativo\", \"pagina\": \"{pagina_atual}\"}}",
  "getvar": "{lista_clientes_api}",
  "group": "connect",
  "id": "o1p2q3r4-0003",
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

**Exemplo JSON (POST com upload de arquivo):**
```json
{
  "father": "request",
  "command": "{\"method\": \"POST\", \"url\": \"https://api.empresa.com/v1/documentos/upload\", \"header\": {\"Authorization\": \"Bearer {token_api}\"}, \"file\": \"C:/bot/documentos/nota_fiscal.pdf\"}",
  "getvar": "{resposta_upload}",
  "group": "connect",
  "id": "o1p2q3r4-0004",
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

**Exemplo JSON (com proxy):**
```json
{
  "father": "request",
  "command": "{\"method\": \"GET\", \"url\": \"https://api.externa.com/dados\", \"header\": {\"Accept\": \"application/json\"}, \"proxy\": {\"http\": \"http://proxy.empresa.com:8080\", \"https\": \"http://proxy.empresa.com:8080\"}}",
  "getvar": "{dados_externos}",
  "group": "connect",
  "id": "o1p2q3r4-0005",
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

> **Dica:** A resposta em `getvar` é sempre string. Para parsear JSON use `execScriptPython`:
> ```python
> import json
> resp = GetVar("resposta_api")
> dados = json.loads(resp)
> SetVar("dados_dict", dados)
> ```


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

### Conectar URL GET
- **father:** `geturl`
- **Descrição:** Conecta com uma URL fazendo GET e armazena os dados de resposta.
- **Parâmetros:**
  - `url` — URL alvo (ex: `https://api.exemplo.com/dados`)
  - `var_` — Variável para armazenar a resposta

### Conectar URL Avançado
- **father:** `request`
- **Descrição:** Requisição HTTP configurável (GET, POST, PUT, DELETE, etc.) com headers e body.
- **Parâmetros:**
  - `url` — URL alvo
  - `method` — Método HTTP (GET, POST, PUT, DELETE…)
  - `headers` — Cabeçalhos da requisição (JSON/dict)
  - `body` — Corpo da requisição
  - `var_` — Variável para armazenar a resposta

## Exemplo de Uso

```json
{"father":"geturl","command":"geturl","url":"https://jsonplaceholder.typicode.com/todos/1","var_":"{response}"}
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
