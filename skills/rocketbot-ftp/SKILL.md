---
name: rocketbot-ftp
description: Referência de comandos do módulo Rocketbot ftp_. Use quando o bot precisar conectar e gerenciar um
  servidor FTP, incluindo listar, criar, navegar diretórios, fazer upload/download de arquivos e pastas, deletar
  arquivos e fechar conexão. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: ftp_

**Versão:** 1.6.2 | **Plataformas:** Windows, Mac, Linux, Docker

Conectar e gerenciar servidor FTP. Suporta FTP e FTP com TLS.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Conectar com FTP

**Função:** `conn_ftp`

**Descrição:** Conecta ao servidor FTP para gerenciá-lo com Rocketbot.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Servidor | `server_` | input | Sim | Endereço do servidor FTP |
| Porta | `port` | input | Não | Porta do servidor (ex: 21) |
| Usuário | `user_` | input | Sim | Usuário FTP |
| Senha | `pass_` | input | Sim | Senha FTP |
| TLS | `tls` | checkbox | Não | Marcar para usar FTP com TLS |
| Codificação | `encoding_` | input | Não | Codificação (ex: utf-8) |
| Variável resultado | `var_` | input | Sim | Variável onde salvar resultado da conexão |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"conn_ftp\",\"server_\":\"ftp.exemplo.com\",\"port\":\"21\",\"user_\":\"{ftp_user}\",\"pass_\":\"{ftp_pass}\",\"tls\":false,\"encoding_\":\"utf-8\",\"var_\":\"ftp_conn\"}",
  "module": "conn_ftp",
  "group": "scripts"
}
```

---

### Listar diretório

**Função:** `list_`

**Descrição:** Lista o diretório atual do FTP em uma variável do Rocketbot.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `var_` | input | Sim | Variável onde salvar a lista de arquivos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"list_\",\"var_\":\"lista_ftp\"}",
  "module": "list_",
  "group": "scripts"
}
```

---

### Criar diretório

**Função:** `mkdir_`

**Descrição:** Cria um diretório no caminho atual do FTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do diretório | `dir_` | input | Sim | Nome do diretório a criar |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"mkdir_\",\"dir_\":\"nova_pasta\",\"var_\":\"mkdir_result\"}",
  "module": "mkdir_",
  "group": "scripts"
}
```

---

### Ir para o diretório

**Função:** `go_dir`

**Descrição:** Navega para o diretório especificado no FTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do diretório | `dir_` | input | Sim | Nome ou caminho do diretório |
| Salvar diretório atual | `var_` | input | Não | Variável para salvar o diretório atual |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"go_dir\",\"dir_\":\"/uploads/2024\",\"var_\":\"dir_atual\"}",
  "module": "go_dir",
  "group": "scripts"
}
```

---

### Carregar arquivo

**Função:** `upload_`

**Descrição:** Faz upload de um arquivo para o diretório atual do FTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Arquivo a subir | `file_` | file_select | Sim | Arquivo a fazer upload |
| Timeout | `timeout` | input | Não | Tempo limite em segundos |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"upload_\",\"file_\":\"C:/Users/User/relatorio.pdf\",\"timeout\":\"30\",\"var_\":\"upload_result\"}",
  "module": "upload_",
  "group": "scripts"
}
```

---

### Baixar arquivo

**Função:** `download_`

**Descrição:** Baixa um arquivo do diretório atual do FTP.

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
  "command": "{\"module_name\":\"ftp_\",\"module\":\"download_\",\"file_\":\"arquivo.xlsx\",\"path_\":\"C:/Users/User/Downloads\",\"var_\":\"download_result\"}",
  "module": "download_",
  "group": "scripts"
}
```

---

### Baixar diretório

**Função:** `download_dir`

**Descrição:** Baixa o diretório atual completo do FTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta de destino | `path_` | folder_select | Sim | Pasta local onde salvar |
| Incluir subdiretórios | `recursive_` | checkbox | Não | Marcar para incluir subdiretórios |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"download_dir\",\"path_\":\"C:/Users/User/Downloads\",\"recursive_\":true,\"var_\":\"download_dir_result\"}",
  "module": "download_dir",
  "group": "scripts"
}
```

---

### Apagar arquivo

**Função:** `delete_file`

**Descrição:** Apaga um arquivo no diretório atual do FTP.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nome do arquivo | `file_` | input | Sim | Nome do arquivo a apagar |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"delete_file\",\"file_\":\"arquivo_antigo.txt\",\"var_\":\"delete_result\"}",
  "module": "delete_file",
  "group": "scripts"
}
```

---

### Fechar Conexão

**Função:** `close_conn`

**Descrição:** Fecha a conexão FTP.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"ftp_\",\"module\":\"close_conn\"}",
  "module": "close_conn",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.6.2
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/ftp_
- **Market:** https://market.rocketbot.com/module/ftp_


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
