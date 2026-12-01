# Padrão matemático de roteiro longo (8 a 12 min): versão 2 (01/12/2026, com ganchos e loops)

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

**M5: o guia de produção da MrBeast que vazou em 2024.** O guia diz que o primeiro minuto é o mais importante, porque
é quando mais gente sai. Também recomenda "reengajar" o espectador de novo cerca de 3 minutos depois. Fontes:
- [Passionfruit](https://passionfru.it/?p=81151), que conta que o documento foi confirmado com quatro funcionários;
- [OMR](https://omr.com/de/daily/mrbeast-doc-pdf-leak), a única que cita o intervalo de 3 minutos.

A data do documento não foi confirmada.

**M6: os tipos de gancho no Virlo**, na categoria religião e espiritualidade, consulta de 01/12/2026. A taxa é a parte
dos vídeos de cada tipo que viralizou (Virality Score 18 ou mais):

| Tipo de gancho | Vídeos | Taxa |
|---|---|---|
| comparação | 393 | 27,7% |
| afirmação de choque | 1.779 | 24,8% |
| cena com que a pessoa se identifica | 1.953 | 24,8% |
| mistério | 98 | 23,7% |
| pergunta | 7.930 | 21,1% |
| promessa de ensinar | 10.879 | 16,0% |

**O que M6 mostra:** a pergunta é o gancho mais usado, mas rende menos que a afirmação de choque e a comparação.

**Decisão do editor (01/12/2026):** "começa o vídeo sempre por uma cena interessante". A abertura com 4 perguntas
seguidas foi reprovada. Agora o vídeo abre no meio de uma cena forte, com personagem falando (L2 e L26). Os loops do
gancho são abertos por afirmação do narrador logo depois da cena, não por série de perguntas. O tipo "suspense" (cliffhanger) teve a
taxa mais alta, 33%, mas em só 25 vídeos: é amostra fraca. O limite: são dados de vídeos curtos.

**O que a pesquisa não achou.** Sobre "loops abertos" não existe estudo controlado. O que circula é conselho de criador,
ligado ao efeito Zeigarnik (lembrar mais de tarefas inacabadas), cuja replicação na psicologia é irregular. Por isso
os números de loop daqui vêm da **medição de M3**, e não de blog.

## 2. Loops abertos e fechados: o que M3 faz (medido na transcrição, 01/12/2026)

Um **loop** é uma pergunta que o vídeo deixa na cabeça de quem assiste e só responde depois. Em M3 há 4 camadas:

1. **Os loops do gancho.** Três perguntas a cerca de 1% do vídeo, fechadas em escada:
   - "por que ele se rebelou?" fecha por volta de 10%;
   - "qual era a ligação dele com Jesus?" fecha entre 57% e 61%;
   - o arco inteiro fecha no fim.
2. **Os loops longos plantados.** A visão de Zacarias é aberta a 31% ("um ser que seria um desastre para as acusações
   dele") e a promessa de "tirar o pecado num só dia" a 35%. As duas só fecham na cruz, entre 57% e 75%.
3. **Os micro-loops**, abertos e fechados em poucos minutos. Exemplos:
   - "até que um homem chamado Jó…" (de 19% a 25%);
   - "mais um truque na manga" (de 22% a 24%);
   - "a arma secreta esperava no fundo" (de 53% a 62%);
   - "as próximas 15 horas" (de 65% a 72%);
   - "será que ele venceu?" (71%, fechado na hora pela ressurreição).
4. **A abertura adicional.** Quase todo loop que fecha já tem outro aberto ao lado, e o vídeo nunca fica sem pergunta
   no ar. Por isso o fecho de um loop sempre traz uma pergunta nova.

**Como marcar no roteiro:**
- O JSON tem `loops`, uma lista de ids, cada um com tipo e pergunta.
- Cada batida pode ter `abre` e `fecha`.
- Os tipos são:
  - gancho;
  - longo;
  - medio;
  - micro (fechado em até 60 s).

O verificador confere as metas L20 a L26.

**Regra de conteúdo:** o loop é pergunta verdadeira, e a resposta está no texto bíblico. Nada de loop que o vídeo não
paga, nem pergunta que põe pensamento na cabeça de personagem.

## 3. As metas (T = duração total; posições em fração de T)

| Código | Meta | Valor | Origem | Peso |
|---|---|---|---|---|
| L1 | Gancho até 0,03T, ou até 45 s em vídeo de menos de 15 min | sim | M3; editor (01/12/2026) | obrigatória |
| L2 | O gancho é uma cena: personagem falando, no meio da ação, e no máximo 1 pergunta do narrador | sim | decisão do editor, 01/12/2026 (a série de perguntas do vídeo 1 foi reprovada: "extremamente desinteressante") | 1,0 |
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

| L20 | Todo loop aberto é fechado (sem promessa que o vídeo não paga) | todos | regra do canal; M4 (promessa não cumprida faz sair) | obrigatória |
| L21 | Loops do gancho, fechados em escada | 3 ou mais; 1 fecha até 0,20T, 1 entre 0,40T e 0,80T e 1 depois de 0,85T | M3 | 1,0 |
| L22 | Loop longo plantado no corpo (uma palavra ou cena que volta muito depois) | 1 ou mais, com vão de 0,25T ou mais | M3 (Zacarias: de 0,31 a 0,57) | 0,8 |
| L23 | Abertura adicional: nunca ficar com zero loops abertos | sempre 1 ou mais, do fim do gancho até 0,90T | M3; M5 | 1,0 |
| L24 | Loop novo com frequência; micro-loop curto | maior intervalo sem loop novo de até 120 s; micro-loop fechado em até 60 s | M3 ajustado para 10 min; M5 | 0,8 |
| L25 | Carga: loops grandes (do gancho, longos e médios) abertos ao mesmo tempo | 5 ou menos | M3 (até 4 ou 5); limite da memória de trabalho, de cerca de 4 itens | 0,6 |
| L26 | O vídeo abre direto na cena, com fala de personagem, sem narração antes | sim | editor (01/12/2026); M6 (pergunta rende menos que choque) | 0,6 |

- **Nota:** soma dos pesos das metas cumpridas, dividida pela soma dos pesos (sem contar as obrigatórias). Aprova com
  0,85 ou mais e com todas as obrigatórias.
- **Limite honesto:** M3 é um vídeo só, e M1 e M2 vêm de outros formatos. Os números servem de ponto de partida; quem
  confirma é a retenção dos nossos vídeos no YouTube Studio. Depois de cada publicação, compare a curva de retenção com
  as posições acima e ajuste a tabela.
