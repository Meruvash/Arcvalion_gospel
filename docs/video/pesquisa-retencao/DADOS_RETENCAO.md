# Dados reais de retenção: onde as pessoas saem, por quê, e o que as segura

Pesquisa de 26/12/2026. Leitura: **[I]** = texto principal lido inteiro; **[P]** = lido em parte (digo qual); **[R]** = só resumo ou fonte de segunda mão. Força: correlação não é causa; quase tudo aqui é correlação.

## 1. Resumo em 9 linhas

1. A maior perda é no começo. MOOC: 36,6 de cada 100 sessões saem nos primeiros 3% do vídeo. MrBeast: 21 de 60 milhões saem no 1º minuto. vidIQ: de 95% para cerca de 65% em 30 s, depois a linha quase deita.
2. A duração explica boa parte da retenção: mais de 58% da variação da porcentagem assistida em 5,3 milhões de vídeos do YouTube.
3. Mediana medida (YouTube, 2016): 72% em vídeo de 1 min; 59% em 2 min; 51% em 3 min.
4. No TikTok, 45% das exibições vão até o fim; 24% são puladas antes de 20% do vídeo; 40% antes da metade.
5. Entre anúncios de 30 a 60 s no Facebook, ação, suspense, romance e música reduziram o abandono; blocos de história explicada e texto na tela aumentaram.
6. Em texto (600 mil sessões), segura a linguagem fácil e a emoção que deixa incerteza (ansiedade, esperança, empolgação); tristeza faz largar. É o único achado daqui com experimento controlado que testa a causa.
7. Pico de "revisto" pode ser interesse **ou** confusão. O próprio YouTube avisa.
8. Sinalizar o fim derruba a curva (visível nas curvas do MrBeast; a Jenny relata ganho de 5 pontos ao cortar 1 s do fim).
9. **Não achei** estudo público que meça, segundo a segundo, o efeito de "loop aberto", "mas/portanto" ou virada de roteiro na retenção do YouTube. Isso segue sendo hipótese nossa.

## 2. Números de referência para vídeo de 1 a 3 minutos

### 2.1 Mapa de Wu, Rizoiu e Xie (conta minha sobre o arquivo deles)
O repositório público traz `data/engagement_map.p`, com os percentis de porcentagem média assistida por duração. Extraí os valores; o artigo mostra só o gráfico.

| Duração | 10% piores | 25% | **Mediana** | 25% melhores | 10% melhores | 5% melhores |
|---|---|---|---|---|---|---|
| 30 s | 65% | 75% | **84%** | 92% | 100% | 100% |
| 45 s | 57% | 68% | **77%** | 85% | 91% | 96% |
| 60 s | 51% | 62% | **72%** | 81% | 87% | 91% |
| 90 s | 42% | 53% | **64%** | 74% | 80% | 84% |
| 120 s | 36% | 48% | **59%** | 69% | 77% | 81% |
| 150 s | 34% | 44% | **55%** | 66% | 74% | 78% |
| 180 s | 30% | 40% | **51%** | 62% | 71% | 75% |
| 5 min | 24% | 33% | **44%** | 55% | 64% | 69% |

**Leitura:** num vídeo **deitado** de 3 min, 51% é o comum, 62% entra no quarto de cima, 71% no décimo de cima.
**Limites:** vídeos de julho e agosto de 2016, antes dos Shorts, citados no Twitter e com 100 ou mais visualizações em 30 dias. É a média do vídeo inteiro, não a curva. Não serve de meta para Shorts.

### 2.2 Outras referências

| Medida | Valor | Fonte |
|---|---|---|
| Média assistida, 1 a 3 min, vídeo de empresa | 50% (relatório 2026); 46% (relatório 2025, via Martech Edge) | Wistia (vende hospedagem) |
| Ainda assistindo aos 30 s | 60% é a meta sugerida; melhores, mais de 65% | vidIQ (vende ferramenta) |
| Ainda assistindo aos 30 s, vídeo de 14 min | 69%; o Studio chama de "típico" para o canal | curva do MrBeast |
| Porcentagem média assistida em Shorts, um canal só | 73,6% (12 meses até jun/2026) | vidIQ, canal próprio |
| Ficou ou passou nos Shorts | abaixo de 60% raramente vai bem; melhores, 70% a 90% | Galloway, 2023 |
| Ficou ou passou, pela Jenny | mínimo 70%; tenta 85% | declaração dela |

**Shorts e vídeo deitado não se comparam.** No Studio, a porcentagem assistida dos Shorts conta só quem **ficou** depois dos primeiros segundos; quem passou fica fora. Dá para ter 90% de retenção e vídeo morto.

## 3. (A) Dado medido por terceiros

### A1. Kim, Guo, Seaton, Mitros, Gajos e Miller, 2014 [P: resumo, método, as três análises e parte das recomendações]
- https://up.csail.mit.edu/other-pubs/las2014-juhokim-peaks.pdf (ACM L@S, mar/2014)
- **Amostra:** 862 vídeos, 4 cursos do edX, 127.839 alunos, 39,3 milhões de eventos de tocar e pausar.
- **Medida:** abandono segundo a segundo e picos de revisão.
- **Números:** 55,2% das sessões param antes do fim; **36,6% saem nos primeiros 3%** e 18,6% no resto. São pontos sobre todas as sessões (36,6 + 18,6 = 55,2), então cerca de dois terços dos abandonos acontecem na largada. Vídeo de 5 min: abandono previsto de 53% (35% na largada); de 20 min: 71% (47%). Quem vê pela primeira vez abandona 48,6%; quem revê, 78,6%. Tutorial 61,3%, aula 54,1%.
- **Picos:** 3,7 por vídeo, largura mediana de 9 s. Em 80 vídeos rotulados à mão, **61% dos picos têm troca visual por perto**; 39% não têm: são fala importante, reforço ou piada.
- **Financiamento:** em parte Quanta Computer; bolsa Samsung para o 1º autor.
- **Limites:** aluno, não público de feed. O vídeo tocava sozinho, o que infla a saída inicial. Pico é revisão, não permanência: "troca visual segura gente" **não** foi provado. Os autores até recomendam evitar trocas bruscas.

### A2. Guo, Kim e Rubin, 2014 [I]
- https://up.csail.mit.edu/other-pubs/las2014-pguo-engagement.pdf (ACM L@S, mar/2014)
- **Amostra:** 6.902.358 sessões, 862 vídeos, 127.839 alunos.
- **Medida:** tempo de sessão e tentativa de resolver o exercício em até 30 min.
- **Números:** duração foi "de longe" o indicador mais forte. Mediana de tempo assistido de no máximo 6 min, seja qual for o tamanho. Em vídeos de 0 a 3 min, 75% das sessões passaram de três quartos do vídeo. Desenho à mão em tutorial segurou de 1,5 a 2 vezes mais que slide ou código. Fala mais rápida acompanhou até 2 vezes mais tempo (48 a 254 palavras por minuto; média 156).
- **Ressalva deles sobre a fala:** velocidade é sinal de entusiasmo; acelerar quem não tem energia pode não ajudar. Entre 6 e 12 min, a faixa pior foi a do meio (145 a 165).
- **Produção cara:** mesa de escritório ganhou do estúdio de TV, mas é **um só par** de cursos.
- **Financiamento:** não achei declaração; um autor é do edX.
- **Limites:** observação, sem experimento; só exatas; sessões com menos de 5 s foram retiradas, então não serve para medir gancho.

### A3. Wu, Rizoiu e Xie, 2018 [I, exceto o fim das limitações]
- https://arxiv.org/pdf/1709.02541 (ICWSM 2018). Dados: https://github.com/avalanchesiqi/youtube-engagement
- **Amostra:** 5.331.204 vídeos, 1.257.412 canais, jul/ago de 2016.
- **Números:** duração sozinha explica mais de 58% da variação da porcentagem assistida. Com tema e histórico do canal, chega a R² de 0,77. O histórico do canal é o melhor preditor da retenção corrigida por duração (R² de 0,42); tema e contexto juntos valem pouco mais que 0,19. De 7 para 30 dias, 92,7% dos vídeos mudam menos de 0,1 na posição relativa.
- **Visualização não é tempo assistido:** entre os 500 mais fortes, a correlação das duas listas cai para 0,08.
- **Uso para nós:** comparar com vídeo do mesmo tamanho; com 7 dias já dá para julgar retenção.
- **Financiamento:** Laboratório de Pesquisa da Força Aérea dos EUA; infraestrutura do governo australiano.
- **Limites:** ver 2.1. Não diz qual roteiro segura.

### A4. Zannettou e outros, TikTok, 2024 [P: resumo, método e resultados de atenção]
- https://homes.cs.washington.edu/~franzi/pdf/zannettou-tiktok-chi24.pdf (CHI 2024)
- **Amostra:** 347 usuários que doaram o histórico; 9,2 milhões de exibições.
- **Números:** mediana assistida de 82% do vídeo; **45% até o fim**; 24% pulados antes de 20%; 40% antes de 50%. Ninguém terminou mais de 65% do que viu. Conta que a pessoa **não** segue foi vista até o fim mais vezes (44% a 46%) que conta seguida (38% a 42%).
- **Limites:** tempo **inferido** pelo intervalo entre um vídeo e outro; três quartos dos vídeos tinham até cerca de 30 a 35 s; 52% dos participantes da África; amostra paga. Não vale direto para 1 a 3 min.

### A5. Kuaishou, KDD 2022 [P: resumo e introdução]
- https://arxiv.org/pdf/2206.06003. Autores da empresa. Figura com mais de 20 bilhões de registros: o tempo assistido sobe com a duração do vídeo.
- **Uso:** tempo assistido bruto favorece vídeo longo; por isso eles comparam dentro da mesma duração, como em A3. Não diz por que se abandona.

### A6. Berger, Moe e Schweidel, 2023 (Journal of Marketing) [P: versão prévia, resumo e principais resultados]
- https://faculty.wharton.upenn.edu/wp-content/uploads/2016/11/main-paper.pdf
- **Amostra:** mais de 600 mil sessões de **leitura**, 35 mil textos, mais experimentos (um deles com 278 pessoas).
- **Medida:** continuar para o parágrafo seguinte.
- **Números:** um desvio-padrão a mais de facilidade de leitura = cerca de 25% mais chance de terminar; de linguagem ansiosa = cerca de 14%. No experimento, quiseram continuar 80% (ansiosa), 71% (raiva), 52% (triste). O caminho foi **incerteza e ativação**.
- **Limites:** texto, não vídeo; um dos experimentos mede escolha declarada de continuar. Mas é a melhor prova de mecanismo que achei. Financiamento: não achei.

### A7. Vana e Neslin, Dartmouth [R do estudo: li inteira a matéria da faculdade, não o artigo]
- https://tuck.dartmouth.edu/news/articles/but-will-they-watch-till-the-end (16/01/2024)
- **Amostra:** mais de 200 trailers de cinema de 30 a 60 s no Facebook (filmes de 2017 e 2018, público de 18 a 30 anos); 9 avaliadores deram nota a cada quarto do vídeo.
- **Números:** 90% de quem passou dos 3 s não chegou ao fim; **70% saíram na primeira metade**.
- **Achado:** ação, suspense, romance e música reduzem abandono; história e texto (temas informativos) aumentam. Melhor ordem: ação no começo, romance no meio, suspense no fim.
- **Limites:** artigo ainda em elaboração na data da matéria; anúncio de filme; correlação. "História" ali é tema informativo, não prova contra narrar.

### A8. Teixeira, Wedel e Pieters, 2012 (Journal of Marketing Research) [R]
- https://research.tilburguniversity.edu/en/publications/emotion-induced-engagement-in-internet-video-ads/
- 58 adultos, 28 anúncios; expressão do rosto, olhar e botão de pular. Surpresa e alegria seguram; para não pular, conta mais a **subida** da alegria que o nível dela. Amostra pequena, laboratório.

### A9. Di Lizia, Universidade de Warwick, versão de 13/11/2026 [P: resumo e introdução]
- https://warwick.ac.uk/fac/soc/economics/staff/adilizia/adamdilizia-jmp.pdf
- 25 canais de notícia, 6 milhões de fatias do mapa "mais revistos". Depois dos Shorts, pular trechos subiu cerca de 40% sobre a média anterior; mais em vídeo longo e **mais denso em palavras por minuto**. O valor do **contexto** caiu pelo menos um quarto.
- **Limites:** artigo não publicado; só notícia; o mapa mede cliques, não saída. Apoio do ESRC (Reino Unido).
- **Uso:** contexto e explicação são o que mais se pula. Densidade não é retenção automática.

### A10. Curva "mais revistos"
- Duico e outros, 2023, https://arxiv.org/pdf/2309.06102 [P]: 500 vídeos de viagem e vlog; os autores não acharam padrão claro para certos picos; gente e máquina preveem mal.
- "Text Barely Beats Timing", página do NeurIPS 2026, https://neurips.cc/virtual/2026/179968 [R]: 13.008 vídeos; a **posição** no tempo prevê quase tão bem quanto a transcrição.
- **Conclusão:** serve para achar um momento, não para dizer que uma fala "segura".

### A11. Park, Naaman e Berger, 2016 [P]
- https://ojs.aaai.org/index.php/ICWSM/article/download/14781/14630. 1.125 vídeos aleatórios e 1.814 sessões de 158 pessoas. Vídeo curto é visto em proporção maior; curtidas por visualização e comentário **negativo** acompanham mais tempo assistido.

## 4. Documentos oficiais do YouTube

**Momentos-chave da retenção** [I], https://support.google.com/youtube/answer/9314415
- **Intro:** porcentagem ainda assistindo aos 30 s. Alta = a abertura cumpriu título e capa e manteve o interesse.
- **Melhores momentos:** quase ninguém saiu. Se vêm tarde, a página manda trazê-los para mais cedo.
- **Picos:** revisto ou compartilhado; pode ser interesse **ou falta de clareza**.
- **Quedas:** pulou ou saiu.
- **Linha plana** = assistem do início ao fim; **descida gradual** = perda de interesse, e os vídeos em geral descem.
- Retenção típica = seus 10 últimos vídeos de tamanho parecido. Precisa de 60 s e 100 visualizações.
- **Novidade:** retenção segundo a segundo desde 25/11/2026.

**Métricas dos Shorts** [P], https://support.google.com/youtube/answer/12220281
- "Stayed to watch": porcentagem que ficou **depois dos segundos iniciais**. É o antigo "viu ou passou".
- Duração média e porcentagem média contam só quem ficou.
- **Não achei** meta oficial do YouTube para nenhuma dessas medidas.

## 5. Bases de empresas (interesse comercial declarado)

| Fonte | O que é | Números | Cuidado |
|---|---|---|---|
| **Paddy Galloway** [I, só o texto], 14/04/2023, https://threadreaderapp.com/thread/1646898356419981315.html | 5.400 Shorts, 33 canais, 3,3 bilhões de visualizações | Abaixo de 60% de "viu" raramente vai bem; melhores 70% a 90%; duração média acima de 50 s = média de 4,1 milhões; curtida e comentário sem relação forte | Consultor. Shorts só até 60 s na época. Ele chama de resultado inicial. Canais não são amostra aleatória |
| **Wistia 2026** [P], https://www.wistia.com/state-of-video | 13 milhões de vídeos, 79 milhões de horas | Menos de 1 min 52%; **1 a 3 min 50%**; 3 a 5 min 49%; 5 a 30 min 40% | Vende hospedagem. Vídeo de empresa em site, onde a pessoa escolheu tocar |
| **Metricool 2026** [I, comunicado], https://metricool.com/press-release-youtube-study-2026/ | 799.718 vídeos, 71.177 contas, fev/2025 contra fev/2026 | Shorts: +127% de visualizações, com "três vezes menos" tempo por Short | Vende ferramenta. O comunicado não dá os segundos; mudança na contagem de visualizações pode explicar parte (inferência minha) |
| **Virlo**, nov/2026 [P], https://virlo.ai/data/how-long-should-a-youtube-short-be | 10.827 Shorts | Contra canais do mesmo porte: até 15 s 1,08x; 30 a 60 s 0,96x; 60 a 90 s 0,95x; **90 s a 3 min 1,04x** | Vende ferramenta. Mede visualização, não retenção; diferenças pequenas |
| **OverseerOS**, 29/10/2026 [P], https://www.overseeros.com/blog/best-youtube-shorts-length | 16.537 vídeos, 1.137 canais | Mediana: 16 a 30 s 36.970; 61 a 90 s 18.849; 121 a 180 s 31.847. No mesmo canal, 16 a 30 s contra 121 a 180 s: empate, 13 de 26 | Vende ferramenta. Não mede retenção |
| **vidIQ** [P], https://vidiq.com/blog/post/increase-audience-retention-youtube/ | Só o canal deles, 16,5 milhões de visualizações longas | Longo 30,3%; Shorts 73,6%; intros de 38,1% a 67,9% no mesmo canal | Vende ferramenta; um canal |
| **Retention Rabbit** [R] | Dizem 10 mil vídeos, 75 nichos | 23,7% de média; mais de 55% saem no 1º min; intro acima de 65% = 58% mais duração | **Não li o original:** a página dá erro 404. Vende produto. Fontes discordam da amostra. **Não usar como prova** |
| **OpusClip** [P], https://www.opus.pro/blog/ideal-youtube-shorts-length-format-retention | Propaganda: 13,5 milhões de clipes | "15 a 30 s passam de 80%"; "50% a 60% das saídas em 3 s"; "legenda dá 15% a 25%" | **Sem amostra nem método.** O estudo de ganchos mede visualização, e o 1º lugar tem só 40 clipes. **Tratar como opinião** |

## 6. (B) Dado do próprio criador

### B1. Guia interno do MrBeast [P: cerca de metade corrida, mais todos os trechos sobre retenção e 4 gráficos]
https://gwern.net/doc/economics/advertising/2024-mrbeast-howtosucceedinmrbeastproduction.pdf (vazado em set/2024; a autoria foi noticiada pela imprensa; ele fala de vídeos de cerca de 13 min 37 s)

| Trecho | O que ele manda |
|---|---|
| 1º minuto | Onde mais se perde: 21 de 60 milhões (35%), e isso é "acima da média". Cumprir título e capa, abrir com coisa forte, nada sem plano |
| Minutos 1 a 3 | Parar de prometer e começar a mostrar. "Progressão maluca": vários dias da história nos 3 primeiros minutos |
| Minuto 3 | Reengajamento: algo impressionante que caiba na história |
| Minutos 3 a 6 | O mais empolgante e **simples**, com trocas rápidas de cena |
| Minuto 6 | Outro reengajamento, que empurra a segunda metade |
| Segunda metade | Quem chegou à metade tende a ficar. **Nunca sinalizar o fim.** Final abrupto, para proteger a retenção |
| Formatos | O prêmio só sai no fim; ou escada, com a aposta subindo |

**Curvas que ele mostra (li nos gráficos):**
- 13:59 de vídeo: 53,0% de média; 69% aos 30 s; linha quase plana e **tombo no fim**.
- Dois vídeos de cerca de 11 min: 49,9% (5:58) contra 68,3% (7:36). O segundo teve 120 milhões de visualizações, o outro 45 milhões. Os dois caem no começo; o melhor fica em cerca de 75%, o pior em cerca de 60%.
- Propaganda à moda antiga abre uma cratera; integrada na história, a queda é bem menor.

**Limites:** um canal gigante; exemplos escolhidos por ele; sem teste controlado. Converter para 1 a 3 min é inferência.

### B2. Antes e depois
| Criador | Mudança | Resultado | Força |
|---|---|---|---|
| Jenny Hoyos, Creator Science, out/2023, 7:07 (fichas do nosso repositório: `docs/video/pesquisa-jenny/DECLARACOES.md`) | Cortou **1 s do fim** do mesmo vídeo | 83% para 88%, e o vídeo decolou | Mesmo vídeo; relato falado, sem gráfico; cortar o vídeo já sobe a porcentagem |
| Danny Deer, Substack [I], https://dannydeer.substack.com/p/3-lessons-about-youtube | Tirou a introdução com o vídeo no ar: 7 s, 15 s, toda | Retenção "+10%"; visualizações subiram por pouco tempo | Mesmo vídeo; canal pequeno; o tamanho menor ajuda a conta |
| "Caso" da TubeAnalytics [P], https://tubeanalytics.net/blog/case-study-retention-analytics-content-decisions | Introdução de 45 para 15 s e outras mudanças, 12 vídeos | 38% para 56% | Criador **anônimo**, texto do vendedor. **Não usar** |

**Não achei** nenhum teste limpo (mesmo vídeo, público dividido, uma mudança só) publicado por criador. É lacuna, e dá para preencher com os nossos vídeos.

## 7. (C) Opinião sem dado
- "Mude algo a cada 3, 5 ou 7 segundos", "corte a cada 2 a 4 s": OpusClip e outros, sem método.
- "Loop aberto segura": coerente com a incerteza de A6, mas sem medida direta em vídeo que eu tenha achado.
- "O algoritmo testa num grupo semente": vidIQ; não achei confirmação do YouTube.
- "Precisa de 90% de retenção": declaração da Jenny, com a própria ressalva de um vídeo que fez 10 milhões com 70% no início.

## 8. O que isso autoriza no roteiro

| Regra | Base | Força |
|---|---|---|
| O primeiro instante cumpre a promessa da capa, sem apresentação | A1, YouTube, B1, vidIQ | Forte para "a perda é ali"; média para "é por isso" |
| O fato vem antes do contexto; contexto só quando a história pede | A7, A9, B1, B2 | Média |
| Palavra simples e concreta | A6 | Forte em texto; provável em vídeo |
| Manter o resultado incerto e a emoção ativa até o fim; não estacionar na tristeza | A6, A7, B1 | Média a forte |
| A aposta sobe em degraus | B1 | Fraca a média (um criador) |
| Acabar de repente, sem anunciar o fim | B1 (curva), B2 (Jenny) | Média |
| Comparar só com vídeo do mesmo tamanho | A2, A3, A5, YouTube | Forte |
| Encurtar só para subir a porcentagem | nenhuma | **Não vale:** a conta sobe sozinha |

**Teste sugerido (hipótese, não dado):** em vídeo de 3 min, a proporção do MrBeast daria um ponto de reengajamento por volta de 40 s e outro por volta de 1 min 20 s (3 e 6 min sobre 13 min 37 s). Conferir na nossa curva segundo a segundo.

**Metas iniciais, vídeo deitado de 3 min:** mais de 60% aos 30 s (vidIQ) e mais de 62% de média (quarto de cima em A3). **Shorts:** mais de 70% "ficou para assistir" (Galloway e Jenny). São réguas de fora; depois de 10 vídeos vale a "retenção típica" do canal.
