# Câmera do Blender sobre cenário pintado
1. `python3 -m venv bl && bl/bin/pip install bpy` (testado com 5.3.1, sem GPU).
2. Gerar as pinturas: fundo com `estilo_fundo.txt` (sem traço, fora de foco), personagens em fundo verde.
3. `prep_personagens.py` recorta e calcula o relevo; `prep_cenario.py` prepara as camadas e as sombras.
4. `bl/bin/python cena.py -- A .75 2 0 1 2 ...` (cena, escala, núcleos, quadros). Cerca de 3,5 s por quadro com 2 núcleos.
5. `monta.py` junta voz, passagens e legenda. Ele usa funções do motor dos reels (`filme.py` e `motor.py`), que ficam no repositório privado.

Não modelar o cenário em 3D: o editor recusou (24/12/2026).
