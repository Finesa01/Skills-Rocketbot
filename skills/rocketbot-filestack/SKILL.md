---
name: rocketbot-filestack
description: Filestack integration Use ao automatizar com o módulo filestack_ no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - filestack_

> **Versao:** 0.1
> **Autor:** Marcela Vergara
> **Repositorio:** https://github.com/rocketbot-cl/filestack_
> **Market:** https://market.rocketbot.com/module/filestack_

## Descricao
Filestack integration

## Comandos Disponiveis

### `upload_`
**Nome:** Upload Image
**Descricao:** Upload Image
**Parametros:**
- `key_`: Api Key: (input, required)
- `path_`: Path to file: (file_select, required)
- `id_`: Assign result to a variable: (input, optional)

### `resize`
**Nome:** Resize Image
**Descricao:** Resize Image
**Parametros:**
- `id_`: Image ID: (input, required)
- `width_`: Width: (input, required)
- `height_`: Height: (input, required)
- `check_`: Scale (checkbox, optional)
- `var_`: Assign result to a variable: (input, optional)

### `crop`
**Nome:** Crop Image
**Descricao:** Crop Image
**Parametros:**
- `id_`: Image ID: (input, required)
- `x_`: Position X: (input, required)
- `y_`: Position Y: (input, required)
- `width_`: Width: (input, required)
- `height_`: Height: (input, required)
- `var_`: Assign result to a variable: (input, optional)

### `download_`
**Nome:** Download Image
**Descricao:** Download Image
**Parametros:**
- `id_`: Image ID: (input, required)
- `path_`: Path to save it: (folder_select, required)
- `name_`: File name: (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
