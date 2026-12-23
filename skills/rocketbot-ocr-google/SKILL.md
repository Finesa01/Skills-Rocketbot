---
name: rocketbot-ocr-google
description: Referência de comandos do módulo Rocketbot OCR-Google. Use quando o bot precisar extrair texto de imagens
  usando a API do Google Cloud Vision (OCR). Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: OCR-Google

**Versão:** 1.1 | **Plataformas:** Windows, Mac, Linux, Docker

Módulo para aplicar OCR sobre imagen web ou arquivo. Utiliza a API do Google Cloud Vision para extrair texto de imagens.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OCR-Google\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### OCR Google convertir imagen

**Função:** `GetOCR`

**Descrição:** Extrai texto de uma imagem ou arquivo usando a API Google Cloud Vision.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem | `image_path` | file_select | Sim | Arquivo de imagem ou URL |
| Credenciais | `api_key` | input | Sim | Caminho do arquivo de credenciais Google (JSON) |
| Resultado | `result` | input | Sim | Variável onde salvar o texto extraído |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"OCR-Google\",\"module\":\"GetOCR\",\"image_path\":\"C:/Users/User/imagem.png\",\"api_key\":\"C:/Users/User/credentials.json\",\"result\":\"texto_ocr\"}",
  "module": "GetOCR",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.1
- **Autor:** Danilo Toro
- **Repositório:** https://github.com/rocketbot-cl/OCR-Google
- **Market:** https://market.rocketbot.com/module/OCR-Google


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
