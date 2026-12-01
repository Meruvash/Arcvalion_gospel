# Padrão matemático de roteiro longo (8 a 12 min): versão 1 (01/12/2026)

Pedido do editor: juntar as big ideas num vídeo só e criar padrões matemáticos de roteiro. Este documento junta os
números medidos até agora num único conjunto de metas. O verificador
`tools/video/roteiro_longo/auditar_longo.py` confere cada meta num roteiro em JSON.

## 1. De onde vêm os números

| Fonte | O que foi medido | Onde está |
|---|---|---|
| **M1:** modelo de novela de 1 hora ("Married Into a Wealthy Family by Mistake") | 12 ciclos de humilhação e virada; virada a 64% do ciclo; 4 ciclos nos primeiros 10% | `docs/video/novela/FORMULAS_NOVELA.md` |
| **M2:** padrão ouro (Dostoiévski, Jorge Amado e João Emanuel Carneiro) | confissão entre 70% e 88%; sentença entre 96% e 97%; riso entre 35% e 75%; segredo do meio a 56%; fala longa de 2,5 vezes a mediana | `docs/video/novela/PADRAO_OURO_NOVELA.md` |
| **M3:** "The Entire Biblical Story told from Satan's Perspective" (Bible Animations; 4,57 milhões de visualizações, 35,8 vezes a média do canal; vidIQ, 01/12/2026) | transcrição lida pelo Virlo em 01/12/2026 (fora do repositório, por direito autoral); contagens abaixo | — |
| **M4:** os vídeos que mais rendem no mesmo canal (Outlierkit) | o que se repete: mistério de muita curiosidade, alcance de "guia completo", lista ou linha do tempo desenhada, gancho de medo ou de verdade escondida | `docs/video/PAUTA_DISCIPULADO.md` §9 |

**O que a transcrição de M3 mostra.** As posições são estimadas pela proporção do texto, com margem de cerca de 5
pontos.
- **Gancho:** 6 perguntas retóricas nos primeiros 87 s, cerca de uma a cada 14 s, mais uma promessa explícita ("a
  história que vou contar…"). A história começa aos 87 s, por volta de 3% do vídeo.
- **Corpo:** 16 rodadas do mesmo laço: o inimigo ataca, parece vencer, e vem a virada, que quase sempre começa com
  "mas".
  - As primeiras rodadas são curtas (jardim, dilúvio).
  - As rodadas-pilar são longas (Jó, o deserto, a cruz).
- **Rima:** uma cena antiga volta, de propósito, numa cena maior. A aposta de Jó volta na cruz.
- **Falsa vitória** perto de 65%: na cruz, "será que ele venceu?". A virada principal vem logo depois, por volta de
  70%, na ressurreição.
- **Fim:** o fim dos tempos fecha o arco (cerca de 85% a 97%), e o convite pessoal vem no fim (98%).

**Cuidado:** M3 inventa motivações e conversas (a aposta pela vida de Jesus, por exemplo). Para nós vale só a
**estrutura**. O conteúdo segue a regra de nada inventado.

## 2. As metas (T = duração total; posições em fração de T)

| Código | Meta | Valor | Origem | Peso |
|---|---|---|---|---|
| L1 | Gancho até 0,03T, ou até 30 s em vídeo de menos de 15 min | sim | M3 | obrigatória |
| L2 | Perguntas no gancho | 4 ou mais, uma a cada 15 s ou menos | M3 | 1,0 |
| L3 | Promessa explícita no gancho ("hoje você vai ver…") | sim | M3 | 1,0 |
| L4 | Número de rodadas (ciclos ataque → vitória aparente → virada) | 8 a 16 | M1, M3 | 1,0 |
| L5 | Rajada: rodadas que começam antes de 0,20T | 3 ou mais | M1 (4 em 10% num vídeo de 1 h), ajustado para 10 min | 0,8 |
| L6 | Escada: rodadas-pilar (as maiores) depois de 0,35T, com 1,5 vez a mediana ou mais | 2 ou mais | M1, M3 | 0,8 |
| L7 | Virada dentro da rodada, depois do meio (mediana) | entre 0,50 e 0,80 da rodada | M1 (0,64) | 0,8 |
| L8 | Segredo do meio | entre 0,45T e 0,58T | M2 (0,56) | 0,7 |
| L9 | Falsa vitória | entre 0,58T e 0,70T | M3 | 1,0 |
| L10 | Virada principal depois da falsa vitória | até 0,08T depois | M3 | 1,0 |
| L11 | Pico (confissão ou clímax) | entre 0,70T e 0,88T | M2 | 0,8 |
| L12 | Sentença final | entre 0,92T e 0,97T | M2 | 0,7 |
| L13 | Convite (canal ou lição) | 0,95T ou depois | M3, regra do canal | obrigatória |
| L14 | Rima: uma cena antiga que volta | 1 ou mais | M3 | 0,6 |
| L15 | Re-gancho (pergunta ou "mas" que abre a próxima rodada) | a cada 90 s ou menos | M3 (rodadas de cerca de 2,6 min em vídeo de 45 min; reduzido para 10 min) | 1,0 |
| L16 | Fala por minuto, contando as pausas de imagem | 120 a 160 palavras | a nossa medida (José: cerca de 131) | 0,6 |
| L17 | Citação bíblica marcada com a referência | todas | regra do canal | obrigatória |
| L18 | Riso ou alívio | um, entre 0,35T e 0,75T | M2 | 0,4 |
| L19 | Profundidade da lição do site (pedido do editor, 01/12/2026) | 3 ou mais pontos da lição de Discipulado ditos no vídeo, mais uma aplicação prática entre 0,85T e 0,95T | regra do canal | 0,8 |

- **Nota:** soma dos pesos das metas cumpridas, dividida pela soma dos pesos (sem contar as obrigatórias). Aprova com
  0,85 ou mais e com todas as obrigatórias.
- **Limite honesto:** M3 é um vídeo só, e M1 e M2 vêm de outros formatos. Os números servem de ponto de partida; quem
  confirma é a retenção dos nossos vídeos no YouTube Studio. Depois de cada publicação, compare a curva de retenção com
  as posições acima e ajuste a tabela.
