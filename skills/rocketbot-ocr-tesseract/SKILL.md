---
name: rocketbot-ocr-tesseract
description: Referência de comandos do módulo Rocketbot OCR_Tesseract. Use quando o bot precisar extrair texto de
  imagens usando o Tesseract OCR local (sem API externa). Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: OCR_Tesseract

**Versão:** 1.1 | **Plataformas:** Windows

Módulo para extraer texto de una imagen usando Tesseract OCR. Funciona localmente sem necessidade de API externa.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OCR_Tesseract\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### OCR Tesseract converter imagem

**Função:** `gettext`

**Descrição:** Converte uma imagem para texto usando Tesseract OCR.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem | `image` | file_select | Sim | Arquivo de imagem (JPG, PNG, etc.) |
| Modo de segmentação (psm) | `psm` | input | Não | Page segmentation mode (padrão: 6) |
| Variável resultado | `result` | input | Sim | Variável onde salvar o texto extraído |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OCR_Tesseract\",\"module\":\"gettext\",\"image\":\"C:/Users/User/captura.png\",\"psm\":\"6\",\"result\":\"texto_tesseract\"}",
  "module": "gettext",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.1
- **Autor:** Danilo Toro
- **Repositório:** https://github.com/rocketbot-cl/OCR_Tesseract
- **Market:** https://market.rocketbot.com/module/OCR_Tesseract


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
