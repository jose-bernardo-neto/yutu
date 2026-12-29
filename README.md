# Yutu

App desktop para Windows que baixa vídeos, playlists e canais do YouTube, escrito em Blood.
A interface e a fila são em Blood; o download é feito pelo yt-dlp e a conversão pelo ffmpeg.

## Compilar

Precisa do Blood 0.0.25, do Clang 16+ (`winget install LLVM.LLVM`) e do Visual Studio Build Tools com C++.
Coloque o `yt-dlp.exe` em `tools\` e rode:

    powershell -ExecutionPolicy Bypass -File build.ps1

O programa sai em `build\Yutu.exe`. Mantenha as pastas `build\tools` e `build\assets` junto dele.
O ffmpeg e o Node.js podem estar em `tools\` ou no `PATH` (o yt-dlp usa o Node para o YouTube).

## Criar o instalador

Precisa do Inno Setup 6.7+ (`winget install JRSoftware.InnoSetup`) e destes programas em `tools\`, que vão junto:
`yt-dlp.exe`, `node.exe`, `ffmpeg.exe`, `ffprobe.exe` e `vcruntime140.dll`. Depois rode:

    powershell -ExecutionPolicy Bypass -File installer.ps1

Ele compila o app e cria `build\installer\Yutu-Setup-VERSÃO.exe`, com a versão de `package.blood`.
Para experimentar mudanças nas telas, `-Fast -SkipBuild` cria um maior, bem mais depressa, em `build\installer-test`.
O instalador não pede administrador: instala em `%LOCALAPPDATA%\Programs\Yutu`. Desinstalar mantém as configurações.
Ele não tem assinatura digital, por isso o Windows pode mostrar um aviso ao abrir.
Ao trocar um programa de `tools\`, atualize a licença dele em `installer/licenses`.

## Testar

    blood test --engine vm links_tests.blood options_tests.blood report_tests.blood queue_tests.blood design_tests.blood
    blood test --engine native state_tests.blood mascot_tests.blood

## Onde está cada coisa

| Arquivo | Papel |
|---|---|
| `links.blood` | reconhece links do YouTube e recusa o resto |
| `options.blood` | opções e argumentos do yt-dlp |
| `report.blood` | lê o que o yt-dlp imprime |
| `queue.blood` | fila, progresso, cancelar, repetir e quem baixa o quê (até dois vídeos por vez) |
| `engine.blood` | processos filhos, sem travar a janela |
| `crew.blood` | os processos do yt-dlp que executam a fila |
| `e2e.blood` | baixa uma lista pelo terminal, para medir e testar |
| `design.blood` | design system: cores, letra, ícones e componentes ([docs](docs/design-system.md)) |
| `state.blood`, `views.blood`, `strings.blood` | estado, telas e textos |
| `mascot.blood` | movimentos da mascote |
| `main.blood` | laço da janela |
| `installer/` | telas, textos e licenças do instalador |
| `assets/` | fontes, mascote e ícone; `python assets/make.py` refaz as imagens (usa ffmpeg e o Edge); os desenhos são os SVG de `assets/poses`, e `lemur.svg` tem as partes da mascote |

As configurações ficam em `%APPDATA%\Yutu\settings.json`.

Inspirado no [YoutubePlaylistDownloader](https://github.com/shaked6540/YoutubePlaylistDownloader) (Apache-2.0).
Letra [Inter](https://rsms.me/inter/) e ícones [Lucide](https://lucide.dev); as licenças estão em `assets/fonts`.
Baixe apenas conteúdo que você tem direito de baixar.
