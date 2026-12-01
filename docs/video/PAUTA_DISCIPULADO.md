# Pesquisa de pauta: vídeos do Discipulado (histórias bíblicas em desenho)

Pedido do editor (30/11/2026): "o que faz os vídeos do agro darem certo é a pesquisa do que as pessoas estão querendo
saber". Esta política vale **antes** de qualquer roteiro de vídeo do Discipulado e espelha `docs/video/PAUTA_AGRO.md`.

Cada vídeo conta **uma história bíblica que responde a uma dúvida real** e termina com o link da lição publicada que
aprofunda o tema (`https://opaladino.com.br/discipulado/<slug>/`).

## 1. Pesquisa mínima antes de propor

Levante **pelo menos 5 pautas candidatas**, cada uma com:
- a **dúvida** que as pessoas buscam;
- a **história bíblica** que responde a ela;
- a **lição publicada** que leva o link.

**1. Demanda do público (obrigatória).** Use os começos de busca da seção 4. Guarde o JSON da coleta em
`docs/video/pesquisa/` com a data.
- **Autocomplete do YouTube** (mostra o que se procura em vídeo):
  `https://suggestqueries.google.com/complete/search?client=youtube&ds=yt&hl=pt-BR&gl=BR&q=<começo>`
- **Autocomplete do Google**: `client=firefox`, no mesmo endereço.
- **Google Trends**: só o autocomplete de tópicos. A página de comparação responde 429 e **não se contorna**.
- **Reddit e "Pessoas também perguntam"**: só pelo que a WebSearch mostrar.

**2. Calendário.** Datas cristãs que se aproximam (Advento e Natal, Páscoa, Pentecostes) e assuntos do momento, sem
sensacionalismo.

**3. Acervo.** Confira se há lição publicada sobre a dúvida (`conteudo/discipulado/*/licao.json`, status `publicado`).
Sem lição, a pauta vira **sugestão de lição** para a rotina do Discipulado, e o vídeo só sai depois que ela estiver no ar.

**Nunca use as ferramentas para contornar bloqueio:** sem trocar o user-agent e respeitando o robots.txt.

## 2. Critérios (nota de 1 a 5)

| Critério | Pergunta |
|---|---|
| Demanda | A dúvida ou a história aparece no autocomplete do YouTube **e** do Google, e bem colocada? |
| Gancho | Cabe num "Você sabia…" verdadeiro, que surpreende, tirado do próprio texto bíblico? |
| Cena | A história tem ação, virada e personagens desenháveis (não só conceito)? |
| Lição | Há lição publicada que responde à dúvida, para o link final? |
| Momento | Conversa com a época (data cristã, notícia, série em alta)? |
| Originalidade | Personagens, livro e tipo de gancho são diferentes dos últimos vídeos (§ 5)? |

Apresente ao editor as **3 melhores**, com nota e uma linha de justificativa, mais a recomendação. Só depois escreva o
roteiro (estrutura de 10 batidas de `PROMPT_VIDEO_AGRO.md`, adaptada; ver
`docs/video/roteiros/` para o modelo do filho pródigo).

## 3. Cuidados de conteúdo

- **Texto bíblico:** NTLH lido na fonte (Bíblia Online; reserva: BibleGateway). Citação só letra por letra.
- **Linha editorial pentecostal** (`docs/PADRAO_EDITORIAL.md`). O que for disputado entre igrejas vira pergunta, nunca
  afirmação.
- **Público:** o vídeo é para adultos e jovens que estão começando na fé.
  - A busca por "história bíblica infantil" e "para dormir" é enorme, mas é outro público.
  - Desenho infantil só se o editor pedir.
- **Temas de "crente pode…" e "é pecado…"** (tatuagem, bebida, festa junina): muita procura e muita divisão. Só com
  lição publicada que trate do tema e com os dois lados.

## 4. Começos de busca que rendem

"parábola do", "parábola de", "história bíblica", "como saber se Deus", "Deus me perdoa", "por que Deus", "o que a
bíblia diz sobre", "é pecado", "crente pode", "como orar", e o nome de cada personagem ("zaqueu", "pedro negou",
"davi e golias", "a mulher samaritana", "josé do egito", "jonas", "lázaro", "judas").

## 5. Registro

Depois de cada vídeo entregue ou pauta recusada, registre na tabela abaixo.

| Data | Vídeo | História | Lição do link | Dúvida que responde | Tipo de gancho | Situação |
|---|---|---|---|---|---|---|
| 30/11/2026 | "Ele voltou pedindo emprego e ganhou uma festa" | Filho pródigo (Lucas 15:11-32) | arrepender-se | "filho pródigo significado"; "como saber se Deus me perdoou" | pedido absurdo (herança com o pai vivo) | entregue em 30/11/2026 |
| 30/11/2026 | "Duas fogueiras" | Pedro nega e é restaurado (Lucas 22:31-62; João 21:1-19) | deus-me-aceita-de-volta | "como saber se Deus me perdoou" | fato do texto original (a palavra grega das brasas só aparece duas vezes no NT) | **vídeo completo entregue em 30/11/2026** (roteiro, voz de Jesus e ficha aprovados; título escolhido pelo editor no final) |
| 30/11/2026 | "Ela foi buscar água e voltou sem o pote" | A samaritana no poço (João 4:1-42) | adoracao | "a mulher samaritana era adúltera"; "o que é adoração a Deus" | fato do texto (o Messias revelado a uma samaritana, num poço, ao meio-dia) | **vídeo entregue em 30/11/2026** (1º episódio no estilo referência; título escolhido pelo editor no final) |
| 30/11/2026 | "Dez foram curados. Só um voltou" | Os dez leprosos (Lucas 17:11-19) | gratidao | "dez leprosos só um voltou para agradecer" | fato do texto (a cura veio no caminho) + revelação (o que volta é samaritano) | roteiro enviado ao editor em 30/11/2026 (1º episódio no padrão v2; com convite ao canal) |
| 01/12/2026 | "O irmão que eles venderam" (vídeo longo, ~8 min) | José do Egito (Gênesis 37, 39-46, 50) | perdoar | "história de josé do egito completo" | abertura no clímax (o copo no saco) + 18 reviravoltas no sistema da novela | vídeo entregue em 01/12/2026 (7 min 42 s, 16:9, padrão "mescla"; `tools/video/novela-biblica/jose/`) |

## 6. Pesquisa de 30/11/2026

Coleta em `docs/video/pesquisa/autocomplete_2026-11-30.json`: 30 começos de busca × YouTube e Google, `hl=pt-BR`, `gl=BR`.

### O que as pessoas procuram

- **Perdão e voltar para Deus.** "como saber se Deus me perdoou" é a 1ª sugestão do Google e a 2ª do YouTube para "como
  saber se Deus". "Deus me perdoa pelos meus pecados" aparece nos dois. É a dúvida mais forte da coleta.
- **Parábolas.** Na ordem do YouTube:
  1. semeador
  2. talentos
  3. filho pródigo
  4. bom samaritano
  5. joio e trigo
  6. trabalhadores da vinha
  7. rico e Lázaro

  O Google repete os cinco primeiros, com "filho pródigo significado" e "parábola do semeador explicação".
- **"Por que Deus…"** (perguntas de mistério, boas para gancho):
  - destruiu Sodoma e Gomorra;
  - endureceu o coração de Faraó;
  - não aceitou a oferta de Caim;
  - criou o Leviatã.
- **Personagens.** "a mulher samaritana era adúltera" (Google) e "a mulher samaritana the chosen" (YouTube) mostram
  curiosidade sobre ela. "judas se enforcou" e "zaqueu o publicano" também aparecem.
- **Época.** "o que significa advento" aparece em "o que significa" no YouTube e no Google. O Advento começa agora, e o
  Natal está perto. **Não há lição de Natal ou Advento publicada.**
- **Vídeo bíblico em desenho é muito procurado** ("desenho bíblico", "história bíblica animada"), mas quase sempre para
  crianças (§ 3).

### Pautas candidatas

| # | Pauta (história → dúvida) | Lição do link | Demanda | Gancho | Cena | Lição | Momento | Original. | Total |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **Pedro negou três vezes e ouviu três vezes "você me ama?"** → "como saber se Deus me perdoou" | deus-me-aceita-de-volta | 5 | 5 | 5 | 5 | 3 | 5 | **28** |
| 2 | Filho pródigo → "filho pródigo significado", arrependimento | arrepender-se | 4 | 5 | 5 | 5 | 3 | 4 | **26** |
| 3 | Pedro anda sobre as águas e afunda → medo | vencer-o-medo | 3 | 4 | 5 | 5 | 3 | 4 | **24** |
| 4 | A samaritana no poço → "era adúltera?" e o que Jesus disse sobre adorar | adoracao | 4 | 4 | 4 | 4 | 4 (série em alta) | 5 | **25** |
| 5 | Dez curados, um volta para agradecer → gratidão | gratidao | 2 | 4 | 4 | 5 | 3 | 5 | **23** |
| 6 | Advento e Natal: o que significa esperar → "o que significa advento" | **não há lição** | 4 | 3 | 4 | 1 | 5 | 5 | sugerir lição |
| 7 | Parábola do semeador (a mais procurada) | **não há lição** | 5 | 3 | 4 | 1 | 3 | 5 | sugerir lição |

### Recomendação

- **Ordem dos vídeos:**
  - Seguir com o **filho pródigo**, cujo roteiro já está pronto.
  - O **próximo vídeo** deve ser o **#1, Pedro**: é a resposta mais direta à dúvida mais buscada.
  - O #1 e o #2 respondem à mesma dúvida de perdão com histórias diferentes. **Não fazer os dois seguidos sem outra
    história no meio**, se o editor preferir variar.
- **Sugestões de lição para a rotina do Discipulado,** para virarem vídeo depois:
  - "O que significa o Advento?", antes do Natal;
  - a parábola do semeador.

## 7. Coleta complementar de 30/11/2026 (`docs/video/pesquisa/autocomplete_2026-11-30_b.json`)

12 começos de busca (YouTube e Google) para histórias ainda sem vídeo.
- **Dez leprosos:** o Google sugere "dez leprosos só um voltou para agradecer" e "os dez leprosos que jesus curou"; o
  YouTube, "os dez leprosos só um voltou". Lição publicada: gratidao. **Escolhida** para o 1º episódio no padrão v2.
- **Jesus acalma a tempestade e Jesus anda sobre as águas:** muita procura ("explicação", "reflexão", "e chama Pedro"),
  ligadas à lição vencer-o-medo. É a melhor candidata para o episódio seguinte.
- **A mulher do fluxo de sangue:** muita procura ("estudo", "the chosen"), mas não há lição que trate dela; vira
  sugestão de lição.
- **Lázaro, Zaqueu, Bartimeu e o bom samaritano:** muitas sugestões são de músicas (playback, letra, cifra). É sinal de
  outro público; ficam para depois.
- **Regra nova (pedido do editor, 30/11):** todo vídeo tem um convite ao canal, sutil e tirado do tema da história, no
  fim, depois da pergunta final.

## 8. Pesquisa para o vídeo longo de 8 minutos (01/12/2026, `docs/video/pesquisa/autocomplete_2026-12-01_longos.json`)

Pedido do editor: tema mais emocionante, mais procurado e já validado por vídeos longos no YouTube. Coleta: autocomplete
do YouTube e do Google para 17 histórias, Virlo (vídeos mais vistos) e busca na web por canais de histórias bíblicas.
A página de busca do YouTube não foi lida (proibida no robots.txt), e a busca na web não trouxe contagem de
visualizações: a validação é a procura ("completa", "narrado", "filme") e a quantidade de vídeos longos já feitos.
- **José do Egito:** a mais forte. O YouTube sugere "completo", "narrado por Cid Moreira", "em desenho", e "jose historia
  biblica completa (animada)" aparece até na busca genérica por "história bíblica completa". Há vários vídeos longos e
  playlists só dele. Arco de traição a perdão; lição publicada: perdoar. **Recomendada.**
- **Jó:** "completa", "narrada por Cid Moreira", pregações e músicas. Lição: por-que-deus-permite-o-sofrimento.
- **Sansão e Dalila:** "completa", "superbook", "infantil". Lições: arrepender-se, deus-me-aceita-de-volta.
- **Davi e Golias, Moisés, Daniel, Ester:** muita procura, mas com mais ruído (nomes de pessoas, novelas da TV).
- Os vídeos curtos (dez leprosos) ficam pausados enquanto o editor decide o longo.

## 9. "Big ideas" que deram certo em canais de animação cristã (pesquisa de 01/12/2026)

**Base:** o canal Bible Animations (@bible.animations, Austrália).
- **Números:** 820 mil inscritos e 71,5 milhões de visualizações, segundo o vidIQ em 01/12/2026. Faz 0,7 vídeo por
  semana, e 94% das visualizações vêm de vídeo longo.
- **Leitura do Outlierkit (17/07/2026):** o canal estoura quando transforma "um mistério bíblico de muita curiosidade e
  muito em jogo num explicador animado completo".
- **Canais brasileiros** (Anima Gospel, NT Kids, Criança Cristã): não achei números confiáveis por vídeo, e quase
  todos são infantis.

| Vídeo | Visualizações | Padrão |
|---|---|---|
| Every Angel in the Bible Drawn and Explained | 6,37 mi | catálogo completo "desenhado e explicado" |
| The Entire Biblical Story told from Satan's Perspective | 4,57 mi (35,8x a média do canal) | a história conhecida contada por outro ponto de vista |
| 23 Bible Stories with Deeper Meanings | 3,11 mi | significados escondidos em histórias conhecidas |
| The Humans BEFORE Adam and Eve were SCARY... | 2,63 mi | mistério e medo (especulação: não serve para nós) |
| The Unforgivable Sin is FAR worse than I thought... | 2,34 mi | a pergunta teológica que dá medo |
| What REALLY Happens After You Die According To The Bible? | 1,8 mi | o que acontece depois da morte |
| WILD Deeper Meaning about LEPERS in the Bible | 54 mil nas primeiras 7 horas (30/11/2026) | significado escondido; o tema é o dos nossos dez leprosos |

Fontes: [vidIQ](https://vidiq.com/youtube-stats/channel/@bible.animations) e
[Outlierkit](https://outlierkit.com/channel/bible-animations).

**As 5 big ideas para o nosso canal.** São o padrão comprovado mais o que é nosso (novela, NTLH lida na fonte, linha
pentecostal, lição do Discipulado):
1. **"A história contada por quem estava do outro lado".** Por exemplo, "A crucificação contada por Pedro, o que
   negou" ou "José do Egito contado pelos irmãos que o venderam". É o padrão de 35,8x. A narração fica presa ao texto
   bíblico: a perspectiva muda, os fatos não.
2. **"Todos os ___ da Bíblia, desenhados e explicados"**, com as listas tiradas do próprio texto e com versículo:
   anjos; demônios e a batalha espiritual (lição o-diabo-existe); milagres de Jesus; profetas.
3. **"Detalhes escondidos em histórias que você conhece".** É o nosso "Você sabia" em versão longa: dez leprosos
   (lição gratidao, roteiro pronto), samaritana, Pedro e as duas fogueiras.
4. **"A pergunta que dá medo"**: "O pecado imperdoável: o que Jesus realmente disse" (lição
   quem-e-o-espirito-santo, linha pentecostal) e "O que acontece depois que a gente morre, segundo a Bíblia" (lição
   ressurreicao).
5. **"Jesus vai voltar: o que a Bíblia diz, sem sensacionalismo"** (lição jesus-vai-voltar). Escatologia é o tema que
   mais rende nesses canais. Exige cuidado com o "nada inventado".

**Regra:** antes de qualquer roteiro, confirmar a procura em português no autocomplete, como na seção 8.
