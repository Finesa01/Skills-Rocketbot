---
name: rocketbot-docreader
description: Referência de comandos do módulo Rocketbot DocReader. Use quando o bot precisar ler e extrair texto
  de documentos PDF ou XPS, com opção de leitura por página específica. Inclui todos os parâmetros e estrutura JSON
  de cada comando.
---

# Módulo: DocReader

**Versão:** 2.1.1 | **Plataformas:** Windows

Read and extract data for PDF and XPS files. Permite ler documentos PDF e XPS e extrair o texto para uma variável.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"DocReader\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Leer documento (XPS ou PDF)

**Função:** `read`

**Descrição:** Lê documentos XPS e PDF por página com opções de modo de leitura.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do documento | `path` | file_select | Sim | Caminho do arquivo PDF ou XPS |
| Página | `page` | input | Não | Número da página a ler |
| Opção | `option` | select | Sim | Opção de leitura: `1` ou `2` |
| Variável resultado | `result` | input | Sim | Variável onde salvar o texto extraído |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"DocReader\",\"module\":\"read\",\"path\":\"C:/Users/User/documento.pdf\",\"page\":\"1\",\"option\":\"1\",\"result\":\"texto_extraido\"}",
  "module": "read",
  "group": "scripts"
}
```

---

### Leer PDF

**Função:** `readPDF`

**Descrição:** Lê documentos PDF e extrai todo o texto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do documento | `path` | file_select | Sim | Caminho do arquivo PDF |
| Variável resultado | `result` | input | Sim | Variável onde salvar o texto extraído |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"DocReader\",\"module\":\"readPDF\",\"path\":\"C:/Users/User/documento.pdf\",\"result\":\"texto_pdf\"}",
  "module": "readPDF",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 2.1.1
- **Autor:** Rocketbot
- **Repositório:** https://github.com/rocketbot-cl/DocReader
- **Market:** https://market.rocketbot.com/module/DocReader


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
