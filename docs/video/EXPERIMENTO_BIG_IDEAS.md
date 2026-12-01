# Experimento: qual big idea funciona melhor (plano de 01/12/2026)

Pedido do editor: medir qual das 5 big ideas (`PAUTA_DISCIPULADO.md` §9) funciona melhor, com vídeos que combinem pelo
menos duas delas.

## 1. As 5 ideias (letras usadas nas planilhas)

| Letra | Big idea |
|---|---|
| P | a história contada por quem estava do outro lado |
| C | catálogo: "todas as ___, desenhadas e explicadas" |
| D | detalhes escondidos em histórias conhecidas |
| M | a pergunta que dá medo |
| F | fim dos tempos, sem sensacionalismo |

## 2. O desenho: todos os pares, uma vez cada

São 10 vídeos, um para cada par de ideias (5 escolhe 2). Assim:
- cada ideia aparece em **4 vídeos** e faz par **uma vez** com cada uma das outras;
- nenhuma ideia leva vantagem por andar sempre com a ideia mais forte;
- dá para separar o efeito de cada ideia por **mínimos quadrados**, mesmo com 2 ideias por vídeo.

O roteiro do diabo, que junta as 5 ideias, fica **fora** da conta: ele serve de referência de teto.

**A ordem de publicação** foi equilibrada: nos 5 primeiros vídeos, cada ideia aparece exatamente 2 vezes (o ciclo
PC, CD, DM, MF, PF). Isso impede que o crescimento do canal com o tempo pareça efeito de uma ideia. O modelo ainda
desconta a ordem.

| Ordem | Par | Título provisório | Texto-base | Lição |
|---|---|---|---|---|
| 1 | PC | Os 7 sinais de Jesus contados por quem recebeu | João 2-11 | quem-e-jesus |
| 2 | DM | O que acontece depois da morte: o detalhe que muda tudo | Lucas 16; 2 Coríntios 5; 1 Tessalonicenses 4 | ressurreicao |
| 3 | PF | O Apocalipse pelos olhos de João, preso numa ilha | Apocalipse 1 | jesus-vai-voltar |
| 4 | CD | Todas as vezes que Jesus chorou (e o detalhe de cada uma) | João 11; Lucas 19; Hebreus 5 | o-que-deus-pensa-de-mim |
| 5 | MF | Dá para perder a salvação antes de Jesus voltar? | João 10; Hebreus 6; 1 João 5 | certeza-da-salvacao |
| 6 | CF | Todos os sinais da volta de Jesus em Mateus 24 | Mateus 24 | jesus-vai-voltar |
| 7 | PM | O ladrão da cruz: dá para ser salvo no último minuto? | Lucas 23:39-43 | salvacao |
| 8 | DF | O detalhe do Apocalipse que quase ninguém percebe: o Cordeiro que parece morto | Apocalipse 5 | jesus-vai-voltar |
| 9 | CM | Tudo o que Jesus disse sobre o inferno | Mateus 5, 10, 25; Marcos 9 | salvacao |
| 10 | PD | A noite da cruz pelos olhos de Pedro: 3 detalhes que quase ninguém percebe | Lucas 22-23 | deus-me-aceita-de-volta |

## 3. Formato: vídeo longo, com cortes de divulgação (decisão do editor, 01/12/2026)

Cada vídeo do experimento é um **vídeo longo**:
- de 8 a 10 minutos, em 16:9, no visual aprovado;
- escrito pelo padrão matemático (`docs/video/PADRAO_MATEMATICO_ROTEIRO.md`) e aprovado no verificador;
- com **profundidade da lição do site** (meta L19): pelo menos 3 pontos da lição do Discipulado ditos no vídeo, mais uma
  aplicação prática entre 85% e 95%.

Cada um também ganha **3 cortes verticais** (Shorts), sempre os mesmos 3 tipos de trecho:
- o gancho;
- o segredo do meio;
- a virada principal.

Todos levam "Vídeo relacionado" apontando para o longo. Como os 10 vídeos recebem a mesma divulgação, a comparação
continua justa.

**O que fica igual em todos**, para só a ideia mudar:
- a duração (de 8 a 10 min);
- o mesmo narrador e o mesmo visual;
- o gancho de até 30 s, que começa com uma afirmação de choque, e os mesmos padrões de loop (metas L20 a L26);
- o convite no fim;
- a nota 0,85 ou mais no verificador;
- o mesmo dia da semana e a mesma hora de publicação;
- a mesma regra de título: o termo buscado mais a emoção;
- o mesmo padrão de thumbnail.

**A demanda do tema** muda de vídeo para vídeo e não dá para igualar. Por isso ela é medida: nota de 0 a 3 pelo
autocomplete do YouTube, coletado antes de publicar. Ela entra no modelo como correção.

**Ritmo:** de 1 a 2 vídeos longos por semana. Os 10 ficam prontos em 5 a 10 semanas.

## 4. O que medir (YouTube Studio, 7 dias depois de cada publicação)

Preencher `tools/video/experimento/plano_videos.csv`:
- **views_7d:** visualizações do vídeo longo em 7 dias. É o número principal; entra no modelo em logaritmo.
- **impressoes_7d e ctr_7d:** a taxa de cliques mede o título e a thumbnail.
- **pct_assistido_medio:** a porcentagem média assistida, que mede o roteiro. É o número que mais conversa com o padrão matemático.
- **pct_viu_vs_pulou:** só nos cortes ("Visualizado" contra "Deslizado para fora"); dado de apoio.
- **inscritos_7d:** inscritos ganhos em 7 dias.

## 5. A conta

`python3 tools/video/experimento/analisar.py` ajusta, por mínimos quadrados, este modelo:

```
log(views_7d) = b0 + bP·P + bC·C + bD·D + bM·M + g1·ordem + g2·demanda + erro
```

- A ideia F é a referência: cada efeito aparece em relação a ela.
- O intervalo de 80% vem de reamostragem (bootstrap).
- A mesma conta roda para o % que viu em vez de pular, para o % assistido e para a taxa de cliques.

**Para ler o resultado:**
- A ideia com o maior efeito, e com o intervalo longe do zero, **é a vencedora**.
- Com só 10 vídeos, uma diferença pequena entre duas ideias é **empate**.
- Se der empate, roda-se uma segunda volta com os 10 pares em temas novos. Com 20 vídeos, a precisão dobra.

## 6. Limites honestos

- **O que não se mede:** o efeito de cada **par** (por exemplo, se P e D juntas valem mais que a soma). Cada par aparece
  uma vez só. Medimos o efeito médio de cada ideia.
- **O tema pesa muito,** e a correção pela demanda é aproximada.
- **Canal pequeno:** com poucas centenas de visualizações por vídeo, o barulho é grande. O resultado é uma direção para
  a próxima produção, não uma lei.
