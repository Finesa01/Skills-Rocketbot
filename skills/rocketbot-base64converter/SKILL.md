---
name: rocketbot-base64converter
description: Referência de comandos do módulo Rocketbot Base64Converter. Use quando o bot precisar codificar arquivos
  para base64 ou decodificar strings base64 para arquivo. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: Base64Converter

**Versão:** 1.2.2 | **Plataformas:** Windows, Mac, Linux

Encode and decode any file to base64. Permite converter arquivos para formato base64 e decodificar base64 de volta para arquivos.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Base64Converter\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Codificar arquivo

**Função:** `encode`

**Descrição:** Codifica um arquivo para base64.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path_file` | file_select | Sim | Caminho completo do arquivo a codificar |
| Variável resultado | `result` | input | Sim | Variável onde salvar o resultado em base64 |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Base64Converter\",\"module\":\"encode\",\"path_file\":\"C:/Users/User/Desktop/arquivo.pdf\",\"result\":\"base64_string\"}",
  "module": "encode",
  "group": "scripts"
}
```

---

### Decodificar base64

**Função:** `decode`

**Descrição:** Decodifica um arquivo em base64.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto base64 | `base64_text` | input | Sim | Texto ou variável em base64 |
| Tipo de decodificação | `type_decode` | select | Sim | `utf-8`, `ascii` ou `latin-1` |
| Caminho de destino | `path_file` | file_new | Sim | Caminho onde salvar o arquivo decodificado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Base64Converter\",\"module\":\"decode\",\"base64_text\":\"{base64_var}\",\"type_decode\":\"utf-8\",\"path_file\":\"C:/Users/User/Desktop/arquivo_decodificado.pdf\"}",
  "module": "decode",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.2.2
- **Autor:** Rocketbot
- **Repositório:** https://github.com/rocketbot-cl/Base64Converter
- **Market:** https://market.rocketbot.com/module/Base64Converter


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
