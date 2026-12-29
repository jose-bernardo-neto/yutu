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
- No máximo dois processos do yt-dlp (`--ignore-errors`), cada um em um vídeo. O segundo entra quando a
  média de um download sozinho passa de 900 KB/s, ou enquanto o primeiro converte áudio. Mais que isso
  aumenta o risco de o YouTube bloquear por excesso de pedidos.
- Na mesma lista, o segundo processo vem do fim para o começo (`-I ::-1`). Eles param ao se encontrar, sem
  combinar antes quem baixa o quê. Listas com menos de três vídeos restantes não são divididas.
- O segundo não entra enquanto o YouTube pede login, e a média só conta depois de 1 MB de cada arquivo.
- O mesmo endereço nunca roda duas vezes ao mesmo tempo, porque escreveria nos mesmos arquivos.
- M4A e Opus já existem no YouTube e são gravados sem reconverter; MP3, FLAC e WAV são convertidos.
- Cancelar encerra a árvore de processos (yt-dlp e ffmpeg).
