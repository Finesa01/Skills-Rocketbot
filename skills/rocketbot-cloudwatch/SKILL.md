---
name: rocketbot-cloudwatch
description: 'Module to interact with AWS CloudWatch Logs: connect, create/delete log groups and streams, put and
  get log events, and list log streams. Use ao automatizar com o módulo Cloudwatch no Rocketbot Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — Cloudwatch

> **Versão:** 1.1.3  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/Cloudwatch  
> **Market:** https://market.rocketbot.com/module/Cloudwatch

## Descrição
Module to interact with AWS CloudWatch Logs: connect, create/delete log groups and streams, put and get log events, and list log streams.

## Comandos Disponíveis

### `connect`
**Nome:** Connect to AWS  
**Descrição:** This command allows you to connect to your AWS account  
**Parâmetros:**
- `access_id`: Access Key ID [input] [required]
- `secret_key`: Secret Access Key [input] [required]
- `session_token`: Session Token (Optional) [input] [optional]
- `region`: Region [input] [required]
- `result`: Assign result to a Variable [input] [optional]

### `create_log_group`
**Nome:** Create Log Group  
**Descrição:** This command allows you to create a log group in Cloudwatch  
**Parâmetros:**
- `name`: Log group name [input] [required]
- `result`: Assign result to a Variable [input] [optional]

### `delete_log_group`
**Nome:** Delete Log Group  
**Descrição:** This command allows you to delete a log group in Cloudwatch  
**Parâmetros:**
- `name`: Log group name [input] [required]
- `result`: Assign result to a Variable [input] [optional]

### `create_log_stream`
**Nome:** Create Log Stream  
**Descrição:** This command allows you to create a log stream in Cloudwatch  
**Parâmetros:**
- `log_group_name`: Log group name [input] [required]
- `log_stream_name`: Log stream name [input] [required]
- `result`: Assign result to a Variable [input] [optional]

### `delete_log_stream`
**Nome:** Delete Log Stream  
**Descrição:** This command allows you to delete a log stream in Cloudwatch  
**Parâmetros:**
- `log_group_name`: Log group name [input] [required]
- `log_stream_name`: Log stream name [input] [required]
- `result`: Assign result to a Variable [input] [optional]

### `put_log_events`
**Nome:** Put Log Events  
**Descrição:** This command allows you to load log events into a log stream in Cloudwatch  
**Parâmetros:**
- `log_group_name`: Log group name [input] [required]
- `log_stream_name`: Log stream name [input] [required]
- `log_events`: Log events [textarea] [optional]
- `rocketbot_log`: Rocketbot log file [file_select] [optional]
- `result`: Assign result to a Variable [input] [optional]

### `get_log_events`
**Nome:** Get Log Events  
**Descrição:** This command allows you to get log events from a log stream in Cloudwatch  
**Parâmetros:**
- `log_group_name`: Log group name [input] [required]
- `log_stream_name`: Log stream name [input] [required]
- `result`: Assign result to a Variable [input] [optional]

### `get_log_streams`
**Nome:** Get log streams  
**Descrição:** Retrieves a list of log streams for a group in CloudWatch Logs  
**Parâmetros:**
- `log_group_name`: Log group name [input] [required]
- `log_stream_prefix`: Log Stream Prefix [input] [optional]
- `result`: Assign result to a Variable [input] [optional]

## Aprendizados e Melhorias
> Esta secao e atualizada automaticamente pelo assistente a cada execucao.

### Padroes Observados
_(vazio)_

### Erros Comuns e Solucoes
_(vazio)_

### Melhores Praticas
_(vazio)_

### Historico de Versoes da Skill
_(vazio)_
