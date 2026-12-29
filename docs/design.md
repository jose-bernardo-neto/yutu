# Playlist Downloader em Blood: design

Aprovado em 2026-12-29. Referência: `../rewrite-basis` (C#, Apache-2.0), que não é alterado.

## Objetivo
App desktop para Windows, escrito em Blood, que baixa playlists, canais e vídeos do YouTube,
parecido com o YoutubePlaylistDownloader.

## Primeira versão
- Telas: Baixar, Fila, Em massa, Configurações. (Primeira versão. As telas de hoje estão em [design-system.md](design-system.md).)
- Vídeo (qualidade, mp4/mkv) ou só áudio (mp3, m4a, opus, flac, wav), intervalo da playlist,
  legendas, tags, padrão do nome do arquivo, pular os já baixados.
- Fila com progresso, velocidade, cancelar e tentar de novo. Um vídeo com erro não para os outros.
- Tema claro e escuro; português e inglês.

## Fora
Outros 12 idiomas, atualizador automático, instalador.

## Abordagens
1. **yt-dlp e ffmpeg como processos (escolhida):** mudanças do YouTube se resolvem atualizando o yt-dlp.
2. Extração do YouTube em Blood: sem yt-dlp, mas frágil e muito mais cara.

## Restrições
- Blood 0.0.25, Clang 16+, Windows x86-64. `pkg/ui` no Windows é experimental.
- O YouTube pode exigir login ("confirm you're not a bot"). O app explica o erro e não tenta contornar.
- Links entram no yt-dlp depois de `--`, sem shell, e só hosts do YouTube são aceitos.

## Decisões de construção
- `ui.app.Runner` com laço próprio: a janela só desenha o estado; entre quadros, `engine` lê a saída
  do processo sem bloquear.
- Um processo do yt-dlp por item da fila (`--ignore-errors`), um item por vez.
- Cancelar encerra a árvore de processos (yt-dlp e ffmpeg).
