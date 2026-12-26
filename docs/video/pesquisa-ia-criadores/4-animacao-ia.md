# Animação com IA: o que os donos dos canais fazem de verdade

Pesquisa de 26/12/2026. Números de canal lidos na página pública do YouTube nesse dia, salvo quando digo outra coisa.
Oito criadores e um que serve só de alerta. Fala direta lida inteira: Joni, God Built That, Filipe, Dwyer e Clay. Ziller, Neural Viz, Gossip Goblin e Daubrez: li inteira a reportagem que cita as falas deles, não o vídeo original.
As transcrições de vídeo são automáticas: o minuto confere, mas uma palavra ou outra pode ter saído errada.

## O que se repete entre eles

1. **A IA produz; o humano escolhe.** Nenhum dos oito deixa a IA decidir sozinha o que vai ao ar. O humano fica com a escolha do formato, a história e a reprovação das imagens.
2. **Existe uma fórmula fixa de roteiro antes da ferramenta.** Joni: uma pergunta e uma medida que cresce. God Built That: "então você... mas agora...". Filipe: sitcom com três personagens fixos.
3. **O personagem é um só, guardado como arquivo.** Modelo 3D, desenho-base ou folha de personagem. Ninguém descreve o personagem de novo a cada cena.
4. **A primeira versão é ruim e ninguém publica a primeira.** 7 rodadas na girafa (God Built That), até 7 versões por vídeo (Joni), cerca de 150 gerações para 90 segundos (Gossip Goblin).
5. **A imagem segue a narração, e não o contrário.** Os dois canais de Shorts geram a voz inteira, tiram o tempo de cada palavra e cortam a imagem por ele.
6. **Desacordo real: música.** God Built That tirou a música; Joni usa trilha baixa. Não é regra, é teste.

## 1. Joni Ziegler: o caso mais parecido com o nosso

**Quem é e prova.** Alemão. Canal em inglês com 3,09 mil inscritos (pequeno), mas ele mostra o painel dos canais que cria. Conferi o canal do teste com IA, "Peti will's wissen" (@petiwillswissen): 2.462.318 visualizações, 10 vídeos, 1,4 mil inscritos. Vende comunidade paga, e o vídeo é patrocinado pela Higgsfield.

**Dois testes dele, com 10 Shorts cada, em alemão:**

| | Bonecos azul e vermelho (nov/2026) | Tudo com IA, "Peti" (dez/2026) |
|---|---|---|
| Quem escreveu | Ele ("write a funny script") | Claude, com aprovação dele |
| Fim do teste | 5,5 milhões e 13.462 inscritos | 1,7 milhão e 1.000 inscritos |
| Ficaram para ver (vídeo 1) | mais de 82% | 61,3%, depois 70% |
| Tempo por vídeo | 3 h no primeiro, depois cerca de 1 h | uma rodada de cerca de 45 min; alguns levaram 7 versões |

Atenção: mudaram o formato, o tema e o humor, não só o autor. A comparação não prova que o roteiro humano causou a diferença.

**Passo a passo com IA:**
1. **Nicho (humano).** Rola os Shorts atrás de vídeos com milhões de visualizações publicados nas últimas duas semanas. Leva o formato para uma língua onde não achou ninguém fazendo.
2. **Roteiro e checagem (Claude).** Tabela "estação, valor, link da fonte". Ele lê e aprova.
3. **Voz (Higgsfield).** Uma geração só. Dela sai o tempo de cada palavra.
4. **Personagem (Higgsfield).** Uma imagem vira modelo 3D com esqueleto, usado em todas as cenas. Folha de contato com frente, lado e costas.
5. **Animação (Claude escreve o código, Blender renderiza).**
6. **Conferência (Claude e ele).** Um quadro por segundo antes do render final; no MP4 pronto, um a cada meio segundo.
7. **Publicação (humano).** Título é a pergunta do vídeo.

**Comando.** "Master prompt" público, lido inteiro: https://docs.google.com/document/d/1_4ZvPDePAQtFWE_Yj9fLmH3ACYeOL7dVICgvXz73rq8/edit
- Papel: "You are the researcher, writer, director, Blender artist, sound designer and editor. I only give feedback at the checkpoints."
- Quatro paradas obrigatórias: roteiro com fatos; personagem e objetos; prévia; vídeo final.
- "Only say something is fixed after you have seen it in the render."
- "Feedback changes only what I asked for."
- "The main character experiences every step himself. He does not watch, he does it."
- Fecho: um último fato e "Cut right after the last word".

**Custo.** Não diz o valor. O prompt manda informar o custo em créditos antes de gerar cada peça.

**Frase.** "AI made the videos. But it didn't pick the niche, and some of these videos took 7 versions until I was happy with them." https://youtu.be/SsLGdgbslqk?t=1291 (cerca de 21:31)

**Estrutura do teste que foi melhor:** "hook, tension, twist, abrupt ending", com cena 3D nos três primeiros segundos. https://youtu.be/RSY084XayEg?t=1001 (cerca de 16:41)

**Serve para nós:** as quatro paradas, a tabela de fatos com link e a regra de só dizer "corrigido" depois de ver o quadro. Ele também mostra que um vídeo pode ficar quase dois dias parado e só depois disparar.
**Não serve:** a queda. Os vídeos do meio em diante renderam bem menos que o primeiro. A mesma pergunta repetida ("how fast", "how high") pode ter cansado; isso é leitura minha.

## 2. God Built That: a melhor receita de roteiro e som

**Quem é e prova.** Anônimo. Canal com 11,9 mil inscritos, 3.040.205 visualizações e 7 vídeos, aberto em 19/12/2026. Girafa: 1.243.053. Elefante: 1.152.385.
**Ressalva:** o título fala em 10 milhões e a narração em mais de 6 milhões nos dois vídeos. No YouTube eu só vejo 2,4 milhões nos dois. O resto é alegação dele, talvez de outras redes, e ele não explica. Canal com uma semana: resultado forte, mas ainda sem provar que dura.

**Passo a passo:**
1. **Fórmula (humano).** "Você constrói um animal que...", "então você...", "mas agora...". Cada conserto cria o próximo problema.
2. **Roteiro (Claude).** 170 a 200 palavras, 60 a 70 s, linguagem de criança de dez anos.
3. **Checagem (Claude).** Cada afirmação recebe OK, SUAVIZAR ou CORTAR, com motivo e fonte.
4. **Leitor impaciente (Claude).** "Read this script as a 13-year-old scrolling Shorts. Mark every line where you would swipe away and say why. Then rewrite only those lines."
5. **Voz (ElevenLabs).** Roteiro inteiro numa geração, duas tomadas, fica a melhor. Três pausas curtas no vídeo todo.
6. **Animal (Claude Code e Blender).** Um modelo só. Primeiro uma imagem parada, com a lista do que parece falso; só depois anima.
7. **Som (ElevenLabs).** Um efeito por ação, no quadro exato. Sem música, sem ambiente contínuo, sem "whoosh". O elefante levou 15 sons.
8. **Conferência (humano e IA).** Cerca de 2.000 quadros por vídeo, checados em blocos.

**Por que não usa gerador de vídeo:** "Video generators can't keep the same animal for 60 seconds." https://youtu.be/j_DlMZg_faA?t=228 (trecho de 3:28 a 3:58)

**Humano decide:** fórmula, voz, notas sobre a imagem, o que é reprovado. **Material:** PDF público lido inteiro: https://drive.google.com/file/d/19CxKe9L-ujzVVunyZEiNVufSVum94Qdp/view
**Tempo e custo:** não diz. Diz só que é lento.

**Frases.**
- "The AI didn't make these videos good. It made them possible." https://youtu.be/j_DlMZg_faA?t=452 (trecho de 7:32)
- "And that's the real skill here. Not the tool. Your eyes." https://youtu.be/j_DlMZg_faA?t=272 (trecho de 4:32)

**Serve para nós:** é o que mais serve.
- A corrente "então... mas agora..." cabe no produtor: ele tenta uma saída, a saída cria outro problema, até a virada.
- A pergunta do meio vira título.
- Acaba na última fala, sem "siga".
- O leitor impaciente entra como agente próprio.
- Regra de roteiro: toda linha tem de ser algo que se VÊ acontecer.

## 3. Nate Ziller: o desenho-base e o reaproveitamento

**Quem é e prova.** Animador à mão no YouTube desde 2007. 112 mil inscritos e 24.746.817 visualizações. "AI Animation": 5.621.241; "AI Hype": 2.539.749.

**Etapas com IA:** só um personagem, o boneco palito que representa a própria IA, e a voz desse boneco, que é a voz dele passada num gerador.
**Processo:** ideias soltas num documento, gravação das vozes, storyboard em cima do áudio, animação plano a plano. O desenho parado do boneco entra no gerador com pedido simples: "hand-drawn stick figure talks passionately". Ele aproveita o segundo bom de um clipe ruim, recorta no After Effects e ajusta o tempo para a pose cair na palavra. Guarda clipes antigos e reusa.
**Não entrega à IA:** cenário, pré-produção, música, piada e os movimentos sutis.
**Tempo:** meses por episódio; "AI Jobs" levou cerca de três.

**Frases.**
- "And majority of the outputs are bad. And they're bad in a way that's boring or unusable."
- "I don't use AI for the backgrounds or really any of the pre-production stuff at all."

Fonte: reportagem que transcreve os dois bastidores dele, https://www.thedaringcreatives.com/creator-stories/nate-ziller-ai-series-stick-figure/ (não assisti aos vídeos originais: OtaB6SFRdgY e A5tLYsB7eEs).

**Serve para nós:** biblioteca de clipes, poses e reações do elenco, e storyboard feito sobre a voz já gravada. O prazo de meses não serve.

## 4. Neural Viz (Josh Kerrigan): desenhar o mundo em volta do defeito da ferramenta

**Quem é e prova.** 238 mil inscritos, 15.181.004 visualizações e 57 vídeos no YouTube. Mais de dez anos de cinema antes. Vive do canal desde o começo de 2025.

**Processo:** roteiro completo escrito por ele; storyboard; uma imagem por quadro, a maioria no Midjourney; ele atua na webcam e o Runway passa a atuação para o personagem; ElevenLabs na voz, às vezes sobre a dele; Hedra na boca; corte no Premiere.
**A decisão que vale ouro:** a IA erra em gente realista e em ação. Então fez alienígenas falando para a câmera, com cara de TV velha. O defeito virou estilo.
**Tempo e custo:** cerca de 12 horas por peça de 2 a 3 minutos e cerca de US$ 100 por mês em assinaturas, segundo ele, na mesma reportagem.
**Não entrega à IA:** roteiro, atuação, ritmo de comédia, montagem.

**Frase.** "Everything I do within these tools is a skill set that's been built up over a decade plus." https://www.thedaringcreatives.com/the-showrunner-how-neural-viz-makes-an-entire-tv-universe-with-ai/
Confirmação de que ele escreve, dirige, edita e atua: https://takehomehub.com/creator-money/channel-breakdowns/neural-viz
O perfil da Wired (out/2025) é pago; não li.

**Serve para nós:** listar o que o nosso desenho faz mal (mão, rosto realista, gente andando) e escolher cenas que não dependem disso.

## 5. Gossip Goblin (Zack London): volume e descarte

**Quem é e prova.** 1,63 milhão de inscritos, 239.907.997 visualizações e 185 vídeos (@Gossip.Goblin).

**Processo de 2025, sozinho:** roteiro; Midjourney nos personagens; Seedream para pôr o personagem no cenário; Veo 3 e Runway na cena; HeyGen na boca; ElevenLabs na voz; CapCut no corte.
**Volume:** "probably 400 prompts / 1600 images" para os rostos de um grupo de personagens e "about 150 generations for a 90-second scene".
**Tempo:** "12–14 hours end-to-end" por peça. Custo: não achei.
**Em 2026:** virou equipe, com quinze nomes nos créditos de "Pomegranate", e nos filmes longos toda voz é de ator humano.
**Descrição do canal:** "Crafting stories scripted from the human brain, curated through vision, and rendered by the machine."

**Frase.** "Every video starts with a script." https://www.thedaringcreatives.com/creator-stories/gossipgoblin-zack-london-workflow/
**Do chefe de animação, sobre o que volta do gerador:** "most of what comes back is wrong. Not ugly, but wrong." (Alexandru Mihai) https://www.thedaringcreatives.com/creator-stories/gossip-goblin-gods-dont-give-gifts-behind-the-scenes/

**Serve para nós:** antes de gerar, definir o momento, a câmera, o que o personagem quer, as referências e a voz. Depois, conferir direção do olhar, tempo do gesto e posição de cada um.

## 6. Filipe Pereira, "Eu, a Dona e o Gato": o caso brasileiro

**Quem é e prova.** Bombeiro militar formado em Marketing; faz com a esposa, Raissa. Diz ter passado de 39 milhões de visualizações no Instagram em 60 dias, com quase 400 mil seguidores (jornal de 24/12/2026; alegação dele, que não consegui conferir). No YouTube o canal é pequeno: 8,01 mil inscritos. É encenação falada em estilo sitcom, não desenho narrado.

**Processo:** o roteiro nasce de coisas que o casal viveu; a cena é imaginada inteira antes; a IA cria as cenas e dá vida aos personagens; depois vem a pós-produção. Tema, cenário, roupa e comida em cena são escolhidos por eles. Episódios numerados, com gancho para o próximo.
**Não diz:** ferramentas, tempo e custo.

**Frases.**
- "Meu processo começa pelo roteiro, que considero a etapa mais importante. A história precisa nascer de nós."
- "Muita gente acha que basta escrever um comando e pronto, mas precisamos idealizar a cena inteira antes e passar cada detalhe do que queremos mostrar."

Fonte: https://correiodoestado.com.br/correio-b/2026/12/24/da-criatividade-a-inteligencia-artificial-a-sitcom-dos-anos-90-que-conquistou-milhoes-de-pessoas.html

**Público:** ele diz que a maioria tem mais de 30 anos, faixa que interessa ao nosso produtor.
**Serve para nós:** elenco fixo com defeito e mania conhecidos, e história tirada da vida real. O nosso material próprio são os casos do campo que o Dr. Pelicioni conhece, sem identificar ninguém.

## 7. Hoyt Dwyer e Henry Daubrez: só pelo método

Entram pelo ofício, não pela audiência.

**Hoyt Dwyer** (diretor; também diretor criativo da série "On This Day… 1776", distribuída pela TIME). Desenho de 5 minutos em 4 meses; calcula 3 semanas para o próximo, com personagem e cenários prontos.
- Personagem: rascunho à mão, modelo 3D por IA, textura, volta ao 2D.
- Fundo e personagem separados: personagem animado em fundo verde e colado sobre o cenário pintado.
- Roteiro: ele escreve o primeiro rascunho. Depois, "I assigned different LLMs the personas of Charlie Kaufman, the Coen Brothers, and Dan Harmon, then let them critique my first draft, then rewrite it, then critique each other's drafts". Sobrou pouco: "Probably around 3 to 4 lines of dialogue came directly from this process".
- Fonte, entrevista por e-mail: https://hallucineafilmfestival.blogspot.com/2025/10/pexote-jack-ohio-review-interview.html

**Henry Daubrez** (canal com 3,38 mil inscritos; foi cineasta residente do Google Labs). Fábula de 9 minutos em 10 dias, com acesso antecipado e parceria da Meta.
- Uma folha de personagem para **cada estado**: pijama, óculos quebrados, tempestade.
- "I started with the worst version of the story. And built it up, brick by brick." Primeiro o filme inteiro em rascunho, depois troca peça por peça.
- Fonte: https://www.thedaringcreatives.com/creator-stories/henry-daubrez-keepers-of-odds-and-ends/

**Serve para nós:** conselho de críticos em cima do rascunho, não no lugar do autor; folha do produtor limpo, sujo de barro, molhado; e animatic completo antes de acabar qualquer cena.

## Caso de alerta: Clay, Digital Income Project

318 mil inscritos no YouTube. Mostra no painel um Reel de animação que diz ter passado de 80 milhões de visualizações, feito com Claude e Higgsfield em menos de 12 minutos e por "less than a cup of coffee" (menos que um café). Não conferi o Reel. É patrocinado e vende curso.
O método é refazer um vídeo que já estourou: "I basically just described what I saw in that viral video". https://youtu.be/t0RQgNM_Dkk?t=250 (trecho de 4:10)
**Não copiar:** é a história de outra pessoa. O que dá para aproveitar: emoção que se enxerga (a palavra dura vira prego na roupa), quase sem fala.

## Os moldes que você já escolheu

- **Zelva Studio** (52,3 mil inscritos, 16.974.036 visualizações, 23 vídeos). Não achei entrevista nem bastidor do dono. Só a descrição do canal: "Filmmaker and animator by trade, now adapting to AI... with a real human touch" e "written, designed, animated and edited by Zelva Studio". Os muitos tutoriais "faça igual ao Zelva" são de terceiros e não provam como ele trabalha.
- **IFNation** (@ifnation-f4z, 97,7 mil inscritos, 52.948.201 visualizações, 102 vídeos). Não achei nenhuma fala do dono sobre processo.
- **Beanie Survives** (116 mil inscritos, 9.406.180 visualizações). O canal não diz quem faz nem com que ferramenta. Útil só como formato: cada fato da história tem fonte na descrição.

## Tradução para a nossa equipe de agentes (proposta minha, a partir dos casos)

| Ordem | Agente | Recebe | Entrega | Copiado de |
|---|---|---|---|---|
| 1 | Garimpo de formato | Shorts de até 2 semanas com milhões de visualizações | 3 formatos; **o editor escolhe** | Joni |
| 2 | Roteirista | caso real do campo e a corrente "então... mas agora..." | rascunho em que toda linha se vê | God Built That, Filipe |
| 3 | Checador | rascunho | OK, suavizar ou cortar, com link | God Built That, Joni |
| 4 | Leitor impaciente | roteiro | linhas em que sairia; reescreve só elas | God Built That |
| 5 | Voz | roteiro aprovado | 2 tomadas inteiras e o tempo de cada palavra | God Built That, Joni |
| 6 | Guardião do elenco | fichas, uma por estado do personagem | modelo único e biblioteca de poses | Daubrez, Ziller |
| 7 | Animador | voz e fichas | animatic inteiro; depois as cenas finais | Daubrez, Joni |
| 8 | Som | tempos e lista de ações | um som por ação visível | God Built That |
| 9 | Fiscal exigente | quadros | lista do que parece falso; volta até passar | God Built That, Gossip Goblin |

**Paradas para o editor:** formato e roteiro; elenco; prévia; vídeo final.
**Fica com gente:** escolher o formato, dar a história real, reprovar imagem.
**Ajuste nosso:** a fala da IA nunca explica lei nem dá conselho; o Dr. Pelicioni age na cena.

## O que não achei

- Entrevista ou bastidor do Zelva, do IFNation e do Beanie Survives.
- Custo por vídeo em dinheiro de Joni, God Built That, Gossip Goblin e Filipe.
- Dono de canal de **desenho narrado com história, em português**, que mostre números e processo. O mais próximo é o Filipe.
- Prova de que esses canais novos se sustentam: God Built That tem uma semana e o do Joni perdeu força no meio do teste.
- Vários números e processos saem de um só site (The Daring Creatives), que cita os criadores mas escolhe quem já tinha ofício antes da IA. Isso puxa a conclusão "quem tem ofício vence".
