# Yutu: design system

Objetivo: um app mais intuitivo e leve. Você cola um ou vários links, escolhe vídeo ou áudio, e baixa.

## Decisões
- **Menu lateral** com Baixar, Fila e Ajustes. O topo tem o lêmur e o nome; o rodapé mostra o download atual em qualquer tela.
- **Um campo só** para um ou vários links. A aba Em massa some.
- **À vista:** vídeo ou áudio, qualidade, Baixar. **Em "Mais opções":** formato, pasta, intervalo.
- **Repositório privado**, porque o lêmur parece um personagem com dono. Trocar a mascote antes de torná-lo público.

## Caminhos considerados
- *Componentes próprios sobre a biblioteca `ui`* (escolhido): seguem as referências, com ícones e degradês.
- *Só mudar as cores do `ui.kit`*: mais rápido, mas o `ui.kit` só aceita os temas prontos e não usa a fonte Inter.

## Base
| | Escuro | Claro |
|---|---|---|
| Fundo / lateral | `#0A0B0E` / `#0F1115` | `#F7F7F8` / `#FFFFFF` |
| Cartão / controle | `#15181D` / `#1D2127` | `#FFFFFF` / `#F0F0F2` |
| Borda | `#262A31` | `#E3E3E7` |
| Texto / apagado | `#F2F3F5` / `#969CA6` | `#17181B` / `#63676F` |
| Destaque (coral) | `#EF4444` | `#DC2626` |
| Aviso (olhos do lêmur) / certo | `#F5D327` / `#3ECF8E` | `#8A6100` / `#0F6B4C` |

- **Letra:** Inter. 22 título da tela, 15 título de cartão, 13,5 texto, 12 apoio.
- **Espaços:** múltiplos de 4. **Cantos:** 14 cartão, 10 controle, redondo em etiqueta e barra.
- **Ícones:** Lucide, 18 no menu e 16 em botões.
- **Degradê** vermelho-escuro só no cartão do download atual, para ele ser sempre o ponto mais forte.
- Texto precisa de contraste de pelo menos 4,5:1, também sobre as etiquetas coloridas (6% da cor). Um teste confere.
- **Janela:** abre em 980×700 e não fica menor que 860×560.

## Componentes (`design.blood`)
Ícone, texto, botão (principal, secundário, discreto, só ícone), item do menu, seletor, interruptor, campo de texto,
cartão, barra de progresso, etiqueta de situação, aviso e tela vazia com a mascote.
