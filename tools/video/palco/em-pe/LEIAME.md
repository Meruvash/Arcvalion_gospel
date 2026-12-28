# Palco em pé (28/12/2026)
Desenho animado vertical por camadas. Fez "O caseiro era o dono": 2 min, 2.876 quadros, render em cerca de 2,5 min com 4 processos.
**Ordem:** `falas.json` → vozes aprovadas no crivo → `pedidos.txt` (desenhos, pelo `genk.sh`/`lote.sh` de `../`) → `corta.py` → pontos da boca (`pontos_dono.json`) e `bocas.py tudo` → `monta.py` (tempos) → `planos.py` (um `@pl(fala, início, fim)` por plano) → `filma.py folha.jpg [falas]` → `compoe.py fV parte 4` → `mixa.py` → `../cod.sh V` → `../crivo.py` e pronúncia dentro do vídeo. Capas: `capas.py`.
Precisa, na mesma pasta, dos arquivos de `../`, da fonte Jost e dos desenhos (`../../biblioteca/caseiro-dono/` e outros da biblioteca).
**Aprendido:**
- O `strec.txt` (estilo e fundo verde) tem de estar na pasta: sem ele, os desenhos saem sem verde e o lote se perde.
- Figura da cintura para cima só entra com a base abaixo da borda do quadro. Cortada no meio da tela, parece adesivo.
- Quem fala precisa de desenho com a boca fechada; bigode também funciona, com a linha logo abaixo dele.
- Cortar o silêncio dentro da fala com limiar seco estraga a pronúncia: 8 falas reprovaram e voltaram ao original.
- Legenda sobe para o alto quando a prova ou a ação está embaixo.
- Objeto da piada final (a porteira) tem de aparecer inteiro, e a ação final tem de ser vista.
