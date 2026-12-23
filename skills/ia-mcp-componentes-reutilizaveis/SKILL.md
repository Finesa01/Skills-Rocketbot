---
name: ia-mcp-componentes-reutilizaveis
description: Criacao de componentes/sub-robos reutilizaveis e bibliotecas de fluxos no Rocketbot. Use ao padronizar
  blocos comuns (login, leitura de planilha, envio de e-mail).
metadata:
  origem: consolidacao-oficial
---

# Componentes Reutilizaveis

## Principio
Extrair blocos repetidos (login, leitura de Excel, envio de e-mail, tratamento de erro padrao) em **sub-robos** chamados via "Executar outro script", parametrizados por variaveis herdadas (Pai→Filho).

## Boas praticas
- Um sub-robo = uma responsabilidade.
- Entradas/saidas documentadas no cabecalho (skill rocketbot-doc).
- Versionar componentes; manter compatibilidade retroativa.
- Catalogo de componentes oficiais no repositorio do time.

## Exemplos de componentes
| Componente | Entrada | Saida |
|---|---|---|
| Login_Sistema | url, usuario, credencial | sessao ok/erro |
| Ler_Planilha | caminho, aba | matriz de dados |
| Enviar_Alerta | destinatario, assunto, corpo | status envio |
| Tratar_Erro_Padrao | etapa, erro | log + parada controlada |

