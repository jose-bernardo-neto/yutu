# Plano de implementação

**Spec:** `docs/design.md`. Cada tarefa: teste que falha, código, `blood test`.

| # | Arquivo | Entrega | Prova |
|---|---|---|---|
| 1 | `links.blood` | `parse(str) -> Option<Link>`: vídeo, playlist, canal | `links_tests.blood` |
| 2 | `options.blood` | `Options`, `download_args`, `probe_args`, `output_template` | `options_tests.blood` |
| 3 | `report.blood` | `parse_probe` (JSON) e `parse_line` (progresso, erro) | `report_tests.blood` |
| 4 | janela mínima | abre no Windows; se falhar, parar e avisar | captura de tela |
| 5 | `queue.blood` | fila: adicionar, avançar, cancelar, repetir | `queue_tests.blood` |
| 6 | `engine.blood` | processo filho sem bloquear | teste com servidor local |
| 7 | `strings.blood`, `state.blood`, `views.blood`, `main.blood` | telas, idiomas, configurações salvas | testes sem janela e captura |

## Casos que mais podem incomodar
- Link que começa com `-` ou de outro site: recusado, nunca vira opção do yt-dlp.
- Título com acentos, emoji ou `%`: nome de arquivo correto.
- Vídeo removido no meio da playlist: os outros continuam e o erro aparece na fila.
- YouTube pede login: mensagem clara, sem repetir em laço.
- Fechar o app durante um download: nenhum yt-dlp ou ffmpeg fica rodando.
