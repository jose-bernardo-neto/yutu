# Yutu: design system

Objetivo: um app mais intuitivo e leve. Você cola um ou vários links, escolhe vídeo ou áudio, e baixa.

## Decisões
- **Menu lateral** com Baixar, Fila e Ajustes. O topo tem o lêmur e o nome; o rodapé mostra o download atual em qualquer tela.
- **Um campo só** para um ou vários links. A aba Em massa some.
- **À vista:** vídeo ou áudio, qualidade, Baixar. **Em "Mais opções":** formato, pasta, intervalo.
- **Mascote original:** um lêmur de fones vermelhos, desenhado para o Yutu. O histórico do Git ainda guarda a imagem antiga, que parece um personagem com dono: não torne este repositório público sem limpar o histórico.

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
| Aviso / certo | `#F5D327` / `#3ECF8E` | `#8A6100` / `#0F6B4C` |

- **Letra:** Inter. 22 título da tela, 15 título de cartão, 13,5 texto, 12 apoio.
- **Espaços:** múltiplos de 4. **Cantos:** 14 cartão, 10 controle, redondo em etiqueta e barra.
- **Ícones:** Lucide, 18 no menu e 16 em botões.
- **Degradê** vermelho-escuro só no cartão do download atual, para ele ser sempre o ponto mais forte.
- Texto precisa de contraste de pelo menos 4,5:1, também sobre as etiquetas coloridas (6% da cor). Um teste confere.
- **Janela:** abre em 980×700 e não fica menor que 860×560.

## Componentes (`design.blood`)
Ícone, texto, botão (principal, secundário, discreto, só ícone), item do menu, seletor, interruptor, campo de texto,
cartão, barra de progresso, etiqueta de situação, aviso e tela vazia com a mascote.

## Desenho da mascote
As partes do lêmur (cabeça, olhos, braços, rabo) ficam em `assets/poses/lemur.svg`, e cada pose só as posiciona.
Mudou uma parte, rode `python assets/make.py`: o app, o ícone e o instalador saem iguais.
Cores: pelo `#8F9BB0`, rosto `#FFF8EC`, mãos e rabo `#4B566B`, olhos `#FFB703`, fones no coral `#EF4444` (escuros no ícone, que já é coral).

## Mascote em movimento (`mascot.blood`)
- **Baixar, sem link:** o lêmur olha para cima e aponta para o campo com dois toques, um pulinho em cada um, e descansa. Pisca de vez em quando.
- **Fila vazia:** dorme de manta na cadeira de balanço, com três "z" que sobem da cabeça, crescem e somem.
- **Leve:** só se move na tela em que aparece e com a janela em uso. Fora disso, não gasta processador.
- **Respeita o Windows:** com "Mostrar animações no Windows" desligado (lido ao abrir), o lêmur aparece parado.
- O app gira o desenho sozinho, porque a biblioteca de janelas não gira imagens no Windows. Há uma imagem por pose.
