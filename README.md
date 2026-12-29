# Yutu

App desktop para Windows que baixa vídeos, playlists e canais do YouTube, escrito em Blood.
A interface e a fila são em Blood; o download é feito pelo yt-dlp e a conversão pelo ffmpeg.

## Compilar

Precisa do Blood 0.0.25, do Clang 16+ (`winget install LLVM.LLVM`) e do Visual Studio Build Tools com C++.
Coloque o `yt-dlp.exe` em `tools\` e rode:

    powershell -ExecutionPolicy Bypass -File build.ps1

O programa sai em `build\PlaylistDownloader.exe`. Mantenha a pasta `build\tools` junto dele.
O ffmpeg e o Node.js precisam estar no `PATH` (o yt-dlp usa o Node para o YouTube).

## Testar

    blood test --engine vm links_tests.blood options_tests.blood report_tests.blood queue_tests.blood
    blood test --engine native state_tests.blood

## Onde está cada coisa

| Arquivo | Papel |
|---|---|
| `links.blood` | reconhece links do YouTube e recusa o resto |
| `options.blood` | opções e argumentos do yt-dlp |
| `report.blood` | lê o que o yt-dlp imprime |
| `queue.blood` | fila, progresso, cancelar e repetir |
| `engine.blood` | processos filhos, sem travar a janela |
| `state.blood`, `views.blood`, `strings.blood` | estado, telas e textos |
| `main.blood` | laço da janela |

As configurações ficam em `%APPDATA%\BloodPlaylistDownloader\settings.json`.

Inspirado no [YoutubePlaylistDownloader](https://github.com/shaked6540/YoutubePlaylistDownloader) (Apache-2.0).
Baixe apenas conteúdo que você tem direito de baixar.
