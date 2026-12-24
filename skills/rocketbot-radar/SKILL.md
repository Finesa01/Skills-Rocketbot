---
name: rocketbot-radar
description: Connect to Radar Use ao automatizar com o módulo radar no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - radar

> **Versao:** 0.1.0
> **Autor:** Franco Villalba
> **Repositorio:** https://github.com/rocketbot-cl/radar
> **Market:** https://market.rocketbot.com/module/radar

## Descricao
Connect to Radar

## Comandos Disponiveis

### `connect`
**Nome:** Connection to Radar
**Descricao:** Enter the data for the connection
**Parametros:**
- `email`: E-mail: (input, required)
- `apitoken`: ApiToken: (input, required)
- `url`: Url: (input, required)
- `session`: Session: (input, optional)
- `var_`: Assign result to a Variable: (input, optional)

### `getBalance`
**Nome:** Get Balance
**Descricao:** Enter the data to obtain the balance
**Parametros:**
- `session`: Session: (input, optional)
- `var_`: Assign result to a Variable: (input, optional)

### `createTransaction`
**Nome:** create Transaction
**Descricao:** Enter the data to create a new transaction
**Parametros:**
- `rut`: RUT: (input, required)
- `name`: Name: (input, required)
- `email`: E-mail (input, required)
- `sbif`: SBIF Number: (input, required)
- `accountNumber`: Account Number: (input, required)
- `messageToAdressee`: Message to addressee: (input, optional)
- `amount`: Amount to transfer: (input, required)
- `session`: Session: (input, optional)
- `var_`: Assign result to a Variable: (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
