---
name: rocketbot-pdf
description: Referência de comandos do módulo Rocketbot PDF. Use quando o bot precisar manipular arquivos PDF, incluindo
  dividir, mesclar, criptografar, descriptografar, ler texto, contar páginas, preencher formulários, converter para
  JPG, adicionar imagens e rotacionar páginas. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: PDF

**Versão:** 1.5.9 | **Plataformas:** Windows, Mac, Linux, Docker (alguns: apenas Windows)

Módulo para realizar ações com arquivos PDF. Operações completas sobre PDFs incluindo leitura, manipulação e conversão.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Dividir PDF

**Função:** `split_pdf`

**Descrição:** Divide um arquivo PDF em vários arquivos PDF com um determinado número de páginas.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF de entrada | `pdf` | file_select | Sim | Caminho para o PDF |
| Pasta de saída | `folder` | folder_select | Sim | Pasta onde salvar os PDFs resultantes |
| Páginas por divisão | `step` | input | Sim | A cada quantas páginas dividir o PDF |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"split_pdf\",\"pdf\":\"C:/Users/User/documento.pdf\",\"folder\":\"C:/Users/User/Saida\",\"step\":\"1\"}",
  "module": "split_pdf",
  "group": "scripts"
}
```

---

### Dividir o PDF em páginas específicas

**Função:** `SplitPdfMergeSpecificStep`

**Descrição:** Divide um PDF em um passo específico (intervalos de páginas).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF | `pdf` | file_select | Sim | Caminho para o PDF |
| Pasta de saída | `folder` | folder_select | Sim | Pasta onde salvar o resultado |
| Como dividir | `step` | input | Sim | Intervalos de páginas, ex: ['1-3', '4-5'] |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"SplitPdfMergeSpecificStep\",\"pdf\":\"C:/Users/User/documento.pdf\",\"folder\":\"C:/Users/User/Saida\",\"step\":\"['1-3', '4-5']\"}",
  "module": "SplitPdfMergeSpecificStep",
  "group": "scripts"
}
```

---

### Combinar PDFs

**Função:** `merge_pdf`

**Descrição:** Combina vários PDFs de uma pasta em um único PDF.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta com PDFs | `pdfs_folder` | folder_select | Sim | Pasta contendo os PDFs a combinar |
| Arquivo de saída | `output_folder` | file_new | Sim | Caminho do PDF resultante |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"merge_pdf\",\"pdfs_folder\":\"C:/Users/User/PDFs\",\"output_folder\":\"C:/Users/User/combinado.pdf\"}",
  "module": "merge_pdf",
  "group": "scripts"
}
```

---

### Encriptar PDF

**Função:** `encrypt_pdf`

**Descrição:** Adiciona uma senha a um arquivo PDF.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF a encriptar | `path` | file_select | Sim | Caminho do PDF |
| PDF encriptado | `out` | file_select | Sim | Caminho onde salvar o PDF com senha |
| Senha | `pass` | input | Sim | Senha para o PDF |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"encrypt_pdf\",\"path\":\"C:/Users/User/documento.pdf\",\"out\":\"C:/Users/User/documento_enc.pdf\",\"pass\":\"senha123\"}",
  "module": "encrypt_pdf",
  "group": "scripts"
}
```

---

### Desencriptar PDF

**Função:** `decrypt_pdf`

**Descrição:** Descriptografa um arquivo PDF protegido por senha.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF encriptado | `in_path` | file_select | Sim | Caminho do PDF encriptado |
| Senha | `pass_pdf` | input | Sim | Senha do PDF |
| Salvar PDF | `out_path` | file_new | Sim | Caminho onde salvar o PDF descriptografado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"decrypt_pdf\",\"in_path\":\"C:/Users/User/doc_enc.pdf\",\"pass_pdf\":\"senha123\",\"out_path\":\"C:/Users/User/doc_decriptado.pdf\"}",
  "module": "decrypt_pdf",
  "group": "scripts"
}
```

---

### Ler PDF

**Função:** `read_pdf`

**Descrição:** Lê um PDF e extrai o texto. Se encriptado, fornecendo a senha, ele será descriptografado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF | `path` | file_select | Sim | Caminho do PDF |
| Opção de leitura | `option` | select | Sim | `1`, `2` ou `3` (diferentes métodos) |
| Páginas | `pages` | input | Não | Páginas específicas (ex: 1,3,5) |
| Formato dicionário | `list_dict` | checkbox | Não | Retornar em formato lista de dicionário |
| Senha | `pass` | input | Não | Senha se PDF encriptado |
| Variável resultado | `result` | input | Sim | Variável onde salvar o texto |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"read_pdf\",\"path\":\"C:/Users/User/documento.pdf\",\"option\":\"1\",\"pages\":\"\",\"list_dict\":false,\"pass\":\"\",\"result\":\"texto_pdf\"}",
  "module": "read_pdf",
  "group": "scripts"
}
```

---

### Ler caixas de texto e caixas de seleção em PDF

**Função:** `readTextBoxes`

**Descrição:** Lê as caixas de texto e caixas de seleção de um arquivo PDF (campos de formulário).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do PDF | `pdf` | file_select | Sim | Caminho do PDF com formulário |
| Variável resultado | `result` | input | Sim | Variável para armazenar o resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"readTextBoxes\",\"pdf\":\"C:/Users/User/formulario.pdf\",\"result\":\"campos_formulario\"}",
  "module": "readTextBoxes",
  "group": "scripts"
}
```

---

### Contar Páginas

**Função:** `count_pages`

**Descrição:** Conta as páginas de um PDF.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF | `path` | file_select | Sim | Caminho do PDF |
| Variável resultado | `nro_pag` | input | Sim | Variável onde salvar o número de páginas |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"count_pages\",\"path\":\"C:/Users/User/documento.pdf\",\"nro_pag\":\"total_paginas\"}",
  "module": "count_pages",
  "group": "scripts"
}
```

---

### Escrever em input de PDF

**Função:** `writeTextBoxes`

**Descrição:** Escreve em inputs de um PDF (preenche campos de formulário), criando um novo PDF com os dados carregados.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do PDF | `pdf` | file_select | Sim | PDF com formulário |
| Dicionário de inputs | `dictionary` | textarea | Sim | Dicionário com os dados {key1:valor1, key2:valor2} |
| PDF resultante | `new_path` | file_new | Sim | Caminho do PDF preenchido |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"writeTextBoxes\",\"pdf\":\"C:/formulario.pdf\",\"dictionary\":\"{nome: João, cpf: 123.456.789-00}\",\"new_path\":\"C:/formulario_preenchido.pdf\"}",
  "module": "writeTextBoxes",
  "group": "scripts"
}
```

---

### Cortar imagem de PDF

**Função:** `cropImage`

**Descrição:** Cria uma imagem a partir das coordenadas atribuídas de uma página do PDF.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF de entrada | `pdf` | file_select | Sim | Arquivo PDF |
| Imagem JPG | `jpg` | file_new | Sim | Caminho da imagem de saída |
| Página | `page` | input | Sim | Número da página |
| Coordenadas de início | `coordinates` | input | Sim | Coordenadas X,Y iniciais (ex: 0,0) |
| Coordenadas finais | `size` | input | Sim | Coordenadas X,Y finais (ex: 1000,1000) |
| DPI | `dpi` | input | Não | Resolução em DPI (ex: 150) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"cropImage\",\"pdf\":\"C:/documento.pdf\",\"jpg\":\"C:/recorte.jpg\",\"page\":\"1\",\"coordinates\":\"0,0\",\"size\":\"500,300\",\"dpi\":\"150\"}",
  "module": "cropImage",
  "group": "scripts"
}
```

---

### Converter para JPG

**Função:** `toJpg`

**Descrição:** Converte cada folha de um arquivo PDF para o formato JPG.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF de entrada | `pdf` | file_select | Sim | Arquivo PDF |
| Arquivo JPG | `jpg` | file_new | Sim | Caminho e nome do JPG de saída |
| Largura | `width` | input | Não | Largura da imagem |
| DPI | `dpi` | input | Não | Resolução em DPI |
| Somente primeira página | `only_first` | checkbox | Não | Marcar para converter apenas a primeira página |
| Resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"toJpg\",\"pdf\":\"C:/documento.pdf\",\"jpg\":\"C:/imagem.jpg\",\"width\":\"1500\",\"dpi\":\"150\",\"only_first\":true,\"result\":\"jpg_result\"}",
  "module": "toJpg",
  "group": "scripts"
}
```

---

### Rotar PDF

**Função:** `rotate_pdf`

**Descrição:** Rotaciona as páginas que se indiquem de um PDF.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| PDF | `path` | file_select | Sim | Caminho do PDF |
| PDF de saída | `out` | file_new | Sim | Caminho do PDF rotacionado |
| Graus | `degrees` | input | Sim | Graus a girar (ex: 90, 180, 270) |
| Páginas | `pages` | input | Não | Páginas a rotacionar (ex: 2, 3-5) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"PDF\",\"module\":\"rotate_pdf\",\"path\":\"C:/documento.pdf\",\"out\":\"C:/documento_rotacionado.pdf\",\"degrees\":\"90\",\"pages\":\"1,3\"}",
  "module": "rotate_pdf",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.5.9
- **Autor:** Nicolas Garcia
- **Repositório:** https://github.com/rocketbot-cl/PDF
- **Market:** https://market.rocketbot.com/module/PDF


## 🧠 Aprendizados e Melhorias
> Seção atualizada continuamente pelo assistente conforme o módulo é usado em automações reais.

### Padrões Observados
_(vazio — preencher com o uso)_

### Erros Comuns e Soluções
_(vazio — preencher com o uso)_

### Melhores Práticas
_(vazio — preencher com o uso)_

### Histórico de Versões da Skill
_(vazio — preencher com o uso)_
