---
name: rocketbot-anticaptcha
description: Module to resolve CAPTCHA challenges (ReCaptcha, hCaptcha, Image Captcha) using the anti-captcha.com
  API service. Use ao automatizar com o módulo Anticaptcha no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill — Anticaptcha

> **Versão:** 1.1.2  
> **Autor:** Rocketbot  
> **Repositório:** https://github.com/rocketbot-cl/Anticaptcha  
> **Market:** https://market.rocketbot.com/module/Anticaptcha

## Descrição
Module to resolve CAPTCHA challenges (ReCaptcha, hCaptcha, Image Captcha) using the anti-captcha.com API service.

## Comandos Disponíveis

### `ReCaptchaV2`
**Nome:** Resolve ReCaptcha  
**Descrição:** Resolve ReCaptcha with an API of https://anti-captcha.com  
**Parâmetros:**
- `apikey`: Key Anticaptcha [input] [required]
- `url`: Url of the page that has ReCaptcha [input] [required]
- `sitekey`: Token ReCaptcha [input] [required]
- `result`: Variable where the Anticaptcha result is stored [input] [optional]

### `captchaimagen`
**Nome:** Resolve Image Captcha  
**Descrição:** Resolve a Image Captcha with an API of https://anti-captcha.com  
**Parâmetros:**
- `apikey`: Key Anticaptcha [input] [required]
- `path`: Image path [file_select] [required]
- `result`: Variable where the Anticaptcha result is stored [input] [optional]

### `HCaptcha`
**Nome:** Resolve hCaptcha  
**Descrição:** Resolve a hCaptcha type Captcha with https://anti-captcha.com API  
**Parâmetros:**
- `apikey`: Key Anticaptcha [input] [required]
- `sitekey`: Token HCaptcha [input] [required]
- `url`: URL of the page with hCaptcha [input] [required]
- `rqdata`: rqdata [input] [optional]
- `result`: Variable where the Anticaptcha result is stored [input] [optional]

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.

### Padrões Observados
_(vazio — será preenchido com o uso)_

### Erros Comuns e Soluções
_(vazio — será preenchido com o uso)_

### Melhores Práticas
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
_(vazio — será preenchido com o uso)_
