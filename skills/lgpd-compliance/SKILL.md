---
name: lgpd-compliance
description: Política obrigatória de conformidade com a LGPD (Lei nº 13.709/2018) para desenvolvimento de software
  e automações RPA. Use sempre que código manipular, trafegar, armazenar ou logar qualquer dado pessoal — nome,
  CPF, email, endereço, login, senha, IP, dados de saúde, biométricos, ou qualquer informação que identifique ou
  possa identificar uma pessoa natural. Esta skill é referenciada automaticamente pelas skills bot-rocketbot, saturn-rocketbot
  e rocketbot-module-dev e deve ser aplicada em conjunto com elas.
---

# LGPD Compliance Skill

> Baseado na **Lei nº 13.709/2018** — Lei Geral de Proteção de Dados Pessoais (atualizada até junho/2024).
> Sanções: multa de até **2% do faturamento** ou **R$ 50.000.000,00 por infração** (Art. 52).

---

## 1. Classificação de Dados — O que proteger

### 1.1 Dados Pessoais (Art. 5°, I)

Qualquer informação que identifique ou possa identificar uma pessoa natural:

| Categoria | Exemplos |
|---|---|
| Identificação direta | Nome completo, CPF, RG, CNH, passaporte, NIS |
| Contato | Email, telefone, celular, endereço físico |
| Digital | IP, cookies, device ID, user agent, histórico de navegação |
| Financeiro | Número de conta, cartão, dados bancários |
| Acesso | Login/usuário, senha, token de sessão, chave API pessoal |
| Localização | GPS, CEP, coordenadas, endereço de entrega |
| Comportamental | Histórico de compras, preferências, perfil de uso |

### 1.2 Dados Pessoais Sensíveis (Art. 5°, II) — Nível de Proteção Máximo

Requerem **consentimento específico e destacado** ou base legal explícita:

- Origem racial ou étnica
- Convicção religiosa, opinião política
- Filiação a sindicato ou organização religiosa/filosófica/política
- **Dados de saúde ou vida sexual**
- **Dados genéticos ou biométricos** (impressão digital, reconhecimento facial, voz)

> ⚠️ Nunca trafegar dados sensíveis sem criptografia. Nunca logar dados sensíveis, nem mesmo em logs de debug.

### 1.3 Credenciais de Sistemas (tratamento equivalente a dados pessoais)

Login, senha, tokens de API, chaves privadas, certificados — mesmo que não sejam de pessoas físicas, devem receber o mesmo nível de proteção.

---

## 2. Princípios Obrigatórios no Desenvolvimento (Art. 6°)

| Princípio | Como aplicar no código |
|---|---|
| **Finalidade** | Colete apenas o dado necessário para aquela operação específica |
| **Adequação** | Não reutilize dados de uma operação em outra com finalidade diferente |
| **Necessidade** | Mínimo indispensável — não armazene o que não vai usar |
| **Segurança** | Criptografia em trânsito (HTTPS/TLS) e em repouso para dados sensíveis |
| **Prevenção** | Aplique proteção desde a concepção (Privacy by Design) — Art. 46, §2° |
| **Responsabilização** | Todo acesso a dado pessoal deve ser rastreável nos logs |

---

## 3. Regras Mandatórias de Desenvolvimento

### 3.1 Credenciais e Dados de Acesso — NUNCA hardcode

```python
# ❌ PROIBIDO — viola Art. 46 (segurança) e expõe credenciais no versionamento
username = "joao.silva"
password = "MinhaS3nh4@2024"
api_key = "sk-prod-abc123xyz"

# ✅ CORRETO — usar variáveis de ambiente ou cofre de segredos
import os
username = os.environ.get("SISTEMA_USER")
password = os.environ.get("SISTEMA_PASS")
api_key  = os.environ.get("API_KEY")
```

**No Rocketbot:** usar variáveis declaradas nas `vars` do robô com dados vindos de:
- Variáveis Globais do ambiente (Saturn: `saturn__get_global_variable`)
- Parâmetros de entrada do webhook (nunca logar)
- Vault/cofre externo via chamada API segura

### 3.2 Logs — Nunca logar dados pessoais

```python
# ❌ PROIBIDO — dados pessoais em logs
print(f"Processando usuário: {nome}, CPF: {cpf}, senha: {senha}")
log.info(f"Login realizado: {email} / {password}")

# ✅ CORRETO — logar apenas identificadores não-pessoais e status
print(f"Processando registro ID={record_id} — status: OK")
log.info(f"Login realizado: user_id={user_id}")
```

**No Rocketbot (`log_message`):** nunca incluir valores de variáveis que contenham PII. Logar apenas IDs internos, status e contadores.

### 3.3 Transmissão de Dados — Exigir HTTPS/TLS

```python
# ❌ PROIBIDO — transmissão em texto claro
response = requests.get("http://api.empresa.com/clientes")

# ✅ CORRETO — sempre HTTPS
response = requests.get("https://api.empresa.com/clientes", verify=True)
```

**No Rocketbot (`request` / `saturn__requests`):** toda URL com dados pessoais deve ser `https://`. Nunca usar `http://` em produção para endpoints que recebem ou retornam PII. Nunca desabilitar verificação SSL (`ignore_ssl: false`).

### 3.4 Armazenamento — Criptografia e Minimização

```python
# ❌ PROIBIDO — armazenar senha em texto claro
db.execute("INSERT INTO usuarios VALUES (?, ?, ?)", (nome, email, senha))

# ✅ CORRETO — hash com salt para senhas, dados mínimos necessários
from bcrypt import hashpw, gensalt
db.execute("INSERT INTO usuarios VALUES (?, ?, ?)", (nome, email, hashpw(senha.encode(), gensalt())))
```

**No Rocketbot (`.db` SQLite local):** nunca armazenar senhas, tokens de sessão ou dados sensíveis em texto claro. Se for necessário armazenar credenciais, usar criptografia simétrica (AES-256) antes de gravar.

### 3.5 Compartilhamento e APIs de Terceiros

- Verificar se a API de destino tem política de privacidade compatível com LGPD (Art. 26)
- Nunca enviar dados pessoais a APIs não homologadas
- Em payloads de API, usar apenas o mínimo necessário — não enviar registros completos quando apenas um campo é necessário
- Documentar explicitamente quais dados são compartilhados e com qual finalidade

### 3.6 Eliminação de Dados (Art. 15/16)

```python
# Ao término do processo, eliminar dados intermediários
temp_dados_pessoais = None
os.remove(arquivo_temporario_com_pii)
```

**No Rocketbot:** variáveis com dados pessoais devem ser zeradas (`SetVar` com `""`) ao final do fluxo. Arquivos temporários com PII devem ser deletados no bloco `finally` ou no passo de Finalização.

---

## 4. Regras Específicas por Stack

### 4.1 Rocketbot — Variáveis e Comandos

| Situação | Regra |
|---|---|
| Variável com login/senha | Nunca interpolar em `log_message`. Usar tipo `string` com valor default `""` |
| `execScriptPython` com PII | Nunca usar `print()` com dados pessoais — usar `SetVar` para resultado e logar só o ID |
| `request` com autenticação | Header `Authorization` via variável `{TOKEN}` — nunca valor literal no JSON |
| Webhook recebendo dados pessoais | Validar token antes de processar qualquer dado. Não logar o payload cru |
| SQLite (`.db`) | Não armazenar senhas/tokens em claro. Armazenar apenas hashes ou referências |
| `AdvancedExcel` com PII | Não gerar planilhas com dados pessoais em diretórios compartilhados sem controle de acesso |

### 4.2 Python (scripts inline e módulos)

| Situação | Regra |
|---|---|
| Leitura de credenciais | `os.environ.get()` ou parâmetro via `GetVar()` do Rocketbot |
| Tratamento de exceções | `except Exception as e: SetVar('erro', str(e))` — não incluir dados pessoais no `str(e)` |
| Manipulação de arquivos com PII | Usar `try/finally` para garantir fechamento e deleção |
| Chamadas HTTP | Sempre `verify=True` (SSL). Em desenvolvimento, aceitar `verify=False` somente com aprovação explícita |

### 4.3 T-SQL (SQL Server)

| Situação | Regra |
|---|---|
| Queries com CPF/nome | Usar `WHERE` restritivo — nunca `SELECT *` em tabelas com PII |
| Procedures com credenciais | Parâmetros obrigatoriamente via `@param` — nunca concatenação de string |
| Logs de auditoria | Registrar `user_id` e `timestamp` — não registrar o dado em si |
| Views com PII | Aplicar `WITH SCHEMABINDING` e restringir `GRANT` ao mínimo necessário |
| Dados em trânsito (OPENQUERY) | Garantir que o linked server usa conexão criptografada |

### 4.4 JavaScript (DOM e avaliações)

| Situação | Regra |
|---|---|
| Leitura de campos de formulário | Nunca armazenar senha em variável JS além do momento de uso imediato |
| `console.log` | Proibido logar dados pessoais — apenas IDs e status |
| `localStorage`/`sessionStorage` | Nunca armazenar PII no storage do browser durante automação |
| Injeção de credenciais via JS | Usar `element.value = '{VAR}'` — nunca construir string com dados reais no código-fonte |

---

## 5. Checklist de Conformidade LGPD

Aplicar antes de finalizar qualquer robô, módulo ou script que toque em dados pessoais:

### Coleta e Transmissão
- [ ] Toda comunicação com PII usa HTTPS (nunca HTTP)
- [ ] SSL/TLS não está desabilitado (`verify=True`, `ignore_ssl: false`)
- [ ] Apenas os dados estritamente necessários são coletados/transmitidos

### Credenciais e Acesso
- [ ] Nenhuma senha, token ou chave API está hardcoded no código
- [ ] Credenciais são lidas de variáveis de ambiente, `vars` do robô ou cofre
- [ ] O token de autenticação é validado antes de qualquer processamento de dados

### Logs e Debug
- [ ] Nenhum log contém nome, CPF, email, senha, token ou outro PII
- [ ] Em caso de erro, a mensagem de erro não expõe dados pessoais
- [ ] Logs de auditoria registram apenas IDs internos e timestamps

### Armazenamento
- [ ] Dados pessoais em banco de dados não estão em texto claro quando sensíveis
- [ ] Arquivos temporários com PII são deletados ao final do processo
- [ ] Variáveis com PII são zeradas ao término do fluxo

### Ciclo de Vida
- [ ] O dado é eliminado quando o propósito for atingido (Art. 15)
- [ ] Há controle de acesso ao banco/arquivo onde os dados ficam armazenados
- [ ] Dados de terceiros são compartilhados apenas via canais seguros e homologados

---

## 6. Risco e Sanções (Art. 52)

| Penalidade | Descrição |
|---|---|
| Advertência | Com prazo para correção |
| Multa simples | Até **2% do faturamento** ou **R$ 50.000.000** por infração |
| Multa diária | Enquanto a infração persistir |
| Publicização | Divulgação pública da infração confirmada |
| Bloqueio | Suspensão do banco de dados afetado |
| Eliminação | Exclusão compulsória dos dados |
| Suspensão | Até 6 meses das atividades de tratamento |
| Proibição | Parcial ou total das atividades |

> ⚠️ A responsabilidade é solidária entre controlador e operador (Art. 42). Na prática de RPA, quem desenvolve e quem executa a automação são corresponsáveis.

---

## 7. Referência Rápida — O que NUNCA fazer

```
❌ http:// em endpoints com dados pessoais
❌ Senha/token hardcoded no código ou JSON do robô
❌ log_message ou print() com CPF, nome, senha, email
❌ SELECT * em tabelas com PII sem necessidade
❌ Armazenar senha em texto claro em SQLite ou arquivo
❌ Enviar payload completo quando apenas um campo é necessário
❌ ignore_ssl: true em produção
❌ Variáveis com PII sem zerar ao final do fluxo
❌ Dados pessoais em nomes de variáveis visíveis em logs de execução
❌ Compartilhar dados com APIs de terceiros sem base legal documentada
```
