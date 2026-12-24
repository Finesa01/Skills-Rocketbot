---
name: rocketbot-whatsappbusiness
description: Referência de comandos do módulo Rocketbot WhatsappBusiness. Use quando o bot precisar enviar mensagens
  de texto ou templates via API oficial do WhatsApp Business. Inclui todos os parâmetros e estrutura JSON de cada
  comando.
---

# Módulo: WhatsappBusiness

**Versão:** 1.2.3 | **Plataformas:** Windows, Mac, Linux, Docker

Conectar à API do WhatsApp Business e enviar mensagens. Utiliza a API oficial Meta/WhatsApp Business Cloud.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WhatsappBusiness\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Configurar o servidor

**Função:** `conf_whatsapp`

**Descrição:** Configura a API do WhatsApp para poder executar comandos.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| API KEY | `api_key` | input | Sim | Token de acesso da API WhatsApp Business |
| Identificador de número | `phone_id` | input | Sim | ID do número de telefone WhatsApp Business |
| Variável resultado | `result` | input | Sim | Variável onde salvar o resultado da configuração |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WhatsappBusiness\",\"module\":\"conf_whatsapp\",\"api_key\":\"{whatsapp_token}\",\"phone_id\":\"{phone_number_id}\",\"result\":\"whatsapp_conn\"}",
  "module": "conf_whatsapp",
  "group": "scripts"
}
```

---

### Enviar mensagem de texto ou template

**Função:** `send_message`

**Descrição:** Envia uma mensagem de texto ou de um template para um número de WhatsApp.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Número de WhatsApp | `phone_number` | input | Sim | Número destino com código do país (ex: 5511999999999) |
| Template e idioma | `template` | input | Não | Nome do template e código de idioma (ex: hello_world, pt_BR) |
| Parâmetros do template | `template_params` | input | Não | Parâmetros do template como lista (ex: ['param1', 'param2']) |
| Mensagem | `message` | textarea | Não | Mensagem de texto livre (não usar junto com template) |
| Variável resultado | `result` | input | Não | Variável onde salvar resultado |

**Exemplo JSON (mensagem de texto):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WhatsappBusiness\",\"module\":\"send_message\",\"phone_number\":\"5511999999999\",\"template\":\"\",\"template_params\":\"\",\"message\":\"Olá! Seu processo foi concluído com sucesso.\",\"result\":\"send_result\"}",
  "module": "send_message",
  "group": "scripts"
}
```

**Exemplo JSON (template):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"WhatsappBusiness\",\"module\":\"send_message\",\"phone_number\":\"5511999999999\",\"template\":\"hello_world, pt_BR\",\"template_params\":\"[]\",\"message\":\"\",\"result\":\"send_result\"}",
  "module": "send_message",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.2.3
- **Autor:** Nicolas Garcia
- **Repositório:** https://github.com/rocketbot-cl/WhatsappBusiness
- **Market:** https://market.rocketbot.com/module/WhatsappBusiness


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
