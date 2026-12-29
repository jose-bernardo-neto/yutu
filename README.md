<p align="center"><img src="docs/images/yutu.png" width="120" alt="Ícone do Yutu: um lêmur com fones de ouvido"></p>

<h1 align="center">Yutu</h1>

<p align="center">Baixe vídeos, playlists e canais do YouTube no Windows. Cole o link, escolha o formato e pronto.</p>

![A Fila do Yutu, com uma playlist baixando dois vídeos ao mesmo tempo](docs/images/fila.png)

O Yutu é um app desktop escrito em [Blood](https://github.com/anomalyco/blood). A interface e a fila são em Blood; o
download é feito pelo [yt-dlp](https://github.com/yt-dlp/yt-dlp) e a conversão pelo [FFmpeg](https://ffmpeg.org).

## O que ele faz

- **Vídeos, playlists e canais.** Cole um link ou vários de uma vez; ele mostra o título e a capa antes de baixar.
- **Vídeo de 480p a 4K**, em MP4 ou MKV, com legendas se você quiser.
- **Só o áudio**, em MP3, M4A, Opus, FLAC ou WAV. M4A e Opus são gravados como vêm do YouTube, sem perda extra.
- **Até dois vídeos ao mesmo tempo**, quando a internet passa de 900 KB/s ou enquanto um áudio é convertido.
- **Só uma parte da playlist**, do vídeo X ao Y, pulando o que já foi baixado.
- **Arquivos organizados:** uma pasta por playlist, nome do arquivo ao seu gosto e título, artista e álbum gravados nele.
- **Fila com cancelar e repetir.** Um vídeo com problema não para os outros.
- Tema claro e escuro, em português e inglês.

## Telas

| Cole um link | Escolha o formato |
|---|---|
| ![Tela inicial, com a mascote apontando para o campo do link](docs/images/inicio.png) | ![Playlist encontrada, com as opções de vídeo e qualidade](docs/images/baixar.png) |
| **Só áudio, no tema claro** | **Ajustes** |
| ![Opções de áudio abertas, no tema claro](docs/images/tema-claro.png) | ![Tela de Ajustes](docs/images/ajustes.png) |

Quando não há nada para baixar, a mascote aproveita para dormir:

<img src="docs/images/fila-vazia.png" width="520" alt="Fila vazia, com a mascote dormindo em uma cadeira de balanço">

As imagens usam uma playlist de demonstração.

## Instalar

Baixe o `Yutu-Setup` na página de [versões](https://github.com/jose-bernardo-neto/yutu/releases/latest) e abra. Ele já
traz tudo o que o Yutu precisa e não pede administrador. O instalador não tem assinatura digital, por isso o Windows
pode mostrar um aviso ao abrir.

Precisa do Windows 10 ou 11 de 64 bits e de um processador com AVX2. Até agora só foi testado no Windows 11.

## Como usar

1. Em **Baixar**, cole o link de um vídeo, de uma playlist ou de um canal.
2. Escolha **Vídeo** ou **Só áudio** e a qualidade. Em **Mais opções** ficam a pasta e o trecho da playlist.
3. Clique em **Baixar** e acompanhe em **Fila**.

Se aparecer que o YouTube pediu login, ele está limitando a sua conexão. O Yutu não contorna isso: espere um pouco e
use **Tentar de novo** na Fila.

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

## Licença

[MIT](LICENSE). Os programas e as fontes que vêm junto têm as próprias licenças, listadas abaixo.

## Créditos

- Inspirado no [YoutubePlaylistDownloader](https://github.com/shaked6540/YoutubePlaylistDownloader) (Apache-2.0).
- Letra [Inter](https://rsms.me/inter/) e ícones [Lucide](https://lucide.dev); as licenças estão em `assets/fonts`.
- O instalador leva o yt-dlp, o FFmpeg e o Node.js sem mudanças; as licenças estão em
  [`installer/licenses`](installer/licenses/NOTICE.txt).

O Yutu não tem ligação com o YouTube nem com o Google. Baixe apenas conteúdo que você tem direito de baixar.
