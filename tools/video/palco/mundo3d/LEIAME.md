# Mundo em 3D com personagens desenhados (29/12/2026)
Cenário em código (three.js) e personagens recortados, sempre de frente para a câmera. Feito para "Nessa vila, a terra anda".
- `mundo.js`: `terra` (pedaço de chão com camadas de barro), `agua`, `ceu`, `casa`, `cerca`, `arvore`, `tufos`, `boneco`, `luz`.
- `abre.html`: a abertura, com `desenha(t)`. `grava.cjs`: grava os quadros.
- Precisa: a pasta do three.js 0.170 em `./three`, os recortes no caminho usado em `boneco(...)` e um servidor local (`python3 -m http.server 8123 --bind 127.0.0.1`); ajustar o endereço em `grava.cjs`.
- `node grava.cjs abre.html INICIO FIM QUADROS_POR_SEGUNDO LARGURA PASTA PARTES RESTO`: 0,3 s por quadro em 1080 de largura; rodar quatro partes juntas.
- Personagem que corre ou anda precisa de duas poses ou mais; uma só fica dura.
