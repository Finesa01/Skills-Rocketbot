---
name: rocketbot-native-frameworks
description: 'Referência do comando nativo RTFramework do grupo frameworks no Rocketbot Studio. Use quando o bot
  precisar estruturar automações de alto volume com o Rocketbot Transaction Framework (RTF): inicialização, fila
  de transações (queue), processamento com retry/tentativas, tratamento de exceções por transação, e finalização.
  Ideal para processos de grande escala que processam listas de itens com resiliência a falhas individuais.'
---

# Comandos Nativos: Frameworks

Grupo: `frameworks` | Total: 1 comando

Framework de transações para automações de alto volume com controle de fila, retry e tratamento de erros por transação.

## Estrutura de Comando Nativo

```json
{
  "father": "RTFramework",
  "command": "<JSON string com configuração completa do framework>",
  "group": "frameworks",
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

### Rocketbot Transaction Framework (RTFramework)

**Father:** `RTFramework`
**Descrição:** Cria e executa um Rocketbot Transaction Framework. Gerencia transações de forma estruturada com fases de inicialização, processamento iterativo com retry, e finalização. Projetado para processar listas de itens com resiliência individual — falha em um item não cancela os demais.

**Disponibilidade:** Somente Windows

**Fases do Framework:**

| Fase | Descrição |
|------|-----------|
| **Init** | Executada uma vez no início. Carrega dados, configura conexões. |
| **Get Transaction Data** | Obtém o próximo item da fila para processar. |
| **Process Transaction** | Processa o item atual. Executado para cada transação. |
| **End Process** | Executada uma vez ao final. Fecha conexões, gera relatório. |

**Parâmetros configurados via formulário visual (iframe no Studio):**

| Parâmetro | Tipo | Descrição |
|-----------|------|-----------|
| `max_retry` | int | Número máximo de tentativas por transação em caso de erro de sistema |
| `transaction_source` | string | Variável com a lista de transações a processar |
| `transaction_var` | string | Nome da variável que receberá o item atual |
| `init_commands` | list | Comandos da fase de inicialização |
| `get_data_commands` | list | Comandos para obter próxima transação |
| `process_commands` | list | Comandos para processar a transação atual |
| `end_commands` | list | Comandos de finalização |

**Exemplo JSON (estrutura simplificada):**
```json
{
  "father": "RTFramework",
  "command": "{\"max_retry\": 3, \"transaction_source\": \"{lista_pedidos}\", \"transaction_var\": \"pedido_atual\", \"init\": [], \"get_data\": [], \"process\": [], \"end\": []}",
  "group": "frameworks",
  "id": "p1q2r3s4-0001",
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

**Fluxo típico de uso:**

```
1. [Init Phase]
   - Autenticar no sistema
   - Abrir navegador/conexão DB
   - Carregar lista de transações → {lista_pedidos}

2. [Get Transaction Data]
   - Framework pega próximo item de {lista_pedidos}
   - Disponibiliza como {pedido_atual}

3. [Process Transaction] (repetido para cada item)
   - Acessar sistema com dados de {pedido_atual}
   - Preencher formulário, clicar botões
   - Registrar resultado

4. [End Phase]
   - Fechar navegador/conexão
   - Enviar e-mail com resumo
   - Salvar log de execução
```

**Tratamento de erros pelo framework:**
- **Business Exception:** Marca transação como falha de negócio (não tenta novamente)
- **System Exception:** Tenta novamente até `max_retry` vezes, depois marca como falha de sistema
- Transações com falha são registradas para análise posterior

**Integração com raise_exception:**
```json
// Dentro do process, para marcar falha de negócio:
{
  "father": "raise_exception",
  "command": "CPF inválido: {cpf_cliente}",
  "options": "BusinessError",
  "group": "system"
}

// Para falha de sistema (será reprocessado):
{
  "father": "raise_exception",
  "command": "Timeout na conexão com o sistema",
  "options": "SystemError",
  "group": "system"
}
```

> **Quando usar RTFramework vs. FOR loop:**
> - Use **RTFramework** quando processar listas grandes com possibilidade de falha individual, necessidade de retry automático, ou quando precisar de estatísticas de execução por transação.
> - Use **FOR** simples quando a lista é pequena, os itens são independentes e uma falha pode parar tudo sem problema.


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

### Rocketbot Transaction Framework
- **father:** `RTFramework`
- **Descrição:** Cria e executa um Rocketbot Transaction Framework.
  Projetado para lidar com erros, exceções e transações em robôs de automação de forma estruturada.
- **Parâmetros:**
  - `init_script` — Script de inicialização
  - `get_data_script` — Script para obter dados/transações
  - `process_script` — Script de processamento de cada transação
  - `end_script` — Script de finalização
  - `max_retries` — Número máximo de tentativas por transação
  - `var_` — Variável para resultado

## Boas Práticas

- Use o framework para processar listas/filas de itens com resiliência a falhas.
- O `get_data_script` deve retornar a lista de itens a processar.
- O `process_script` recebe cada item individualmente.
- Erros em um item não interrompem o processamento dos demais.

## Exemplo de Uso

```json
{"father":"RTFramework","command":"RTFramework","get_data_script":"get_data.json","process_script":"process_item.json","max_retries":"3"}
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
