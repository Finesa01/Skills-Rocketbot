---
name: rocketbot-native-virtual
description: 'Referência dos comandos nativos do grupo virtual no Rocketbot Studio. Use quando o bot precisar automatizar
  por reconhecimento de imagem na tela: clicar em imagem, mover para imagem, arrastar para imagem, verificar se
  imagem existe, extrair texto via OCR de imagem, ou aguardar imagem aparecer. Ideal para sistemas legados ou interfaces
  sem seletor acessível. Requer que a imagem de referência seja capturada previamente.'
---

## Rutas portables

`{ROCKETBOT_ROOT}` representa la carpeta real de Rocketbot que se haya verificado en el entorno de destino. Sustitúyelo antes de usar los ejemplos. La estructura mostrada procede del documento original y puede variar entre versiones; el marcador no confirma una ruta actual.

# Comandos Nativos: Virtual

Grupo: `virtual` | Total: 6 comandos

Automação baseada em reconhecimento de imagem (template matching) e OCR para interfaces sem seletores acessíveis.

## Estrutura de Comando Nativo

```json
{
  "father": "<father_id>",
  "command": "<caminho da imagem de referência>",
  "options": "<posição de clique>",
  "group": "virtual",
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

## Posições Disponíveis (options)

- `Center` — Centro da imagem encontrada
- `Top` — Topo
- `Center Top` — Centro topo
- `Right` — Direita
- `Center Right` — Centro direita
- `Bottom` — Base
- `Center Bottom` — Centro base
- `Left` — Esquerda
- `Center Left` — Centro esquerda

---

## Comandos

### Clicar na Imagem

**Father:** `clickimage`
**Descrição:** Busca uma imagem de referência na tela e clica na posição especificada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem referência | `command` | string | Sim | Caminho da imagem PNG/JPG de referência |
| Posição de clique | `options` | string | Sim | `Center`, `Top`, `Right`, `Bottom`, `Left`, etc. |

**Exemplo JSON:**
```json
{
  "father": "clickimage",
  "command": "C:/bot/imagens/botao_confirmar.png",
  "options": "Center",
  "group": "virtual",
  "id": "j1k2l3m4-0001",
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

### Mover para Imagem

**Father:** `move_to`
**Descrição:** Move o ponteiro do mouse para uma posição específica de uma imagem encontrada na tela.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem referência | `command` | string | Sim | Caminho da imagem de referência |
| Posição | `options` | string | Sim | Posição relativa à imagem encontrada |

**Exemplo JSON:**
```json
{
  "father": "move_to",
  "command": "C:/bot/imagens/icone_menu.png",
  "options": "Center",
  "group": "virtual",
  "id": "j1k2l3m4-0002",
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

### Arrastar para Imagem

**Father:** `drag_to`
**Descrição:** Clica e mantém pressionado na posição atual do mouse, arrastando até a posição da imagem encontrada.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem destino | `command` | string | Sim | Caminho da imagem de destino do arraste |
| Posição | `options` | string | Sim | Posição relativa à imagem destino |

**Exemplo JSON:**
```json
{
  "father": "drag_to",
  "command": "C:/bot/imagens/area_destino.png",
  "options": "Center",
  "group": "virtual",
  "id": "j1k2l3m4-0003",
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

### Verificar se Imagem Existe

**Father:** `existimage`
**Descrição:** Verifica se uma imagem de referência está visível na tela e armazena `True` ou `False` em variável.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem referência | `command` | string | Sim | Caminho da imagem a procurar |
| Variável resultado | `getvar` | string | Não | Nome da variável para `True`/`False` |

**Exemplo JSON:**
```json
{
  "father": "existimage",
  "command": "C:/bot/imagens/popup_erro.png",
  "getvar": "{popup_visivel}",
  "group": "virtual",
  "id": "j1k2l3m4-0004",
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

### OCR em Imagem

**Father:** `ocrimage`
**Descrição:** Localiza uma imagem de referência na tela e extrai o texto via OCR, salvando em variável.

**Parâmetros:**
| Parâmetro | ID | Tipo | Obrigatório | Descrição |
|-----------|-----|------|-------------|-----------|
| Imagem referência | `command` | string | Sim | Imagem que delimita a área para OCR |
| Variável resultado | `getvar` | string | Não | Variável para o texto extraído |

**Exemplo JSON:**
```json
{
  "father": "ocrimage",
  "command": "C:/bot/imagens/campo_codigo.png",
  "getvar": "{codigo_extraido}",
  "group": "virtual",
  "id": "j1k2l3m4-0005",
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

### Aguardar Imagem

**Father:** `waitimage`
**Descrição:** Aguarda N segundos que uma imagem de referência apareça na tela e armazena resultado em variável.

**Parâmetros:**
| Parâmetro | ID (`command` key) | Tipo | Obrigatório | Descrição |
|-----------|-------------------|------|-------------|-----------|
| Segundos | `command` | string/int | Sim | Tempo máximo de espera |
| Imagem de referência | (crop) | — | Sim | Imagem configurada via crop no Studio |
| Variável resultado | `getvar` | string | Não | `True`/`False` se encontrou |

**Exemplo JSON:**
```json
{
  "father": "waitimage",
  "command": "15",
  "getvar": "{imagem_apareceu}",
  "group": "virtual",
  "id": "j1k2l3m4-0006",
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
| Clique na imagem | `clickimage` | Procura imagem de referência e clica |
| Mover para imagem | `move_to` | Move ponteiro do mouse para posição de imagem |
| Arrastar para imagem | `drag_to` | Arrasta do ponto atual para posição de imagem |
| Procurar por Imagem | `existimage` | Verifica se imagem está visível (retorna bool) |
| OCR para Imagem | `ocrimage` | Transcreve texto de uma região de imagem |
| Esperar por Imagem | `waitimage` | Espera imagem aparecer na tela |

## Parâmetros Comuns
- `image` — Caminho da imagem de referência (.png)
- `confidence` — Nível de confiança (0.0–1.0, padrão: 0.9)
- `timeout` — Tempo máximo de espera (segundos)
- `var_` — Variável para resultado

## Boas Práticas
- Use imagens de referência com resolução capturada no mesmo monitor/escala que o robô irá executar.
- Prefira `waitimage` em vez de `existimage` + loop manual para aguardar carregamentos.
- Para OCR, defina a região exata para melhor precisão.

## Exemplo de Uso

```json
{"father":"waitimage","command":"waitimage","image":"C:/imagens/btn_salvar.png","timeout":"10","var_":"{encontrado}"}
{"father":"clickimage","command":"clickimage","image":"C:/imagens/btn_ok.png","confidence":"0.95"}
```

---

## ✅ Boas Práticas (docs.rocketbot.com/buenas-practicas-en-la-creacion-de-bots)

### Prioridade de uso
Virtualização (reconhecimento de imagem) deve ser a **última opção**, nesta ordem:
1. Comandos nativos e módulos (Web, Office, Email, BD, SAP, FTP, Arquivos)
2. Gravadores (Desktop Recorder, Java Recorder)
3. Virtualização (somente quando as opções acima não são viáveis)

### Considerações antes de usar
- A resolução do PC afeta diretamente o reconhecimento — capturar as imagens de referência na
  mesma resolução em que o robô vai rodar em produção.
- A imagem de referência precisa estar **visível** na tela e a tela **não pode estar bloqueada**
  durante a execução.
- **Não permite execuções em paralelo** na mesma máquina — para escalar, usar VMs ou equipamentos
  físicos separados, cada um com sua própria licença.

### Padrão recomendado: buscar/esperar → IF
Sempre encadear `existImage`/`waitimage` com `evaluateIf` a partir do retorno `True`/`False` antes
de agir sobre o elemento — nunca pressupor que a imagem foi encontrada.

### Troubleshooting comum
- **Windows — clique não funciona em nenhuma imagem:** instalar .NET Framework e Visual C++;
  verificar se a escala de tela está em 100%.
- **Windows — funciona em algumas imagens e não em outras:** executar o Rocketbot como administrador.
- **Windows — clique cai em lugar errado:** especificar uma referência (elemento que não se repete
  na tela) e um foco (ponto exato do clique) bem definidos; em RDP, ajustar a resolução antes de
  entrar no servidor remoto.
- **Windows Enterprise (7/10):** verificar presença da DLL `api-ms-win-downlevel-shlwapi-l1-1-0.dll`.
- **Windows Server 2012 via RDP:** desabilitar "permitir alterar o nível de escala" e confirmar que
  o recurso "Experiência de Área de Trabalho" está instalado.
- **macOS — permissão negada ao usar OCR:** `chmod 744` (apenas o usuário) ou `chmod 777` (todos)
  no binário em `{ROCKETBOT_ROOT}/drivers/mac/tesseract`.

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
