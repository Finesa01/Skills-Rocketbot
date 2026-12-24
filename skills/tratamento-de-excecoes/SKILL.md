---
name: tratamento-de-excecoes
description: Padroes de tratamento de erros, retentativas, circuit breaker e recuperacao de falhas em robos Rocketbot.
  Use ao projetar robustez de uma automacao.
metadata:
  origem: consolidacao-oficial
---

# Tratamento de Excecoes — Padroes Rocketbot

## 1. Try/Catch
Envolver pontos de falha (rede, login, arquivo, BD) em `trycatch` (`group: logic`): bloco `children` = try, `else` = catch. No catch: logar com `log_message` nivel `error` e decidir parar/continuar.

## 2. Validacao apos operacao
Todo comando com retorno → `evaluateIf` (`'{resultado}' != ''`): ok segue, else loga e para.

## 3. Retentativas
Para operacoes idempotentes (HTTP GET, leitura): loop `for` com contador + `evaluatewhile`, backoff via "Esperar". Limite de tentativas; ao esgotar, registrar e escalar.

## 4. Circuit Breaker
Apos N falhas consecutivas de um sistema externo, abrir o "circuito": parar de tentar, registrar incidente e (opcional) acionar alerta via `RocketLog`/Email, evitando martelar o sistema.

## 5. Recuperacao de falhas
- Checkpoints: persistir progresso (datastore/arquivo) para retomar do ponto.
- Compensacao: desfazer efeitos parciais quando o processo nao completa.
- Limpeza garantida: fechar navegador/BD/arquivos no catch tambem.

## 6. Niveis de log
`trace` < `info` < `warn` < `error` < `fatal`. Nunca logar PII.

