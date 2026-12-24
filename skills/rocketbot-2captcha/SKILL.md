---
name: rocketbot-2captcha
description: Referência de comandos do módulo Rocketbot 2Captcha. Use quando o bot precisar resolver CAPTCHAs automaticamente
  via API 2captcha.com, incluindo ReCaptcha v2, hCaptcha e Captcha de imagem. Inclui todos os parâmetros e estrutura
  JSON de cada comando.
---

# Módulo: 2Captcha

**Versão:** 2.1.2 | **Plataformas:** Windows, Mac, Linux, Docker

Módulo para resolver recaptchas com o 2Captcha. Integra com a API https://2captcha.com para resolver automaticamente ReCaptcha v2, hCaptcha e Captchas de imagem.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"2Captcha\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Resolver ReCaptcha

**Função:** `ReCaptchaV2`

**Descrição:** Resolva o ReCaptcha com a API https://2captcha.com. Mais informações https://2captcha.com/2captcha-api#solving_recaptchav2_new

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Key 2Captcha | `key` | input | Sim | Chave de API do 2Captcha |
| URL da página | `url` | input | Sim | URL da página que tem ReCaptcha (pageurl) |
| Token ReCaptcha | `token` | input | Sim | Token/sitekey do ReCaptcha |
| Variável resultado | `result` | input | Sim | Variável onde o resultado do 2Captcha é armazenado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"2Captcha\",\"module\":\"ReCaptchaV2\",\"key\":\"{api_key}\",\"url\":\"{page_url}\",\"token\":\"{site_key}\",\"result\":\"captcha_result\"}",
  "module": "ReCaptchaV2",
  "group": "scripts"
}
```

---

### Resolver hCaptcha

**Função:** `hCaptcha`

**Descrição:** Resolva o hCaptcha com a API https://2captcha.com. Mais informações https://2captcha.com/2captcha-api#solving_hcaptcha

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Key 2Captcha | `key` | input | Sim | Chave de API do 2Captcha |
| URL da página | `url` | input | Sim | URL da página que tem hCaptcha (pageurl) |
| Token hCaptcha | `token` | input | Sim | Token/sitekey do hCaptcha |
| Variável resultado | `result` | input | Sim | Variável onde o resultado do 2Captcha é armazenado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"2Captcha\",\"module\":\"hCaptcha\",\"key\":\"{api_key}\",\"url\":\"{page_url}\",\"token\":\"{site_key}\",\"result\":\"captcha_result\"}",
  "module": "hCaptcha",
  "group": "scripts"
}
```

---

### Resolver Captcha Imagen

**Função:** `captchaimagen`

**Descrição:** Resolva um Captcha de imagem com a API https://2captcha.com

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Key 2Captcha | `key` | input | Sim | Chave de API do 2Captcha |
| Caminho da imagem | `path` | file_select | Sim | Caminho para a imagem no seu computador |
| Variável resultado | `result` | input | Sim | Variável onde o resultado do 2Captcha é armazenado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"2Captcha\",\"module\":\"captchaimagen\",\"key\":\"{api_key}\",\"path\":\"C:/Users/User/Desktop/captcha.png\",\"result\":\"captcha_result\"}",
  "module": "captchaimagen",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 2.1.2
- **Autor:** Rocketbot
- **Repositório:** https://github.com/rocketbot-cl/2Captcha
- **Market:** https://market.rocketbot.com/module/2Captcha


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
