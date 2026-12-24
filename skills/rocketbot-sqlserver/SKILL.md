---
name: rocketbot-sqlserver
description: Referência de comandos do módulo Rocketbot SQLServer_. Use quando o bot precisar conectar ao SQL Server,
  executar queries SELECT/INSERT, chamar stored procedures, exportar ou importar dados, baixar arquivos do banco
  ou fechar conexão. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: SQLServer_

**Versão:** 6.10.12 | **Plataformas:** Windows, Docker (alguns: apenas Windows)

Conectar ao SQL Server, executar queries, procedures. Suporta múltiplas sessões simultâneas.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Conexão com SQLServer

**Função:** `connectionBD`

**Descrição:** Conecta ao banco de dados SQLServer.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão (ex: Conn1) |
| Servidor | `server` | input | Sim | Endereço do servidor SQL Server |
| Driver | `driver` | input | Sim | Driver ODBC (ex: {ODBC Driver 17 for SQL Server}) |
| Nome do BD | `database` | input | Sim | Nome do banco de dados |
| Usuário | `user` | input | Não | Usuário do banco — em produção, raramente usado (3 de 1073 chamadas analisadas); a maioria usa autenticação Windows/trusted connection via `driver` |
| Senha | `password` | input | Não | Senha do banco — mesma observação acima |
| Variável resultado | `var` | input | Sim | Variável onde salvar resultado da conexão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"connectionBD\",\"session\":\"Conn1\",\"server\":\"SERVIDOR\\\\SQLEXPRESS\",\"driver\":\"{ODBC Driver 17 for SQL Server}\",\"database\":\"MeuBanco\",\"user\":\"{db_user}\",\"password\":\"{db_pass}\",\"var\":\"conn_result\"}",
  "module": "connectionBD",
  "group": "scripts"
}
```

---

### Consulta SQLServer

**Função:** `QueryBD`

**Descrição:** Executa uma query SELECT no banco de dados SQL Server.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Consulta SQL | `query` | input | Sim | Query SQL a executar |
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Variável resultado | `var` | input | Sim | Variável onde salvar os dados retornados |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"QueryBD\",\"query\":\"SELECT * FROM dbo.Clientes WHERE Ativo = 1\",\"session\":\"Conn1\",\"var\":\"dados_clientes\"}",
  "module": "QueryBD",
  "group": "scripts"
}
```

---

### Inserir SQLServer

**Função:** `InsertDB`

**Descrição:** Insere dados em um banco de dados SQL Server.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Insert Query | `query` | input | Sim | Query INSERT (sem os VALUES) |
| Valores | `values` | input | Sim | Valores a inserir (ex: ('15', 'Rocketbot')) |
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Variável resultado | `var` | input | Não | Variável onde salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"InsertDB\",\"query\":\"INSERT INTO dbo.Log (processo, data, status)\",\"values\":\"('Bot1', GETDATE(), 'OK')\",\"session\":\"Conn1\",\"var\":\"insert_result\"}",
  "module": "InsertDB",
  "group": "scripts"
}
```

---

### Exportar dados

**Função:** `ExportData`

**Descrição:** Exporta dados de uma query SQL Server para um arquivo Excel.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Consulta SQL | `query` | input | Sim | Query SQL |
| Arquivo de saída | `path_file` | file_new | Sim | Caminho do arquivo Excel de saída |
| Arquivo base | `path_file_base` | file_select | Não | Arquivo Excel base (opcional) |
| Nome da planilha | `sheet_name` | input | Não | Nome da aba (ex: Hoja1) |
| Célula inicial | `cell_name` | input | Não | Célula inicial de inserção |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"ExportData\",\"session\":\"Conn1\",\"query\":\"SELECT * FROM dbo.Relatorio\",\"path_file\":\"C:/relatorio.xlsx\",\"path_file_base\":\"\",\"sheet_name\":\"Dados\",\"cell_name\":\"A1\"}",
  "module": "ExportData",
  "group": "scripts"
}
```

---

### Importar dados

**Função:** `importData`

**Descrição:** Importa dados de um arquivo Excel para um banco de dados SQL Server.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Nome da planilha | `hoja` | input | Sim | Nome da aba Excel |
| Schema da tabela | `schema` | input | Sim | Schema da tabela destino (ex: dbo) |
| Tabela | `tabla` | input | Sim | Nome da tabela destino |
| Arquivo | `path_file` | file_select | Sim | Arquivo Excel com os dados |
| Tamanho do batch | `chunk` | input | Não | Tamanho do lote (ex: 2000) |
| Método | `method` | select | Não | `None` (um INSERT por linha) ou `multi` (múltiplas linhas por INSERT) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"importData\",\"session\":\"Conn1\",\"hoja\":\"Sheet1\",\"schema\":\"dbo\",\"tabla\":\"MinhaTabela\",\"path_file\":\"C:/dados.xlsx\",\"chunk\":\"2000\",\"method\":\"multi\"}",
  "module": "importData",
  "group": "scripts"
}
```

---

### Baixar Arquivo

**Função:** `DownloadFileDB`

**Descrição:** Baixa arquivos armazenados no banco de dados SQL Server.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Consulta SQL | `query` | input | Sim | Query para obter o arquivo (SP ou SELECT) |
| Pasta de saída | `path_file` | folder_select | Sim | Pasta onde salvar o arquivo |
| Coluna com nome | `columna_nombre` | input | Sim | Nome da coluna com o nome do arquivo |
| Coluna com conteúdo | `columna_contenido` | input | Sim | Nome da coluna com o conteúdo binário |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"DownloadFileDB\",\"session\":\"Conn1\",\"query\":\"EXEC up_Arquivos_Select @IdTipo = 1, @IdProp = 100\",\"path_file\":\"C:/Downloads\",\"columna_nombre\":\"NomeArquivo\",\"columna_contenido\":\"ConteudoArquivo\"}",
  "module": "DownloadFileDB",
  "group": "scripts"
}
```

---

### Crie um SP com variáveis

**Função:** `createSp`

**Descrição:** Cria um Stored Procedure com variáveis no SQL Server.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Nome do SP | `spName` | input | Sim | Nome do Stored Procedure |
| Variáveis do SP | `spVariables` | input | Sim | Parâmetros do SP (ex: @Nome nvarchar(50)) |
| Query | `spQuery` | textarea | Sim | Query do corpo do SP |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"createSp\",\"session\":\"Conn1\",\"spName\":\"up_BuscarCliente\",\"spVariables\":\"@CPF nvarchar(14)\",\"spQuery\":\"SELECT * FROM dbo.Clientes WHERE CPF = @CPF\"}",
  "module": "createSp",
  "group": "scripts"
}
```

---

### Obter SPs

**Função:** `getSps`

**Descrição:** Obtém os Stored Procedures disponíveis no banco.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Variável resultado | `whereToStoreData` | input | Sim | Variável onde salvar a lista de SPs |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"getSps\",\"session\":\"Conn1\",\"whereToStoreData\":\"lista_sps\"}",
  "module": "getSps",
  "group": "scripts"
}
```

---

### SP para executar

**Função:** `getSelectSps`

**Descrição:** Executa um Stored Procedure selecionado com seus parâmetros.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Schema | `schema` | input | Sim | Schema do SP (ex: dbo) |
| Variável resultado | `whereToStoreData` | input | Sim | Variável onde salvar o resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"getSelectSps\",\"session\":\"Conn1\",\"schema\":\"dbo\",\"whereToStoreData\":\"sp_resultado\"}",
  "module": "getSelectSps",
  "group": "scripts"
}
```

---

### Excluir um SP

**Função:** `deleteSp`

**Descrição:** Exclui o Stored Procedure indicado.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão ativa |
| Nome do SP | `spName` | input | Sim | Nome do SP a excluir |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"deleteSp\",\"session\":\"Conn1\",\"spName\":\"up_BuscarCliente\"}",
  "module": "deleteSp",
  "group": "scripts"
}
```

---

### Desligar conexão

**Função:** `close`

**Descrição:** Fecha a conexão com o SQL Server.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Sessão | `session` | input | Sim | Nome da sessão a fechar |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"SQLServer_\",\"module\":\"close\",\"session\":\"Conn1\"}",
  "module": "close",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 6.10.12
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/SQLServer_
- **Market:** https://market.rocketbot.com/module/SQLServer_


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
