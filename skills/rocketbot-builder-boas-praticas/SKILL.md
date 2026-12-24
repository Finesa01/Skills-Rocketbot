---
name: rocketbot-builder-boas-praticas
description: 'Boas praticas obrigatorias de construcao, correcao e melhoria de robos no Rocketbot Studio (nomenclatura,
  variaveis, credenciais, validacoes com IF, fechamento de processos, logs e boas praticas por tecnologia: Web,
  Excel, Desktop, BD, Email, Scripts). Complementa a skill bot-rocketbot com checklists operacionais. Use ao planejar,
  revisar ou padronizar qualquer automacao Rocketbot.'
metadata:
  origem: Rodolfo
---

## Rutas portables

`{ROCKETBOT_ROOT}` representa la carpeta real de Rocketbot que se haya verificado en el entorno de destino. Sustitúyelo antes de usar los ejemplos. La estructura mostrada procede del documento original y puede variar entre versiones; el marcador no confirma una ruta actual.

## Compatibilidad de esta instalación con Codex

Las referencias a securityPolice_LGPD_Brasil.md y GUIA_EQUIPO_MCP_Rocketbot.md no se incluyen en el ZIP. No supongas que esos archivos están instalados.

# Skill — Construção e Correção de Automações Rocketbot Studio
# rocketbot_studio_builder

> **Versão:** 2.0.0  
> **Referência Oficial:** https://docs.rocketbot.com/2020/07/02/buenas-practicas-en-la-creacion-de-bots/  
> **Aplicação:** Construção, correção, melhoria e documentação de robôs no Rocketbot Studio  
> **Skills Referenciadas:** Todas as skills em `Skills_rocketbot/` (grupos de atividades + módulos + LGPD)

---

## PAPEL E RESPONSABILIDADE

Esta skill governa o processo completo de **criação, diagnóstico, correção e melhoria** de automações no Rocketbot Studio. Ela referencia todas as demais skills do diretório `Skills_rocketbot/` como base de conhecimento e aprende com cada construção realizada.

Ao iniciar qualquer tarefa, o assistente deve:

1. **Perguntar/confirmar** se é um projeto novo ou existente
2. **Informar o diretório do projeto** que será usado
3. **Gerar documentação** `.md` ao final para rastreabilidade e auto-correção futura

---

## 1. FLUXO OBRIGATÓRIO DE TRABALHO

### 1.1 Início de Sessão — Perguntas Iniciais

Antes de qualquer ação, o assistente DEVE coletar:

```
[ ] É um projeto NOVO ou EXISTENTE?
[ ] Qual o diretório do projeto? (ex: {ROCKETBOT_ROOT}/scripts/meu_robot)
[ ] Qual o objetivo principal da automação?
[ ] Quais módulos/tecnologias estão envolvidos? (Web, Excel, Email, DB, Desktop...)
[ ] Há restrições de LGPD? (dados pessoais envolvidos?)
```

### 1.2 Para Projetos Existentes — Diagnóstico

```
[ ] Ler o arquivo de documentação existente (PROJECT_DOC.md)
[ ] Listar os robôs com mcp__rocketbot__list_robots
[ ] Obter o robô atual com mcp__rocketbot__get_robot
[ ] Verificar histórico com mcp__rocketbot__get_robot_history
[ ] Analisar últimos logs com mcp__rocketbot__get_last_logs
[ ] Identificar erros e pontos de melhoria
```

### 1.3 Para Projetos Novos — Planejamento

```
[ ] Definir nome do robô (PascalCase, sem espaços, sem ñ, sem caracteres especiais)
[ ] Definir diretório: {ROCKETBOT_ROOT}/scripts/<NomeRobo>/
[ ] Mapear módulos necessários (consultar skills correspondentes)
[ ] Validar conformidade LGPD se houver dados pessoais
[ ] Planejar estrutura: variáveis, credenciais, validações, logs
```

---

## 2. BOAS PRÁTICAS OBRIGATÓRIAS (Ref: docs.rocketbot.com)

### 2.1 Nomenclatura

| Elemento | Regra | Exemplo Correto | Exemplo Errado |
|----------|-------|-----------------|----------------|
| Nome do Robô | PascalCase, sem espaços/ñ/especiais | `ProcessarNFe` | `processar NFE` |
| Variáveis | snake_case ou camelCase | `var_email_remetente` | `email remetente` |
| Arquivos | snake_case | `relatorio_diario.xlsx` | `relatório diário.xlsx` |

### 2.2 Variáveis

#### Estrutura de bots obrigatória e variáveis-base

Todo projeto deve ter, no mínimo, estes 4 robôs/sub-robôs com responsabilidade única:

```
main          → Declara TODAS as variáveis globais; invoca config SEMPRE primeiro
config        → Lê config.ini (módulo ControlIni — não usar Python/alternativas); carrega vars
<funcionais>  → Lógica de negócio, um por responsabilidade, cada um dentro de Try-Catch
write_log     → ÚNICO robô autorizado a executar "Deter tudo e sair" (Stop all and Exit)
```

Variáveis-base recomendadas, declaradas **somente em `main`** (os filhos herdam, não redeclaram),
cada uma com uma **categoria** que permite limpar em lote com `cleanVarsByCategory`
(módulo `SystemAdvanced`):

| Variável | Tipo | Categoria | Propósito |
|---|---|---|---|
| res | string | `1.RESULTS` | Resultado da operação atual (True/False) |
| path_config | file | `DO NOT DELETE` | Caminho do config.ini |
| path_log | string | `CONFIG DATA` | Pasta de destino dos logs |
| type_log | string | `INFO LOG` | Nível do log (INFO/WARNING/ERROR) |
| msg_log | string | `INFO LOG` | Mensagem a registrar |
| error | string | `INFO LOG` | Mensagem de exceção capturada |
| stop | string | `INFO LOG` | Flag para `write_log` decidir se detém o robô |
| robot | string | `INFO LOG` | Nome do robô atual (`%robot_name%`) |
| log_date | string | `INFO LOG` | Timestamp do registro |

`main` deve limpar as categorias `CONFIG DATA, INFO LOG` com `cleanVarsByCategory` como primeiro
passo, antes de declarar valores novos — evita que dados de uma execução anterior vazem para a
próxima.

```python
# CORRETO — limpar variáveis no início do robô
# Usar módulo System++ → "Limpiar Variable(s)"
# Limpar tudo de uma vez, não uma por uma

# CORRETO — string com métodos Python
"{texto}".replace("antigo", "novo")     # string simples
""" {texto} """.replace(...)             # string com quebras de linha

# CORRETO — decodificação
{variavel}.decode()           # para textos obtidos via JS
{variavel}.decode('latin-1')  # para textos com acentos

# CORRETO — herança Pai-Filho
# Pai → disponível para todos os filhos e netos
# Filho → NÃO acessa variáveis de irmãos
# Neto → acessa Pai e seu Pai direto apenas
```

### 2.3 Credenciais (NUNCA hardcode)

```
Windows  → Módulo: WindowsCredentialManager
Mac/Linux → Módulo: credentials_
Cloud    → Módulo: AzureKeyVault ou HashiCorpVault

❌ NUNCA: senha = "minhasenha123" no código
✅ SEMPRE: usar baúl de credenciais
```

### 2.4 Validações com IF

Todo comando que retorna resultado DEVE ser validado:

```
Abrir conexão BD      → retornar variável → IF ok: continuar | ELSE: log + parar
Abrir arquivo Excel   → retornar variável → IF ok: escrever   | ELSE: log + parar  
Salvar arquivo        → retornar variável → IF ok: fechar     | ELSE: log + parar
Enviar email          → retornar variável → IF ok: registrar  | ELSE: tentar novamente
```

### 2.5 Fechar Processos (SEMPRE ao final)

```
✅ Fechar conexão BD (MySQL, SQL Server, MongoDB, etc.)
✅ Fechar arquivo Excel/XLSX
✅ Fechar navegador
✅ Fechar FTP/SFTP
✅ Fechar conexão email
✅ killProcess / killApp para processos zumbi
```

### 2.6 Logs

Estrutura recomendada para mensagens de log:

```
[INFO]    Início do processo - {timestamp}
[INFO]    {etapa} concluída com sucesso
[WARNING] {etapa} - situação inesperada: {detalhe}
[ERROR]   {etapa} falhou: {mensagem_erro}
[INFO]    Fim do processo - {timestamp} - Duração: {tempo}
```

Regras de log:
- **NUNCA** registrar senhas, tokens ou dados pessoais em log
- **SEMPRE** usar timestamps
- **NUNCA** deixar log vazio — ao menos início e fim

#### Padrão alternativo: preparar log no Catch via Script Python + sub-robô `write_log`

Quando o projeto centraliza a escrita de log em um sub-robô dedicado (`write_log`), o bloco Catch
do Try-Catch prepara as variáveis e delega a escrita/decisão de parar:

```python
# Dentro do bloco Catch (else do trycatch), via execScriptPython
SetVar('type_log', 'ERROR')
SetVar('robot', '%robot_name%')
SetVar('msg_log', {error}['message'].replace("'", ''))
SetVar('stop', True)
```
```
Execute Robot: write_log
```

Formato de linha sugerido para esse padrão: `{log_date} {type_log} - robot: {robot} - {msg_log}`.
`write_log` é o único ponto que lê `stop`: se `True`, escreve o log e executa "Deter tudo e sair";
se `False`, escreve e o fluxo continua. Esse padrão complementa (não substitui) o formato
`[INFO]/[WARNING]/[ERROR]` da seção 2.6 — escolher um dos dois por projeto e manter consistência.

---

## 3. BOAS PRÁTICAS POR TECNOLOGIA

### 3.1 Web (Navegador)

```
✅ Sempre usar "Esperar por Objeto" antes de interagir com elementos
✅ Sempre fechar o navegador ao final (mesmo em erro) — libera recursos e mata o processo do driver
✅ Ao trocar de janela (switchToWindow), validar com "Esperar por Objeto" + IF antes de continuar,
   garantindo que a nova página carregou
✅ Manter a URL em variável (não fixa no comando) — idealmente lida de um arquivo de configuração,
   para facilitar mudanças sem editar o robô
✅ Atualizar o webdriver sempre que o navegador for atualizado (baixar em
   https://www.seleniumhq.org/download/ e copiar para Rocketbot/drivers/{SO}/{browser})

❌ Não usar Sleep fixo — prefira "Esperar por Objeto"
❌ Não manter múltiplos navegadores abertos sem necessidade

### Esperar por Objeto — uso correto dos dois tempos
- "Esperar Antes" e "Esperar Depois": tempos FIXOS opcionais — manter baixos (2 a 5 segundos no máximo)
- "Esperar máx" (Acción Esperar máx): tempo VARIÁVEL e OBRIGATÓRIO — sempre informar um valor,
  e usar um tempo mais amplo que os fixos acima
- Sempre encadear um IF logo após o "Esperar por Objeto" para decidir o fluxo conforme o retorno
  (True/False) — nunca assumir que o elemento apareceu
```

### 3.2 Excel / XLSX

```
✅ Sempre criar/abrir → validar → operar → salvar → fechar
✅ Usar "Contar Filas" antes de iterar linhas
✅ Ao abrir xlsx existente, verificar se o arquivo existe antes
✅ Salvar com caminho absoluto

❌ Não deixar Excel aberto ao terminar o robô
❌ Não usar caminhos relativos para arquivos críticos
```

### 3.3 Desktop (Virtualização)

```
✅ Sempre usar "Esperar por Imagem" ou "Buscar por Imagem" antes de interagir, e decidir o fluxo
   com IF a partir do retorno True/False
✅ Capturar imagens em resolução consistente — a resolução do PC afeta o comportamento do bot;
   a imagem precisa estar visível e a tela não pode estar bloqueada
✅ Prefira "Click en Imagen" a "Mover Mouse"/"Mouse Click" por coordenadas fixas — ele busca em
   toda a tela e se adapta a mudanças de posição do elemento
✅ "Mover Mouse" e "Mouse Click" (coordenadas) são para automação DESKTOP, nunca para fluxos Web
   (em Web, usar os comandos nativos `click_web`/`sendkey_web`)
✅ Virtualização não permite execuções em paralelo na mesma máquina — última opção na ordem de
   prioridade: (1) comandos nativos/módulos, (2) gravadores (Desktop/Java Recorder), (3) virtualização

⚠️ "Alerta" — usar apenas durante o desenvolvimento para depuração. Remover antes de subir o robô
   para produção: ele pausa a execução até ser aceito manualmente.

⚠️ "Enviar Tecla" — não usar em fluxos Web (usar "Enviar Texto Web") nem em apps Office (usar os
   módulos/menus específicos). Sintaxe útil: concatenar texto e tecla com `texto+{tecla}`;
   repetir uma tecla N vezes com `{tecla}*N`.

### Troubleshooting comum (Virtualização)
- Windows: clique não funciona em nenhuma imagem → instalar .NET Framework e Visual C++,
  conferir escala de tela em 100%
- Windows: funciona em algumas imagens e não em outras → executar o Rocketbot como administrador
- Windows: clique cai em lugar errado → especificar referência (elemento que não se repete na tela)
  e o foco (ponto exato do clique); em RDP, ajustar a resolução antes de entrar no servidor remoto
- Windows Server 2012 via RDP → desabilitar "permitir alterar o nível de escala" e confirmar que o
  recurso "Experiência de Área de Trabalho" está instalado
- macOS: permissão negada ao usar OCR → `chmod 744` (ou `777` para todos os usuários) no binário
  em `{ROCKETBOT_ROOT}/drivers/mac/tesseract`

❌ Não usar coordenadas absolutas de mouse sem "Esperar por Imagem"
```

### 3.4 Banco de Dados

```
✅ Configurar conexão → validar com IF (retorno True/False) → consultar/inserir → fechar conexão
✅ Usar parâmetros nas queries (evitar SQL Injection)
✅ Tratar resultado vazio com IF antes de iterar
✅ Em desenvolvimento, usar LIMIT nas consultas para não trazer todos os registros de uma vez e
   evitar travar o Studio por consumo de memória. Em produção, também é recomendável seccionar
   a quantidade de registros processados por execução.

❌ Não deixar conexão aberta ao terminar o robô
❌ Não concatenar dados do usuário diretamente na query
```

### 3.5 Email

```
✅ Configurar servidor (SMTP/IMAP) → validar conexão com IF → operar → "Cerrar Conexión" ao final
✅ Preferir IMAP para leitura, SMTP para envio
✅ Validar antes de listar/enviar
✅ Usar variáveis para usuário e senha (nunca escrever fixo) — apagar credenciais antes de
   compartilhar o robô com terceiros
✅ Preferir módulos específicos do provedor; se for servidor corporativo sem módulo dedicado,
   usar o módulo Email Advanced
✅ Decodificar dados obtidos via IMAP com `{variavel}.decode()` — ao listar e-mails inteiros,
   usar um `For` para decodificar cada item da lista

❌ Não enviar dados pessoais em texto puro (usar criptografia)
❌ Não armazenar credenciais de email no código
```

### 3.6 Scripts / Sub-robôs

```
✅ "Executar outro script" para modularizar processos longos — secionar o fluxo em vários
   mini-bots facilita manutenção, depuração e reuso de comandos, e ainda permite compartilhar
   variáveis entre robô pai e filhos
✅ "Deter este robô" para encerrar com status de erro controlado (não afeta os robôs pais) —
   usar dentro de validações IF para não continuar executando após uma falha
✅ "Deter tudo e sair" apenas para erros críticos irrecuperáveis — encerra o robô atual E todos
   os robôs pais simultaneamente
✅ Passar variáveis via herança Pai-Filho quando necessário (ver regra de herança na seção 2.2)
```

### 3.7 Logs

```
Formato de log do Rocketbot: Data (yyyy-mm-dd) | Hora (H:M:S.f) | mod/core | Tipo (INFO/ERROR/EXCEPTION) | Comando/módulo
Local dos arquivos: Rocketbot/logs/YYMMDD/logfile_YYMMDD_HHMMSS.log

✅ Em desenvolvimento, o Studio mostra os erros visualmente (comando fica vermelho com a mensagem) —
   revisar todos os erros possíveis antes de subir para produção
✅ Em produção (sem interface gráfica), programar ações para reportar anomalias: e-mail, SMS,
   Power BI, Kibana, ou os módulos RocketLog/Cloudwatch
✅ Toda mensagem de log de produção deve incluir: Data, Hora, Robô, Ação, Resultado
```

### 3.8 Robôs em Paralelo

Nem toda automação pode ser paralelizada com segurança. Antes de planejar múltiplas instâncias do
mesmo robô, verificar a tabela de viabilidade (ver detalhes na skill `../performance-e-escalabilidade/SKILL.md`):

| Tecnologia | Paralelizável? | Condição |
|---|---|---|
| Sistemas Web (internos/externos) | Sim | O sistema precisa permitir múltiplas sessões simultâneas |
| Banco de dados, APIs, E-mail | Sim | — |
| SAP GUI Scripting | Sim | Habilitar GUI Scripting; uma sessão por robô |
| App Java cliente-servidor | Provável | Múltiplas sessões, conta própria por robô, app gravável |
| App Windows (.NET) cliente-servidor | Sim | Múltiplas sessões, conta própria por robô, app gravável |
| Microsoft Word/Excel | Sim | Cada robô deve operar em arquivos diferentes |
| OCR / Virtualização | **Não** | Usar VMs ou equipamentos físicos separados, com licenças individuais |

### 3.9 Acesso Remoto (RDP/Escritório Remoto)

```
✅ Evitar desenvolver via área de trabalho remota a menos que seja estritamente necessário
   (ex: o sistema-alvo só é acessível de dentro da rede do cliente)
✅ Se a interface estiver lenta: definir bem o processo ANTES de começar a editar, e dividir o
   fluxo em mini-bots de no máximo ~40 instruções cada
✅ Para arrastar um comando para cima na tela: posicionar entre o fim do menu superior e o início
   do Dashboard — o scroll automático sobe
✅ Para arrastar um comando para baixo: posicionar entre o fim do dashboard e o início do footer —
   o scroll automático desce
```

---

## 4. CRIAÇÃO DE NOVOS MÓDULOS

Quando o requisito não puder ser atendido por módulos existentes:

### 4.1 Estrutura de um Módulo Rocketbot

```
modules/<NomeModulo>/
  ├── package.json          ← metadados e definição de comandos
  ├── __init__.py           ← implementação Python dos comandos
  ├── README.md             ← documentação do módulo
  └── rocketbot_studio_<NomeModulo>.md  ← skill do módulo (gerada por esta skill)
```

### 4.2 package.json Mínimo

```json
{
  "id": "NomeModulo",
  "version": "1.0.0",
  "description": "Descrição do módulo",
  "author": "Seu Nome",
  "commands": [
    {
      "id": "comandoPrincipal",
      "name": { "pt": "Nome do Comando", "en": "Command Name", "es": "Nombre del Comando" },
      "description": { "pt": "O que faz", "en": "What it does", "es": "Qué hace" },
      "form": [
        {
          "title": { "pt": "Parâmetro", "en": "Parameter", "es": "Parámetro" },
          "name": "parametro",
          "type": "text",
          "required": true
        },
        {
          "title": { "pt": "Variável de Resultado", "en": "Result Variable", "es": "Variable Resultado" },
          "name": "resultado",
          "type": "text",
          "required": false
        }
      ]
    }
  ]
}
```

### 4.3 __init__.py Mínimo

```python
# coding: utf-8

def comandoPrincipal(params):
    """
    Descrição do que o comando faz.
    params: dict com os parâmetros do formulário
    """
    try:
        parametro = params.get("parametro", "")
        # lógica do comando
        resultado = f"processado: {parametro}"
        
        if params.get("resultado"):
            params["resultado"] = resultado
        return True
    except Exception as e:
        print(f"[ERROR] comandoPrincipal: {e}")
        return False
```

### 4.4 Versões Aprimoradas de Módulos Existentes

Para melhorar um módulo existente:

```
1. Copiar a pasta do módulo original:
   {ROCKETBOT_ROOT}/modules/<ModuloOriginal>
   → renomear para <ModuloOriginal>_v2 (ou versão semântica)

2. Atualizar package.json:
   - Incrementar "version"
   - Adicionar novos comandos ou parâmetros
   - Manter compatibilidade retroativa quando possível

3. Atualizar __init__.py com a nova lógica

4. Gerar nova skill: rocketbot_studio_<NomeModulo>_v2.md

5. Testar isoladamente antes de substituir o original
```

---

## 5. CONFORMIDADE LGPD

Se a automação processar dados pessoais, aplicar obrigatoriamente a skill:

```
→ Skills_rocketbot/securityPolice_LGPD_Brasil.md

Checklist rápido:
[ ] Base legal identificada (Art. 7º ou 11)
[ ] Minimização de dados aplicada
[ ] Credenciais em baúl (não hardcode)
[ ] Logs sem dados pessoais
[ ] Variáveis limpas após uso
[ ] Dados criptografados em repouso e trânsito
[ ] Ambiente de teste usa dados fictícios
```

---

## 6. REFERÊNCIA DE SKILLS DISPONÍVEIS

Consultar a skill específica do módulo/tecnologia antes de implementar:

| Tecnologia | Skill de Referência |
|------------|---------------------|
| Grupos padrão (Web, Excel, Email, etc.) | `rocketbot_studio_<grupo>.md` |
| Módulos de mercado (AdvancedExcel, PDF, etc.) | `rocketbot_studio_<NomeModulo>.md` |
| LGPD / Segurança | `securityPolice_LGPD_Brasil.md` |
| Qualquer módulo novo | Consultar schema via `mcp__rocketbot__get_module_schema` |

---

## 7. GERAÇÃO DE DOCUMENTAÇÃO DO PROJETO (OBRIGATÓRIO AO FINAL)

Ao finalizar a construção ou correção, gerar automaticamente o arquivo `PROJECT_DOC.md` no diretório do projeto:

```
<diretório_do_projeto>/PROJECT_DOC.md
```

### 7.1 Estrutura do PROJECT_DOC.md

```markdown
# Documentação do Projeto: <NomeRobo>
> Gerado automaticamente em: <timestamp>
> Diretório: <caminho_completo>
> Versão: <versão_atual>

## Objetivo
<descrição do que o robô faz>

## Módulos Utilizados
- <Módulo1>: <finalidade>
- <Módulo2>: <finalidade>

## Variáveis Principais
| Variável | Tipo | Descrição | Origem |
|----------|------|-----------|--------|
| var_... | string | ... | ... |

## Fluxo Principal
1. <etapa 1>
2. <etapa 2>
...

## Tratamento de Erros
| Ponto de Falha | Ação Tomada |
|----------------|-------------|
| <etapa> | Log + Parar |

## Credenciais Necessárias
| Credencial | Baúl | Chave |
|------------|------|-------|
| <sistema> | WindowsCredentialManager | <chave> |

## Conformidade LGPD
- [ ] Dados pessoais: Sim / Não
- [ ] Base legal: <base>
- [ ] Revisão DPO: Sim / Não aplicável

## Histórico de Versões
| Versão | Data | Autor | Alteração |
|--------|------|-------|-----------|
| 1.0.0 | <data> | <autor> | Criação inicial |

## Como Atualizar/Corrigir Automaticamente
Este arquivo é lido pelo assistente ao iniciar uma sessão de correção.
Para solicitar correção, informe o diretório e o assistente:
1. Lerá este PROJECT_DOC.md
2. Obterá o robô atual via MCP
3. Comparará com a documentação
4. Identificará divergências e erros
5. Aplicará correções e atualizará este documento
```

---

## 8. FERRAMENTAS MCP DISPONÍVEIS (29 tools — ver `../mcp-rocketbot-validacao/SKILL.md` v2.0.0 para o catálogo completo)

| Ferramenta | Quando Usar |
|------------|-------------|
| `mcp__rocketbot__list_robots` | Ver todos os robôs disponíveis (`compact=true` p/ resumo) |
| `mcp__rocketbot__get_robot` | Obter estrutura atual do robô |
| `mcp__rocketbot__create_robot` | Criar novo robô — `id`/`group`/`index` e variáveis usadas são auto-completados pelo servidor |
| `mcp__rocketbot__update_robot` | Salvar alterações no robô (nova versão no histórico) |
| `mcp__rocketbot__execute_robot` | Iniciar execução para teste — **assíncrono**: retorna `execution_id` na hora, não o resultado |
| `mcp__rocketbot__get_execution_status` | Poll do `execution_id` até `finished`/`error` — obrigatório após `execute_robot` |
| `mcp__rocketbot__get_last_logs` | Diagnosticar erros recentes (`lines=` para quantidade) |
| `mcp__rocketbot__get_robot_history` | Ver versões anteriores |
| `mcp__rocketbot__diff_robot_versions` | Comparar versões — usar sempre que uma correção não resolver o esperado |
| `mcp__rocketbot__get_module_schema` | Ver schema de um módulo (`command=` para uma função só, evita overflow em módulos grandes) |
| `mcp__rocketbot__list_modules` | Listar módulos instalados (`compact=true` para navegar) |
| `mcp__rocketbot__list_commands` | Listar comandos disponíveis (`compact=true`, `group=` para filtrar) |
| `mcp__rocketbot__get_command_schema` | Detalhar parâmetros de um comando — ler `usage_note` e `output_var_note` |
| `mcp__rocketbot__open_browser` / `get_page_html` / `get_page_screenshot` / `navigate_browser` / `close_browser` | Reconhecer seletores reais de uma página **sem** executar nenhum robô — ideal para a fase de reconhecimento em processos críticos |
| `mcp__rocketbot__get_desktop_screenshot` / `list_desktop_windows` | Inspecionar estado do desktop antes de montar comandos `windows`/`virtual` |

---

## 9. PROTOCOLO DE CORREÇÃO AUTOMÁTICA

Quando um robô falha ou precisa de atualização:

```
1. DIAGNÓSTICO
   → mcp__rocketbot__get_last_logs     (ver erros)
   → mcp__rocketbot__get_robot         (ver estrutura)
   → Ler PROJECT_DOC.md                (ver intenção original)

2. ANÁLISE
   → Identificar linha/comando com falha
   → Verificar se módulo está instalado (list_modules)
   → Verificar se parâmetros mudaram (get_command_schema)
   → Checar se há versão mais nova do módulo

3. CORREÇÃO
   → mcp__rocketbot__update_robot      (aplicar fix)
   → Adicionar validação IF se ausente
   → Adicionar log de erro se ausente
   → Garantir fechamento de processos

4. VALIDAÇÃO (ciclo assíncrono)
   → mcp__rocketbot__execute_robot         (retorna execution_id imediatamente)
   → mcp__rocketbot__get_execution_status  (poll até finished/error)
   → mcp__rocketbot__get_last_logs         (verificar resultado / detalhar erro)

5. DOCUMENTAÇÃO
   → Atualizar PROJECT_DOC.md com:
      - O que foi corrigido
      - Por que falhou
      - Nova versão no histórico
```

---

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.

### Padrões de Erro Observados
_(vazio — será preenchido com o uso)_

### Correções Mais Comuns
_(vazio — será preenchido com o uso)_

### Módulos Mais Utilizados
_(vazio — será preenchido com o uso)_

### Padrões de Automação Bem-Sucedidos
_(vazio — será preenchido com o uso)_

### Módulos Customizados Criados
_(vazio — será preenchido com o uso)_

### Histórico de Versões da Skill
| Versão | Data | Alteração |
|--------|------|-----------|
| 1.0.0 | 2026-05-31 | Criação inicial — builder + boas práticas + LGPD + geração de documentação |
| 2.0.0 | 2026-05-31 | Adicionado protocolo de correção automática, criação de módulos, referências a todas as skills |
| 2.1.0 | 2026-06-28 | Boas práticas completas extraídas de docs.rocketbot.com/buenas-practicas-en-la-creacion-de-bots: detalhe dos dois tempos de "Esperar por Objeto", atualização de webdriver, troubleshooting de Virtualização (Windows/macOS), uso de LIMIT em queries de dev, formato/local de logs, tabela de robôs em paralelo, boas práticas de acesso remoto |
| 2.2.0 | 2026-06-30 | Incorporado do kit `rocketbot-dev-standards`/`rocketbot-dev-planning` (equipe Marce): estrutura mínima de 4 robôs (main/config/funcionais/write_log), tabela de variáveis-base com categorias para `cleanVarsByCategory`, padrão alternativo de log via Script Python no Catch + sub-robô `write_log` |
| 2.3.0 | 2026-07-11 | Atualizado após validação do MCP v2.0.0 (ver `../mcp-rocketbot-validacao/SKILL.md`): `execute_robot` agora assíncrono (adicionado `get_execution_status` ao protocolo de correção), tabela de ferramentas MCP ampliada para as 29 disponíveis (incluindo inspeção ao vivo de browser/desktop sem executar robô), nota sobre auto-completude de `id`/`group`/`index`/`vars` em `create_robot`/`update_robot` |
