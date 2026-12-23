---
name: rocketbot-sftp
description: Referência de comandos do módulo Rocketbot sftp_. Use quando o bot precisar conectar e gerenciar um
  servidor SFTP (SSH File Transfer Protocol), incluindo navegar diretórios, fazer upload/download de arquivos e
  pastas, renomear, deletar arquivos/pastas, listar arquivos e fechar conexão. Suporta autenticação por senha e
  por chave .pem. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: sftp_

**Versão:** 1.8.1 | **Plataformas:** Windows, Mac, Linux, Docker

Conectar e gerenciar SFTP. Suporta autenticação por senha e por certificado .pem.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Conectar com SFTP

**Função:** `conn_sftp`

**Descrição:** Conecta ao servidor SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Servidor | `server_` | input | Sim | Endereço do servidor SFTP |
| Porta | `port_` | input | Não | Porta (padrão: 22) |
| Usuário | `user_` | input | Sim | Usuário SFTP |
| Senha | `pass_` | input | Não | Senha (ou usar .pem) |
| Arquivo .pem | `pem` | file_select | Não | Caminho do certificado .pem |
| Sistema operacional do servidor | `serverOs` | select | Não | `UnixType` para Linux/MacOS |
| Variável resultado | `var_` | input | Sim | Variável onde salvar resultado da conexão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"conn_sftp\",\"server_\":\"sftp.exemplo.com\",\"port_\":\"22\",\"user_\":\"{sftp_user}\",\"pass_\":\"{sftp_pass}\",\"pem\":\"\",\"serverOs\":\"\",\"var_\":\"sftp_conn\"}",
  "module": "conn_sftp",
  "group": "scripts"
}
```

---

### Ir para o diretório

**Função:** `go_dir`

**Descrição:** Navega para o diretório indicado pelo nome ou caminho absoluto no SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do diretório | `dir_` | input | Sim | Nome ou caminho absoluto do diretório |
| Salvar diretório atual | `var_` | input | Não | Variável para salvar o diretório atual |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"go_dir\",\"dir_\":\"/home/uploads\",\"var_\":\"dir_atual\"}",
  "module": "go_dir",
  "group": "scripts"
}
```

---

### Carregar arquivo

**Função:** `upload_`

**Descrição:** Carrega um arquivo para o diretório indicado no SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo a subir | `file_` | file_select | Sim | Arquivo a fazer upload |
| Diretório de destino | `dir_` | input | Não | Diretório SFTP de destino (ex: /home/ftp/uploads) |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"upload_\",\"file_\":\"C:/Users/User/relatorio.xlsx\",\"dir_\":\"/home/uploads\",\"var_\":\"upload_result\"}",
  "module": "upload_",
  "group": "scripts"
}
```

---

### Carregar pasta

**Função:** `upload_folder`

**Descrição:** Carrega uma pasta completa para o diretório atual do SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta a subir | `folder_` | folder_select | Sim | Pasta a fazer upload |
| Diretório de destino | `dir_` | input | Não | Diretório SFTP de destino |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"upload_folder\",\"folder_\":\"C:/Users/User/pasta_dados\",\"dir_\":\"/home/uploads\",\"var_\":\"upload_folder_result\"}",
  "module": "upload_folder",
  "group": "scripts"
}
```

---

### Renomear arquivo

**Função:** `rename_file`

**Descrição:** Renomeia um arquivo que está no diretório atual do SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo a renomear | `file_` | input | Sim | Nome atual do arquivo |
| Novo nome | `new_name` | input | Sim | Novo nome do arquivo |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"rename_file\",\"file_\":\"arquivo_old.txt\",\"new_name\":\"arquivo_new.txt\",\"var_\":\"rename_result\"}",
  "module": "rename_file",
  "group": "scripts"
}
```

---

### Baixar arquivo

**Função:** `download_`

**Descrição:** Baixa um arquivo do diretório atual do SFTP ou de um caminho absoluto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do arquivo | `file_` | input | Sim | Nome do arquivo a baixar |
| Pasta de destino | `path_` | folder_select | Sim | Pasta local onde salvar |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"download_\",\"file_\":\"relatorio.pdf\",\"path_\":\"C:/Users/User/Downloads\",\"var_\":\"download_result\"}",
  "module": "download_",
  "group": "scripts"
}
```

---

### Excluir arquivo

**Função:** `delete_file`

**Descrição:** Exclui um arquivo do diretório atual ou do caminho absoluto no SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do arquivo | `file_` | input | Sim | Nome do arquivo a excluir |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"delete_file\",\"file_\":\"arquivo_antigo.txt\",\"var_\":\"delete_result\"}",
  "module": "delete_file",
  "group": "scripts"
}
```

---

### Listar arquivos em diretório

**Função:** `list_files`

**Descrição:** Lista os arquivos contidos em uma pasta do SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do diretório | `dir_` | input | Sim | Caminho do diretório a listar |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a lista de arquivos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"list_files\",\"dir_\":\"/home/uploads\",\"var_\":\"lista_sftp\"}",
  "module": "list_files",
  "group": "scripts"
}
```

---

### Criar pasta

**Função:** `create_folder`

**Descrição:** Cria uma pasta no diretório atual ou na rota indicada do SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta | `folder_` | input | Sim | Nome da pasta a criar |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"create_folder\",\"folder_\":\"nova_pasta\",\"var_\":\"create_result\"}",
  "module": "create_folder",
  "group": "scripts"
}
```

---

### Eliminar pasta

**Função:** `delete_folder`

**Descrição:** Exclui uma pasta do diretório atual ou do caminho absoluto no SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta | `folder_` | input | Sim | Nome da pasta a excluir |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"delete_folder\",\"folder_\":\"pasta_antiga\",\"var_\":\"delete_folder_result\"}",
  "module": "delete_folder",
  "group": "scripts"
}
```

---

### Fechar conexão

**Função:** `close_`

**Descrição:** Fecha a conexão com o servidor SFTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `var_` | input | Não | Variável para salvar resultado da desconexão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"sftp_\",\"module\":\"close_\",\"var_\":\"close_result\"}",
  "module": "close_",
  "group": "scripts"
}
```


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
