# Prompt de estilo extraído do vídeo de referência (30/11/2026)

**De onde vem:**
- **Vídeo enviado pelo editor:** "Why Millions Cheer A Real Killer". Vertical, 720x1280, 24 fps, 1 min 46 s. Canal de
  referência: ZelvaStudio.
- **Como foi analisado:** 35 quadros (1 a cada 3 s) e os 17 cortes de cena, com amostra de cor medida nos pixels.
- **O vídeo não entra no repositório** (direito autoral). Daqui só sai o **estilo**: nenhum personagem, cena ou roteiro
  dele.

## 1. O que o vídeo é, de verdade

**É quase certo que não é desenho feito em código.** As marcas são de **imagem gerada por IA animada por modelo de
vídeo** (imagem para vídeo, como Seedance ou Kling):
- **luz de cinema nos cenários:** raios de sol, poeira no ar, contraluz, bloom em lustre e holofote;
- **foco de lente:** desfoque de fundo e cano de revólver desfocado em primeiro plano;
- **cenários e multidões complexos:** estádio, saloon com lustre e roda de gente;
- **câmera sempre em movimento**, sem corte seco, com movimento de modelo de vídeo.

**Nota honesta de semelhança do nosso traço em código** (ficha de "Duas fogueiras"): **cerca de 35%**, sem arredondar.
O que denuncia a diferença:

| Item | Referência | Nós (código) |
|---|---|---|
| Pele | **rosa-magenta** (#d690a7; idosos mais quentes, #cc6a7f), com bochecha de círculo rosado chapado | salmão-laranja (#ef7a5a) |
| Traço | tinta **preta fina e uniforme**, fios de cabelo soltos por dentro da massa, rugas em linhas finas cruzadas | contorno mais grosso, sépia |
| Proporção | corpo de **quadrinho europeu** (cabeça de 1/6 a 1/7 da altura, mãos grandes); só os vilões são caricatos e enormes | cabeça enorme de caricatura (30% a 45%) |
| Olhos | pequenos, íris azul viva, pálpebra pesada, sobrancelha fina; no susto, círculo branco com ponto preto | olho lilás, pupila preta |
| Textura | sardas laranja, pelos em tracinhos no braço, rugas em rede no rosto do velho | tracinhos e pontos (perto) |
| Cenário | **pintura digital com luz real**: pôr do sol laranja, noite azul profunda, sombras longas e azuis, foco raso | cenário chapado em camadas |
| Luz | pôr do sol pêssego (#f1886a) contra sombra azul-marinho (#242b49, #2c447b) | dois tons chapados |
| Movimento | câmera de cinema contínua, personagem com respiração e gesto de modelo de vídeo | marionete recortada |

**Conclusão:** para ficar *extremamente* semelhante é preciso **gerar a imagem e animar com IA** (como já fizemos na
novelinha rural, no Higgsfield). Em código dá para chegar mais perto nos personagens, com pele rosa, traço fino e
corpo proporcional (talvez 55% a 60%), mas não na luz e na câmera.

⚠️ **Decisão do editor:** o `CLAUDE.md` proíbe imagem gerada por IA em matéria do portal, e o Discipulado até aqui foi
feito "sem IA". Usar o método da referência nos vídeos da Novela Bíblica pede uma ordem expressa do editor, e o post tem
de levar o rótulo de IA (como na novela rural).

## 2. Paleta medida

| Papel | Hex |
|---|---|
| Pele (padrão) | #d690a7 |
| Pele envelhecida ou queimada | #cc6a7f |
| Bochecha (círculo chapado) | #e8737f |
| Sardas | #d9733f |
| Cabelo loiro e palha | #c49b3e |
| Céu do pôr do sol | #f1886a / #e18f5b |
| Luz quente na madeira | #eeb894 |
| Sombra noturna | #242b49 / #1a223c / #2c447b |
| Azul do dia, camisa e céu | #91a9ce / #457ab6 |
| Tecido claro | #ccc3ca / #bfbab9 |
| Couro e calça de lona | #b8643d / #6e4336 |
| Tinta | #09090b (preto puro, não sépia) |
| Legenda | amarelo-ouro com contorno escuro grosso, fonte arredondada e pesada, 1 a 3 palavras no meio da tela |

## 3. Prompt mestre de imagem (Nano Banana Pro, Seedream ou outro gerador)

Em inglês, que é como os modelos respondem melhor. Cole o **BLOCO DE ESTILO** em todo prompt e troque só a CENA.

```text
STYLE: hand-inked 2D animation still, European bande-dessinée meets modern indie animated short.
Thin uniform black ink linework (pure black, ~2px at 1080 wide), no thick outlines, no cel-shading gradients on characters.
Characters: flat colour fills, pink-magenta skin (#d690a7), older or sunburnt skin warmer (#cc6a7f),
flat round blush circles on cheeks, orange freckles, fine crossed wrinkle lines on aged faces, small hair ticks on forearms.
Hair as a flat mass with loose internal ink strands. Small eyes, vivid blue irises, heavy upper lids, thin brows;
shock = white disc eyes with dot pupils. Realistic comic proportions (head 1/6 of body), big expressive hands;
only villains and comic extras are exaggerated (huge torsos, tiny heads, bald, black beards).
Clothes with simple fold lines and visible patches/stitches.
BACKGROUND: painterly digital matte painting with cinematic light: low golden-hour sun, peach-orange sky (#f1886a),
long blue-violet shadows, dusty air, god rays, or deep navy night (#242b49) with warm lamp light (#eeb894).
Shallow depth of field, background softly blurred behind close-ups, subtle film grain.
COMPOSITION: vertical 9:16, cinematic framing (extreme close-up, low angle, over-the-shoulder, top-down),
foreground element out of focus.
NO text, no captions, no logos, no watermark.
SCENE: <descrever a cena aqui>
```

**Negativo:**

```text
3D render, plastic, photorealistic faces, anime eyes, chibi, thick sticker outlines, gradient skin,
glossy highlights, text, letters, watermark, extra fingers, deformed hands, modern objects
```

**Folha de personagem** (uma por personagem, reaproveitada em todos os planos):

```text
<BLOCO DE ESTILO> Character turnaround sheet on plain warm off-white background: front, three-quarter, side and back
views, full body, same outfit, plus 5 head expressions (neutral, talking, fear, grief, joy). Character: <descrição>.
Consistent proportions and colours across all views. No text.
```

## 4. Prompt de animação (imagem para vídeo: Seedance 2.0 Mini, 2.5 ou Kling)

Um plano por clipe, de 3 a 6 s, partindo da imagem aprovada.

```text
Animate this hand-inked 2D still. Keep the exact drawing style, line weight, colours and character design;
no morphing, no style drift. Motion: <ex.: slow cinematic push-in toward the face>, subtle breathing,
one blink, <uma ação simples: turns head / points finger / steps back>, embers and dust drifting in the light.
Camera always moving smoothly (push-in, drift, orbit or crane), never static, no cuts.
No dialogue lip-sync unless specified. No background music. No subtitles, no text on screen.
```

**Ritmo medido na referência:**
- a imagem muda a cada 2 a 3 s;
- 17 cortes em 106 s; o resto é câmera contínua;
- os ângulos alternam close extremo, plano aberto de paisagem, vista de cima e plano por cima do ombro;
- a narração é única e rápida, e a legenda acompanha palavra por palavra.

## 5. Exemplo aplicado à Bíblia ("Duas fogueiras", apenas exemplo)

```text
SCENE: night courtyard of a first-century Jerusalem house, a charcoal fire in the centre lighting faces from below;
a young servant woman in a red head-veil points her finger straight at a broad-shouldered Galilean fisherman with a
curly dark beard and rough brown cloak; he recoils, hands up; guards and servants around the fire turn their heads;
deep navy night, warm ember light, sparks drifting, close-up from a low angle, foreground fire out of focus.
```

```text
SCENE: dawn on the shore of the Sea of Galilee, small charcoal fire with fish and bread on it, a soaking-wet fisherman
in a dripping cloak stands frozen on the sand; beside the fire a calm man in a cream tunic and red mantle holds out his
hand; pink-orange sky over the lake, long blue shadows, mist on the water, wide shot.
```

Figurino de época (século I): túnica, manto, cinto de tecido ou corda, sandálias, véu na mulher. Nada de roupa moderna.

## 6. Se o editor mantiver o desenho em código
Ajustes para chegar mais perto da referência, sem IA:
1. Pele rosa-magenta #d690a7, com círculo de bochecha chapado e sardas.
2. Tinta preta pura, mais fina e uniforme.
3. Corpo proporcional de quadrinho; caricatura só nos vilões.
4. Olho de íris azul.
5. Cabelo com fios soltos por dentro.
6. Cenário com degradê de céu, raios de luz e névoa, mais desfoque de fundo atrás dos closes.

Ainda assim, a luz de cinema e a câmera ficam abaixo da referência.
