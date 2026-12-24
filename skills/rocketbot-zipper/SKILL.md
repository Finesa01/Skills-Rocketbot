---
name: rocketbot-zipper
description: Compress and decompress zip files Use ao automatizar com o módulo zipper no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - zipper

> **Versao:** 2.1
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/zipper
> **Market:** https://market.rocketbot.com/module/zipper

## Descricao
Compress and decompress zip files

## Comandos Disponiveis

### `encryptZip`
**Nome:** Encrypt Zip
**Descricao:** Create an encrypted zip
**Parametros:**
- `file`: File: (file_select, required)
- `method`: Compression type: (select, required)
- `bits`: Bits: (select, optional)
- `pass`: Password: (input, required)
- `zip`: Path where save zip: (file_new, required)
- `var_`: Assign result to a Variable: (input, optional)

### `desencryptZip`
**Nome:** Decrypt Zip
**Descricao:** Get files of encrypted zip
**Parametros:**
- `zip`: File: (file_select, required)
- `pass`: Password: (input, required)
- `file`: Path where extract zip: (folder_select, required)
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
