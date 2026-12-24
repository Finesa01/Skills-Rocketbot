---
name: rocketbot-doc
description: 'Skill para gerar documentação Markdown de robôs Rocketbot ao final de cada criação ou edição significativa.
  Gera um arquivo .md com nome sugerido baseado na função do robô (ex: Consulta_Receita_Federal.md, Login_Mercado_Livre.md),
  contendo descrição do que o robô faz e o passo a passo do fluxo. O arquivo é salvo no mesmo diretório do arquivo
  do robô. Esta skill é chamada automaticamente pelas skills bot-rocketbot, saturn-rocketbot e rocketbot-module-dev
  ao concluir e aprovar um robô. Também pode ser invocada diretamente quando o usuário pedir para documentar, registrar
  ou gerar o README de um robô existente.'
---

## Rutas portables

`{VAULT_OBSIDIAN}` representa el destino documental elegido por el usuario. Sustituye la ruta del entorno del autor; si no se usa un vault, conserva los documentos en el proyecto acordado.

## Compatibilidad de esta instalación con Codex

Las rutas del vault de Obsidian y sus índices pertenecen al entorno del autor. Usa el destino documental indicado por el usuario; si no existe uno, guarda el resultado en el proyecto actual.

# Rocketbot Doc Skill

## Objetivo

Gerar um arquivo Markdown de documentação técnica para cada robô Rocketbot criado ou
significativamente editado. O arquivo serve como registro de referência para manutenção,
handoff e auditoria futura.

---

## Quando executar

Esta skill deve ser executada **após o robô ter sido criado/atualizado e aprovado** pelo
usuário — ou seja, depois que o usuário confirmar que o robô está funcionando como esperado.

Não gerar documentação para edições menores (correções pontuais, ajuste de uma variável)
a menos que o usuário peça explicitamente.

---

## Passo 1 — Definir o nome do arquivo

Gerar um nome de arquivo descritivo baseado na **função principal** do robô, não no nome
técnico interno. Use snake_case com inicial maiúscula por palavra.

**Exemplos:**
- Robô que consulta CNPJ na Receita Federal → `Consulta_Receita_Federal.md`
- Robô que faz login no Mercado Livre → `Login_Mercado_Livre.md`
- Robô que envia relatório por e-mail → `Envio_Relatorio_Email.md`
- Robô que processa planilha de vendas → `Processamento_Planilha_Vendas.md`

Sugerir o nome ao usuário e confirmar antes de salvar. Se o usuário propuser outro nome,
usar o nome dele.

---

## Passo 2 — Determinar onde salvar

O arquivo deve ser salvo **no mesmo diretório do arquivo do robô**. Verificar com o usuário
qual é o caminho do projeto/robô quando não estiver claro:

- **Rocketbot local**: normalmente o JSON do robô está em alguma pasta do projeto. Perguntar
  ao usuário: *"Em qual pasta está o arquivo do robô para que eu salve a documentação junto?"*
- **Saturn Studio**: como o robô é cloud, perguntar ao usuário onde ele deseja salvar o `.md`
  localmente (pasta do projeto no repositório, por exemplo).
- **Módulo**: salvar dentro da pasta do módulo, na raiz (ao lado do `package.json`).

---

## Passo 3 — Estrutura do documento

Usar esta estrutura base, adaptando conforme a complexidade do robô:

```markdown
# [Nome do Robô]

## O que este robô faz

[Descrição clara em 2-4 frases. O que automatiza, qual sistema acessa, qual resultado entrega.]

## Gatilho

[Como o robô é iniciado: webhook POST, agendamento cron, execução manual, etc.]

## Pré-requisitos

- [Acesso necessário, credenciais, módulos instalados, etc.]

## Passo a passo do fluxo

1. **[Nome do passo]** — [O que acontece neste passo]
2. **[Nome do passo]** — [O que acontece neste passo]
3. ...

## Variáveis

| Variável | Tipo | Descrição |
|---|---|---|
| `nomeVar` | string | Para que serve |

## Integrações externas

| Sistema | Tipo | Endpoint / Detalhe |
|---|---|---|
| Nome da API | REST GET | `https://...` |

## Observações técnicas

- [Comportamentos não-óbvios, regras de negócio embutidas, limitações conhecidas]
- [Módulos extras usados e por quê]

## Histórico

| Data | Versão | Alteração |
|---|---|---|
| AAAA-MM-DD | 1.0 | Criação inicial |
```

---

## Seções opcionais (incluir quando aplicável)

**Tratamento de erros** — quando há trycatch com respostas de erro documentadas:
```markdown
## Tratamento de erros

| Situação | Resposta |
|---|---|
| Token inválido | HTTP 401 — `{"error": "Unauthorized"}` |
| Campo ausente no body | HTTP 400 — `{"error": "Bad Request"}` |
| Falha na API externa | HTTP 502 — `{"error": "External API error"}` |
```

**Exemplos de uso** — quando o robô recebe entrada (webhook, parâmetros):
```markdown
## Exemplos de uso

### Requisição de entrada
\`\`\`json
{
  "campo": "valor_exemplo"
}
\`\`\`

### Resposta de sucesso
\`\`\`json
{
  "success": true,
  "dados": { ... }
}
\`\`\`
```

---

## Passo 4 — Salvar o arquivo

Salvar o arquivo `.md` no diretório confirmado com o usuário. Após salvar, informar o
caminho completo do arquivo gerado.

---

## Passo 5 — Atualizar o Obsidian (quando aplicável)

Se o usuário mantém o vault em `{VAULT_OBSIDIAN}`, registrar
também lá:

1. Criar ou atualizar nota em `01-Robos/` com link para o `.md` gerado
2. Adicionar entrada no `08-Logs-de-Aprendizado/📓 Log de Aprendizado.md`
3. Atualizar `00-INDEX.md` se for um robô novo

---

## Notas gerais

- **Tom técnico, objetivo** — sem texto decorativo ou marketing
- **Passo a passo deve refletir o fluxo real** do JSON do robô, não uma descrição genérica
- **Variáveis e integrações** devem ser extraídas do código real, não inventadas
- Se alguma seção não se aplica (ex: sem integrações externas), omiti-la completamente
