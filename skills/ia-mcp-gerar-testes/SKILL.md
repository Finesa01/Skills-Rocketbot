---
name: ia-mcp-gerar-testes
description: Geracao de casos de teste e roteiros de validacao para robos Rocketbot. Use ao pedir testes, validacao
  de qualidade ou criterios de aceitacao de uma automacao.
metadata:
  origem: consolidacao-oficial
---

# Testes e Qualidade — Geracao de Testes para Robos

## Tipos de Teste
- **Caminho feliz** — entrada valida, saida esperada.
- **Bordas** — vazio, volume alto, caracteres especiais/acentos, datas limite.
- **Falha controlada** — sistema indisponivel, credencial invalida, arquivo ausente → robo deve logar e parar com status de erro (nao travar).
- **Idempotencia** — reexecucao nao duplica efeitos.

## Estrutura de um caso
| ID | Pre-condicao | Entrada | Acao | Resultado esperado | Status |
|----|-------------|---------|------|--------------------|--------|

## Validacao via MCP
1. `execute_robot` com dados de teste controlados.
2. `get_last_logs` — conferir marcos de inicio/fim e ausencia de erro.
3. Verificar artefatos gerados (arquivos, registros em BD, e-mails).
4. Registrar evidencias e resultado no documento de teste.

## Criterios de aceitacao
Robo so e "Oficial/produtivo" quando: trata erros, fecha recursos, nao expoe PII, tem logs de inicio/fim e passou nos casos de borda.

