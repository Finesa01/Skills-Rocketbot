---
name: rocketbot-splitpdfmerge
description: PDF split, merge, encrypt, decrypt and read operations. Use ao automatizar com o módulo SplitPdfMerge
  no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - SplitPdfMerge

> **Versao:** 4.3.1
> **Autor:** Danilo Toro
> **Repositorio:** https://github.com/rocketbot-cl/SplitPdfMerge
> **Market:** https://market.rocketbot.com/module/SplitPdfMerge

## Descricao
PDF split, merge, encrypt, decrypt and read operations.

## Comandos Disponiveis

### `split_pdf`
**Nome:** Split Pdf
**Descricao:** Split PDF
**Parametros:**
- `pdf`: Path to PDF (file_select, required)
- `folder`: Folder to save split PDFs (folder_select, required)
- `step`: Every few pages divide (input, required)

### `merge_pdf`
**Nome:** Merge Pdf
**Descricao:** Merge PDFs
**Parametros:**
- `pdfs_folder`: Folder path with pdfs (folder_select, required)
- `output_folder`: Output file path (file_new, required)

### `encrypt_pdf`
**Nome:** Encrypt Pdf
**Descricao:** Add password to a PDF
**Parametros:**
- `path`: PDF to encrypt (file_select, required)
- `out`: Output file path (file_select, required)
- `pass`: Password (input, required)

### `read_pdf`
**Nome:** Read Encrypted Pdf
**Descricao:** Read a pdf with password
**Parametros:**
- `path`: Encrypted PDF (file_select, required)
- `pass`: Password (input, required)
- `result`: Result variable (input, optional)

### `decrypt_pdf`
**Nome:** Decrypt Pdf
**Descricao:** Decrypt PDF with a password
**Parametros:**
- `in_path`: Encrypted PDF (file_select, required)
- `pass_pdf`: Password (input, required)
- `out_path`: Save decrypt PDF (file_new, required)

### `SplitPdfMergeSpecificStep`
**Nome:** Split Pdf in specific steps
**Descricao:** Splits the pdf in a certain pace
**Parametros:**
- `pdf`: Path to PDF (file_select, required)
- `folder`: Folder to save split PDFs (folder_select, required)
- `step`: How to divide the PDF (input, required)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
