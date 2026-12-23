---
name: rocketbot-twitter
description: Module to interact with Twitter (X) API. Allows connecting, sending tweets, reading mentions, user
  timelines, and more. Use ao automatizar com o módulo Twitter no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - Twitter

> **Versao:** 1.2.2
> **Autor:** Nicolas Liendro
> **Repositorio:** https://github.com/rocketbot-cl/Twitter
> **Market:** https://market.rocketbot.com/module/Twitter

## Descricao
Module to interact with Twitter (X) API. Allows connecting, sending tweets, reading mentions, user timelines, and more.

## Comandos Disponiveis

### `connect`
**Nome:** Connect
**Descricao:** Connect to Twitter API using credentials
**Parametros:**
- `api_key`: API Key (input, required)
- `api_secret`: API Secret (input, required)
- `access_token`: Access Token (input, required)
- `access_token_secret`: Access Token Secret (input, required)

### `send_tweet`
**Nome:** Send Tweet
**Descricao:** Send a tweet
**Parametros:**
- `tweet`: Tweet text (input, required)
- `result`: Variable to store result (input, optional)

### `get_tweets`
**Nome:** Get Tweets
**Descricao:** Get tweets from a search query
**Parametros:**
- `query`: Search query (input, required)
- `count`: Number of tweets (input, optional)
- `result`: Variable to store result (input, optional)

### `get_mentions`
**Nome:** Get Mentions
**Descricao:** Get mentions of the authenticated user
**Parametros:**
- `count`: Number of mentions (input, optional)
- `result`: Variable to store result (input, optional)

### `get_user_id`
**Nome:** Get User ID
**Descricao:** Get user ID from username
**Parametros:**
- `username`: Username (input, required)
- `result`: Variable to store result (input, optional)

### `user_timeline`
**Nome:** User Timeline
**Descricao:** Get timeline of a user
**Parametros:**
- `username`: Username (input, required)
- `count`: Number of tweets (input, optional)
- `result`: Variable to store result (input, optional)

### `retweet`
**Nome:** Retweet
**Descricao:** Retweet a tweet by ID
**Parametros:**
- `tweet_id`: Tweet ID (input, required)
- `result`: Variable to store result (input, optional)

### `get_tweet_info`
**Nome:** Get Tweet Info
**Descricao:** Get information about a specific tweet
**Parametros:**
- `tweet_id`: Tweet ID (input, required)
- `result`: Variable to store result (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
