---
name: rocketbot-native-db
description: Referência dos comandos nativos do grupo db no Rocketbot Studio. Use quando o bot precisar conectar
  a banco de dados MySQL e executar queries SQL (SELECT, INSERT, UPDATE, DELETE). Para SQL Server/outras bases,
  verifique módulos específicos. Para lógica pesada de dados, prefira T-SQL via procedures antes de trazer dados
  para memória.
---

# Comandos Nativos: DB

Grupo: `db` | Total: 2 comandos

Conexão e execução de queries em banco de dados MySQL.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "db",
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

### Configurar Conexão MySQL

**Father:** `connect`
**Descrição:** Configura e abre a conexão com o servidor MySQL. Deve ser executado antes de `query`.

**Parâmetros:** Configurados via formulário no Studio (host, porta, banco, usuário, senha).

**Exemplo JSON:**
```json
{
  "father": "connect",
  "command": "{\"host\": \"{db_host}\", \"port\": \"{db_porta}\", \"database\": \"{db_nome}\", \"user\": \"{db_usuario}\", \"password\": \"{db_senha}\"}",
  "getvar": "{conexao_ok}",
  "group": "db",
  "id": "n1o2p3q4-0001",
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

### Consulta MySQL

**Father:** `query`
**Descrição:** Executa uma query MySQL (SELECT, INSERT, UPDATE, DELETE, CALL procedure, etc.) e armazena o resultado.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Query SQL | `command` | string | Sim | Query SQL a executar |
| Variável resultado | `getvar` | string | Não | Para SELECT: lista de dicts com os registros |

**Exemplo JSON (SELECT):**
```json
{
  "father": "query",
  "command": "SELECT id, nome, status FROM clientes WHERE status = 'ativo' ORDER BY nome",
  "getvar": "{lista_clientes}",
  "group": "db",
  "id": "n1o2p3q4-0002",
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

**Exemplo JSON (INSERT):**
```json
{
  "father": "query",
  "command": "INSERT INTO log_execucao (data, robô, status, total) VALUES (NOW(), 'RoboRelatorio', '{status_final}', {total_processado})",
  "getvar": "{insert_ok}",
  "group": "db",
  "id": "n1o2p3q4-0003",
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

**Exemplo JSON (CALL procedure):**
```json
{
  "father": "query",
  "command": "CALL sp_ProcessarPedidos('{data_hoje}', {id_filial})",
  "getvar": "{resultado_procedure}",
  "group": "db",
  "id": "n1o2p3q4-0004",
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

> **Boas práticas:** Para queries complexas, prefira chamar stored procedures em vez de montar SQL dinâmico no robô. Isso melhora performance, segurança e manutenibilidade.


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

### Configurar Conexão MySQL
- **father:** `connect`
- **Descrição:** Configura a conexão com o servidor MySQL.
- **Parâmetros:**
  - `host` — Endereço do servidor
  - `port` — Porta (padrão: 3306)
  - `user` — Usuário
  - `pass_` — Senha
  - `db` — Nome do banco
  - `var_` — Variável para resultado da conexão

### Consulta MySQL
- **father:** `query`
- **Descrição:** Executa uma consulta MySQL (SELECT, INSERT, UPDATE, DELETE, etc.).
- **Parâmetros:**
  - `query` — Query SQL
  - `var_` — Variável para armazenar resultado

## Exemplo de Uso

```json
{"father":"connect","command":"connect","host":"localhost","port":"3306","user":"root","pass_":"senha","db":"minha_base","var_":"{conn}"}
{"father":"query","command":"query","query":"SELECT * FROM clientes WHERE ativo=1","var_":"{resultado}"}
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
