---
name: rocketbot-aistudio
description: 'Integração com a API do Rocketbot AI Studio: autenticação, consulta e execução de tasks de IA. Use
  ao automatizar com o módulo AiStudio no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill: AiStudio (Módulo)

## Descrição
Integração com a API do Rocketbot AI Studio: autenticação, consulta e execução de tasks de IA.

> **Plataformas:** Windows, Mac

## Comandos Disponíveis

### Login
- **module:** `login`
- **Descrição:** Autentica na API do AI Studio.
- **Parâmetros:**
  - `api_key` — API Key (ex: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`)
  - `server` — Servidor: `PROD` ou `QA`
  - `result` — Variável para resultado

### Obter Tasks
- **module:** `get_tasks`
- **Descrição:** Obtém as tasks disponíveis do usuário.
- **Parâmetros:**
  - `result` — Variável para lista de tasks

### Executar Task
- **module:** `run_task`
- **Descrição:** Executa uma task por ID.
- **Parâmetros:**
  - `task_id` — ID da task (ex: `d0877abb7789b897e0b0`)
  - `mode` — `WAIT` (aguarda resposta) ou `BACKGROUND` (executa em background)
  - `start_date`, `end_date` — Para tasks de e-mail
  - `text` — Texto de entrada (para tasks de texto)
  - `file` — Arquivo de entrada
  - `result` — Variável para resultado

### Obter Resultados
- **module:** `get_results`
- **Descrição:** Obtém resultados de uma task por ID.
- **Parâmetros:**
  - `task_id` — ID da task
  - `result` — Variável para resultado

## Exemplo de Uso

```json
{
  "father": "module",
  "command": "{\"module_name\":\"AiStudio\",\"module\":\"login\",\"api_key\":\"{api_key}\",\"server\":\"PROD\",\"result\":\"{session}\"}",
  "module": "login",
  "group": "scripts"
}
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
