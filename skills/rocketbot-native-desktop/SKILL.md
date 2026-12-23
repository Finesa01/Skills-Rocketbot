---
name: rocketbot-native-desktop
description: Referência dos comandos nativos do grupo desktop no Rocketbot Studio. Use quando o bot precisar controlar
  o mouse (mover, clicar, scroll), capturar screenshot, exibir alertas/notificações do sistema, e enviar teclas
  globais para o foco ativo. Para automação de janelas Windows específicas (com selector XML), prefira o grupo windows.
  Para automação baseada em imagem, use o grupo virtual.
---

# Comandos Nativos: Desktop

Grupo: `desktop` | Total: 9 comandos

Controle de mouse, teclado global, captura de tela e notificações para automação de área de trabalho.

**⚠️ Boa prática (docs.rocketbot.com):** `mouseMoveTo`/`MouseClick` por coordenadas fixas são para
automação **Desktop**, nunca para fluxos **Web** (em Web, usar `click_web`/`sendkey_web` do grupo
`native-web`). Quando possível, prefira o comando "Click en Imagen" do grupo `virtual` em vez de
coordenadas fixas — ele busca o elemento em toda a tela e se adapta a mudanças de posição.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<valor>",
  "group": "desktop",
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

### Mover Mouse

**Father:** `mouseMoveTo`
**Descrição:** Move o cursor do mouse para uma posição específica da tela (coordenadas absolutas).

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Posição | `command` | string | Sim | Coordenadas no formato `x,y` (ex: `500,300`) |

**Exemplo JSON:**
```json
{
  "father": "mouseMoveTo",
  "command": "960,540",
  "group": "desktop",
  "id": "g1h2i3j4-0001",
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

### Scroll do Mouse

**Father:** `scroll`
**Descrição:** Executa scroll com o mouse N vezes na posição atual.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Quantidade de cliques | `command` | string/int | Sim | Número de "cliques" de scroll (negativo = para baixo) |

**Exemplo JSON:**
```json
{
  "father": "scroll",
  "command": "5",
  "group": "desktop",
  "id": "g1h2i3j4-0002",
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

### Obter Posição do Mouse

**Father:** `getmousepos`
**Descrição:** Aguarda N segundos e captura a posição atual do mouse, salvando em variável.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Segundos de espera | `seconds` | int | Não | Tempo antes de capturar a posição |
| Variável resultado | `result` | string | Não | Variável para armazenar `x,y` |

**Exemplo JSON:**
```json
{
  "father": "getmousepos",
  "command": "{\"seconds\": 3, \"result\": \"{posicao_mouse}\"}",
  "group": "desktop",
  "id": "g1h2i3j4-0003",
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

### Clique do Mouse

**Father:** `MouseClick`
**Descrição:** Clica com o botão do mouse na posição atual do cursor.

**Parâmetros:**
| Parâmetro | ID (`options` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Botão | `options` | string | Não | `left` (padrão), `right`, `middle` |

**Exemplo JSON:**
```json
{
  "father": "MouseClick",
  "command": "",
  "options": "left",
  "group": "desktop",
  "id": "g1h2i3j4-0004",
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

### Alerta (Caixa de Mensagem)

**Father:** `alert`
**Descrição:** Exibe uma caixa de diálogo com mensagem (bloqueia até o usuário fechar).

**⚠️ Boa prática (docs.rocketbot.com):** use `alert` apenas durante o desenvolvimento/depuração.
Remova-o antes de subir o robô para produção — ele pausa toda a execução até alguém aceitar
manualmente a caixa, o que trava robôs não-supervisionados (ex: `notify`, que não bloqueia, é a
alternativa adequada para produção).

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Mensagem | `command` | string | Sim | Texto a exibir na caixa de alerta |

**Exemplo JSON:**
```json
{
  "father": "alert",
  "command": "Processamento concluído! Total de registros: {total_registros}",
  "group": "desktop",
  "id": "g1h2i3j4-0005",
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

### Notificação do Sistema

**Father:** `notify`
**Descrição:** Gera uma notificação toast do sistema operacional com ícone, título e mensagem.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Ícone PNG/JPG | `icon` | string | Não | Caminho do arquivo de ícone |
| Título | `title` | string | Sim | Título da notificação |
| Mensagem | `message` | string | Sim | Corpo da notificação |

**Exemplo JSON:**
```json
{
  "father": "notify",
  "command": "{\"icon\": \"C:/bot/assets/icone.png\", \"title\": \"Rocketbot\", \"message\": \"Robô finalizado com sucesso!\"}",
  "group": "desktop",
  "id": "g1h2i3j4-0006",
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

### Captura de Tela

**Father:** `getscreenshot`
**Descrição:** Tira uma screenshot de toda a tela e salva como arquivo PNG/JPG.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Caminho de destino | `path` | string | Sim | Onde salvar a imagem (`.png` ou `.jpg`) |

**Exemplo JSON:**
```json
{
  "father": "getscreenshot",
  "command": "{\"path\": \"C:/bot/evidencias/screen_{data_hoje}.png\"}",
  "group": "desktop",
  "id": "g1h2i3j4-0007",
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

### Enviar Teclas (novo)

**Father:** `send_keys`
**Descrição:** Envia texto e/ou tecla especial para o elemento em foco. Suporta repetição.

**Parâmetros (form):**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto | `text` | string | Não | Texto a digitar |
| Chave especial | `key` | string | Não | Ex: `ENTER`, `TAB`, `F5`, `CONTROL`, etc. |
| Repetir | `repeat` | int | Não | Número de repetições (padrão: 1) |

**Chaves especiais disponíveis:** `ADD`, `ALT`, `ARROW_DOWN`, `ARROW_LEFT`, `ARROW_RIGHT`, `ARROW_UP`, `BACKSPACE`, `CONTROL`, `DELETE`, `DOWN`, `END`, `ENTER`, `ESCAPE`, `F1`–`F12`, `HOME`, `INSERT`, `LEFT`, `LEFT_CONTROL`, `LEFT_SHIFT`, `NUMPAD0`–`NUMPAD9`, `PAGE_DOWN`, `PAGE_UP`, `RETURN`, `RIGHT`, `SHIFT`, `SPACE`, `TAB`, `UP`

**⚠️ Boas práticas (docs.rocketbot.com):**
- Não usar em fluxos **Web** — usar `sendkey_web` (grupo `web`) em vez disso.
- Não usar em aplicativos **Office** — usar os menus/módulos específicos (ex: `AdvancedExcel`, `MicrosoftWord`).
- Sintaxe alternativa de texto livre aceita por este comando: concatenar texto e tecla com
  `"texto+{tecla}"`, ou repetir uma tecla N vezes com `"{tecla}*N"` (equivalente ao parâmetro `repeat`).

**Exemplo JSON:**
```json
{
  "father": "send_keys",
  "command": "{\"text\": \"{cpf_cliente}\", \"key\": \"TAB\", \"repeat\": 1}",
  "group": "desktop",
  "id": "g1h2i3j4-0008",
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

### Enviar Tecla (legado)

**Father:** `sendKey`
**Descrição:** Envia texto e uma tecla especial para a janela em foco (versão legada do `send_keys`).

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Texto | `command` | string | Não | Texto a digitar |
| Tecla especial | `options` | string | Não | `ENTER`, `TAB`, `ESCAPE`, etc. |

**Exemplo JSON:**
```json
{
  "father": "sendKey",
  "command": "{valor_pesquisa}",
  "options": "ENTER",
  "group": "desktop",
  "id": "g1h2i3j4-0009",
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

| Comando | father | Descrição |
|---------|--------|-----------|
| Mova o Mouse | `mouseMoveTo` | Move o mouse para uma posição (x, y) |
| Mouse Scroll | `scroll` | Faz scroll no mouse N cliques |
| Obter coordenadas do Mouse | `getmousepos` | Obtém a posição atual do mouse |
| Mouse Clique | `MouseClick` | Clica onde o mouse está posicionado |
| Alerta | `alert` | Mostra uma janela de mensagem de alerta |
| Notificação | `notify` | Gera uma notificação do sistema |
| Captura de Tela | `getscreenshot` | Obtém captura de tela completa |
| Enviar chave (texto) | `send_keys` | Escreve texto sobre o input em foco |
| Enviar tecla | `sendKey` | Envia tecla especial para janela em foco |

## Parâmetros Comuns

- `x`, `y` — Coordenadas em pixels
- `text` — Texto ou tecla a enviar
- `path` — Caminho para salvar screenshot
- `var_` — Variável para resultado

## Exemplo de Uso

```json
{"father":"getscreenshot","command":"getscreenshot","path":"C:/temp/tela.png","var_":"{img}"}
{"father":"MouseClick","command":"MouseClick","button":"left","clicks":1}
```

---

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.
> Ao usar comandos deste grupo, registre observações, erros encontrados e boas práticas descobertas.

### Padrões Observados
<!-- [DATA] - [Observação sobre comportamento ou padrão de uso] -->
_(vazio — será preenchido com o uso)_

### Erros Comuns e Soluções
<!-- [DATA] - [Erro] → [Solução] -->
_(vazio — será preenchido com o uso)_

### Melhores Práticas
<!-- [DATA] - [Dica ou boa prática descoberta] -->
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
<!-- [DATA] - [O que mudou nesta skill] -->
_(vazio — será preenchido com o uso)_
