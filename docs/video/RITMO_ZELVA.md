# Ritmo de câmera do Zelva (visto quadro a quadro, 24/12/2026)

> **Detalhe de `BASE.md`** (26/12/2026). Se os dois discordarem, vale a base.


Pedido do editor: a mudança de câmera existe para impressionar e contar melhor a história, com elementos que prendam a atenção.
Base: os primeiros 60 s de "Why Millions Cheer A Real Killer", lidos em 150 quadros (2,5 por segundo). Contagem a olho.

## O que ele faz
- **Enquadramento novo a cada 1,5 s, mais ou menos,** junto com um pedaço da frase (3 ou 4 palavras).
- **Cada mudança revela algo novo:** quem chegou, o objeto na mão, quem reage, quem está atrás.
- **Alterna distâncias:** aberto, médio, rosto, objeto. Nunca dois enquadramentos iguais seguidos.
- **Passagens com função:** o objeto engole a tela e abre a próxima cena; os olhos de um viram os olhos do outro; a mesma pose atravessa dia, noite e idade; o recuo mostra a multidão; a vista de cima mostra a chegada.
- **Cenário:** pintura macia, fora de foco, sem traço e com poucos elementos. Só o personagem tem contorno nítido.

## Regras nossas
1. Roteiro de imagem por pedaço de frase, não por fala: 1,2 a 2,3 s por enquadramento.
2. Escreva ao lado de cada um o que ele revela. Se não revela nada, corte.
3. Personagem que fala: de frente, reto e simétrico. A aproximação é por corte ou lenta, nunca girando em volta dele.
4. Blender só quando a volta em 3D mostra algo (na prévia: de que lado da cerca está a obra).
5. Uma passagem especial a cada 4 ou 5 s, no máximo; o resto é corte ou chicote.
6. Mãos sempre ligadas a um corpo; pose e escala conferidas de perto.

## Correções do editor na produção de 24/12/2026
1. **Blender em todos os planos,** com a câmera andando por camadas em profundidade. Zoom em desenho parado não é Blender, e não se diz que é.
2. **Nenhum personagem cortado flutuando.** Busto só com o corte do desenho fora do quadro (`bust()` em `pisa.py`); se a câmera abre, ele aparece de corpo inteiro e com sombra no chão. Pé, mão ou busto solto no ar é erro.
3. **Cenário rico.** Paiol, curral com gado, casa com varanda, silo e trator, pomar, poço, varal, milharal, vila ao fundo e canteiro na frente. "Não pode ser uma casinha só."
4. **Personagem em todos os ângulos** (`tools/video/biblioteca/personagens/`): frente, três quartos, perfil, costas, de baixo, de cima, topo e poses de fala. O Dr. Pelicioni tem o conjunto maior.
5. **Boca pelo Rhubarb** (`bocas.py`): a linha do lábio do próprio desenho se abre em 9 formas, com dentes e língua, mais a piscada.
