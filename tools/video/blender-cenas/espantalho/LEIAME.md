# "E se o gerente do banco jurasse que choveu?" (24/12/2026)
Scripts da produção. Base comum (base.py, comum.py, bocas.py, folha.py, corta.py, genk.sh, genc2.sh) em `../surdo/`. Desenhos em `tools/video/biblioteca/`.
1. `falas.py`, `vozes.py`, `voz_editor_s_neutro.py` e `monta.py`: vozes, tempos, legendas por palavra e bocas (Rhubarb).
2. `campo.py`: cenário único da fazenda de Rondônia na seca (`campo("dia"|"noite"|"chuva")`).
3. `cena_a.py` (falas 1 a 9, 22, 24, 25) e `cena_b.py` (10 a 21, 23); antes, `prep_b.py` e `prep_b13.py`.
4. `planos.py`, prévia com `compoe.py --de`, auditoria com `aud/PEDIDO.md` **antes** do render.
5. `fila.sh LOG CENA FALAS...` (4 falas ao mesmo tempo; `final.sh` sozinho usa 1 núcleo) e `monta_final.sh`.

`v3/`: versão final, com a narração do crivo de pronúncia (67,8 s). `mixa3.py` faz o som; `fecha3.sh` junta e audita.

**Cabeça que deforma (reprovado pelo editor, 25/12/2026):** ao girar parte de um desenho único, a área da mão não pode alcançar a cabeça, e a cabeça gira inteira (`cab`: rígida até o queixo, só o pescoço cede). O dedo gira do punho (`mao_dedo`), não do cotovelo. Antes de renderizar, rode `mede_deformacao.py`: o alvo é 0%; o dedo chegou a 66% e ficou em 7% no pior ponto da borda da nuca, conferido quadro a quadro.
