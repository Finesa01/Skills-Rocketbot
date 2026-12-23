---
name: rocketbot-assets-noc
description: Referência de comandos do módulo Rocketbot assets_noc. Use quando o bot precisar recuperar, adicionar
  ou modificar assets (credenciais e configurações seguras) armazenados no Rocketbot NOC/Orchestrator. Inclui todos
  os parâmetros e estrutura JSON de cada comando.
---

# Módulo: assets_noc

**Versão:** 1.1.13 | **Plataformas:** Windows, Mac, Linux, Docker

Módulo para recuperação de assets do Rocketbot NOC. Gerencia credenciais e configurações centralizadas no orquestrador.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"assets_noc\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Login NOC

**Função:** `loginNOC`

**Descrição:** Faz login no NOC usando credenciais como e-mail e senha, chave de API e arquivo noc.ini.

**⚠️ Divergência observada em produção:** uma chamada real analisada não usa `ignore_ssl`, e sim um objeto aninhado `iframe` com `user`, `password`, `apikey` e `path_ini`/`options`, além de `server_url` no nível raiz. A amostra é única — valide a estrutura via `mcp__rocketbot__get_module_schema` antes de assumir os parâmetros abaixo como completos.

**Parâmetros (conforme catálogo do módulo):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL Servidor | `server_url` | input | Sim | URL do servidor NOC |
| Ignorar SSL | `ignore_ssl` | checkbox | Não | Marcar para ignorar verificação SSL |
| Variável resultado | `var_` | input | Sim | Variável onde salvar resultado do login |

**Exemplo JSON (catálogo):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"assets_noc\",\"module\":\"loginNOC\",\"server_url\":\"https://roc.myrb.io/\",\"ignore_ssl\":false,\"var_\":\"noc_session\"}",
  "module": "loginNOC",
  "group": "scripts"
}
```

**Exemplo JSON (real de produção, estrutura alternativa observada):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"assets_noc\",\"module\":\"loginNOC\",\"iframe\":{\"user\":\"\",\"password\":\"\",\"apikey\":\"{api_key}\",\"path_ini\":\"\",\"options\":\"2\"},\"server_url\":\"https://orchestrator.myrb.io/\"}",
  "module": "loginNOC",
  "group": "scripts"
}
```

---

### Obter Asset específico

**Função:** `getData`

**Descrição:** Obtém o ativo específico indicado pelo nome.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do Asset | `name_` | input | Sim | Nome do asset no NOC |
| Token do processo | `process_` | input | Sim | Token do processo |
| Key de Instância | `instance_` | input | Sim | Chave da instância |
| Obter dados extras | `extra_data_` | checkbox | Não | Marcar para obter dados adicionais |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o asset |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"assets_noc\",\"module\":\"getData\",\"name_\":\"DB_PASSWORD\",\"process_\":\"{process_token}\",\"instance_\":\"{instance_key}\",\"extra_data_\":false,\"var_\":\"db_password\"}",
  "module": "getData",
  "group": "scripts"
}
```

---

### Obter todos os Assets

**Função:** `getAllData`

**Descrição:** Obtém todos os Assets disponíveis para o processo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `var_` | input | Sim | Variável onde salvar todos os assets |
| Obter dados extras | `extra_data_` | checkbox | Não | Marcar para obter dados adicionais |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"assets_noc\",\"module\":\"getAllData\",\"var_\":\"todos_assets\",\"extra_data_\":false}",
  "module": "getAllData",
  "group": "scripts"
}
```

---

### Adicionar Asset

**Função:** `addAsset`

**Descrição:** Adiciona um Asset ao Orquestrador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do Asset | `name_` | input | Sim | Nome do novo asset |
| Token do processo | `process_token_` | input | Sim | Token do processo |
| Key de Instância | `instance_key_` | input | Sim | Chave da instância |
| Mails dos usuários | `users_` | input | Não | Lista de e-mails dos usuários com acesso |
| Tipo do Asset | `type_` | select | Sim | `text` (General), `password` ou `encrypted` |
| Valor do Asset | `value_` | input | Sim | Valor do asset |
| Variável resultado | `result_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"assets_noc\",\"module\":\"addAsset\",\"name_\":\"API_KEY_NOVO\",\"process_token_\":\"{process_token}\",\"instance_key_\":\"{instance_key}\",\"users_\":\"[user@email.com]\",\"type_\":\"password\",\"value_\":\"minhasenha123\",\"result_\":\"add_result\"}",
  "module": "addAsset",
  "group": "scripts"
}
```

---

### Modifica o ativo específico

**Função:** `editData`

**Descrição:** Modifica o ativo específico indicado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| ID do Asset | `Asset_id` | input | Sim | ID do asset a modificar |
| Novo nome | `name_` | input | Não | Novo nome do asset |
| Novo token | `process_token_` | input | Não | Novo token do processo |
| Nova key de instância | `instance_key_` | input | Não | Nova chave de instância |
| Novos mails | `users_` | input | Não | Nova lista de e-mails |
| Novo tipo | `type_` | select | Não | `text`, `password` ou `encrypted` |
| Novo valor | `value_` | input | Não | Novo valor do asset |
| Variável resultado | `result_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"assets_noc\",\"module\":\"editData\",\"Asset_id\":\"{asset_id}\",\"name_\":\"\",\"process_token_\":\"\",\"instance_key_\":\"\",\"users_\":\"\",\"type_\":\"password\",\"value_\":\"nova_senha456\",\"result_\":\"edit_result\"}",
  "module": "editData",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.1.13
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/assets_noc
- **Market:** https://market.rocketbot.com/module/assets_noc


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
