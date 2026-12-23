---
name: rocketbot-keyboard
description: Referência de comandos do módulo Rocketbot Keyboard_. Use quando o bot precisar enviar teclas ou combinações
  de teclas ao sistema operacional, como Alt+Tab, Ctrl+C, Enter, F-keys, capturar teclas pressionadas pelo usuário
  ou enviar texto caractere por caractere. Inclui todos os parâmetros e estrutura JSON de cada comando.
---

# Módulo: Keyboard_

**Versão:** 2.0.5 | **Plataformas:** Windows (Get keys e Send key: também Docker)

Módulo para realizar diferentes ações relacionadas com o teclado. Permite enviar combinações, repetir teclas e capturar entrada do teclado.

## Estrutura de Comando (padrão módulo)

Todo comando de módulo segue esta estrutura no JSON do Rocketbot:
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Keyboard_\",\"module\":\"<fn>\",\"<param_id>\":\"<value>\"}",
  "module": "<fn>",
  "group": "scripts"
}
```

## Comandos Disponíveis

### Enviar Combinacoes

**Função:** `sendKey`

**Descrição:** Envia teclas predefinidas (combinações como Alt+Tab, Ctrl+C, etc.).

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Ação | `key_` | select | Sim | Combinação a enviar: `alt_tab`, `win`, `wind`, `winr`, `wine`, `ctrlc`, `ctrlv`, `ctrla`, `ctrle`, `ctrlb`, `ctrlg`, `contextual`, `ctrl_press`, `ctrl_release`, `alt_press`, `alt_release`, `shift_press`, `shift_release`, entre outros |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Keyboard_\",\"module\":\"sendKey\",\"key_\":\"ctrlc\"}",
  "module": "sendKey",
  "group": "scripts"
}
```

---

### Repetir a chave

**Função:** `repeat_key`

**Descrição:** Envia uma tecla e o número de repetições.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Tecla | `key_` | select | Sim | Tecla a repetir: `backspace`, `enter`, `escape`, `tab`, `delete`, `f1`-`f12`, `up`, `down`, `left`, `right`, `page_up`, `page_down`, `home`, `end`, `space`, etc. |
| Repetir | `repeat` | input | Sim | Número de repetições |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Keyboard_\",\"module\":\"repeat_key\",\"key_\":\"tab\",\"repeat\":\"3\"}",
  "module": "repeat_key",
  "group": "scripts"
}
```

---

### Obter combinação de teclas

**Função:** `get`

**Descrição:** Aguarda até que o usuário pressione uma tecla ou combinação e a armazena em uma variável.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Resultado | `result` | input | Sim | Variável onde salvar a tecla pressionada |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Keyboard_\",\"module\":\"get\",\"result\":\"tecla_pressionada\"}",
  "module": "get",
  "group": "scripts"
}
```

---

### Enviar tecla

**Função:** `send`

**Descrição:** Comando para enviar texto e/ou tecla quando o comando nativo falhar. Se desejar escrever em maiúsculo, a tecla de bloqueio de maiúsculas deve estar desativada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Texto | `text` | input | Não | Texto a digitar |
| Tecla | `key_` | select | Não | Tecla a pressionar após o texto |
| Tempo entre caracteres | `sleep` | input | Não | Tempo de espera entre caracteres (segundos) |

**Exemplo JSON:**
```json
{
  "father": "module",
  "command": "{\"module_name\":\"Keyboard_\",\"module\":\"send\",\"text\":\"usuario@email.com\",\"key_\":\"tab\",\"sleep\":\"0.05\"}",
  "module": "send",
  "group": "scripts"
}
```

## 📦 Metadados do Módulo (Marketplace)
- **Versão:** 2.0.5
- **Autor:** Marcela Vergara
- **Repositório:** https://github.com/rocketbot-cl/Keyboard_
- **Market:** https://market.rocketbot.com/module/Keyboard_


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
