# Capas do YouTube (pedido do editor, 25/12/2026: "as suas thumbnails estão muito básicas")

> **Detalhe de `BASE.md`** (26/12/2026). Se os dois discordarem, vale a base.


## Como o padrão foi achado
Vi 80 capas de 8 canais de história animada ou rural, lado a lado: as 5 mais vistas e as 5 menos vistas de cada um, com pelo menos algumas semanas no ar. Só conta como prova o vídeo que passou muito da **mediana do próprio canal**. Refazer: `tools/video/placar/lib.mjs` lê canais públicos sem login.

| Canal | Campeão | Vezes a mediana recente do canal | O que a capa mostra |
|---|---|---|---|
| IFOLOGY | `y300HjYnHPw` | 162x | herói mais rápido que o carro; "10x / TOO SLOW." |
| Nobody Gets In | `oXj7bWgRX_I` | 79x | mesmo lugar em dois tempos: "DAY 1 / DAY 30" |
| Contos do Nordeste | `oI3idgbJRSY` | 68x | sem texto: velho amarrado, coronel olhando |
| Tramas de Ouro | `VTGcJsGu-Xk` | 67x | sem texto: a rica aponta, a humilde de cabeça baixa |
| Hardy Humans | `wqMaepNXeBc` | 53x | "8 BILLION GONE", cidade vazia |
| IFNation | `cPw3qkLoPjQ` | 13x | objeto impossível na mão; fala: "you made WIFI?!" |
| Corações da Roça | `3BQUQcjOYRw` | 3x | sem texto: mãe expulsa com a mala, filho no portão |

(What If Effect, `_4UaoCZFXsQ`, fez 2,2 milhões num canal de mediana 1.200: "AGE: 0 / IQ: ∞".)

## Padrões (cada um em 3 canais ou mais)
1. **Uma situação entre duas pessoas**, entendida sem ler nada: um manda, o outro sofre (Tramas, Corações, Contos, IFNation).
2. **Um absurdo ou contraste visível**: bebê gênio, dia 1 e dia 30, homem mais rápido que carro (What If Effect, Nobody Gets In, IFOLOGY, IFNation).
3. **Rosto grande e emoção clara**, com quem olha reagindo (IFNation, Hardy Humans, What If Effect).
4. **Texto de 1 a 4 palavras que não repete o título**: a fala de um personagem ou os dois estados. Branco e amarelo, contorno preto (IFNation, IFOLOGY, Hardy Humans, What If Effect).
5. **Personagem recortado do fundo** por luz na borda; fundo simples e em outra cor (IFNation, What If Effect, IFOLOGY).

**O que o estudo NÃO mostra:** as capas fracas têm o mesmo acabamento das campeãs. Capa bonita não salva ideia fraca: o que muda é a situação. Ideia, título e capa se decidem **antes** do roteiro.

## Dados de fora
- vidIQ, 500 vídeos que estouraram (jul/2026): rosto em 69% (80% nos 50 maiores); expressão exagerada em só 5%; 28% sem texto; mediana de 5 palavras entre os que têm texto. Mostra associação, não causa. https://vidiq.com/research/youtube-thumbnail-study/
- YouTube: 90% dos vídeos de melhor desempenho têm capa própria; não complicar o desenho. https://support.google.com/youtube/answer/12340300
- Tamanho recomendado: 3840x2160 (16:9), até 50 MB no computador. https://support.google.com/youtube/answer/72431
- **Teste A/B:** até 3 capas e títulos; vence a de maior tempo assistido; até 2 semanas; só no computador, com recursos avançados ligados. **Não funciona em Shorts.** Capas parecidas demais não decidem nada. https://support.google.com/youtube/answer/16391400

## Regra de produção
1. Título e 3 capas de **ideias diferentes** antes do roteiro: (A) a fala do vilão contra o que se vê; (B) dois mundos; (C) o vilão pego.
2. Feitas em `tools/video/capas/capa.py` (exemplo: `exemplo_espantalho.py`), com nossos personagens.
3. Reprova se: precisa ler para entender; repete o título; tem mais de 4 palavras por ideia; some em 168 px (`prova_celular`); algo cortado na borda ou debaixo do selo de duração (canto de baixo, à direita); promete o que o vídeo não mostra.
4. As 3 vão ao teste A/B; o resultado entra no `PLACAR.md`.

## Projetos do GitHub (estudar antes de instalar)
`AgriciDaniel/claude-youtube` (MIT, commit 6b4b9d9): lido, **não instalado nem executado**. Os scripts pedem chave ou login do YouTube e usam yt-dlp, que não usamos; não vi código malicioso nos trechos lidos. Aproveitadas só três ideias: capa e título dividem a informação, três variantes, conferir em tamanho pequeno. Os percentuais dele não trazem método, então não entram como prova.
