---
name: rocketbot-webpro
description: 'Referência de comandos do módulo Rocketbot webpro. Use quando o bot precisar de funcionalidades estendidas
  para automação web, complementando os comandos web nativos do Rocketbot. Inclui: lista de elementos, limpar e
  enviar texto, salvar/carregar cookies, recarregar página, voltar, duplo clique, scroll, contar elementos, selecionar
  elemento, clicar elemento, converter HTML para PDF, Chrome headless, screenshots, obter dimensões de elementos,
  mudança de modo, depurador, screenshot completo, hover, abrir Edge, clicar elemento pro, obter texto, select pro,
  mudar iframes, enviar teclas, imprimir PDF, forçar download, nova aba, arrastar e soltar, upload de arquivos,
  combinações de teclas, clique direito, obter imagem, seleção múltipla, gerenciar cookies, shadow DOM, zoom, gerenciar
  abas e usar Playwright. Inclui todos os parâmetros e estrutura JSON de cada comando.'
---

# Módulo: webpro

**Versão:** 12.12.9 | **Plataformas:** Windows, Mac, Linux

Funcionalidades estendidas para o navegador, complemento aos comandos web. Módulo avançado de automação web com 47 comandos.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Lista de itens

**Função:** `webelementlist`

**Descrição:** Obtém uma lista de todos os elementos e seus filhos a partir de uma classe ou nome para iterar sobre ela.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Tipo Classes ou atributo | `type_` | input | Sim | Tipo de seletor (ex: name, class, id) |
| Classes ou atributo | `data_` | input | Sim | Valor do seletor (ex: col-md-6) |
| Tipo de Elemento | `el_` | input | Não | Tipo HTML do elemento (ex: div, span) |
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"webelementlist\",\"type_\":\"class\",\"data_\":\"linha-tabela\",\"el_\":\"tr\",\"result\":\"lista_elementos\"}",
  "module": "webelementlist",
  "group": "scripts"
}
```

---

### Limpa um input e envia o texto

**Função:** `CleanInputs`

**Descrição:** Apaga o conteúdo de um input e envia o texto.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto | `texto` | input | Sim | Texto a enviar |
| Dado a buscar | `search_data` | input | Sim | Seletor do elemento |
| Tipo de dado | `tipo` | select | Sim | `xpath`, `class`, `name`, `tag`, `id` |
| Enviar com teclas | `simulationKey` | checkbox | Não | Usar simulação de teclas |
| Espera 1 segundo | `sleep_` | checkbox | Não | Aguardar 1 segundo após enviar |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"CleanInputs\",\"texto\":\"{valor}\",\"search_data\":\"//input[@id='campo']\",\"tipo\":\"xpath\",\"simulationKey\":false,\"sleep_\":false}",
  "module": "CleanInputs",
  "group": "scripts"
}
```

---

### Salvar Cookies

**Função:** `SaveCookies`

**Descrição:** Salva os cookies da sessão atual em um arquivo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path` | file_new | Sim | Arquivo onde salvar os cookies |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"SaveCookies\",\"path\":\"C:/cookies.json\",\"result\":\"save_result\"}",
  "module": "SaveCookies",
  "group": "scripts"
}
```

---

### Carregar Cookies

**Função:** `LoadCookies`

**Descrição:** Carrega cookies de um arquivo para a sessão atual.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho do arquivo | `path` | file_select | Sim | Arquivo com os cookies |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"LoadCookies\",\"path\":\"C:/cookies.json\",\"result\":\"load_result\"}",
  "module": "LoadCookies",
  "group": "scripts"
}
```

---

### Recarregar Página

**Função:** `reloadPage`

**Descrição:** Recarrega a página atual do navegador.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"reloadPage\"}",
  "module": "reloadPage",
  "group": "scripts"
}
```

---

### Voltar

**Função:** `back`

**Descrição:** Volta para a página anterior no histórico do navegador.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"back\"}",
  "module": "back",
  "group": "scripts"
}
```

---

### Duplo Clique

**Função:** `DoubleClick`

**Descrição:** Realiza um duplo clique em um elemento da página.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | `xpath`, `class`, `name`, `tag`, `id` |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"DoubleClick\",\"search_data\":\"//button[@id='btn']\",\"tipo\":\"xpath\",\"result\":\"dbl_result\"}",
  "module": "DoubleClick",
  "group": "scripts"
}
```

---

### Scroll

**Função:** `Scroll`

**Descrição:** Faz scroll na página para uma posição específica ou até um elemento.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Direção | `direction` | select | Sim | `up`, `down`, `left`, `right` ou elemento |
| Quantidade | `quantity` | input | Não | Quantidade de pixels ou número de scrolls |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"Scroll\",\"direction\":\"down\",\"quantity\":\"500\",\"result\":\"scroll_result\"}",
  "module": "Scroll",
  "group": "scripts"
}
```

---

### Contar elementos

**Função:** `length_`

**Descrição:** Conta o número de elementos que correspondem ao seletor.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Variável resultado | `result` | input | Sim | Variável onde salvar a contagem |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"length_\",\"search_data\":\"tr.linha\",\"tipo\":\"class\",\"result\":\"total_linhas\"}",
  "module": "length_",
  "group": "scripts"
}
```

---

### Selecionar elemento

**Função:** `selectElement`

**Descrição:** Seleciona uma opção em um elemento select/dropdown pelo texto ou valor.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento select |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Valor | `value` | input | Sim | Valor ou texto da opção |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"selectElement\",\"search_data\":\"//select[@id='estado']\",\"tipo\":\"xpath\",\"value\":\"SP\",\"result\":\"select_result\"}",
  "module": "selectElement",
  "group": "scripts"
}
```

---

### Clicar elemento

**Função:** `clickElement`

**Descrição:** Clica em um elemento pelo índice (quando há múltiplos elementos com o mesmo seletor).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Índice | `index` | input | Não | Índice do elemento (0 = primeiro) |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"clickElement\",\"search_data\":\"btn-acao\",\"tipo\":\"class\",\"index\":\"0\",\"result\":\"click_result\"}",
  "module": "clickElement",
  "group": "scripts"
}
```

---

### HTML para PDF

**Função:** `html2pdf`

**Descrição:** Converte a página HTML atual para PDF.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho PDF | `path` | file_new | Sim | Caminho onde salvar o PDF |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"html2pdf\",\"path\":\"C:/pagina.pdf\",\"result\":\"pdf_result\"}",
  "module": "html2pdf",
  "group": "scripts"
}
```

---

### Chrome Headless

**Função:** `chromeHeadless`

**Descrição:** Abre o Chrome em modo headless (sem interface visual) para automação em background.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL | `url` | input | Sim | URL a abrir |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"chromeHeadless\",\"url\":\"https://exemplo.com\",\"result\":\"headless_result\"}",
  "module": "chromeHeadless",
  "group": "scripts"
}
```

---

### Screenshot

**Função:** `screenshot`

**Descrição:** Tira uma captura de tela da área visível do navegador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho | `path` | file_new | Sim | Caminho onde salvar a captura |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"screenshot\",\"path\":\"C:/captura.png\",\"result\":\"screenshot_result\"}",
  "module": "screenshot",
  "group": "scripts"
}
```

---

### Obter dimensões do elemento

**Função:** `getBoundingClientRect`

**Descrição:** Obtém as dimensões e posição de um elemento na tela (top, left, width, height).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Variável resultado | `result` | input | Sim | Variável onde salvar as dimensões |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"getBoundingClientRect\",\"search_data\":\"//div[@id='container']\",\"tipo\":\"xpath\",\"result\":\"dimensoes\"}",
  "module": "getBoundingClientRect",
  "group": "scripts"
}
```

---

### Obter Localização

**Função:** `getLocation`

**Descrição:** Obtém a URL atual da página.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `result` | input | Sim | Variável onde salvar a URL |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"getLocation\",\"result\":\"url_atual\"}",
  "module": "getLocation",
  "group": "scripts"
}
```

---

### Obter Tamanho

**Função:** `getSize`

**Descrição:** Obtém o tamanho (largura e altura) de um elemento.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Variável resultado | `result` | input | Sim | Variável onde salvar o tamanho |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"getSize\",\"search_data\":\"#div-principal\",\"tipo\":\"id\",\"result\":\"tamanho_elemento\"}",
  "module": "getSize",
  "group": "scripts"
}
```

---

### Modo Chrome

**Função:** `chromeMode`

**Descrição:** Altera o modo do Chrome (ex: modo de depuração, incógnito).

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"chromeMode\",\"mode\":\"incognito\"}",
  "module": "chromeMode",
  "group": "scripts"
}
```

---

### Depurador

**Função:** `debugger`

**Descrição:** Ativa o modo depurador do navegador para diagnóstico.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"debugger\"}",
  "module": "debugger",
  "group": "scripts"
}
```

---

### Screenshot completo

**Função:** `fullScreenshot`

**Descrição:** Tira uma captura de tela da página completa (incluindo a parte não visível).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho | `path` | file_new | Sim | Caminho onde salvar a captura |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"fullScreenshot\",\"path\":\"C:/pagina_completa.png\",\"result\":\"full_screenshot\"}",
  "module": "fullScreenshot",
  "group": "scripts"
}
```

---

### Hover

**Função:** `Hover`

**Descrição:** Move o mouse sobre um elemento (hover) para mostrar tooltips ou menus.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"Hover\",\"search_data\":\"//li[@id='menu']\",\"tipo\":\"xpath\",\"result\":\"hover_result\"}",
  "module": "Hover",
  "group": "scripts"
}
```

---

### Abrir Edge

**Função:** `Edge_`

**Descrição:** Abre o navegador Microsoft Edge.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL | `url` | input | Sim | URL a abrir no Edge |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"Edge_\",\"url\":\"https://exemplo.com\",\"result\":\"edge_result\"}",
  "module": "Edge_",
  "group": "scripts"
}
```

---

### Clicar elemento pro

**Função:** `clickPro`

**Descrição:** Clica em um elemento com opções avançadas (espera o elemento aparecer antes de clicar). **É o comando de toda a base de skills mais usado em produção (4820 ocorrências analisadas).**

**⚠️ Parâmetros reais confirmados em produção (não usam `search_data`/`tipo`/`method`):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `data` | input | Sim | Valor do seletor |
| Tipo de seletor | `data_type` | select | Sim | `xpath`, `id`, `class`, `name`, `css selector`, etc. |
| Tempo de espera | `wait` | input | Não | Segundos máximos aguardando o elemento aparecer antes de clicar |

**Exemplo JSON (real de produção):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"clickPro\",\"data\":\"//span[@id='userName']\",\"data_type\":\"xpath\",\"wait\":\"5\"}",
  "module": "clickPro",
  "group": "scripts"
}
```

---

### Obter Texto

**Função:** `getText`

**Descrição:** Obtém o texto de um elemento ou atributo.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Atributo | `attribute` | input | Não | Atributo a obter (vazio = innerText) |
| Variável resultado | `result` | input | Sim | Variável onde salvar o texto |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"getText\",\"search_data\":\"//span[@class='valor']\",\"tipo\":\"xpath\",\"attribute\":\"\",\"result\":\"texto_elemento\"}",
  "module": "getText",
  "group": "scripts"
}
```

---

### Select pro

**Função:** `selectPro`

**Descrição:** Seleciona/foca um elemento (tipicamente um `select`/dropdown) com espera avançada. **2º comando mais usado de toda a base (4073 ocorrências analisadas).**

**⚠️ Parâmetros reais confirmados em produção (não usam `search_data`/`tipo`/`criteria`/`value`):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `data` | input | Sim | Valor do seletor |
| Tipo de seletor | `data_type` | select | Sim | `xpath`, `id`, `class`, `name`, etc. |
| Tempo de espera | `wait` | input | Não | Segundos máximos aguardando o elemento aparecer |

> Em ~4073 chamadas reais analisadas, nenhuma usou um parâmetro de valor/critério de seleção — `selectPro` é usado para focar/abrir o elemento, e a escolha da opção é feita em seguida por outro comando (ex: `click_web`/`clickPro` na opção desejada, ou `sendkey_web`).

**Exemplo JSON (real de produção):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"selectPro\",\"data\":\"TaxaDesconto_chosen\",\"data_type\":\"id\"}",
  "module": "selectPro",
  "group": "scripts"
}
```

---

### Mudar para IFRAME

**Função:** `changeIframePro`

**Descrição:** Muda o contexto para dentro de um iframe pelo índice ou seletor.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Índice ou seletor | `iframe` | input | Sim | Índice numérico ou seletor do iframe |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"changeIframePro\",\"iframe\":\"0\",\"result\":\"iframe_result\"}",
  "module": "changeIframePro",
  "group": "scripts"
}
```

---

### Mudar para múltiplos iframes

**Função:** `changeMultipleIframes`

**Descrição:** Navega por múltiplos iframes aninhados.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Iframes | `iframes` | input | Sim | Lista de índices/seletores dos iframes (ex: [0, 1]) |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"changeMultipleIframes\",\"iframes\":\"[0, 0]\",\"result\":\"iframe_result\"}",
  "module": "changeMultipleIframes",
  "group": "scripts"
}
```

---

### Enviar teclas

**Função:** `sendkeys`

**Descrição:** Envia texto e/ou uma tecla especial para o elemento focado no momento (não recebe seletor — atua sobre o foco atual da página).

**⚠️ Parâmetros reais confirmados em produção (não usam `search_data`/`tipo`/`keys`):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto | `text` | input | Não | Texto a digitar no elemento focado |
| Tecla especial | `special` | select | Não | `TAB`, `ENTER`, `ESCAPE`, etc. |

**Exemplo JSON (real de produção):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"sendkeys\",\"special\":\"TAB\"}",
  "module": "sendkeys",
  "group": "scripts"
}
```

---

### Imprimir PDF

**Função:** `printPDF`

**Descrição:** Salva a página como PDF usando a função de impressão do navegador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho | `path` | file_new | Sim | Caminho onde salvar o PDF |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"printPDF\",\"path\":\"C:/impressao.pdf\",\"result\":\"pdf_result\"}",
  "module": "printPDF",
  "group": "scripts"
}
```

---

### Imprimir PDF (v2)

**Função:** `printPDF2`

**Descrição:** Versão alternativa do comando para salvar página como PDF.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"printPDF2\",\"path\":\"C:/impressao.pdf\",\"result\":\"pdf_result\"}",
  "module": "printPDF2",
  "group": "scripts"
}
```

---

### Forçar download

**Função:** `forceDownload`

**Descrição:** Força o download de um arquivo a partir de uma URL.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL | `url` | input | Sim | URL do arquivo a baixar |
| Pasta destino | `path` | folder_select | Sim | Pasta onde salvar o arquivo |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"forceDownload\",\"url\":\"https://exemplo.com/arquivo.pdf\",\"path\":\"C:/Downloads\",\"result\":\"download_result\"}",
  "module": "forceDownload",
  "group": "scripts"
}
```

---

### Nova aba

**Função:** `new_tab`

**Descrição:** Abre uma nova aba no navegador com uma URL.

**⚠️ Parâmetro real confirmado em produção (354 ocorrências) é `url_`, não `url`:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL | `url_` | input | Sim | URL a abrir na nova aba |

**Exemplo JSON (real de produção):**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"new_tab\",\"url_\":\"https://exemplo.com/pagina2\"}",
  "module": "new_tab",
  "group": "scripts"
}
```

---

### Abrir Navegador (undetected)

**Função:** `open_browser`

**Descrição:** Abre o navegador em modo undetected (evita detecção de bot).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| URL | `url` | input | Sim | URL a abrir |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"open_browser\",\"url\":\"https://exemplo.com\",\"result\":\"browser_result\"}",
  "module": "open_browser",
  "group": "scripts"
}
```

---

### Arrastar e Soltar

**Função:** `drag_and_drop`

**Descrição:** Arrasta um elemento e o solta em outro elemento ou posição.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor origem | `source` | input | Sim | Seletor do elemento a arrastar |
| Tipo origem | `source_type` | select | Sim | Tipo de seletor |
| Seletor destino | `target` | input | Sim | Seletor do elemento destino |
| Tipo destino | `target_type` | select | Sim | Tipo de seletor |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"drag_and_drop\",\"source\":\"//div[@id='item']\",\"source_type\":\"xpath\",\"target\":\"//div[@id='destino']\",\"target_type\":\"xpath\",\"result\":\"drag_result\"}",
  "module": "drag_and_drop",
  "group": "scripts"
}
```

---

### Upload de Arquivos

**Função:** `uploadFiles`

**Descrição:** Faz upload de um ou múltiplos arquivos em um campo de file input.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do input file |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Arquivo(s) | `files` | input | Sim | Caminho(s) dos arquivos |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"uploadFiles\",\"search_data\":\"input[type='file']\",\"tipo\":\"css\",\"files\":\"C:/arquivo.pdf\",\"result\":\"upload_result\"}",
  "module": "uploadFiles",
  "group": "scripts"
}
```

---

### Enviar combinação de teclas

**Função:** `sendKeyCombination`

**Descrição:** Envia uma combinação de teclas para um elemento (ex: Ctrl+A, Ctrl+C).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Tecla modificadora | `modifier` | select | Sim | CONTROL, ALT, SHIFT |
| Tecla | `key` | input | Sim | Tecla a combinar |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"sendKeyCombination\",\"search_data\":\"#campo-texto\",\"tipo\":\"id\",\"modifier\":\"CONTROL\",\"key\":\"a\"}",
  "module": "sendKeyCombination",
  "group": "scripts"
}
```

---

### Clique Direito

**Função:** `RightClick`

**Descrição:** Executa um clique direito (menu de contexto) em um elemento.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"RightClick\",\"search_data\":\"//div[@class='arquivo']\",\"tipo\":\"xpath\",\"result\":\"right_click_result\"}",
  "module": "RightClick",
  "group": "scripts"
}
```

---

### Obter Imagem

**Função:** `getImage`

**Descrição:** Obtém o conteúdo de uma imagem (base64 ou src).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do elemento imagem |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Variável resultado | `result` | input | Sim | Variável onde salvar a imagem |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"getImage\",\"search_data\":\"//img[@id='logo']\",\"tipo\":\"xpath\",\"result\":\"imagem_base64\"}",
  "module": "getImage",
  "group": "scripts"
}
```

---

### Seleção múltipla

**Função:** `multiple_select`

**Descrição:** Seleciona múltiplas opções em um select com múltipla seleção habilitada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `search_data` | input | Sim | Seletor do select multiple |
| Tipo | `tipo` | select | Sim | Tipo de seletor |
| Valores | `values` | input | Sim | Lista de valores a selecionar |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"multiple_select\",\"search_data\":\"#lista-multipla\",\"tipo\":\"id\",\"values\":\"['opcao1', 'opcao2']\",\"result\":\"select_result\"}",
  "module": "multiple_select",
  "group": "scripts"
}
```

---

### Excluir cookies

**Função:** `delete_cookies`

**Descrição:** Exclui todos os cookies da sessão atual.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"delete_cookies\"}",
  "module": "delete_cookies",
  "group": "scripts"
}
```

---

### Obter cookies

**Função:** `get_cookies`

**Descrição:** Obtém todos os cookies da sessão atual.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `result` | input | Sim | Variável onde salvar os cookies |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"get_cookies\",\"result\":\"cookies_sessao\"}",
  "module": "get_cookies",
  "group": "scripts"
}
```

---

### Limpar cache

**Função:** `clear_cache`

**Descrição:** Limpa o cache e dados de navegação do navegador.

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"clear_cache\"}",
  "module": "clear_cache",
  "group": "scripts"
}
```

---

### Shadow DOM

**Função:** `shadow_dom`

**Descrição:** Acessa elementos dentro de um Shadow DOM.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor host | `host` | input | Sim | Seletor do elemento host do shadow DOM |
| Seletor interno | `selector` | input | Sim | Seletor dentro do shadow DOM |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"shadow_dom\",\"host\":\"custom-element\",\"selector\":\"input.internal\",\"result\":\"shadow_element\"}",
  "module": "shadow_dom",
  "group": "scripts"
}
```

---

### Zoom

**Função:** `zoom`

**Descrição:** Aplica zoom na página do navegador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Nível | `level` | input | Sim | Nível de zoom (ex: 0.8, 1.0, 1.5) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"zoom\",\"level\":\"0.75\"}",
  "module": "zoom",
  "group": "scripts"
}
```

---

### Obter títulos das abas

**Função:** `getAllTitles`

**Descrição:** Obtém os títulos de todas as abas abertas no navegador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `result` | input | Sim | Variável onde salvar a lista de títulos |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"getAllTitles\",\"result\":\"titulos_abas\"}",
  "module": "getAllTitles",
  "group": "scripts"
}
```

---

### Mudar aba pelo título

**Função:** `switchByTitle`

**Descrição:** Muda o foco para uma aba específica pelo seu título.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Título | `title` | input | Sim | Título da aba (ou parte do título) |
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"switchByTitle\",\"title\":\"Meu Sistema\",\"result\":\"switch_result\"}",
  "module": "switchByTitle",
  "group": "scripts"
}
```

---

### Usar Playwright

**Função:** `usePlayWright`

**Descrição:** Ativa o modo Playwright no contexto do webpro para comandos avançados.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `result` | input | Não | Variável para salvar resultado |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"webpro\",\"module\":\"usePlayWright\",\"result\":\"playwright_result\"}",
  "module": "usePlayWright",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 12.12.9
- **Autor:** David Cuello
- **Repositório:** https://github.com/rocketbot-cl/webpro
- **Market:** https://market.rocketbot.com/module/webpro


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
