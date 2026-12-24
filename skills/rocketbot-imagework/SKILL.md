---
name: rocketbot-imagework
description: Image management Use ao automatizar com o módulo ImageWork no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - ImageWork

> **Versao:** 3.2.3
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/ImageWork
> **Market:** https://market.rocketbot.com/module/ImageWork

## Descricao
Image management

## Comandos Disponiveis

### `merge`
**Nome:** Merge images
**Descricao:** This command allows you to merge two images into one, the second image is superimposed on the first at the indicated coordinates. The path of the resulting file will be the same as the first image
**Parametros:**
- `jpg-1`: JPG path to merge (file_select, required)
- `jpg-2`: Second JPG path to merge (file_select, required)
- `coordinates`: coordinates (input, required)
- `result`: Result (input, required)

### `toPDF`
**Nome:** Convert to PDF
**Descricao:** Convert image files from a folder to PDF
**Parametros:**
- `jpg-folder`: Path of the folder with image files (folder_select, required)
- `pdf_path`: Name and path of PDF (file_new, required)
- `result`: Result (input, required)

### `searchImage`
**Nome:** Search image in image
**Descricao:** This command searches if image 1 contains image 2 inside and returns True or False depending on the result
**Parametros:**
- `img_base`: Image 1 (file_select, required)
- `img_searched`: Image 2 (file_select, required)
- `min_val`: Minimum similarity (input, optional)
- `result`: Result (input, required)

### `readText`
**Nome:** Extract text
**Descricao:** Extract text from a specific area of an image
**Parametros:**
- `file`: JPG path or PDF path (file_select, required)
- `coordinates`: coordinates (input, required)
- `size`: size (input, required)
- `page`: Page (input, optional)
- `result`: Result (input, required)

### `cropImage`
**Nome:** Crop image
**Descricao:** Crop an image from coordinates
**Parametros:**
- `image`: Image (file_select, required)
- `path`: Path and file name JPG (file_new, required)
- `coordinates`: Coordinates (input, required)
- `size`: Size (input, required)

### `combineImages`
**Nome:** Combine images
**Descricao:** Combines two images into one while maintaining the size of each image. It can be combined horizontally or vertically
**Parametros:**
- `image1`: Image 1 (file_select, required)
- `image2`: Image 2 (file_select, required)
- `orientation`: Orientation (select, required)
- `combined_image`: Combined image (file_new, required)

### `compareFolder`
**Nome:** Compare similarities between images
**Descricao:** Compares an image with a folder of images and returns the percentage of similarity between them.
**Parametros:**
- `image1`: Image to compare (file_select, required)
- `images_folder`: Images folder (folder_select, required)
- `output_folder`: Results folder (folder_select, required)
- `resize`: Resize size in px (input, optional)
- `result`: Result (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
