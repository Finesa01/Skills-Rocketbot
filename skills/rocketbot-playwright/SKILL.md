---
name: rocketbot-playwright
description: Referência de comandos do módulo Rocketbot Playwright. Use quando o bot precisar de funcionalidades
  avançadas de automação web com Playwright, incluindo abrir Chrome/Edge, navegar URLs, clicar elementos, enviar
  texto, extrair texto, tirar screenshots, baixar arquivos, selecionar opções, marcar checkboxes, aguardar estados,
  gerenciar abas, avaliar JavaScript, mudar iframes, interagir com alertas e fazer upload de arquivos. Inclui todos
  os parâmetros e estrutura JSON de cada comando.
---

# Módulo: Playwright

**Versão:** 1.5.2 | **Plataformas:** Windows, Mac, Linux, Docker

Funcionalidades avançadas para o navegador usando Playwright. Automação web moderna com suporte a múltiplas abas, iframes, downloads e JavaScript.

> ⚠️ **Parâmetros confirmados via teste real (v1.5.2, 2026-06-28)** — vários `form_inputs` abaixo
> usam nomes de ID desatualizados (`var_`, `timeout`, `path` genérico). Os nomes reais retornados por
> `get_module_schema` e validados em execução real são:
> - **`open_browser`**: `executable_path` é **obrigatório** (não opcional como a tabela abaixo
>   sugere) — sem ele, lança `Exception: Browser executable path is required`. Demais campos:
>   `url`, `profile_path`, `proxy_server`, `proxy_user`, `proxy_pass`, `headless` (bool),
>   `debugging_port`, `timeout_sec`, `session_id`. **Não tem campo de resultado.**
> - **`goto`**: campos `url`, `wait_until` (`load`/`domcontentloaded`/`networkidle`/`commit`),
>   `open_in_new_tab` (bool), `session_id`, `result`.
> - **`wait_for_selector`**: campos `selector`, `selector_type` (`css`/`xpath`/`text`/`id`),
>   `state` (`visible`/`hidden`/`attached`/`detached` — **não existe** `clickable` apesar do que a
>   tabela do comando "Esperar Objeto" mais abaixo sugere), `timeout_sec`, `session_id`, `result`.
> - **`click`**: `selector`, `selector_type`, `timeout_sec`, `force` (bool), `session_id`. Sem campo
>   de resultado.
> - **`extract_text`**: pega `textContent`/`innerText` — **retorna vazio para elementos `<input>`**
>   (inputs não têm texto visível, só o atributo `value`). Para ler o valor de um campo de
>   formulário/input, usar `get_attribute` com `attribute:"value"` em vez de `extract_text`.
> - **Todos os campos de resultado em comandos de módulo usam `result`** (não `var_` como a maioria
>   dos exemplos abaixo mostra) — confirmado em `goto`, `wait_for_selector`, `get_attribute`.
>
> Em todos os casos, o nome real do campo é o `id` retornado em `form_inputs` por
> `mcp__rocketbot__get_module_schema` — usar esse como fonte da verdade em vez dos exemplos JSON
> deste arquivo quando houver dúvida.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Abrir Chrome

**Função:** `open_browser`

**Descrição:** Abre uma nova instância do Chrome usando Playwright.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL | `url` | input | Sim | URL a abrir |
| Executável do navegador | `executable_path` | file_select | Não | Caminho do chrome.exe (opcional) |
| Pasta de perfil | `profile_path` | folder_select | Não | Pasta com perfil do Chrome |
| Headless | `headless` | checkbox | Não | Modo sem interface visual |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"open_browser\",\"url\":\"https://exemplo.com\",\"executable_path\":\"\",\"profile_path\":\"\",\"headless\":false,\"var_\":\"browser\"}",
  "module": "open_browser",
  "group": "scripts"
}
```

---

### Verificar Bibliotecas

**Função:** `validate_libs`

**Descrição:** Verifica se as bibliotecas Playwright estão instaladas corretamente.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"validate_libs\"}",
  "module": "validate_libs",
  "group": "scripts"
}
```

---

### Fechar navegador

**Função:** `stop_playwright`

**Descrição:** Fecha o navegador Playwright.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"stop_playwright\"}",
  "module": "stop_playwright",
  "group": "scripts"
}
```

---

### Ir para URL

**Função:** `goto`

**Descrição:** Navega para uma URL específica.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL | `url` | input | Sim | URL de destino |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"goto\",\"url\":\"https://exemplo.com/pagina\",\"var_\":\"nav_result\"}",
  "module": "goto",
  "group": "scripts"
}
```

---

### Esperar Objeto

**Função:** `wait_for_selector`

**Descrição:** Aguarda que um seletor esteja visível/clicável na página.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor CSS/XPath do elemento |
| Timeout | `timeout` | input | Não | Tempo máximo em milissegundos |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"wait_for_selector\",\"selector\":\"#meu-botao\",\"timeout\":\"30000\",\"var_\":\"elemento\"}",
  "module": "wait_for_selector",
  "group": "scripts"
}
```

---

### Clique no objeto

**Função:** `click`

**Descrição:** Clica em um elemento da página.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor CSS/XPath do elemento |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"click\",\"selector\":\"#botao-enviar\",\"var_\":\"click_result\"}",
  "module": "click",
  "group": "scripts"
}
```

---

### Limpar input e enviar Texto

**Função:** `send_Text`

**Descrição:** Limpa um campo input e envia texto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do campo |
| Texto | `text` | input | Sim | Texto a digitar |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"send_Text\",\"selector\":\"#campo-email\",\"text\":\"{email}\",\"var_\":\"send_result\"}",
  "module": "send_Text",
  "group": "scripts"
}
```

---

### Extrair Texto Playwright

**Função:** `extract_text`

**Descrição:** Extrai o texto de um elemento da página.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do elemento |
| Variável resultado | `var_` | input | Sim | Variável onde salvar o texto |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"extract_text\",\"selector\":\".resultado\",\"var_\":\"texto_extraido\"}",
  "module": "extract_text",
  "group": "scripts"
}
```

---

### Tirar Screenshot

**Função:** `screenshot`

**Descrição:** Tira uma captura de tela da página.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho | `path` | file_new | Sim | Caminho onde salvar a captura |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"screenshot\",\"path\":\"C:/captura.png\",\"var_\":\"screenshot_result\"}",
  "module": "screenshot",
  "group": "scripts"
}
```

---

### Baixar

**Função:** `expect_download_click`

**Descrição:** Clica em um elemento e espera o download iniciar.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do botão de download |
| Pasta destino | `path` | folder_select | Sim | Pasta onde salvar o arquivo |
| Variável resultado | `var_` | input | Não | Variável para salvar o caminho do arquivo |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"expect_download_click\",\"selector\":\"#btn-download\",\"path\":\"C:/Downloads\",\"var_\":\"arquivo_baixado\"}",
  "module": "expect_download_click",
  "group": "scripts"
}
```

---

### Selecionar Opção

**Função:** `select_option`

**Descrição:** Seleciona uma opção em um elemento select.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do elemento select |
| Valor | `value` | input | Sim | Valor da opção a selecionar |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"select_option\",\"selector\":\"#estado\",\"value\":\"SP\",\"var_\":\"select_result\"}",
  "module": "select_option",
  "group": "scripts"
}
```

---

### Enviar combinação de teclas

**Função:** `sendKeyCombination`

**Descrição:** Envia uma combinação de teclas para um elemento.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"sendKeyCombination\",\"selector\":\"#campo\",\"keys\":\"Control+A\",\"var_\":\"key_result\"}",
  "module": "sendKeyCombination",
  "group": "scripts"
}
```

---

### Marcar / Desmarcar

**Função:** `set_checked`

**Descrição:** Marca ou desmarca um checkbox.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do checkbox |
| Estado | `checked` | checkbox | Sim | True para marcar, False para desmarcar |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"set_checked\",\"selector\":\"#checkbox1\",\"checked\":true,\"var_\":\"check_result\"}",
  "module": "set_checked",
  "group": "scripts"
}
```

---

### Obter Atributo

**Função:** `get_attribute`

**Descrição:** Obtém o valor de um atributo de um elemento. **Esta é a forma correta de ler o valor
de um `<input>`** (campo `value`) — `extract_text` não funciona para isso, pois lê apenas texto
visível, que é vazio num input.

**Parâmetros (confirmados via `get_module_schema`, 2026-06-28):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do elemento |
| Tipo de seletor | `selector_type` | select | Sim | `css`, `xpath`, `text`, `id` |
| Atributo | `attribute` | input | Sim | Nome do atributo (ex: `href`, `value`, `class`) |
| Timeout | `timeout_sec` | input | Não | Tempo máximo em segundos |
| Session ID | `session_id` | input | Não | Vazio usa a sessão padrão |
| Variável resultado | `result` | input | Sim | Variável onde salvar o valor |

**Exemplo JSON (testado de verdade — lê a cotação do dólar de um input do Google):**
```json
{
  "father": "module",
  "module": "get_attribute",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"get_attribute\",\"selector\":\"input.a61j6\",\"selector_type\":\"css\",\"attribute\":\"value\",\"timeout_sec\":\"5\",\"session_id\":\"\",\"result\":\"cotacao_dolar\"}",
  "group": "scripts"
}
```
Resultado real: `cotacao_dolar` = `"5.18"`.

---

### Esperar estado de carga

**Função:** `wait_for_load_state`

**Descrição:** Aguarda um estado de carregamento da página.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Estado | `state` | select | Sim | `load`, `domcontentloaded` ou `networkidle` |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"wait_for_load_state\",\"state\":\"networkidle\",\"var_\":\"load_result\"}",
  "module": "wait_for_load_state",
  "group": "scripts"
}
```

---

### Obter títulos das abas

**Função:** `get_tab_titles`

**Descrição:** Obtém os títulos de todas as abas abertas.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `var_` | input | Sim | Variável onde salvar a lista de títulos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"get_tab_titles\",\"var_\":\"titulos_abas\"}",
  "module": "get_tab_titles",
  "group": "scripts"
}
```

---

### Mudar de aba

**Função:** `switch_tab`

**Descrição:** Muda para uma aba específica pelo título ou índice.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Título ou índice | `tab` | input | Sim | Título da aba ou índice numérico |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"switch_tab\",\"tab\":\"0\",\"var_\":\"tab_result\"}",
  "module": "switch_tab",
  "group": "scripts"
}
```

---

### Avaliar JS

**Função:** `evaluate_js`

**Descrição:** Avalia e executa código JavaScript na página.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Script JS | `script` | textarea | Sim | Código JavaScript a executar |
| Variável resultado | `var_` | input | Não | Variável onde salvar o resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"evaluate_js\",\"script\":\"document.title\",\"var_\":\"titulo_pagina\"}",
  "module": "evaluate_js",
  "group": "scripts"
}
```

---

### Contar elementos

**Função:** `count`

**Descrição:** Conta o número de elementos que correspondem ao seletor.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor CSS dos elementos |
| Variável resultado | `var_` | input | Sim | Variável onde salvar a contagem |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"count\",\"selector\":\"tr.linha-dados\",\"var_\":\"total_linhas\"}",
  "module": "count",
  "group": "scripts"
}
```

---

### Mudar para IFRAME

**Função:** `change_to_Iframe`

**Descrição:** Muda o contexto para dentro de um iframe.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor do iframe | `selector` | input | Sim | Seletor do elemento iframe |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"change_to_Iframe\",\"selector\":\"iframe#myframe\",\"var_\":\"iframe_result\"}",
  "module": "change_to_Iframe",
  "group": "scripts"
}
```

---

### Mudar para conteúdo do body

**Função:** `change_to_body_content`

**Descrição:** Volta o contexto do iframe para o conteúdo principal da página.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"change_to_body_content\"}",
  "module": "change_to_body_content",
  "group": "scripts"
}
```

---

### Clicar em link para nova aba

**Função:** `click_new_tab`

**Descrição:** Clica em um link que abre uma nova aba e muda o foco para ela.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do link |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"click_new_tab\",\"selector\":\"a[target='_blank']\",\"var_\":\"new_tab_result\"}",
  "module": "click_new_tab",
  "group": "scripts"
}
```

---

### Subir arquivo

**Função:** `upload_file`

**Descrição:** Faz upload de um arquivo para um campo de file input.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do input file |
| Arquivo | `file` | file_select | Sim | Arquivo a fazer upload |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"upload_file\",\"selector\":\"input[type='file']\",\"file\":\"C:/arquivo.pdf\",\"var_\":\"upload_result\"}",
  "module": "upload_file",
  "group": "scripts"
}
```

---

### Interagir com alerta

**Função:** `click_and_handle_alert`

**Descrição:** Clica em um elemento e trata o alerta/diálogo que aparecer.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `selector` | input | Sim | Seletor do elemento que abre o alerta |
| Ação no alerta | `action` | select | Sim | Aceitar ou descartar o alerta |
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"click_and_handle_alert\",\"selector\":\"#btn-deletar\",\"action\":\"accept\",\"var_\":\"alert_result\"}",
  "module": "click_and_handle_alert",
  "group": "scripts"
}
```

---

### Baixar como PDF

**Função:** `download_as_pdf`

**Descrição:** Salva a página atual como PDF.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho | `path` | file_new | Sim | Caminho onde salvar o PDF |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"download_as_pdf\",\"path\":\"C:/pagina.pdf\"}",
  "module": "download_as_pdf",
  "group": "scripts"
}
```

---

### Fechar aba

**Função:** `close_tab`

**Descrição:** Fecha a aba atual do navegador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `var_` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Playwright\",\"module\":\"close_tab\",\"var_\":\"close_result\"}",
  "module": "close_tab",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 1.5.2
- **Autor:** Maximiliano Sorin
- **Repositório:** https://github.com/rocketbot-cl/Playwright
- **Market:** https://market.rocketbot.com/module/Playwright


## 🧠 Aprendizados e Melhorias
> Seção atualizada continuamente pelo assistente conforme o módulo é usado em automações reais.

### Padrões Observados
- [2026-06-28] `open_browser` exige `executable_path` apontando para o `.exe` do Chrome (ex:
  `C:/Program Files/Google/Chrome/Application/chrome.exe`) — sem ele, lança exceção e o robô não
  abre o navegador.
- [2026-06-28] Os comandos deste módulo usam **sessão própria do Playwright**, separada do driver
  Selenium usado pelos comandos nativos do grupo `web` (`click_web`, `valueobject`, etc.) e também do
  módulo `chrome_undetected`. **Não é possível misturar** — uma vez que o navegador foi aberto via
  `Playwright.open_browser`, só os comandos deste módulo conseguem interagir com ele.
- [2026-06-28] `wait_for_selector` com `state:"visible"` e timeout curto (2-3s) é a forma confiável
  de checar se um elemento opcional (ex: banner de cookies) está presente antes de tentar `click`
  nele — evita erro de "elemento não encontrado" quando o elemento não aparece.
- [2026-06-28] Testado contra `google.com` em sessão anônima (mesmo cenário que detectava bot com
  Selenium puro) — Playwright não foi bloqueado em nenhuma das execuções de teste, comportamento
  equivalente ao módulo `chrome_undetected` para esse caso.

### Erros Comuns e Soluções
- [2026-06-28] `open_browser` sem `executable_path` → `Exception: Browser executable path is
  required`. Informar o caminho completo do `chrome.exe` instalado na máquina.
- [2026-06-28] `extract_text` num seletor que aponta para um `<input>` → retorna string vazia sem
  lançar erro (falha silenciosa). Usar `get_attribute` com `attribute:"value"` em vez de
  `extract_text` para ler valores de campos de formulário/input.
- [2026-06-28] Rodar `open_browser` de novo sem ter fechado a sessão anterior (`stop_playwright`) →
  `Exception: There is already an active browser using this session. Please close the browser or
  use another session`. Sempre garantir um `stop_playwright` ao final do fluxo (inclusive em
  caminhos de erro), ou usar um `session_id` diferente por execução.

### Melhores Práticas
- [2026-06-28] Para extrair informação visível na tela, primeiro decidir se o elemento é um `<input>`
  (usar `get_attribute` com `value`) ou um elemento de texto comum como `<span>`/`<div>` (usar
  `extract_text`) — inspecionar a página real (DevTools ou Chrome MCP) antes de escolher.
- [2026-06-28] `get_module_schema` é a fonte confiável dos IDs de parâmetro reais — vários exemplos
  deste arquivo usam IDs antigos (`var_`, `timeout`); ao ter dúvida sobre um campo, comparar com a
  saída de `get_module_schema` em vez de copiar o JSON de exemplo diretamente.

### Padrão de URL para scraping do Google (câmbio)
- [2026-07-04] Usar URLs com conversão explícita (`?q=1+USD+em+BRL`) em vez de buscas genéricas
  (`?q=cotação+dólar+hoje`). A busca genérica faz o Google inferir a localidade e pode exibir a
  conversão no sentido inverso (1 BRL = X USD) dependendo do contexto da sessão. A URL explícita
  garante sempre a direção correta, independentemente do perfil ou histórico do browser.
- [2026-07-04] Validado: após executar `Cotacao_Dolar_Playwright` com URL genérica, `cotacao_dolar`
  retornou `1.42` (sentido invertido). Após trocar para `1+USD+em+BRL`, retornou `5.19` (correto).

### Histórico de Versões da Skill
- [2026-06-28] Corrigidos os campos de `open_browser`/`goto`/`wait_for_selector`/`click`/
  `get_attribute` para os nomes reais (`result` em vez de `var_`, `timeout_sec` em vez de `timeout`,
  `executable_path` marcado como obrigatório). Adicionado aviso sobre `extract_text` não funcionar
  em inputs. Validado criando e executando o robô `Cotacao_Dolar_Playwright` (projeto PrimeiroTeste)
  com sucesso em múltiplas execuções seguidas.
- [2026-07-04] Adicionado padrão de URL explícita para Google câmbio. Robô atualizado para buscar
  dólar e euro na mesma execução (`goto` para cada moeda, `get_attribute value` para cada widget).
