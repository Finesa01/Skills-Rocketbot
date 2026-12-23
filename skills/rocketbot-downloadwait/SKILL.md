---
name: rocketbot-downloadwait
description: Referência de comandos do módulo Rocketbot DownloadWait. Use quando o bot precisar aguardar a conclusão
  de downloads do navegador, contar arquivos em pasta de downloads, ou obter o nome do arquivo baixado. Inclui todos
  os parâmetros e estrutura JSON de cada comando.
---

# Módulo: DownloadWait

**Versão:** 3.3.2 | **Plataformas:** Windows, Mac, Linux, Docker

Espera até que termine uma descarga do navegador. Permite aguardar downloads e obter informações sobre os arquivos baixados.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"DownloadWait\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Conta arquivos em Descarga

**Função:** `countDir`

**Descrição:** Obtém a quantidade de arquivos na pasta de download.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta de download | `path_` | folder_select | Sim | Caminho da pasta de downloads |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a contagem |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"DownloadWait\",\"module\":\"countDir\",\"path_\":\"C:/Users/User/Downloads\",\"var_\":\"qtd_arquivos\"}",
  "module": "countDir",
  "group": "scripts"
}
```

---

### Espera Descarga

**Função:** `DownloadWait`

**Descrição:** Espera até que se termine a descarga na pasta indicada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Pasta de download | `path_` | folder_select | Sim | Caminho da pasta de downloads |
| Segundos de espera | `time_` | input | Sim | Tempo máximo de espera em segundos |
| Segundos que demorou | `var_` | input | Não | Variável para salvar quanto tempo demorou |
| Resultado | `var2_` | input | Não | Variável com resultado (True/False) |
| Nome do arquivo | `var3_` | input | Não | Variável para salvar o nome do arquivo baixado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"DownloadWait\",\"module\":\"DownloadWait\",\"path_\":\"C:/Users/User/Downloads\",\"time_\":\"60\",\"var_\":\"tempo_download\",\"var2_\":\"download_ok\",\"var3_\":\"nome_arquivo\"}",
  "module": "DownloadWait",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 3.3.2
- **Autor:** Rocketbot
- **Repositório:** https://github.com/rocketbot-cl/DownloadWait
- **Market:** https://market.rocketbot.com/module/DownloadWait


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
