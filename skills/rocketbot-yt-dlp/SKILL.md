---
name: rocketbot-yt-dlp
description: Download video and audio with yt-dlp - download videos, audio, playlists, subtitles, list formats and
  get metadata. Use ao automatizar com o módulo YT-dlp no Rocketbot Studio via MCP.
metadata:
  origem: consolidada
---

# Skill - YT-dlp

> **Versao:** 1.0.0
> **Autor:** Corina Suarez
> **Repositorio:** https://github.com/rocketbot-cl/YT-dlp
> **Market:** https://market.rocketbot.com/module/YT-dlp

## Descricao
Download video and audio with yt-dlp - download videos, audio, playlists, subtitles, list formats and get metadata.

## Comandos Disponiveis

### `downloadVideo`
**Nome:** Download Video
**Descricao:** Download a video, allowing to define the desired quality.
**Parametros:**
- `url`: URL or ID (input, required)
- `output_path`: Output path (folder_select, required)
- `yt_dlp_path`: yt-dlp Path (file_select, optional)
- `quality`: Quality (input, optional)
- `var_`: Assign result to a Variable (input, optional)

### `downloadAudio`
**Nome:** Download Audio
**Descricao:** Download audio from a video URL, and convert it to the desired format.
**Parametros:**
- `url`: URL or ID (input, required)
- `output_path`: Output path (folder_select, required)
- `audio_format`: Audio Format (input, optional)
- `var_`: Assign result to a Variable (input, optional)

### `downloadPlaylist`
**Nome:** Download Playlist
**Descricao:** Download all videos from a playlist.
**Parametros:**
- `url`: URL or ID (input, required)
- `output_path`: Output path (folder_select, required)
- `var_`: Assign result to a Variable (input, optional)

### `listFormats`
**Nome:** List Formats
**Descricao:** List all available formats for a video.
**Parametros:**
- `url`: URL or ID (input, required)
- `yt_dlp_path`: yt-dlp Path (folder_select, optional)
- `var_`: Assign result to a Variable (input, optional)

### `getMetadata`
**Nome:** Get Metadata
**Descricao:** Get metadata of a video without downloading it.
**Parametros:**
- `url`: URL or ID (input, required)
- `var_`: Assign result to a Variable (input, optional)

### `getAvailableSubtitles`
**Nome:** Available subtitles
**Descricao:** Get list of available manual and automatic subtitles languages.
**Parametros:**
- `url`: URL or ID (input, required)
- `var_`: Assign result to a Variable (input, optional)

### `downloadSubtitles`
**Nome:** Download Manual Subtitles
**Descricao:** Download manual subtitles in specific language.
**Parametros:**
- `url`: URL or ID (input, required)
- `output_path`: Output path (folder_select, required)
- `subtitle_format`: Output Format (input, optional)
- `language`: Language (input, optional)
- `var_`: Assign result to a Variable (input, optional)

### `downloadAutoSubtitles`
**Nome:** Download Automatic Subtitles
**Descricao:** Download automatic subtitles in specific language.
**Parametros:**
- `url`: URL or ID (input, required)
- `output_path`: Output path (folder_select, required)
- `subtitle_format`: Output Format (input, optional)
- `language`: Language (input, optional)
- `var_`: Assign result to a Variable (input, optional)

## Aprendizados e Melhorias

### Padroes Observados
_(vazio - sera preenchido com o uso)_

### Erros Comuns e Solucoes
_(vazio - sera preenchido com o uso)_

### Melhores Praticas
_(vazio - sera preenchido com o uso)_

### Historico de Versoes da Skill
_(vazio - sera preenchido com o uso)_
