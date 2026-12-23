---
name: rocketbot-native-scripts
description: Referência dos comandos nativos do grupo scripts no Rocketbot Studio. Use quando o bot precisar executar
  código Python (inline ou arquivo), chamar outros robôs Rocketbot (por nome no DB ou arquivo JSON), retornar dados
  ao robô pai, ou parar a execução (stop/stop_all). Este é o grupo para lógica complexa e orquestração de sub-robôs.
---

# Comandos Nativos: Scripts

Grupo: `scripts` | Total: 9 comandos disponíveis

Execução de scripts Python, chamada de sub-robôs, retorno de valores e controle de parada.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "scripts",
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

### Executar Arquivo Python

**Father:** `execPython`
**Descrição:** Executa um arquivo `.py` com as bibliotecas básicas e RPA disponíveis.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Caminho do arquivo PY | `command` | string | Sim | Caminho completo do arquivo Python |

**Exemplo JSON:**
```json
{
  "father": "execPython",
  "command": "C:/bot/scripts/processar_dados.py",
  "group": "scripts",
  "id": "e1f2a3b4-0001",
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

> ⚠️ **Armadilha crítica de escopo (closures quebradas):** O Rocketbot executa o arquivo `.py` de um jeito que separa o namespace `globals` do `locals` (equivalente a `exec(codigo, globals_dict, locals_dict)` com dois dicts diferentes). Isso é **transparente para código no nível superior do script** (instruções diretas, fora de qualquer `def`), mas **quebra qualquer função (`def`) que referencie outra variável ou função definida no nível superior do mesmo arquivo**, mesmo que o código seja Python perfeitamente válido fora do Rocketbot.
>
> **Sintoma:** `NameError: name 'xxx' is not defined`, apontando para uma variável/função que claramente está definida em outro ponto do mesmo arquivo, ANTES da função que falhou.
>
> **Por que acontece:** quando uma função é definida via `def` durante a execução do script, seu atributo `__globals__` é fixado no dict de *globals* do `exec`, não no de *locals*. Atribuições simples (`var = valor`) e outras `def` no nível superior do script vão para o dict de *locals*. Logo, quando a função criada tenta resolver um nome livre (uma variável ou outra função do script que não é parâmetro/local dela), ela só procura em `__globals__` — e não encontra, pois o valor está no dict de *locals*.
>
> **Como diagnosticar:** se o erro `NameError` ocorre só quando uma função X é chamada (e não quando a mesma variável é usada diretamente no fluxo principal do script), é esse problema. Bibliotecas importadas (`import x`) parecem não sofrer o mesmo efeito na prática — o problema afeta variáveis e funções **definidas pelo próprio script**.
>
> **Correção robusta:** não dependa de closures/escopo léxico para acessar variáveis ou chamar outras funções do script de dentro de uma função. Passe tudo explicitamente:
> - Variáveis de configuração → parâmetro com valor padrão, vinculado no momento da definição da função: `def minha_func(tempo_espera=tempo_espera_global): ...`
> - Outras funções do script chamadas internamente → também como parâmetro com default: `def minha_func(driver, validar=validar_sessao): validar(driver)`
>
> Como valores-padrão de parâmetros são avaliados **uma única vez**, no momento em que a instrução `def` é executada (no mesmo escopo onde a variável já é visível), o valor é "congelado" dentro do objeto função — eliminando qualquer dependência de lookup em tempo de chamada. Essa é a forma mais segura de contornar o comportamento, independente da causa exata na implementação do Rocketbot.
>
> **Exemplo prático (errado vs. corrigido):**
> ```python
> # ERRADO — falha com NameError ao chamar enviar_alerta() dentro de processar()
> limite = 100
> def enviar_alerta(msg):
>     print(msg)
> def processar(valor):
>     if valor > limite:        # NameError: name 'limite' is not defined
>         enviar_alerta("acima do limite")  # NameError: name 'enviar_alerta' is not defined
>
> # CORRIGIDO — defaults vinculados na definição, sem depender de escopo externo
> limite = 100
> def enviar_alerta(msg):
>     print(msg)
> def processar(valor, limite=limite, enviar_alerta=enviar_alerta):
>     if valor > limite:
>         enviar_alerta("acima do limite")
> ```

---

### Executar Python Inline

**Father:** `execScriptPython`
**Descrição:** Executa código Python diretamente como string inline. Tem acesso às funções `GetVar()`, `SetVar()` e bibliotecas RPA.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Código Python | `command` | string | Sim | Código Python a executar (multilinha) |

**Funções disponíveis no contexto Python:**
- `GetVar("nome_variavel")` — obtém valor de variável do robô
- `SetVar("nome_variavel", valor)` — define valor de variável do robô

> **Importante:** Quando usar `GetVar` para listas/dicts, o retorno pode ser string — use `ast.literal_eval` para converter.

**Exemplo JSON (processamento de lista):**
```json
{
  "father": "execScriptPython",
  "command": "import ast\nlista = GetVar('dados_raw')\nif isinstance(lista, str):\n    lista = ast.literal_eval(lista)\ntotal = sum([float(item['valor']) for item in lista])\nSetVar('total_calculado', total)",
  "group": "scripts",
  "id": "e1f2a3b4-0002",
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

**Exemplo JSON (chamada de API REST):**
```json
{
  "father": "execScriptPython",
  "command": "import requests, json\ntoken = GetVar('token_api')\nurl = GetVar('url_api')\nheaders = {'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'}\nresp = requests.get(url, headers=headers, timeout=30)\nSetVar('resposta_api', resp.text)\nSetVar('status_api', resp.status_code)",
  "group": "scripts",
  "id": "e1f2a3b4-0003",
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

### Executar Robô do Banco de Dados

**Father:** `execRocketBotDB`
**Descrição:** Executa um script/robô Rocketbot salvo no banco de dados pelo nome.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Nome do robô | `command` | string | Sim | Nome exato do robô no banco de dados |

**Exemplo JSON:**
```json
{
  "father": "execRocketBotDB",
  "command": "SubRobo_ValidarDados",
  "group": "scripts",
  "id": "e1f2a3b4-0004",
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

### Executar Robô DB com Expose (retorno)

**Father:** `execRocketBotDBExpose`
**Descrição:** Executa um robô do banco de dados e captura seu retorno em uma variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Nome do robô | `command` | string | Sim | Nome do robô no banco de dados |
| Variável resultado | `options` | string | Não | Nome da variável para o retorno |

**Exemplo JSON:**
```json
{
  "father": "execRocketBotDBExpose",
  "command": "SubRobo_BuscarCliente",
  "options": "dados_cliente",
  "group": "scripts",
  "id": "e1f2a3b4-0005",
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

### Retornar Informação ao Robô Pai

**Father:** `return`
**Descrição:** Retorna um valor ao robô que chamou este (pai). Usado em sub-robôs.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Dados | `command` | string | Sim | Valor ou variável a retornar |

**Exemplo JSON:**
```json
{
  "father": "return",
  "command": "{resultado_processamento}",
  "group": "scripts",
  "id": "e1f2a3b4-0006",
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

### Parar Este Robô

**Father:** `stop`
**Descrição:** Para o script/robô atual imediatamente.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "stop",
  "command": "",
  "group": "scripts",
  "id": "e1f2a3b4-0007",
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

### Parar Tudo e Sair

**Father:** `stop_all`
**Descrição:** Para todos os robôs em execução e encerra completamente.

**Parâmetros:** Nenhum

**Exemplo JSON:**
```json
{
  "father": "stop_all",
  "command": "",
  "group": "scripts",
  "id": "e1f2a3b4-0008",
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

> **Comandos não encontrados no catálogo:** `execvba` (VBA script), `execps1` (PowerShell), `execRocketBot` (JSON file) — podem estar disponíveis em versões específicas do Rocketbot.


---

## 📋 Referência Rápida de Comandos (consolidado de Rodolfo)

 Disponíveis

| Comando | father | Descrição |
|---------|--------|-----------|
| Executar arquivo Python | `execPython` | Executa arquivo .py com bibliotecas RPA |
| Execute Python inline | `execScriptPython` | Executa código Python diretamente |
| Executa JSON RocketBot | `execRocketBot` | Executa arquivo .json exportado do Rocketbot |
| Executar VBScript | `execvba` | Abre e executa arquivo .vbs |
| Executar PowerShell | `execps1` | Abre e executa arquivo .ps1 |
| Executa script do DB | `execRocketBotDB` | Executa script Rocketbot salvo no banco |
| Execute robô (expose) | `execRocketBotDBExpose` | Executa robôs expostos no banco |
| Parar este robô | `stop` | Para o script atual |
| Parar tudo e Sair | `stop_all` | Para tudo e sai do Rocketbot |

## Parâmetros Comuns
- `path` — Caminho do arquivo a executar
- `args` — Argumentos a passar
- `var_` — Variável para resultado

## Exemplo de Uso

```json
{"father":"execScriptPython","command":"execScriptPython","code":"result = int({valor_a}) + int({valor_b})","var_":"{soma}"}
{"father":"execps1","command":"execps1","path":"C:/scripts/limpar_temp.ps1"}
```

---

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.
> Ao usar comandos deste grupo, registre observações, erros encontrados e boas práticas descobertas.

### Padrões Observados
- 2026-06-25 - `execPython` executa o `.py` de forma que separa `globals`/`locals` do `exec`. Código direto no nível superior do arquivo (fora de qualquer `def`) resolve nomes normalmente; código dentro de `def` perde acesso a variáveis e funções definidas no nível superior do mesmo arquivo, pois `func.__globals__` aponta para o dict de globals, não o de locals onde essas definições realmente foram armazenadas.
- 2026-06-25 - O mesmo problema afeta **classes de exceção importadas** quando usadas em `except NomeDaExcecao:` dentro de uma função — não só variáveis e outras funções do script. Ex.: `from selenium.common.exceptions import NoSuchElementException` no topo do arquivo, usada em `except NoSuchElementException:` dentro de uma função, causa `NameError: name 'NoSuchElementException' is not defined` — mas só na primeira vez que aquela função específica é de fato chamada (o bug é "silencioso" até o caminho de código ser exercitado).
- 2026-06-25 - O mesmo problema afeta **list/dict/set comprehensions e generator expressions, mesmo fora de qualquer `def`**. Em Python 3, toda comprehension cria um escopo de função implícito internamente. Uma linha como `lista_x = [item for item in lista_x if item[0] != variavel_externa]`, escrita direto no corpo do script (nível superior, fora de `def`), sofre a mesma separação `globals`/`locals` para `variavel_externa` — gera `NameError`, mesmo que `variavel_externa` seja perfeitamente acessível em código não-comprehension no mesmo bloco.
- 2026-06-25 - O mesmo problema afeta **módulos importados** (não só exceções) dentro de uma função, de forma **imprevisível**: num caso real, uma função usava `By`, `WebDriverWait`, `EC`, `sleep`, `random` (todos top-level imports) sem erro nenhum, mas falhou especificamente em `csv.writer(...)` com `NameError: name 'csv' is not defined`. Não há uma regra clara de QUAIS nomes vão falhar — alguns "funcionam por sorte" no mesmo bloco onde outros falham.

### Erros Comuns e Soluções
- 2026-06-25 - `NameError: name 'xxx' is not defined` ao chamar uma função que referencia uma variável/função do nível superior do script, mesmo a variável/função estando claramente definida acima no arquivo → Reescrever a função para receber a variável/função como parâmetro com valor padrão (ex.: `def f(driver, cfg=cfg, validar=validar_sessao):`), pois defaults são avaliados uma única vez na definição e ficam presos ao objeto função, sem depender de lookup de escopo em tempo de chamada.
- 2026-06-25 - `NameError: name 'NoSuchElementException' is not defined` (ou qualquer outra classe importada) dentro de um `except` em uma função → mesmo tratamento: `def f(driver, NoSuchElementException=NoSuchElementException): ... except NoSuchElementException: ...`.
- 2026-06-25 - Um robô `execPython` que usa Selenium e bate em um `TimeoutException`/`InvalidSessionIdException` inesperado (ex.: elemento não apareceu a tempo, sessão do navegador caiu) pode **encerrar o script inteiro** se essa exceção não for capturada localmente em algum `try/except` — ela propaga até o handler de mais alto nível, que normalmente faz `print(erro); raise`, matando o processo. → Envolver o corpo principal do script (ex.: o loop `while` que mantém o robô vivo) em um `try/except` próprio que capture qualquer exceção, logue, e force o reinício do ciclo (novo login/nova tentativa) em vez de deixar propagar.
- 2026-06-25 - **Lição de Selenium/web scraping (não específica do Rocketbot, mas recorrente em portais corporativos antigos):** botões de navegação em grids ASP.NET WebForms antigas frequentemente são `<input type="submit">` ou `<button>` com `font-family: Webdings` (ou Wingdings) — o `value`/texto é um caractere/número qualquer (ex.: `"4"`) que só faz sentido visualmente por causa da fonte de ícones; não é um link `<a>` com texto literal como `">"` ou `"Próximo"`. Um seletor que procura por texto visível (`contains(text(), '>')`) nunca encontra esse tipo de botão e falha silenciosamente (sem exception, apenas "elemento não encontrado" → lógica de "não há próxima página" disparada incorretamente desde a primeira tentativa). → Sempre inspecionar o HTML real (`driver.page_source` ou `elemento.get_attribute('outerHTML')`) antes de assumir a estrutura de um controle de paginação/navegação por aparência visual; localizar pelo `id` do elemento, não pelo texto renderizado. Validado no robô `eFornecedores` (botão `ctlLoadedControl_btnProximo`, portal e-Fornecedores da Usiminas).
- 2026-06-25 - Num robô que processa uma lista de itens em loop (ex.: motoristas, pedidos), se o tratamento de erro de um item específico (`except` em torno do processamento) **não remove o item da lista nem registra a falha**, o robô encontra o mesmo item de novo no próximo ciclo e repete o mesmo erro indefinidamente — sintoma visível: "robô preso em loop, nunca avança, nunca processa nada". → Todo `except` que envolve o processamento de um item de uma lista de trabalho deve sempre (a) remover o item da lista ativa e (b) registrar a falha em algum lugar (arquivo de log/CSV de erros), mesmo quando o erro é técnico (timeout, elemento não encontrado) e não uma regra de negócio.
- 2026-06-25 - Um CSV cujo cabeçalho usa um delimitador diferente do usado nas linhas de dados (ex.: cabeçalho com `;` mas dados com `,`) faz o `csv.reader` (delimitador `,` por padrão) não conseguir separar a linha de cabeçalho em colunas — ela vira uma lista de 1 elemento só, e se o código não pular explicitamente a primeira linha, o cabeçalho é tratado como um registro de dados válido (porém malformado), causando `IndexError` adiante ao tentar acessar colunas que não existem.

### Melhores Práticas
- 2026-06-25 - Ao escrever scripts `.py` longos para `execPython` no Rocketbot, evite estruturar como "várias funções `def` que se chamam e compartilham variáveis de configuração do topo do arquivo" (padrão comum em Python puro). Prefira: (a) manter a lógica principal em um único bloco de fluxo (sem `def` aninhado) sempre que possível, ou (b) quando funções forem necessárias, vincular explicitamente toda dependência externa via parâmetros com default no momento da definição.
- 2026-06-25 - Esse comportamento foi validado em um robô real (`eFornecedores`, projeto FasiTransportes) que usa `undetected_chromedriver` + Selenium: o script rodava various etapas com sucesso (login, navegação) até a primeira função `def` que referenciava uma variável de configuração do topo do arquivo — só ali o `NameError` aparecia, confirmando que não é um erro de digitação ou de `GetVar`, e sim do modelo de execução do Rocketbot.
- 2026-06-25 - Trate qualquer nome do topo do arquivo (variável, função, classe de exceção importada, **ou módulo importado**) referenciado dentro de uma função OU de uma comprehension fora de função como suspeito até prová-lo testado especificamente naquele ponto — o bug só aparece quando o caminho de código que usa o nome é realmente executado, então testes parciais podem dar falsa sensação de segurança.
- 2026-06-25 - Para robôs Selenium de longa duração via `execPython`, sempre envolver o loop principal (o que mantém o robô vivo enquanto houver trabalho pendente) em `try/except` próprio, distinto dos `try/except` internos de cada sub-etapa. Sem isso, uma única exceção transitória do Selenium (comum em automações web de longa duração) encerra o robô por completo em vez de apenas forçar uma nova tentativa.
- 2026-06-25 - Ao instrumentar um robô para diagnóstico, escrever logs em arquivo (não depender só de `print()`) — em `execPython` no Rocketbot, a saída de `print()` não fica visível nas ferramentas de consulta de log do framework (só erros não-capturados aparecem lá). Um arquivo `debug_xxx.txt`/`status_xxx.txt` gravado pelo próprio script, limpo a cada execução, é a forma confiável de observar o que aconteceu sem precisar de screenshot da automação.
- 2026-06-25 - Páginas de bloqueio/verificação tipo "captcha de espera" (que se resolvem sozinhas, sem interação humana, diferente de reCAPTCHA/hCaptcha interativo) podem ser tratadas com o mesmo mecanismo de detecção por título + refresh periódico usado para violações de acesso — vale generalizar a lista de palavras-chave de detecção (sem assumir um único texto fixo) para cobrir variações que o portal pode usar.

### Histórico de Versões da Skill
- 2026-06-25 - Adicionada seção de alerta sobre quebra de closures em `execPython` (separação globals/locals), com exemplo de código errado vs. corrigido.
- 2026-06-25 - Estendido para cobrir classes de exceção importadas usadas em `except` dentro de funções, e adicionada recomendação de `try/except` no loop principal para evitar que exceções transitórias do Selenium encerrem o robô inteiro.
- 2026-06-25 - Estendido para cobrir comprehensions no nível superior do script (sem `def`) e módulos importados dentro de funções; adicionadas lições sobre tratamento de erro em loops de processamento de listas, CSVs com delimitador inconsistente no cabeçalho, e logging em arquivo em vez de `print()` para diagnóstico em `execPython`.
