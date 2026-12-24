---
name: rocketbot-telnet
description: Telnet protocol module - configure connection, read data and write commands. Use ao automatizar com
  o módulo Telnet no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Telnet

> **Versao:** 1.0.3
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/Telnet
> **Market:** https://market.rocketbot.com/module/Telnet

## Descricao
Telnet protocol module - configure connection, read data and write commands.

## Comandos Disponiveis

### `config`
**Nome:** Configuration
**Descricao:** Setup telnet
**Parametros:**
- `host`: Server (input, required)
- `port`: Port (input, required)
- `var_`: Assign result to variable (input, optional)
- `user`: User (input, optional)
- `password`: Password (input, optional)

### `read`
**Nome:** Read data
**Descricao:** Read all data until connection closed
**Parametros:**
- `result`: Store result in variable (input, optional)

### `write`
**Nome:** Write
**Descricao:** Write data to the socket
**Parametros:**
- `msg`: Data to write (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
