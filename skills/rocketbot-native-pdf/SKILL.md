---
name: rocketbot-native-pdf
description: Referência dos comandos nativos do grupo pdf no Rocketbot Studio. Use quando o bot precisar extrair
  texto de arquivos PDF digitais (não escaneados), converter imagem para PDF, ou adicionar imagem/marca d'água a
  um PDF existente. Para PDFs escaneados (imagem), use OCR externo. Para PDFs com formulários complexos, considere
  módulos adicionais.
---

# Comandos Nativos: PDF

Grupo: `pdf` | Total: 3 comandos

Extração de texto e manipulação básica de arquivos PDF.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "pdf",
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

### Extrair Texto de PDF

**Father:** `pdftext`
**Descrição:** Extrai o texto de um PDF digital (não imagem/escaneado) e armazena em variável. Pode extrair uma página específica ou todas.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo PDF | `command` | string | Sim | Caminho do arquivo PDF |
| Página | `command_1` | string | Não | Número da página (vazio = todas as páginas) |
| Variável resultado | `getvar` | string | Não | Variável para o texto extraído |

**Exemplo JSON (todas as páginas):**
```json
{
  "father": "pdftext",
  "command": "C:/bot/documentos/nota_fiscal.pdf",
  "command_1": "",
  "getvar": "{texto_pdf}",
  "group": "pdf",
  "id": "l1m2n3o4-0001",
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

**Exemplo JSON (página específica):**
```json
{
  "father": "pdftext",
  "command": "C:/bot/documentos/contrato.pdf",
  "command_1": "1",
  "getvar": "{texto_pagina1}",
  "group": "pdf",
  "id": "l1m2n3o4-0002",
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

### Converter Imagem para PDF

**Father:** `pdfimage`
**Descrição:** Converte uma imagem (PNG, JPG) em um arquivo PDF.

> **Nota:** Este comando está marcado como `visible: false` no catálogo — pode estar depreciado ou oculto na interface.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem origem | `command` | string | Sim | Caminho da imagem PNG/JPG |
| PDF destino | `command_1` | string | Sim | Caminho do PDF a gerar |
| Variável resultado | `getvar` | string | Não | Resultado da operação |

**Exemplo JSON:**
```json
{
  "father": "pdfimage",
  "command": "C:/bot/imagens/assinatura.png",
  "command_1": "C:/bot/documentos/assinatura.pdf",
  "getvar": "{pdf_criado}",
  "group": "pdf",
  "id": "l1m2n3o4-0003",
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

### Adicionar Imagem ao PDF

**Father:** `pdfaddimage`
**Descrição:** Adiciona uma imagem a um arquivo PDF existente (marca d'água, código QR, carimbo, etc.).

> **Nota:** Este comando está marcado como `visible: false` no catálogo — pode estar depreciado ou oculto na interface.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem a adicionar | `command` | string | Sim | Caminho da imagem PNG/JPG |
| PDF destino | `command_1` | string | Sim | Caminho do PDF onde adicionar a imagem |
| Variável resultado | `getvar` | string | Não | Resultado da operação |

**Exemplo JSON:**
```json
{
  "father": "pdfaddimage",
  "command": "C:/bot/assets/carimbo_aprovado.png",
  "command_1": "C:/bot/documentos/nota_fiscal.pdf",
  "getvar": "{carimbo_ok}",
  "group": "pdf",
  "id": "l1m2n3o4-0004",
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

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponiveis

### `split_pdf`
**Nome:** Split PDF
**Descricao:** This command allows you to split a PDF file into several PDF files with a certain number of pages.
**Parametros:**
- `pdf`: Path to PDF (file_select, required)
- `folder`: Path of the folder where to save the resulting pdfs (folder_select, required)
- `step`: Every few pages divide the PDF (input, required)

### `SplitPdfMergeSpecificStep`
**Nome:** Split PDF in specific steps
**Descricao:** Splits the PDF in a certain pace
**Parametros:**
- `pdf`: Path to PDF (file_select, required)
- `folder`: Path of the folder where to save the PDF (folder_select, required)
- `step`: How to divide the PDF (input, required)

### `merge_pdf`
**Nome:** Merge PDFs
**Descricao:** This command allows you to merge multiple PDFs from a folder into a single PDF.
**Parametros:**
- `pdfs_folder`: Folder path with pdfs (folder_select, required)
- `output_folder`: Path to use for save the resulting PDF (file_new, required)

### `encrypt_pdf`
**Nome:** Encrypt PDF
**Descricao:** This command allows you to add a password to a PDF file.
**Parametros:**
- `path`: PDF to encrypt (file_select, required)
- `out`: Path and name of the file where to save the encrypted PDF (file_select, required)
- `pass`: Password (input, required)

### `decrypt_pdf`
**Nome:** Decrypt PDF
**Descricao:** This command allows you to decrypt a PDF file.
**Parametros:**
- `in_path`: Encrypted PDF (file_select, required)
- `pass_pdf`: Password (input, required)
- `out_path`: Save decrypted PDF (file_new, required)

### `read_pdf`
**Nome:** Read PDF
**Descricao:** This command allows you to read a PDF. If the PDF is encrypted, providing the password decrypts it.
**Parametros:**
- `path`: PDF to read (file_select, required)
- `option`: Reading option (select, optional)
- `pages`: Page/s (input, optional)
- `list_dict`: Return in dictionary list format (checkbox, optional)
- `pass`: Password (input, optional)
- `result`: Assign result to variable (input, required)

### `readTextBoxes`
**Nome:** Read PDF text boxes and checkboxes
**Descricao:** This command reads the text boxes and checkboxes of a PDF file.
**Parametros:**
- `pdf`: Path to PDF file (file_select, required)
- `result`: Variable to store the result (input, required)

### `count_pages`
**Nome:** Count Pages
**Descricao:** This command allows you to count the pages of a PDF.
**Parametros:**
- `path`: PDF to read (file_select, required)
- `nro_pag`: Assign result to variable (input, required)

### `writeTextBoxes`
**Nome:** Write on PDF input
**Descricao:** This command allows you to write on a PDF input, creating a new PDF with the data loaded.
**Parametros:**
- `pdf`: Path to PDF file (file_select, required)
- `dictionary`: Inputs dictionary (textarea, required)
- `new_path`: Name of the PDF with the loaded data (file_new, required)

### `cropImage`
**Nome:** Crop image from PDF
**Descricao:** Create an image from the assigned coordinates.
**Parametros:**
- `pdf`: Input PDF (file_select, required)
- `jpg`: JPG image (file_new, required)
- `page`: Page (input, required)
- `coordinates`: Start Coordinates (input, required)
- `size`: End Coordinates (input, required)
- `dpi`: DPI (input, optional)

### `toJpg`
**Nome:** Convert to JPG
**Descricao:** Convert each sheet of a PDF file to JPG format
**Parametros:**
- `pdf`: Input PDF (file_select, required)
- `jpg`: Path and name of the JPG file to save (file_new, required)
- `width`: Image width (input, optional)
- `dpi`: DPI (input, optional)
- `only_first`: Convert only first page (checkbox, optional)
- `result`: Result variable (input, optional)

### `addImage`
**Nome:** Add image to PDF
**Descricao:** Adds an image to a PDF on the page and coordinates entered.
**Parametros:**
- `pdf`: Input PDF (file_select, required)
- `jpg`: JPG file (file_select, required)
- `page`: Page (input, required)
- `coordinates`: Coordinates (input, required)
- `pdf_new`: Output PDF (file_new, required)
- `result`: Result variable (input, optional)

### `to_html`
**Nome:** Get HTML
**Descricao:** This command allows you to read a PDF and save it as HTML.
**Parametros:**
- `path`: PDF to read (file_select, required)
- `html_path`: HTML to save (file_new, required)
- `result`: Assign result to variable (input, optional)

### `rotate_pdf`
**Nome:** Rotate PDF
**Descricao:** Rotate specified pages of a PDF
**Parametros:**
- `path`: PDF to read (file_select, required)
- `out`: PDF to save (file_new, required)
- `degrees`: Degrees to rotate (input, required)
- `pages`: Pages (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
