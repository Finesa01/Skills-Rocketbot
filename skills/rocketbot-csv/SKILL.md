---
name: rocketbot-csv
description: Referência de comandos do módulo Rocketbot CSV. Use quando o bot precisar ler arquivos CSV carregando
  o conteúdo em variáveis, ou exportar dados de arrays para arquivos CSV. Inclui todos os parâmetros e estrutura
  JSON de cada comando.
---

# Módulo: CSV

**Versão:** 1.1.6 | **Plataformas:** Windows (leitura: todas)

Module for managing CSV files. Permite ler e exportar arquivos CSV com controle de delimitador e codificação.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"CSV\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Leer CSV

**Função:** `read`

**Descrição:** Lê um arquivo CSV e guarda o conteúdo em uma variável.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path` | file_select | Sim | Caminho completo do arquivo CSV |
| Separador | `delimiter` | input | Sim | Delimitador usado no CSV (ex: `,`, `;`) |
| Codificação | `encoding` | select | Sim | `utf-8` ou `latin1` |
| Variável resultado | `result` | input | Sim | Variável onde salvar o conteúdo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"CSV\",\"module\":\"read\",\"path\":\"C:/Users/User/dados.csv\",\"delimiter\":\",\",\"encoding\":\"utf-8\",\"result\":\"dados_csv\"}",
  "module": "read",
  "group": "scripts"
}
```

---

### Exportar a CSV

**Função:** `export`

**Descrição:** Exporta dados para um arquivo CSV.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Dado a exportar | `data` | input | Sim | Array de dados a exportar, ex: [[data, data], [data, data]] |
| Delimitador | `delimiter` | input | Sim | Delimitador do CSV (ex: `,`) |
| Codificação | `encoding` | select | Sim | `""` (UTF-8), `utf-16` ou `latin1` |
| Caminho do arquivo | `path` | file_new | Sim | Caminho onde salvar o arquivo CSV |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"CSV\",\"module\":\"export\",\"data\":\"{meu_array}\",\"delimiter\":\",\",\"encoding\":\"\",\"path\":\"C:/Users/User/exportado.csv\"}",
  "module": "export",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.1.6
- **Autor:** Rocketbot
- **Repositório:** https://github.com/rocketbot-cl/CSV
- **Market:** https://market.rocketbot.com/module/CSV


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
