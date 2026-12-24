---
name: rocketbot-adobeillustrator
description: 'Module to automate Adobe Illustrator: open files, manage artboards and layers, change colors, export
  files, execute JS scripts and close the application. Use ao automatizar com o módulo AdobeIllustrator no Rocketbot
  Studio via MCP.'
metadata:
  origem: consolidada
---

# Skill — AdobeIllustrator

> **Versão:** 1.4.0  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/AdobeIllustrator  
> **Market:** https://market.rocketbot.com/module/AdobeIllustrator

## Descrição
Module to automate Adobe Illustrator: open files, manage artboards and layers, change colors, export files, execute JS scripts and close the application.

## Comandos Disponíveis

### `open`
**Nome:** Open Illustrator  
**Descrição:** This command allows you to open the Adobe Illustrator program  
**Parâmetros:**
- `file_path`: Program path [file_select] [required]
- `result`: Assign result to variable [input] [optional]

### `open_ai_file`
**Nome:** Open .ai File  
**Descrição:** This command allows you to open a .ai file in Adobe Illustrator  
**Parâmetros:**
- `file_path`: File path [file_select] [required]
- `color_mode`: Document color mode (RGB/CMYK) [select] [optional]
- `result`: Assign result to variable [input] [optional]

### `open_autocad_file`
**Nome:** Open AutoCAD File  
**Descrição:** This command allows you to open an AutoCAD file in Adobe Illustrator  
**Parâmetros:**
- `file_path`: File path [file_select] [required]
- `scale_option`: Global scale option [select] [optional]
- `unit_value`: Units [input] [optional]
- `unit`: Unit of measure [select] [optional]
- `global_scale_percent`: Global scale (percentage) [input] [optional]
- `center_artwork`: Center Artwork [checkbox] [optional]
- `scale_lineweights`: Scale Lineweights [checkbox] [optional]
- `merge_layers`: Merge Layers [checkbox] [optional]
- `result`: Assign result to variable [input] [optional]

### `color_mode`
**Nome:** Change document color mode  
**Descrição:** This command allows you to change the color mode of the current Adobe Illustrator document  
**Parâmetros:**
- `color_mode`: Color mode (RGB/CMYK) [select] [required]

### `change_layer_color_cmyk`
**Nome:** Change CMYK color of layer  
**Descrição:** This command allows you to change the CMYK color of the selected layer  
**Parâmetros:**
- `cyan`: Cyan Color [input] [required]
- `magenta`: Magenta Color [input] [required]
- `yellow`: Yellow Color [input] [required]
- `black`: Black Color [input] [required]

### `add_artboard`
**Nome:** Add artboard  
**Descrição:** This command allows you to add an artboard to the current Adobe Illustrator document  
**Parâmetros:**
- `artboard_name`: Artboard name [input] [required]
- `artboard_length`: Artboard length [input] [required]
- `artboard_width`: Artboard width [input] [required]
- `artboard_x`: Artboard X position [input] [optional]
- `artboard_y`: Artboard Y position [input] [optional]

### `select_artboard`
**Nome:** Select artboard  
**Descrição:** This command allows you to select an artboard from the current Adobe Illustrator document  
**Parâmetros:**
- `artboard_name`: Artboard name [input] [required]

### `duplicate_artboard`
**Nome:** Duplicate artboard  
**Descrição:** This command allows you to duplicate an artboard from the current Adobe Illustrator document  
**Parâmetros:**
- `artboard_name`: Artboard name [input] [required]
- `new_artboard_name`: Name of the new artboard [input] [required]
- `position_artboard`: Artboard position [select] [optional]
- `copy_content`: Copy content [checkbox] [optional]

### `fit_artboard`
**Nome:** Fit to illustration boundaries  
**Descrição:** This command allows you to fit the content of the artboard to the boundaries of the selected illustration  
**Parâmetros:**
- `artboard_name`: Artboard name [input] [required]

### `delete_layer`
**Nome:** Delete layer  
**Descrição:** This command allows you to delete a layer from the current Adobe Illustrator document  
**Parâmetros:**
- `layer_name`: Layer name [input] [required]

### `select_layer`
**Nome:** Select layer  
**Descrição:** This command allows you to select a layer from the current Adobe Illustrator document  
**Parâmetros:**
- `layer_name`: Layer to select [input] [required]

### `set_layer_visibility`
**Nome:** Assign layer visibility  
**Descrição:** This command allows you to assign the visibility of a layer of the current Adobe Illustrator document  
**Parâmetros:**
- `layer_name`: Layer name [input] [required]
- `visibility`: Visibility (Visible/Hidden) [select] [required]

### `select_art_layer`
**Nome:** Select art layer  
**Descrição:** This command allows you to select the art layer from the current Adobe Illustrator document  
**Parâmetros:**
- `layer_name`: Layer name [input] [required]

### `execute_js`
**Nome:** Execute JS Script  
**Descrição:** This command allows you to execute a JavaScript script in the current Adobe Illustrator document  
**Parâmetros:**
- `file`: JS File [file_select] [required]

### `reflect_tool`
**Nome:** Reflect tool  
**Descrição:** This command allows you to reflect the selected object in the current Adobe Illustrator document  
**Parâmetros:**
- `axis`: Axis (Horizontal/Vertical) [select] [required]

### `export_eps`
**Nome:** Save as EPS  
**Descrição:** This command allows you to save an Adobe Illustrator file in EPS format  
**Parâmetros:**
- `file_path`: Path and name of the file to save [file_new] [required]
- `save_multiple_artboards`: Save multiple artboards [checkbox] [optional]
- `artboard_range`: Artboard range [input] [optional]
- `cmyk_postscript`: Include CMYK PostScript in RGB files [checkbox] [optional]
- `embed_all_fonts`: Embed all fonts [checkbox] [optional]
- `embed_linked_files`: Embed linked files [checkbox] [optional]
- `compatibility`: Compatibility [select] [optional]
- `preview_format`: Preview format [select] [optional]
- `include_document_thumbnails`: Include document thumbnails [checkbox] [optional]
- `compatible_gradient_printing`: Compatible gradient printing [checkbox] [optional]
- `adobe_postscript_level`: Adobe PostScript level [select] [optional]
- `result`: Assign result to variable [input] [optional]

### `save_as`
**Nome:** Save .ai  
**Descrição:** This command allows you to save an Adobe Illustrator file in .ai format  
**Parâmetros:**
- `file_path`: Path and name of the file to save [file_new] [required]
- `result`: Assign result to variable [input] [optional]

### `close`
**Nome:** Close Illustrator  
**Descrição:** This command allows you to close the Adobe Illustrator program  
**Parâmetros:**
- `result`: Assign result to variable [input] [optional]

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.

### Padrões Observados
_(vazio — será preenchido com o uso)_

### Erros Comuns e Soluções
_(vazio — será preenchido com o uso)_

### Melhores Práticas
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
_(vazio — será preenchido com o uso)_
