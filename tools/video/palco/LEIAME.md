# Palco: desenho animado sem Blender (25/12/2026)
Fez "E se você apertasse pausa?": 3 minutos deitado e 60 s em pé, com as mesmas cenas e **outra câmera** para cada formato. O longo inteiro (4.342 quadros) sai em uns 2,5 min com 4 processos.

**Ordem:** `falas.json` e vozes aprovadas no crivo → `monta.py` (tempo de cada fala; sequência do longo e do curto) → `planos.py` (um `@pl(fala, início, fim, câmera deitada, câmera em pé, fundo)` por plano) → `filma.py PASTA L|V t` (prévia de 3 quadros por plano) → `compoe.py L|V fL|fV parte 4` (quadros com legenda) → `fol.py` (folhas para revisar) → `mixa.py L|V` → `cod.sh L|V saída crf máximo` → `crivo.py vídeo folha L|V` e `ouve.sh` (pronúncia dentro do vídeo pronto).

- Desenhos em `tx/` (cópia em `../biblioteca/palco/`), gerados pelo Codex da conta do ChatGPT: `lote.sh` e `genk.sh`, sem chave de API. `corta.py` tira o verde; `bocas.py` faz as bocas.
- **Cabeça rígida:** só o pescoço dobra (`cab.json`). O dedo e o braço nunca puxam a cabeça.
- **Legenda:** quebra por frase, depois na vírgula ou no meio. Nenhuma palavra sozinha na tela, a não ser que a frase tenha uma só.
- **No curto a fala pode ter menos quadros:** use `dur(fala, W, H)` para o que anda, senão o movimento é cortado no meio.
- Ninguém dirige trator vazio: máquina andando tem gente no banco.
- **Objeto da história é personagem:** o trator que entra na cena 1 é o mesmo da última. Todo desenho novo dele leva o primeiro como referência.
- **Som dentro do vídeo (`FUNDO` no `mixa.py`):** 7 das 42 falas, limpas na gravação, reprovaram com trilha e efeito por cima. Fala reprovada entra em `FUNDO` com a trilha mais baixa, e o efeito sai de cima da palavra.
