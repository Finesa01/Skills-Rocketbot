---
name: rocketbot-officeoutlook
description: Automação do aplicativo desktop Microsoft Outlook via COM. Conecta, lê, envia, responde, move e salva
  e-mails. Use ao automatizar com o módulo OfficeOutlook no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill: OfficeOutlook (Módulo)

## Descrição
Automação do aplicativo desktop Microsoft Outlook via COM. Conecta, lê, envia, responde, move e salva e-mails.

> **Plataformas:** Windows (requer Outlook instalado)

## Comandos Disponíveis

| Título | module | Descrição |
|--------|--------|-----------|
| Conectar ao Outlook | `connect` | Conecta à instância do Outlook |
| Criar pasta | `makeDir` | Cria pasta no Outlook |
| Listar Pastas | `list_folders` | Lista todas as pastas |
| Pesquisar e-mail por filtro | `search` | Pesquisa e-mails com filtro |
| Ler e-mail por EntryID | `readEmail` | Lê dados do e-mail por EntryID |
| Mover e-mail para pasta | `moveEmail` | Move por EntryID |
| Mover e-mail por nome | `moveEmailByName` | Move para pasta pelo nome |
| Marcar como não lido | `markAsUnread` | Marca e-mail como não lido |
| Enviar E-mail | `sendEmail` | Envia e-mail com anexo |
| Responder E-mail | `replyEmail` | Responde usando EntryID |
| Reenviar E-mail | `Forward` | Reenvia para destinatário |
| Salvar E-mail | `SaveAs` | Salva como .msg |
| Extrair tabela do e-mail | `extractTable` | Extrai tabela HTML do corpo |
| Baixar anexos por EntryID | `get_attachments` | Baixa anexos em pasta |
| Ler arquivo .msg | `read_msg` | Lê arquivo .msg e salva em variável |

## Parâmetros Comuns
- `session` — Sessão do Outlook (deixar vazio para padrão)
- `entry_id` — Identificador único do e-mail (EntryID)
- `result` / `var` — Variável para resultado

## Exemplo de Uso

```json
{
  "father": "module",
  "command": "{\"module_name\":\"OfficeOutlook\",\"module\":\"connect\",\"account\":\"{email}\",\"whereToSave\":\"{conn}\",\"session\":\"session1\"}",
  "module": "connect",
  "group": "scripts"
}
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
