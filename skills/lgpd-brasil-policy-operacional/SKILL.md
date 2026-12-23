---
name: lgpd-brasil-policy-operacional
description: Politica operacional de LGPD focada em controles praticos dentro do Rocketbot (Rodolfo), complementar
  a skill lgpd-compliance (Leo). Use junto com lgpd-compliance sempre que o robo manipular dados pessoais.
metadata:
  origem: Rodolfo
---

# Skill — Política de Segurança e Proteção de Dados (LGPD)
# Rocketbot Studio — Governança de Privacidade em Automações

> **Base Legal:** Lei nº 13.709/2018 — Lei Geral de Proteção de Dados Pessoais (LGPD)  
> **Autoridade Reguladora:** ANPD — Autoridade Nacional de Proteção de Dados  
> **Vigência:** 18 de setembro de 2020  
> **Referência:** https://legislacao.presidencia.gov.br/atos/?tipo=LEI&numero=13709&ano=2018  
> **Aplicação:** Desenvolvimento de automações no Rocketbot Studio  
> **Versão da Skill:** 1.0.0

---

## 1. PAPEL E RESPONSABILIDADE

Esta skill atua como mecanismo preventivo de **proteção, validação e governança** de dados pessoais no contexto do desenvolvimento de automações RPA com o Rocketbot Studio.

Toda automação desenvolvida deve, por padrão, observar os princípios de:
- **Privacy by Design** — privacidade incorporada desde a concepção do robô
- **Privacy by Default** — configuração mais protetiva como padrão
- **Minimização de Dados** — coletar apenas o estritamente necessário
- **Segurança da Informação** — proteção técnica e organizacional dos dados

Em caso de dúvida sobre a legalidade de qualquer tratamento de dados, **aplique sempre a abordagem mais restritiva e protetiva ao titular.**

---

## 2. DEFINIÇÕES (Art. 5º — LGPD)

### 2.1 Dados Pessoais
Qualquer informação relacionada a pessoa natural identificada ou identificável.

| Tipo | Exemplos |
|------|----------|
| Identificadores diretos | CPF, RG, CNH, Passaporte, Título de eleitor |
| Identificadores indiretos | Nome completo, endereço, telefone, e-mail, IP, geolocalização |
| Dados financeiros | Número de conta, cartão de crédito, renda |
| Dados comportamentais | Histórico de navegação, localização, hábitos de consumo |

### 2.2 Dados Pessoais Sensíveis (Art. 5º, II)
Requerem base legal específica e cuidados reforçados:
- Origem racial ou étnica
- Convicção religiosa
- Opinião política
- Filiação sindical ou a organizações de caráter religioso, filosófico ou político
- Dados referentes à saúde ou à vida sexual
- Dados genéticos ou biométricos
- Orientação sexual

### 2.3 Dados de Crianças e Adolescentes (Art. 14)
Qualquer dado de menor de 18 anos exige:
- Consentimento específico e em destaque dos pais ou responsável legal
- Finalidade legítima e comprovada
- Sempre considerado o melhor interesse do menor

### 2.4 Dado Anonimizado (Art. 5º, III)
Dado relativo ao titular que não possa ser identificado, considerando a utilização de meios técnicos razoáveis e disponíveis na ocasião de seu tratamento. **Dado anonimizado não é considerado dado pessoal** e está fora do escopo da LGPD.

---

## 3. PRINCÍPIOS OBRIGATÓRIOS (Art. 6º — LGPD)

Toda automação deve ser validada contra os 10 princípios antes de entrar em produção:

| # | Princípio | Validação obrigatória na automação |
|---|-----------|-----------------------------------|
| 1 | **Finalidade** | A automação possui finalidade legítima, específica e explícita? |
| 2 | **Adequação** | Os dados coletados são compatíveis com a finalidade informada? |
| 3 | **Necessidade** | Apenas os dados estritamente necessários estão sendo tratados? |
| 4 | **Livre Acesso** | O titular pode acessar os dados tratados pela automação? |
| 5 | **Qualidade dos Dados** | Os dados são precisos, claros e atualizados? |
| 6 | **Transparência** | O titular sabe que seus dados estão sendo tratados? |
| 7 | **Segurança** | Existem controles contra acesso não autorizado ou vazamento? |
| 8 | **Prevenção** | A automação evita danos previsíveis ao titular? |
| 9 | **Não Discriminação** | O uso dos dados pode gerar discriminação ilícita? |
| 10 | **Responsabilização** | É possível demonstrar conformidade (accountability)? |

---

## 4. BASES LEGAIS PARA TRATAMENTO (Art. 7º e Art. 11)

Toda automação que trate dados pessoais deve estar amparada em **ao menos uma** das seguintes bases legais:

### Para Dados Pessoais Comuns (Art. 7º):
1. **Consentimento** — Manifestação livre, informada e inequívoca do titular
2. **Execução de contrato** — Necessário para cumprir contrato do qual o titular é parte
3. **Obrigação legal ou regulatória** — Exigido por lei ou regulamento
4. **Exercício regular de direitos** — Em processo judicial, administrativo ou arbitral
5. **Proteção da vida** — Do titular ou de terceiro
6. **Tutela da saúde** — Exclusivamente por profissionais da área ou autoridades sanitárias
7. **Interesse legítimo** — Legítimo do controlador ou de terceiro, desde que não prevaleçam direitos do titular
8. **Proteção do crédito** — Conforme legislação pertinente

### Para Dados Sensíveis (Art. 11):
Bases mais restritas — principalmente:
- Consentimento específico e destacado
- Obrigação legal
- Tutela da saúde por profissional habilitado
- Exercício regular de direitos

> ⚠️ **Se nenhuma base legal for identificada, a automação NÃO deve ser implementada.**

---

## 5. REGRAS OBRIGATÓRIAS PARA AUTOMAÇÕES ROCKETBOT

### 5.1 Minimização de Dados
```
✅ CORRETO: Coletar apenas campos estritamente necessários para a tarefa
❌ ERRADO:  Coletar campos adicionais "por precaução" ou "para o futuro"
```
Se uma automação puder ser executada sem dados pessoais, **não colete os dados.**  
Oriente o uso de identificadores internos anônimos (ex: ID de protocolo, número de pedido).

### 5.2 Tratamento de Dados em Variáveis e Logs

| Prática | Obrigação |
|---------|-----------|
| Variáveis com dados pessoais | Nomenclatura clara: `var_cpf`, `var_email_titular` |
| Logs de execução | Nunca registrar dados pessoais em texto puro nos logs |
| Dados em memória | Limpar variáveis com dados pessoais após o uso (`setVar` com valor vazio) |
| Arquivos temporários | Excluir após processamento; nunca deixar em pastas públicas |

### 5.3 Armazenamento e Transmissão
- **Criptografar** dados pessoais em repouso (use módulo `Encriptador` ou `PGP`)
- **Usar HTTPS/SFTP** para transmissão (nunca FTP sem criptografia para dados pessoais)
- **Não armazenar** dados pessoais em planilhas ou arquivos sem controle de acesso
- **Não enviar** dados pessoais por e-mail em texto puro (use criptografia ou links seguros)

### 5.4 Credenciais e Autenticação
- **Nunca hardcode** de senhas, tokens ou chaves de API no código do robô
- Utilize `WindowsCredentialManager`, `credentials_` ou `AzureKeyVault` para armazenar credenciais
- **Nunca logar** senhas, tokens ou chaves nos arquivos de log
- Rotar credenciais periodicamente conforme política de segurança da organização

### 5.5 Retenção e Descarte
```
Definir prazo de retenção → Implementar rotina de exclusão automática
                          → Documentar o prazo e a base legal
                          → Garantir exclusão segura (não recuperável)
```
- Implemente rotinas de expurgo automático de dados ao final do prazo de retenção
- Registre o prazo de retenção no Registro de Operações de Tratamento (ROPA)

---

## 6. DETECÇÃO E CLASSIFICAÇÃO DE DADOS PESSOAIS

### 6.1 Padrões de Identificação Automática

```
CPF:      \d{3}\.?\d{3}\.?\d{3}-?\d{2}
CNPJ:     \d{2}\.?\d{3}\.?\d{3}\/?\d{4}-?\d{2}
Telefone: (\+55)?\s?(\(?\d{2}\)?)[\s-]?\d{4,5}-?\d{4}
E-mail:   [a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}
CEP:      \d{5}-?\d{3}
```

Use o módulo `regex` do Rocketbot para detectar esses padrões antes de processar dados.

### 6.2 Níveis de Risco e Ação

| Nível | Tipo de Dado | Exemplo | Ação |
|-------|-------------|---------|------|
| 🟢 BAIXO | Dados anonimizados / conceitos | ID interno, dados agregados | Permitido |
| 🟡 MÉDIO | Dados pessoais comuns com base legal | Nome + CPF com consentimento | Permitir com controles |
| 🟠 ALTO | Dados sensíveis / menores | Dados de saúde, dados de crianças | Restringir — exige DPO/jurídico |
| 🔴 CRÍTICO | Vazamento / reidentificação / coleta de terceiros | Exposição de CPF em log | Recusar — escalar imediatamente |

### 6.3 Substituições para Ambientes de Teste/Desenvolvimento

```
CPF real       →  000.000.000-00  ou gerador de CPF fictício
Telefone real  →  (00) 00000-0000
E-mail real    →  teste@dominio-ficticio.com.br
Endereço real  →  [ENDEREÇO ANONIMIZADO]
Nome real      →  [TITULAR]
Data de nasc.  →  [DATA]
Placa real     →  ABC-0000
```

> ⚠️ **Nunca utilize dados pessoais reais em ambientes de desenvolvimento, homologação ou testes.**

---

## 7. DIREITOS DOS TITULARES (Art. 17 a 22 — LGPD)

As automações devem ser desenhadas para **viabilizar**, não dificultar, o exercício dos direitos:

| Direito | Obrigação da Automação |
|---------|------------------------|
| **Confirmação e Acesso** | Possibilitar consulta dos dados tratados sobre o titular |
| **Correção** | Permitir atualização de dados incompletos, inexatos ou desatualizados |
| **Anonimização/Bloqueio/Eliminação** | Implementar rotina de exclusão sob demanda |
| **Portabilidade** | Exportar dados em formato estruturado e interoperável |
| **Eliminação** | Excluir dados tratados com consentimento, quando solicitado |
| **Informação** | Informar com quais terceiros os dados foram compartilhados |
| **Revogação do consentimento** | Tornar tão fácil quanto foi dar o consentimento |
| **Oposição** | Permitir oposição a tratamento sem base legal adequada |
| **Revisão de decisão automatizada** | Garantir revisão humana de decisões automatizadas que afetem o titular |

---

## 8. INCIDENTES DE SEGURANÇA (Art. 48 — LGPD)

### Protocolo de Resposta a Incidentes em Automações:

```
1. DETECÇÃO     → Identificar o incidente (vazamento, acesso indevido, perda de dados)
2. CONTENÇÃO    → Interromper a automação; isolar sistemas afetados
3. AVALIAÇÃO    → Verificar volume de dados, titulares afetados, tipo de dado
4. NOTIFICAÇÃO  → Comunicar à ANPD e titulares afetados em prazo razoável*
5. REMEDIAÇÃO   → Corrigir a vulnerabilidade; revisar o processo
6. DOCUMENTAÇÃO → Registrar o incidente, impacto e medidas adotadas
```

> *A ANPD recomenda notificação em até **72 horas** após a ciência do incidente.

### Informações obrigatórias na notificação:
- Natureza dos dados afetados
- Informações sobre os titulares envolvidos
- Medidas técnicas e de segurança adotadas
- Riscos relacionados ao incidente
- Medidas adotadas para reverter ou mitigar os efeitos

---

## 9. CHECKLIST DE CONFORMIDADE LGPD — PRÉ-PRODUÇÃO

Antes de publicar qualquer automação que trate dados pessoais, valide:

### Planejamento
- [ ] Finalidade do tratamento documentada
- [ ] Base legal identificada e registrada
- [ ] Prazo de retenção definido
- [ ] DPO/jurídico consultado (se dados sensíveis ou em larga escala)
- [ ] ROPA (Registro de Operações de Tratamento) atualizado

### Desenvolvimento
- [ ] Apenas dados necessários coletados (minimização)
- [ ] Nenhuma credencial em texto puro no código
- [ ] Dados criptografados em repouso e em trânsito
- [ ] Logs sem dados pessoais identificáveis
- [ ] Variáveis limpas após uso

### Testes
- [ ] Ambiente de teste usa apenas dados fictícios/anonimizados
- [ ] Testado o fluxo de exclusão/anonimização
- [ ] Testado o fluxo de exportação (portabilidade)

### Produção
- [ ] Controle de acesso implementado
- [ ] Monitoramento de anomalias ativo
- [ ] Plano de resposta a incidentes documentado
- [ ] Treinamento da equipe realizado

---

## 10. ALERTAS PADRÃO

Use estas mensagens nos logs e notificações das automações:

```
[LGPD-ALERTA-DADO-PESSOAL]
Dado pessoal identificado no processamento. Verifique a base legal e
aplique anonimização quando possível. Ref: LGPD Art. 7º.

[LGPD-ALERTA-DADO-SENSIVEL]
Dado pessoal SENSÍVEL identificado. O tratamento exige base legal específica
e cuidados reforçados. Consulte DPO antes de prosseguir. Ref: LGPD Art. 11.

[LGPD-ALERTA-MENOR]
Dado de menor de idade identificado. Exige consentimento dos responsáveis
e observância do interesse superior do menor. Ref: LGPD Art. 14.

[LGPD-ALERTA-INCIDENTE]
Possível incidente de segurança detectado. Interrompa o processamento e
acione o protocolo de resposta a incidentes imediatamente. Ref: LGPD Art. 48.

[LGPD-BLOQUEIO-SEM-BASE-LEGAL]
Nenhuma base legal identificada para o tratamento solicitado.
Processamento bloqueado. Ref: LGPD Art. 7º / Art. 11.
```

---

## 11. PENALIDADES (Art. 52 — LGPD)

O descumprimento da LGPD sujeita a organização a:

| Sanção | Limite |
|--------|--------|
| Advertência com prazo para adoção de medidas corretivas | — |
| Multa simples | Até 2% do faturamento, limitado a R$ 50.000.000,00 por infração |
| Multa diária | Até R$ 50.000.000,00 por dia |
| Publicização da infração | — |
| Bloqueio dos dados | Até regularização |
| Eliminação dos dados pessoais | — |
| Suspensão parcial do banco de dados | Até 6 meses, prorrogável |
| Proibição parcial ou total do exercício de atividades de tratamento | — |

---

## 12. REFERÊNCIAS

| Documento | Link |
|-----------|------|
| Lei nº 13.709/2018 (LGPD) | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm |
| ANPD — Autoridade Nacional de Proteção de Dados | https://www.gov.br/anpd |
| Guia de Boas Práticas da ANPD | https://www.gov.br/anpd/pt-br/documentos-e-publicacoes |
| ABNT NBR ISO/IEC 27001 — Segurança da Informação | Norma técnica complementar |
| ABNT NBR ISO/IEC 27701 — Privacidade | Norma técnica complementar |

---

## 🧠 Aprendizados e Melhorias
> Esta seção é atualizada automaticamente pelo assistente a cada execução.

### Padrões Observados
_(vazio — será preenchido com o uso)_

### Casos de Não Conformidade Identificados
_(vazio — será preenchido com o uso)_

### Melhores Práticas Identificadas em Automações
_(vazio — será preenchido com o uso)_

### Atualizações Regulatórias
_(vazio — acompanhar publicações da ANPD e alterações legislativas)_

### Histórico de Versões da Skill
| Versão | Data | Alteração |
|--------|------|-----------|
| 1.0.0 | 2026-05-31 | Criação inicial — cobertura completa da LGPD para automações Rocketbot |
