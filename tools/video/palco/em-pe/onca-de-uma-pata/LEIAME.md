# "E se o ladrão tentasse te vender a sua própria vaca?" (30/12/2026)
Receita do vídeo no motor em pé (`../`). Desenhos em `tools/video/biblioteca/onca-de-uma-pata/`.

Novidades que servem para os próximos:
- `bocas2.py` + `abertas.json`: anima desenho que **já nasce de boca aberta**. A boca fecha e abre e o queixo acompanha. Resolve gritos, risos e caretas, que o `bocas.py` (boca fechada) não fazia.
- `planos.py`: `desl()` empurra um pedaço do desenho (a língua da vaca), `galope()` alterna duas poses, `rastro()` carimba pegadas idênticas, `po()` faz poeira.
- Fala muito curta com "barato por quê" não passou no crivo em 48 tentativas; "Por que tão barato?" passou na primeira rodada. Trocar o texto cedo.
- Dois gravadores ao mesmo tempo não cabem na memória (6 GB cada): rodar um só.
- GitHub recusa arquivo acima de 100 MB: codificar com teto de 7.800 kb/s.
