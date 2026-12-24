# Vídeo inteiro em Blender com personagens desenhados
Feito para "E se toda terra que você pisasse virasse sua?" (24/12/2026). Sem placa de vídeo, cerca de 5 s por quadro em 1080×1920, por núcleo.

1. **Desenhos:** Codex pela conta do ChatGPT, em fundo verde. Prompts em `lista*.py`. Prontos em `../biblioteca/`.
2. `corta.py` recorta o verde; `tex.py` faz as versões desfocadas, os papéis e os mapas; `mapa.py` monta o mapa ilustrado (`b_mapa`).
3. **Vozes:** `vozes.py` (narrador e personagens) e `../agro-arte/voz_editor_s_neutro.py` (Dr. Pelicioni); `proc.py` corta silêncios e mede os tempos.
4. **Bocas:** Rhubarb 1.14 (`rhubarb -r phonetic --extendedShapes GHX -f json`) e `bocas.py tudo`. Os pontos da boca de cada desenho ficam no dicionário `P`.
5. **Cenas:** `base.py` (mundo, cartas, câmera) e `pisa.py` (um `@pl(linha, início, fim)` por plano). Prévia: `bl/bin/python pisa.py -- .3 4 1 am t1 t2`. Final: `roda.py`.
6. `compoe.py longa|curta` põe chicotes, legenda e notas de lei; `mixa.py longa|curta` faz o som. A versão curta usa os mesmos quadros.

Conferir sempre na montagem final: legenda sem dobrar na troca, nota de lei acima da cabeça (não no rosto) e legenda fora do texto dos papéis.

## Caminho livre (correções do editor, 24/12/2026)
- **Nada no caminho da animação.** Antes do render final, olhar cada plano de 4 em 4 quadros: casa, toco, mato, cerca borrada, ombro borrado ou porteira que o personagem atravessa ou que passa na frente dele sai ou vai para o lado. O caminhão tem estrada livre, com as casas dos dois lados.
- **Animação que funciona fica.** Primeiro tira-se o obstáculo; não se troca o plano por imagem parada.
- **Câmera não gira em volta de desenho plano de corpo inteiro.** O recorte aparece. Para um plano de impacto, `abre.py`: ilustrações feitas na perspectiva certa, cenário limpo (a mesma imagem sem o personagem), recorte pela diferença e movimento de verdade (a bota desce, pisa, o vizinho voa, a terra muda de cor).
- **Terra que muda de cor vista do alto:** usar a mesma paisagem em versão verde (`w_topo_v`), nunca uma mancha de grama por cima da casa e da estrada.
- **Papel sempre na mão de alguém** (matrícula e embargo), nunca solto na frente do personagem.
