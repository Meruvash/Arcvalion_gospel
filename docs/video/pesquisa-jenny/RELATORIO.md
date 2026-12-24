# O que faz um vídeo da Jenny Hoyos ir longe (pesquisa de 24/12/2026)

## Em uma página
1. **O que mais acompanha o sucesso é obstáculo novo por minuto.** Vídeos fortes têm 6,1; fracos, 3,3. É o padrão de roteiro mais forte dos 63 testados: sozinho, p = 0,0003; depois de corrigir por tantos testes, 5,1%, na linha do limite usual de 5%. Um segundo avaliador, sem ver o primeiro, achou o mesmo.
2. **Obstáculo com história B é a melhor combinação.** Com 5 ou mais obstáculos por minuto e uma relação em cena (quase sempre a mãe), a mediana foi 2,4 vezes o padrão do canal. Sem nenhum dos dois, 0,75. Hipótese: os grupos são pequenos.
3. **O mesmo vídeo postado de novo rende em geral 8,6 vezes menos**, mas os fortes tendem a continuar fortes (correlação 0,46 em 34 pares). O conteúdo pesa, e o que sobra é momento, distribuição e sorte.
4. **Brilho, saturação, contraste, velocidade da fala e tamanho exato não separam bom de ruim** neste canal.
5. **Não existe fórmula que preveja.** Treinado nos antigos e testado nos novos, o modelo falhou (correlação 0,11). Quem prometer "chance de viralizar" com estes dados está inventando.

## Como foi feito
| Etapa | O que | Quantidade |
|---|---|---|
| Censo | todos os Shorts públicos do canal, com visualizações | 4.147 |
| Histórias | vídeos com ideia planejada, da fase em que ela aplica o método | 205 |
| Amostra a fundo | 28 fortes, 28 médios e 28 fracos, equilibrados em 4 épocas | 84 |
| Transcrição com tempo | dos 84 | 76 |
| Repostagens | pares com o primeiro quadro idêntico (correlação de 0,95 ou mais) | 49, sendo 34 histórias |
| Segundo avaliador | recodificação às cegas | 24 |

- **Desempenho = visualizações ÷ mediana das 30 histórias postadas mais perto dele**, sem contar o próprio vídeo. Isso compara vídeos da mesma época e reduz o efeito da mudança na contagem de 31/03/2025.
- **Codificação às cegas:** quem deu as notas não sabia o desempenho.
- **Contas:** Spearman com intervalo por reamostragem, controle por anúncio e época, correção para muitos testes (FDR), regressão ridge e árvore, com treino nos antigos e teste nos novos.

## O que os dados dizem
![Obstáculos](graficos/2-obstaculos.png)
![Ranking](graficos/3-ranking.png)
![Mapa temporal](graficos/4-mapa-temporal.png)
![Repostagens](graficos/1-repostagens.png)
![Matriz](graficos/5-matriz.png)

### DNA medido
| Variável | Mediana | Faixa comum (P25 a P75) | Associação com desempenho | Confiança |
|---|---|---|---|---|
| Obstáculos por minuto | 4,8 | 2,9 a 6,3 | **+0,40** [0,17; 0,60] | média: repetida por 2º avaliador; mais forte nos vídeos novos (+0,47) que nos antigos (+0,20) |
| Tempo entre obstáculos | 12 s | 9 a 18 s | mesma medida | média |
| Transições de "mas" | 27% | 20 a 38% | +0,28 [0,06; 0,48] | baixa: avaliadores concordam pouco (0,52) |
| "Mas" + "então" sobre o total | 67% | 50 a 76% | +0,22, cruza o zero | baixa |
| Personagem com papel (0 a 10) | 6 | 1 a 8 | +0,33 [0,11; 0,51] | média |
| História B | em 57% | 0 a 3 aparições | +0,27 [0,04; 0,48] | média |
| 1º quadro claro sem som (0 a 10) | 7 | 5 a 8 | +0,23 [0,02; 0,42] | baixa: some nos vídeos novos |
| Duração da fala | 37 s | 32 a 42 s | +0,12, cruza o zero | sem associação |
| Palavras | 127 | 102 a 149 | +0,15, cruza o zero | sem associação |
| Palavras por minuto | 207 | 189 a 230 | +0,05 | sem associação |
| Fim do gancho | 3,0 s | 2,0 a 5,2 s | −0,04 | sem associação |
| Posição da resposta | 93% | 87 a 95% | +0,11 | sem associação |
| Sobra depois da resposta | 3,3 s | 1,8 a 4,5 s | −0,07 | sem associação |
| Leitura (Flesch-Kincaid) | 2,7 | 1,6 a 4,1 | −0,02 (n=49) | sem associação |
| Pontos de foco no 1º quadro | 3 | 2 a 3 | −0,03 | sem associação |
| Brilho e saturação do 1º quadro | 60% e 36% | 54 a 64% e 26 a 45% | −0,08 e +0,05 | sem associação, também nas 205 |
| Anúncio | 14% | | **−0,32** [−0,53; −0,08] | alta: nas 205, anúncio rende 0,19 e o resto 1,05 |
| Primeiro corte, cortes por minuto, zoom, movimento de câmera | **indisponível** | | | o arquivo do vídeo exige login |

**"Sem associação" não quer dizer inútil.** Quase todos os vídeos dela têm gancho curto, texto simples e final rápido, fortes e fracos. É o piso do ofício: ter não destaca, e faltar não foi testado.

## O que ela diz x o que a amostra mostra
| Declaração dela | Veredito | Número |
|---|---|---|
| Cerca de 34 s | **Parcialmente sustentada** | faixa de 32 a 42 s; 34 não é melhor. Ela mesma mudou para 35 a 45 s em 2025 |
| Leitura de 5º ano ou menos | **Confirmada como hábito** | mediana 2,7; não separa forte de fraco |
| Poucos pontos de foco | **Confirmada como hábito** | mediana 3; não separa |
| Entender sem som | **Parcialmente sustentada** | +0,23, mas não nos vídeos novos |
| Gancho em 3 s | **Confirmada como hábito** | mediana 3,0 s; não separa |
| Surpresa visual imediata | **Não sustentada** | só 38% têm; correlação 0,01 |
| Antecipar o fim | **Confirmada como hábito** | 71% têm; não separa |
| Obstáculos e consequências | **Confirmada** | o achado mais forte |
| Muitas mudanças narrativas | **Inconclusiva** | +0,24 no total, +0,12 por minuto |
| História emocional secundária | **Parcialmente sustentada** | +0,24; mais forte nos novos (+0,46) |
| Brilho e saturação altos | **Não sustentada** | perto de zero em 84 e em 205 |
| Acabar logo depois da resposta | **Confirmada como hábito** | 3,3 s; não separa |
| Retenção de 90% ou mais | **Impossível de medir** | dado privado |

As falas dela, com citação, fonte, data e minuto, estão em `DECLARACOES.md`.

## Quatro moldes que aparecem
A amostra não aponta uma fórmula única. Mediana de desempenho entre parênteses; grupos pequenos.
1. **Pegadinha com a família** (2,4; n=10): segredo, risco de ser descoberta, a reação da mãe é a resposta.
2. **Comida por preço** (2,0; n=8): barato x famoso, cada ingrediente é um problema.
3. **Teste de curiosidade** (0,65; n=11): "será que funciona?". Bom de entender, com pouca complicação.
4. **Desafio contra a meta** (0,29; n=15): foi o grupo mais fraco.

## O padrão da ideia (acrescentado em 24/12/2026)
Dois leitores cegos classificaram as 84 ideias. Fazer algo **escondido de uma pessoa que pode descobrir** (n=13): mediana 3,5 contra 0,8 (razão das médias 4,8, de 2,4 a 9,1; p=0,001; sem anúncios, 3,5 e p=0,006). Limite de dinheiro ou tempo não separa. A hipótese nasceu destes mesmos dados: precisa de confirmação fora deles. Tabela em `dados/ideia_tracos.csv`; classificação em `dados/ideia_classificacao.csv` (1 = os dois leitores, 0,5 = um só).

## Mudança que a amostra não representa
Desde o fim de 2025 o canal virou volume: quase todos os 4.147 vídeos são clipes curtos, muitos com o mesmo título. Ela mesma fala em 20 publicações ou mais por dia em 2026. Esta pesquisa estuda as histórias, que são o que serve para nós.

## Limites
- **Associação não é causa.** Vídeo com ideia melhor pode comportar mais obstáculos.
- **Um canal só**, em inglês, público dela.
- **Notas são julgamento.** Os dois avaliadores são modelos de IA da mesma família, e podem errar juntos. A concordância está em `dados/confiabilidade.csv`.
- **Datas indisponíveis** para a maioria: usei a ordem de publicação. Visualizações vêm arredondadas pelo YouTube.
- **Tempos** têm erro de 1 a 2 s, e a duração é a da fala. 8 dos 84 ficaram sem transcrição, e só 49 vieram com pontuação.
- **Repostagens não são sorteio:** ela tende a repostar o que deu certo, e o público já viu.
- **63 variáveis testadas.** Fora obstáculos e anúncio, trate tudo como hipótese.

## Arquivos
`pesquisa-jenny-hoyos.xlsx` (tudo em abas) ou `dados/*.csv`: censo, histórias, narrativa, visual, repostagens, estatística, confiabilidade e correlação. `modelo.json` para agentes. `SISTEMA.md` com geração de ideias, roteiro, storyboard, vídeo longo e teste. `docs/video/SISTEMA_IDEIAS.md` com o motor de ideias.
