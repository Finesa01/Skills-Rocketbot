---
name: rocketbot-authenticator
description: TOTP two-factor authentication codes - get code from secret key or QR image. Use ao automatizar com
  o módulo authenticator no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - authenticator

> **Versao:** 1.1.2
> **Autor:** Juan Siro
> **Repositorio:** https://github.com/rocketbot-cl/authenticator
> **Market:** https://market.rocketbot.com/module/authenticator

## Descricao
TOTP two-factor authentication codes - get code from secret key or QR image.

## Comandos Disponiveis

### `get_code`
**Nome:** Get code
**Descricao:** Get the authentication code.
**Parametros:**
- `secret`: Secret (input, required)
- `digits`: Number of digits (input, optional)
- `interval`: Interval (input, optional)
- `issuer`: Issuer (input, optional)
- `name`: Name (input, optional)
- `result`: Assign result to variable (input, optional)

### `get_code_QR`
**Nome:** Get code from QR
**Descricao:** Read a QR code from a PNG file and get the authentication code.
**Parametros:**
- `path`: QR image path (file_select, required)
- `result`: Assign result to variable (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
