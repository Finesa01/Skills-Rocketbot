---
name: rocketbot-downloaded-file
description: Referência de comandos do módulo Rocketbot downloaded_file. Use quando o bot precisar obter o caminho
  do último arquivo baixado em uma pasta de downloads, com suporte a filtro por extensão. Inclui todos os parâmetros
  e estrutura JSON de cada comando.
---

# Módulo: downloaded_file

**Versão:** 0.1 | **Plataformas:** Windows, Mac, Linux, Docker

Obter rota do último arquivo baixado. Retorna o caminho completo do arquivo mais recentemente baixado em uma pasta.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"downloaded_file\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Obter rota do último arquivo baixado

**Função:** `getPathFile`

**Descrição:** Obtém o caminho do último arquivo baixado em uma pasta.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta de busca | `path` | folder_select | Sim | Pasta onde buscar o último arquivo baixado |
| Extensão | `extension` | input | Não | Extensão do arquivo (ex: .xlsx) ou vazio para qualquer |
| Variável resultado | `result` | input | Sim | Variável onde salvar o caminho do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"downloaded_file\",\"module\":\"getPathFile\",\"path\":\"C:/Users/User/Downloads\",\"extension\":\".pdf\",\"result\":\"ultimo_arquivo\"}",
  "module": "getPathFile",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 0.1
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/downloaded_file
- **Market:** https://market.rocketbot.com/module/downloaded_file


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
