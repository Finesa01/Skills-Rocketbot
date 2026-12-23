---
name: performance-e-escalabilidade
description: Boas praticas de performance, paralelismo, filas e escalabilidade para robos Rocketbot e orquestracao.
  Use ao otimizar tempo de execucao ou volume.
metadata:
  origem: consolidacao-oficial
---

# Performance e Escalabilidade

## Execucao
- Substituir `sleep` fixo por "Esperar por Objeto/Imagem" (reduz tempo morto).
- Reusar conexoes/navegador dentro do mesmo fluxo; fechar ao final.
- Processar em lote (ler todas as linhas, operar em memoria, escrever uma vez).

## Paralelismo e Filas
- Dividir grandes volumes em fila (datastore/tabela de controle com status: pendente/processando/ok/erro).
- Multiplos robos consumindo a fila (Orchestrator_Framework / Process_Manager).
- Garantir atomicidade ao marcar item como "processando" para evitar duplicidade.

### Viabilidade de execução em paralelo por tecnologia (docs.rocketbot.com/buenas-practicas-en-la-creacion-de-bots)
Antes de planejar múltiplas instâncias do mesmo robô, verificar se a tecnologia-alvo suporta:

| Tecnologia | Paralelizável? | Condição |
|---|---|---|
| Sistemas Web (internos/externos) | Sim | O sistema precisa permitir múltiplas sessões simultâneas |
| Banco de dados, APIs, E-mail | Sim | — |
| SAP GUI Scripting | Sim | Habilitar GUI Scripting; uma sessão por robô |
| App Java cliente-servidor | Provável | Múltiplas sessões, conta própria por robô, app gravável |
| App Windows (.NET) cliente-servidor | Sim | Múltiplas sessões, conta própria por robô, app gravável |
| Microsoft Word/Excel | Sim | Cada robô deve operar em arquivos diferentes |
| OCR / Virtualização (grupo `virtual`) | **Não** | Usar VMs ou equipamentos físicos separados, com licenças individuais — virtualização não permite múltiplas execuções na mesma máquina |

## Escalabilidade
- Orquestrar via Orchestrator_Framework (transacoes, RTFramework) ou Saturn Studio (cloud, headless).
- Robos sem estado compartilhado escalam horizontalmente.

## Recursos
- Liberar memoria de variaveis grandes (`SetVar` vazio) apos uso.
- Evitar leitura repetida de arquivos/planilhas.

