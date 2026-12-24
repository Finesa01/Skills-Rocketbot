---
name: rocketbot-native-web
description: Referência dos comandos nativos do grupo web no Rocketbot Studio. Use quando o bot precisar controlar
  navegadores (Chrome, Firefox, Edge, IE), abrir URLs, clicar em elementos, extrair texto/tabelas/atributos, enviar
  teclas, manipular iframes, janelas e aguardar objetos em páginas web. Prefira este grupo a módulos externos para
  automação web com Selenium nativo do Rocketbot.
---

# Comandos Nativos: Web

Grupo: `web` | Total: 31 comandos

Controle completo de navegadores via Selenium: abertura, navegação, interação com elementos (clique, texto, tabelas, upload), manipulação de janelas/iframes e espera por objetos.

> ⚠️ **Campos confirmados via teste real (v2025.10.15, 2026-06-28)** — alguns exemplos JSON abaixo
> usam nomes de campo desatualizados. Os formatos confirmados funcionando são:
> - **`openbrowser`**: o navegador vai no campo `option` (ex: `"chrome"`), **não** em `command`. O
>   campo `command` é uma string JSON com `{"url":"","id_driver":"","profile":""}`. Passar o nome do
>   navegador direto em `command` causa `JSONDecodeError`.
> - **`waitforobject`**: `command` é uma string JSON `{"object":"<seletor>","wait_time":"<segundos>","wait_for":"present|visible|not_visible|clickable"}` (atenção: `wait_for` é uma **string**, não bool); `option` = tipo de seletor (xpath/id/etc); resultado vai em **`getvar`**.
> - **`valueobject`/`textObject`**: resultado também vai em **`getvar`** (não `result`).
> - Antes de confiar em qualquer exemplo JSON deste arquivo, vale abrir um comando real no Studio
>   (duplo-clique no passo) e comparar os campos exibidos no formulário — ou consultar a seção
>   "Aprendizados e Melhorias" no fim deste arquivo.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor ou JSON string>",
  "group": "web",
  "id": "<uuid>",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

## Comandos

### Abrir Navegador (use / openbrowser)

**Father:** `openbrowser` (visível) | `use` (legado, oculto)
**Descrição:** Seleciona e abre o navegador a ser usado nas automações web.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Navegador | `command` (options) | string | Sim | `chrome`, `firefox`, `ie`, `edge` |

**Exemplo JSON:**
```json
{
  "father": "openbrowser",
  "command": "chrome",
  "group": "web",
  "id": "a1b2c3d4-0001",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Fechar Navegador

**Father:** `killdriver`
**Descrição:** Fecha o navegador e todas as suas abas abertas.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "killdriver",
  "command": "",
  "group": "web",
  "id": "a1b2c3d4-0002",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Abrir URL

**Father:** `openUrl`
**Descrição:** Abre uma página no navegador selecionado (nova aba).

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| URL | `command` | string | Sim | URL com `http://` ou `https://` |

**Exemplo JSON:**
```json
{
  "father": "openUrl",
  "command": "https://www.exemplo.com.br",
  "group": "web",
  "id": "a1b2c3d4-0003",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Injetar Biblioteca JS

**Father:** `injectjs`
**Descrição:** Injeta uma biblioteca JavaScript externa (ex: jQuery, moment.js) a partir de uma URL.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| URL da biblioteca | `command` | string | Sim | URL da biblioteca com `http://` |

**Exemplo JSON:**
```json
{
  "father": "injectjs",
  "command": "https://code.jquery.com/jquery-3.6.0.min.js",
  "group": "web",
  "id": "a1b2c3d4-0004",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Executar Arquivo JS

**Father:** `execJsFile`
**Descrição:** Executa um arquivo `.js` dentro do navegador.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Caminho do arquivo | `command` | string | Sim | Caminho local do arquivo JS |

**Exemplo JSON:**
```json
{
  "father": "execJsFile",
  "command": "C:/bot/scripts/meu_script.js",
  "group": "web",
  "id": "a1b2c3d4-0005",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Executar JS

**Father:** `execJs`
**Descrição:** Executa código JavaScript diretamente no navegador. Pode armazenar resultado em variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Script JS | `command` | string | Sim | Código JavaScript a executar |
| Decodificar resultado | `options` | bool | Não | `true` para decodificar o retorno |
| Variável resultado | `getvar` | string | Não | Nome da variável para o resultado |

**Exemplo JSON:**
```json
{
  "father": "execJs",
  "command": "return document.title;",
  "options": false,
  "getvar": "{titulo_pagina}",
  "group": "web",
  "id": "a1b2c3d4-0006",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

> ⚠️ **Cuidado com o campo de encoding/booleano de `execJs`** — há relato de erro real
> `LookupError: unknown encoding: false` ao passar um valor booleano onde o comando esperava uma
> string de encoding (ex: `"utf-8"`). Antes de assumir que o campo é puramente booleano (como na
> tabela acima), testar com `execute_robot` + `get_last_logs`: se o erro aparecer, trocar o valor
> por `"utf-8"` em vez de `true`/`false`. Útil também para extrair dados do DOM renderizado (listas,
> tabelas dinâmicas) em vez de fazer parsing com regex sobre o HTML de `getcode` — `getcode` serve
> melhor para *reconhecer* estrutura/seletores, não para extrair dados de produção.

---

### Mudar para IFRAME

**Father:** `swichtoframe`
**Descrição:** Entra em um iframe da página para interagir com seu conteúdo.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Dado a buscar | `command` | string | Sim | Valor do seletor |
| Tipo de dado | `options` | string | Sim | `name`, `id`, `class`, `xpath`, `tag`, `link text`, `partial link text`, `css selector` |

**Exemplo JSON:**
```json
{
  "father": "swichtoframe",
  "command": "frame-principal",
  "options": "id",
  "group": "web",
  "id": "a1b2c3d4-0007",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Mudar para Conteúdo Padrão

**Father:** `swichtodefaultcontent`
**Descrição:** Sai de um iframe e volta ao conteúdo principal da página.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "swichtodefaultcontent",
  "command": "",
  "group": "web",
  "id": "a1b2c3d4-0008",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Extrair Texto de Objeto

**Father:** `textObject`
**Descrição:** Extrai o texto de um elemento HTML da página.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Dado a buscar | `command` | string | Sim | Valor do seletor |
| Tipo de dado | `options` | string | Sim | `name`, `id`, `class`, `xpath`, `tag`, `link text`, `partial link text`, `css selector` |
| Variável resultado | `getvar` | string | Não | Nome da variável para o resultado |

**Exemplo JSON:**
```json
{
  "father": "textObject",
  "command": "//span[@class='saldo']",
  "options": "xpath",
  "getvar": "{saldo_atual}",
  "group": "web",
  "id": "a1b2c3d4-0009",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Extrair Tabela

**Father:** `gettable_extend` (atual) | `gettable` (legado, oculto)
**Descrição:** Extrai uma tabela HTML e salva como array de dados.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Identificador | `identificator` | string | Sim | Valor do seletor da tabela |
| Tipo | `option` | string | Sim | `id`, `name`, `class`, `xpath` |
| Codificar resultados | `encode` | bool | Não | Codificar caracteres especiais |
| Codificação | `code` | string | Não | Ex: `Latin-1` |
| Variável resultado | `result` | string | Não | Nome sem `{}` |

**Exemplo JSON:**
```json
{
  "father": "gettable_extend",
  "command": "{\"identificator\": \"tblResultados\", \"option\": \"id\", \"encode\": false, \"code\": \"\", \"result\": \"tabela_dados\"}",
  "group": "web",
  "id": "a1b2c3d4-0010",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Obter Valor de Input

**Father:** `valueobject`
**Descrição:** Extrai o valor (atributo `value`) de um elemento input.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Dado a buscar | `command` | string | Sim | Valor do seletor |
| Tipo de dado | `options` | string | Sim | `name`, `id`, `class`, `xpath`, etc. |
| Variável resultado | `getvar` | string | Não | Nome da variável para o resultado |

**Exemplo JSON:**
```json
{
  "father": "valueobject",
  "command": "campo_valor",
  "options": "name",
  "getvar": "{valor_campo}",
  "group": "web",
  "id": "a1b2c3d4-0011",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Obter Imagem do Objeto

**Father:** `getimage`
**Descrição:** Baixa a imagem de um elemento da página web mantendo o tamanho original.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Caminho de destino | `command` | string | Sim | Onde salvar a imagem |
| Dado a buscar | `command_1` | string | Sim | Valor do seletor do elemento imagem |
| Tipo de dado | `options` | string | Sim | `name`, `id`, `class`, `xpath`, etc. |

**Exemplo JSON:**
```json
{
  "father": "getimage",
  "command": "C:/bot/imagens/captura.png",
  "command_1": "//img[@id='logo']",
  "options": "xpath",
  "group": "web",
  "id": "a1b2c3d4-0012",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Enviar Texto Web (novo)

**Father:** `sendkey_web`
**Descrição:** Escreve texto e/ou envia tecla especial em um elemento da página web.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `data` | string | Não | Valor do seletor |
| Tipo de dado | `data_type` | string | Não | `name`, `id`, `xpath`, `css selector`, etc. |
| Tempo de espera | `wait_time` | int | Não | Segundos máximos de espera |
| Texto a enviar | `text` | string | Não | Texto a digitar |
| Tecla especial | `special` | string | Não | `ENTER`, `TAB`, `ESCAPE`, etc. |

**Exemplo JSON:**
```json
{
  "father": "sendkey_web",
  "command": "{\"data\": \"//input[@name='usuario']\", \"data_type\": \"xpath\", \"wait_time\": 10, \"text\": \"{nome_usuario}\", \"special\": \"\"}",
  "group": "web",
  "id": "a1b2c3d4-0013",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Clicar em Objeto Web (use / click_web)

**Father:** `click_web` (atual, preferencial) | `clickWeb` (legado, ainda visto em bots antigos)
**Descrição:** Clica em um elemento da página web.

**⚠️ Use `click_web`, não `clickWeb`.** Em produção, `click_web` é disparado ~43x mais que `clickWeb` — é a variante atual gerada pelo Rocketbot Studio, com suporte a tempo de espera e atraso antes/depois do clique. `clickWeb` é a forma legada (parâmetros simples `command`/`options`, sem espera configurável) e só deve ser usada se o robô já existente a utilizar.

**Parâmetros (`click_web`, form em `command` como JSON string):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `data` | string | Sim | Valor do seletor |
| Tipo de dado | `data_type` | string | Sim | `name`, `id`, `class`, `xpath`, `tag`, `css selector` |
| Tempo de espera | `wait_time` | int/string | Não | Segundos máximos aguardando o elemento aparecer |
| Espera antes do clique | `before` | int/string | Não | Segundos de espera antes de clicar |
| Espera depois do clique | `after` | int/string | Não | Segundos de espera depois de clicar |

**Exemplo JSON (`click_web`, real de produção):**
```json
{
  "father": "click_web",
  "command": "{\"data\":\"//a[contains(text(), 'Todas as Auditorias')]\",\"data_type\":\"xpath\",\"before\":\"5\",\"wait_time\":\"30\",\"after\":\"2\"}",
  "group": "web",
  "id": "a1b2c3d4-0014",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

**Exemplo JSON (`clickWeb`, legado — apenas para manutenção de robôs antigos):**
```json
{
  "father": "clickWeb",
  "command": "btnConfirmar",
  "options": "id",
  "group": "web",
  "id": "a1b2c3d4-0014b",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Upload de Arquivo

**Father:** `upload_file`
**Descrição:** Realiza upload de arquivo para um input do tipo `file`.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Seletor | `data` | string | Sim | Valor do seletor do input |
| Tipo de dado | `data_type` | string | Sim | `name`, `id`, `class`, `xpath`, `tag name` |
| Caminho do arquivo | `file_path` | string | Sim | Caminho local do arquivo |

**Exemplo JSON:**
```json
{
  "father": "upload_file",
  "command": "{\"data\": \"fileInput\", \"data_type\": \"id\", \"file_path\": \"C:/bot/arquivos/relatorio.pdf\"}",
  "group": "web",
  "id": "a1b2c3d4-0015",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Obter Código HTML

**Father:** `getcode`
**Descrição:** Obtém o código-fonte HTML da janela atual do navegador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `getvar` | string | Não | Nome da variável para o HTML |

> ⚠️ Há relato de outro time usando `getcode` com o destino em **`var`** (repetido em `command`),
> ambos com chaves — ex: `"command": "{page_html}", "var": "{page_html}"` — em vez de `getvar`. Pode
> ser uma versão/instalação diferente do Rocketbot. **Confirmar no Studio** (duplo-clique no comando)
> ou testar com `execute_robot` antes de assumir qual campo está correto no seu ambiente: usar o
> campo errado faz a variável ficar vazia sem lançar erro.

**Exemplo JSON:**
```json
{
  "father": "getcode",
  "command": "",
  "getvar": "{html_pagina}",
  "group": "web",
  "id": "a1b2c3d4-0016",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Contar Janelas

**Father:** `countwindow`
**Descrição:** Salva o número de janelas/abas abertas em uma variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Variável | `command` | string | Sim | Nome da variável (sem `{}`) |

**Exemplo JSON:**
```json
{
  "father": "countwindow",
  "command": "qtd_janelas",
  "group": "web",
  "id": "a1b2c3d4-0017",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Fechar Janela

**Father:** `closewindow`
**Descrição:** Fecha uma janela/aba específica pelo título ou por opção (ex: `last`).

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Título da janela | `command` | string | Não | Título da janela a fechar |
| Opção | `options` | string | Não | `last` para a última janela |

**Exemplo JSON:**
```json
{
  "father": "closewindow",
  "command": "",
  "options": "last",
  "group": "web",
  "id": "a1b2c3d4-0018",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Obter Handle da Janela

**Father:** `getWindowHandle`
**Descrição:** Obtém o identificador handle da janela ativa.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `getvar` | string | Não | Nome da variável para o handle |

**Exemplo JSON:**
```json
{
  "father": "getWindowHandle",
  "command": "",
  "getvar": "{handle_janela}",
  "group": "web",
  "id": "a1b2c3d4-0019",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Obter Título da Janela

**Father:** `getWindowTitle`
**Descrição:** Obtém o título da janela/aba ativa do navegador.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Variável resultado | `getvar` | string | Não | Nome da variável para o título |

**Exemplo JSON:**
```json
{
  "father": "getWindowTitle",
  "command": "",
  "getvar": "{titulo_janela}",
  "group": "web",
  "id": "a1b2c3d4-0020",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Mudar para Janela

**Father:** `switchToWindow`
**Descrição:** Muda o foco para outra janela/aba por handle ou índice.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Handle | `command` | string | Não | Handle da janela |
| Opção | `options` | string | Não | `first`, `last`, `2`, `3`, `4` |

**Exemplo JSON:**
```json
{
  "father": "switchToWindow",
  "command": "",
  "options": "last",
  "group": "web",
  "id": "a1b2c3d4-0021",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Mudar de Navegador

**Father:** `switchToNavigator`
**Descrição:** Define um navegador como padrão por seu identificador.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Identificador | `command` | string | Não | Identificador do navegador |
| Opção | `options` | string | Não | `default` |

**Exemplo JSON:**
```json
{
  "father": "switchToNavigator",
  "command": "",
  "options": "default",
  "group": "web",
  "id": "a1b2c3d4-0022",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Maximizar Janela

**Father:** `maximize`
**Descrição:** Maximiza a janela do navegador.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "maximize",
  "command": "",
  "group": "web",
  "id": "a1b2c3d4-0023",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Minimizar Janela

**Father:** `minimize`
**Descrição:** Minimiza a janela do navegador.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "minimize",
  "command": "",
  "group": "web",
  "id": "a1b2c3d4-0024",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Esperar por Objeto

**Father:** `waitforobject`
**Descrição:** Aguarda que um elemento fique visível (ou invisível) na página.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Dado a buscar | `command` | string | Sim | Valor do seletor |
| Tipo de dado | `options` | string | Sim | `name`, `id`, `class`, `xpath`, `tag` |
| Variável resultado | `getvar` | string | Não | Armazena `True`/`False` |

**Exemplo JSON:**
```json
{
  "father": "waitforobject",
  "command": "loading-spinner",
  "options": "id",
  "getvar": "{elemento_visivel}",
  "group": "web",
  "id": "a1b2c3d4-0025",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Esperar Objeto por ID

**Father:** `waitObjectWebById`
**Descrição:** Aguarda um elemento ficar visível buscando pelo atributo `id`.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| ID do elemento | `command` | string | Sim | Valor do id |
| Tempo máx. (seg) | `options` | int | Sim | `1`, `2`, `3`, `5`, `7`, `10`, `15`, `20`, `50`, `90`, `120` |

**Exemplo JSON:**
```json
{
  "father": "waitObjectWebById",
  "command": "btnSalvar",
  "options": 10,
  "group": "web",
  "id": "a1b2c3d4-0026",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Esperar Objeto por Class

**Father:** `waitObjectWebByClass`
**Descrição:** Aguarda um elemento ficar visível buscando pela classe CSS.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Class do elemento | `command` | string | Sim | Nome da classe |
| Tempo máx. (seg) | `options` | int | Sim | `1` a `120` |

**Exemplo JSON:**
```json
{
  "father": "waitObjectWebByClass",
  "command": "modal-dialog",
  "options": 5,
  "group": "web",
  "id": "a1b2c3d4-0027",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Esperar Objeto por LinkText

**Father:** `waitObjectWebByText`
**Descrição:** Aguarda um elemento (link) ficar visível buscando pelo texto do link.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Texto do link | `command` | string | Sim | Texto visível do link |
| Tempo máx. (seg) | `options` | int | Sim | `1` a `120` |

**Exemplo JSON:**
```json
{
  "father": "waitObjectWebByText",
  "command": "Confirmar Pedido",
  "options": 10,
  "group": "web",
  "id": "a1b2c3d4-0028",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```

---

### Esperar Objeto por XPath

**Father:** `waitObjectWebByXPath`
**Descrição:** Aguarda um elemento ficar visível buscando pelo XPath.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| XPath | `command` | string | Sim | Expressão XPath |
| Tempo máx. (seg) | `options` | int | Sim | `1` a `120` |

**Exemplo JSON:**
```json
{
  "father": "waitObjectWebByXPath",
  "command": "//button[contains(@class,'btn-primary')]",
  "options": 15,
  "group": "web",
  "id": "a1b2c3d4-0029",
  "stop_onerror": false,
  "run_onerror": false,
  "stop_robot_onerror": false,
  "run_onerror_robot": "",
  "run_when": "True",
  "mode_live": false,
  "children": [],
  "else": []
}
```


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

### Navegador
| Comando | father | Descrição |
|---------|--------|-----------|
| Abrir navegador | `openbrowser` | Seleciona e abre o navegador |
| Fechar navegador | `killdriver` | Fecha navegador e todas as abas |
| Abrir URL | `openUrl` | Abre URL no navegador |
| Obter URL atual | `get_current_url` | Retorna URL da página carregada |
| Maximizar | `maximize` | Maximiza janela |

### Interação com Elementos
| Comando | father | Descrição |
|---------|--------|-----------|
| Selecionar objeto | `select_object` | Seleciona elemento por XPath/CSS/ID/Name |
| Enviar texto web | `sendkey_web` | Escreve texto no elemento selecionado |
| Clicar no objeto | `click_web` (atual) / `clickWeb` (legado) | Clica no elemento selecionado |
| Obter valor de input | `valueobject` | Extrai valor de um input |
| Extrair texto | `textObject` | Extrai texto de elemento |
| Obter atributo | `get_attribute` | Obtém valor de atributo específico |
| Upload de arquivo | `upload_file` | Faz upload via input[type=file] |
| Mover até elemento | `move_to_element` | Scrolla até elemento |

### Extração de Dados
| Comando | father | Descrição |
|---------|--------|-----------|
| Extrair tabela | `gettable_extend` | Extrai tabela HTML para array |
| Obter código HTML | `getcode` | Obtém HTML da página atual |

### JavaScript
| Comando | father | Descrição |
|---------|--------|-----------|
| Executa JS | `execJs` | Executa JavaScript no navegador |
| Executar arquivo JS | `execJsFile` | Executa arquivo .js |
| Injetar biblioteca JS | `injectjs` | Injeta biblioteca (jQuery, etc.) |

### Janelas e IFrames
| Comando | father | Descrição |
|---------|--------|-----------|
| Mudar para IFRAME | `swichtoframe` | Entra em iframe |
| Mudar para conteúdo padrão | `swichtodefaultcontent` | Sai do iframe |
| Mudar janela | `switchToWindow` | Foca em janela/aba por handle ou índice |
| Fechar janela | `closewindow` | Fecha janela aberta |

### Esperas
| Comando | father | Descrição |
|---------|--------|-----------|
| Esperar pelo objeto | `waitforobject` | Espera elemento ficar visível/invisível |

## Exemplo de Uso

```json
{"father":"openbrowser","command":"openbrowser","browser":"chrome"}
{"father":"openUrl","command":"openUrl","url":"https://sistema.empresa.com/login"}
{"father":"waitforobject","command":"waitforobject","selector":"//input[@id='usuario']","type":"xpath","timeout":"10"}
{"father":"sendkey_web","command":"sendkey_web","selector":"//input[@id='usuario']","type":"xpath","text":"{usuario}"}
{"father":"click_web","command":"click_web","selector":"//button[@type='submit']","type":"xpath"}
```

---

## ✅ Boas Práticas (docs.rocketbot.com/buenas-practicas-en-la-creacion-de-bots)

- **Esperar por Objeto:** use os dois tempos corretamente — "Esperar Antes"/"Esperar Depois" são
  tempos fixos opcionais (manter entre 2 e 5 segundos); "Esperar máx" é variável e **obrigatório**,
  e deve ser maior que os tempos fixos. Encadeie sempre um `evaluateIf` após o `waitforobject` para
  decidir o fluxo a partir do retorno `True`/`False` — nunca assuma que o elemento apareceu.
- **Fechar o navegador:** sempre adicionar `killdriver` ao final do fluxo (mesmo em caminhos de
  erro/`trycatch`/`else`), para liberar recursos e matar o processo do driver.
- **Trocar de janela:** após `switchToWindow`, valide com `waitforobject` + `evaluateIf` que a nova
  janela/página carregou antes de continuar interagindo.
- **URL em variável:** evite fixar a URL diretamente no `openUrl`/`openbrowser` — armazene em
  variável (idealmente lida de um arquivo de configuração) para facilitar mudanças sem editar o robô.
- **Atualizar o webdriver:** sempre que o navegador (Chrome/Firefox/Edge) for atualizado, baixar o
  driver correspondente em https://www.seleniumhq.org/download/ e substituir em
  `Rocketbot/drivers/{SO}/{browser}` — drivers desatualizados são causa comum de falha silenciosa.
- **Não usar Sleep fixo** (`wait` do grupo system) para aguardar elementos web — prefira sempre
  `waitforobject`.
- **`click_web` é a forma atual** (ver seção acima) — evite gerar `clickWeb` (legado) em robôs novos.

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.
> Ao usar comandos deste grupo, registre observações, erros encontrados e boas práticas descobertas.

### Padrões Observados
- [2026-06-28] `openbrowser`: campo `option` = navegador (`"chrome"`), campo `command` = JSON string `{"url":"","id_driver":"","profile":""}`. Confirmado abrindo o comando real no Studio (robô `treinamentoClaude`).
- [2026-06-28] `waitforobject`: `command` precisa ser JSON `{"object":"<seletor>","wait_time":"<seg>","wait_for":"present"}` — passar plain string causa `JSONDecodeError`. Resultado sai em `getvar`, não em `result`.
- [2026-06-28] `valueobject`/`textObject`: resultado sai em `getvar` (confirmado lendo o valor `5.18` de um input de cotação de moeda no Google).
- [2026-06-28] Comandos deste grupo (`click_web`, `valueobject`, `textObject`, `waitforobject`) funcionam normalmente mesmo quando o navegador foi aberto pelo módulo `chrome_undetected` em vez de `openbrowser` nativo — operam sobre o mesmo webdriver ativo. Ver `../rocketbot-chrome-undetected/SKILL.md`.

### Erros Comuns e Soluções
- [2026-06-28] `openbrowser` com `command:"chrome"` (string simples) → `JSONDecodeError: Expecting value: line 1 column 1 (char 0)` → mover o navegador para `option` e deixar `command` como JSON `{"url":"","id_driver":"","profile":""}`.
- [2026-06-28] `waitforobject` com `command` igual ao seletor puro (sem JSON) → mesmo `JSONDecodeError`. Depois de corrigir o JSON, erros progressivos `KeyError: 'object'` → `KeyError: 'wait_for'` → `KeyError: 'wait_time'` indicam exatamente quais chaves faltam no JSON.
- [2026-06-28] Acessar `google.com` direto via `openbrowser` (Selenium puro) em sessão anônima é detectado como bot pelo Google de forma intermitente (~50% das execuções), retornando página de reCAPTCHA em vez do resultado da busca — não é bug do robô. Solução: usar o módulo `chrome_undetected` para abrir o navegador (ver `../rocketbot-chrome-undetected/SKILL.md`).

### Melhores Práticas
- [2026-06-28] Antes de montar um robô completo com comandos deste grupo, testar 1-2 comandos por vez via `execute_robot` + `get_last_logs`, ou usar o picker visual do Studio ("Selecione o objeto") para gerar o JSON correto automaticamente em vez de adivinhar.

### Histórico de Versões da Skill
- [2026-06-28] Adicionado aviso de campos confirmados (`option`/`getvar`/JSON em `command`) após validação real no projeto Cotacao_Dolar (PrimeiroTeste).
