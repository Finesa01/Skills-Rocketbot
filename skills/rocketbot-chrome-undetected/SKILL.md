---
name: rocketbot-chrome-undetected
description: Referência de comandos do módulo Rocketbot chrome_undetected. Use quando o bot precisar automatizar
  o Google Chrome em modo undetected (anti-bot bypass), incluindo abrir o navegador com perfil personalizado, aguardar
  por objetos e fechar o navegador. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: chrome_undetected

**Versão:** 1.1.2 | **Plataformas:** Windows, Mac, Linux

Automatizar Google Chrome no modo undetected. Usa o driver undetected-chromedriver para evitar detecção de automação por sites com proteção anti-bot.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"chrome_undetected\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Abrir Navegador

**Função:** `open_browser`

**Descrição:** Abre o Google Chrome no modo undetected com a URL especificada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL | `url` | input | Sim | URL a abrir no navegador |
| Porta | `port` | input | Não | Porta de debug (ex: 5002) |
| Pasta de perfil | `profile_folder` | folder_select | Não | Pasta com perfil do navegador (opcional) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"chrome_undetected\",\"module\":\"open_browser\",\"url\":\"https://exemplo.com\",\"port\":\"5002\",\"profile_folder\":\"\"}",
  "module": "open_browser",
  "group": "scripts"
}
```

---

### Aguardar por objeto

**Função:** `wait_for_object`

**Descrição:** Aguarda por um objeto atender a uma determinada condição para continuar com o fluxo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Selector | `data` | input | Sim | Seletor do elemento (XPath, CSS, ID, etc.) |
| Tipo de seletor | `data_type` | select | Sim | `xpath`, `css`, `id`, `name`, `link_text`, `partial_link_text`, `tag_name`, `class_name` |
| Condição | `condition` | select | Sim | `clickable`, `visible`, `not_visible`, `present` |
| Esperar máximo | `wait_max` | input | Não | Tempo máximo de espera em segundos |
| Variável resultado | `result` | input | Não | Variável onde salvar o resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"chrome_undetected\",\"module\":\"wait_for_object\",\"data\":\"/html/body/div[1]/button\",\"data_type\":\"xpath\",\"condition\":\"clickable\",\"wait_max\":\"30\",\"result\":\"obj_found\"}",
  "module": "wait_for_object",
  "group": "scripts"
}
```

---

### Fechar Navegador

**Função:** `close_browser`

**Descrição:** Fecha o navegador Chrome undetected.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"chrome_undetected\",\"module\":\"close_browser\"}",
  "module": "close_browser",
  "group": "scripts"
}
```


## 🧠 Aprendizados e Melhorias
> Seção atualizada continuamente pelo assistente conforme o módulo é usado em automações reais.

### Padrões Observados
- [2026-06-28] Os comandos nativos do grupo `web` (`click_web`, `valueobject`, `textObject`, `sendkey_web`, etc.) funcionam normalmente sobre o navegador aberto pelo `chrome_undetected.open_browser` — é o mesmo webdriver ativo por baixo. Não é preciso reimplementar clique/extração de texto via módulo; só abertura/espera/fechamento têm comando próprio neste módulo (são só 3: `open_browser`, `wait_for_object`, `close_browser`).
- [2026-06-28] `wait_for_object` é a forma confiável de checar presença de um elemento **antes** de tentar interagir com ele (ex: banner de cookies que nem sempre aparece) — evita que `click_web` gere erro "no such element" quando o elemento é opcional. Padrão: `wait_for_object` com `wait_max` curto (2-3s) salvando em variável, depois `evaluateIf` decidindo se clica.

### Erros Comuns e Soluções
- [2026-06-28] Usar `openbrowser`/`killdriver` nativos (Selenium puro) para acessar `google.com` em sessão anônima → Google detecta automação e retorna `google.com/sorry/index` com reCAPTCHA de forma intermitente (~50% das execuções em teste real), mesmo aumentando `wait_time`. → **Solução:** usar `chrome_undetected.open_browser`/`close_browser` em vez dos comandos nativos de navegador. Testado: 6+ execuções seguidas sem nenhum bloqueio, contra falha intermitente com `openbrowser` puro.

### Melhores Práticas
- [2026-06-28] Para qualquer fluxo que acesse Google (ou outros sites com proteção anti-bot) em produção, preferir `chrome_undetected` desde o início em vez de `openbrowser` nativo — evita retrabalho de migração depois que a detecção de bot aparecer em produção.

### Histórico de Versões da Skill
- [2026-06-28] Confirmado via teste real (robô Cotacao_Dolar, projeto PrimeiroTeste) que a estrutura de comando documentada acima está correta para a instalação v2025.10.15 do Rocketbot Studio.
