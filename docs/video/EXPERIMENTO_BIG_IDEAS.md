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

## 3. Formato: Shorts primeiro

Formato recomendado: **Shorts de 75 a 90 s**, no visual aprovado.
- **Por que Shorts:**
  - cada um sai em poucas horas;
  - o YouTube mostra cada Short a centenas ou milhares de pessoas em 1 a 3 dias, o que já dá números para comparar;
  - 10 vídeos longos levariam semanas e cada um conta muito pouco para a estatística.
- **Depois:** as 2 ideias que vencerem viram o próximo vídeo longo, e esse vídeo confirma o resultado.

**O que fica igual em todos**, para só a ideia mudar:
- duração (de 75 a 90 s);
- o mesmo narrador e o mesmo visual;
- o gancho nos primeiros 3 s;
- o convite no fim;
- a mesma hora de postagem: um vídeo a cada 2 dias, sempre no mesmo horário;
- o mesmo padrão de título: até 60 caracteres, com o termo buscado.

**A demanda do tema** muda de vídeo para vídeo e não dá para igualar. Por isso ela é medida: nota de 0 a 3 pelo
autocomplete do YouTube, coletado antes de publicar. Ela entra no modelo como correção.

## 4. O que medir (YouTube Studio, 7 dias depois de cada publicação)

Preencher `tools/video/experimento/plano_videos.csv`:
- **views_7d:** visualizações em 7 dias. É o número principal; entra no modelo em logaritmo.
- **pct_viu_vs_pulou** ("Visualizado" contra "Deslizado para fora"): o melhor sinal de gancho num Short.
- **pct_assistido_medio:** a retenção.
- **inscritos_7d:** inscritos ganhos em 7 dias.
- **impressoes_7d e ctr_7d:** só para os vídeos longos.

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
