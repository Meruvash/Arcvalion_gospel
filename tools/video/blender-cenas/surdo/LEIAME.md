# "E se você fingisse que é surdo pra salvar a sua fazenda?" (24/12/2026)
Produção com equipe de agentes (`docs/video/EQUIPE_DE_AGENTES.md`). Desenhos em `../../biblioteca/` (webp; os scripts esperam PNG em `tx/`).

1. `BRIEFING.md` é o contrato; `tempo.json` diz em que quadro cada fala começa (24 por segundo, 1.431 quadros).
2. Desenho: `genc2.sh`. Recorte: `recorte2.py` (guarda o contorno a nanquim inteiro; `corta.py` comia a linha). Cor fora do padrão: `cor.py` e `cor2.py`. `matriz_padrao.md` é a conferência do guardião.
3. Preparar: `cena_b_tex.py`, `prep_c.py`, `prep_d.py`. Cenas: `cena_a.py` (1–4), `cena_b.py` (5–7), `cena_c.py` (8–11), `cena_d.py` (12–16).
4. Prévia: `r.sh`. Final: `final.sh cena_X.py falas...` (retoma de onde parou; no máximo 4 ao mesmo tempo).
5. `compoe.py` (legenda, relógio, notas de lei), `mixa.py` (som), `cod.sh` (vídeo), `crivo.py` (conferência), `capa.py`.

**Giro da cadeira:** todos os ângulos alinhados pela coluna da cadeira, nunca pelo sapato; senão o pé pula.
