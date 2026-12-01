# Novela Bíblica: padrão gráfico (qualidade de imagem e som)

Consolidado em 30/11/2026 a partir da conversa em que nasceram o teste do Zaqueu, o filme do filho pródigo e a ficha de
"Duas fogueiras". Prompt de origem: `referencias/TOON_GUIDE_prompt_original.md`. Código: `tools/video/novela-biblica/`.

## 0. Decisões do editor (valem acima de tudo)

| Data | Decisão |
|---|---|
| 30/11 | Estilo **desenho de tinta antigo** (TOON Guide): cabeça grande de caricatura, traço de pena sépia, cores chapadas, legenda amarela. |
| 30/11 | **"Eu não gosto de cabeça voando, não."** A cabeça fica presa: o corpo tem pescoço e o queixo (ou a barba) apoia na gola. A cabeça nunca sobe nem desce separada do corpo. |
| 30/11 | **Brutalismo Mitológico Cinematográfico reprovado** ("Pode voltar pro padrão de imagem anterior que esse não deu certo"). O prompt e o código ficam só como registro (`toon/brut_REPROVADO.py`, §7). |
| 30/11 | **"Preciso que você deixe Jesus mais bonito."** Jesus tem desenho próprio (`pedro_cast.head_jesus`): rosto oval harmonioso, olhos amendoados com íris castanha e brilho, nariz fino, barba cheia e bem desenhada, cabelo ondulado com brilho e lábios. Nada de feiura de caricatura nele; o resto do elenco segue a caricatura. |
| 30/11 | **"Jesus tem que ser másculo."** Bonito e másculo: mandíbula larga e quadrada, sobrancelhas grossas, retas e baixas, olhos sem cílio de enfeite e com pálpebra pesada, nariz reto e forte, sombra sob o osso da face, barba cheia e quadrada cobrindo o queixo, sem maçãs rosadas. |
| 30/11 | **Sem IA por custo** ("o custo da IA torna a publicação inviável"): o estilo da referência é perseguido só em código. |
| 30/11 | **"Gostei vamos usar esse estilo nas próximas histórias."** O **estilo referência** (§0.1) passa a ser o padrão e substitui o desenho de tinta antigo das §1 a §3 onde houver conflito. |
| 30/11 | Som sempre gerado no ElevenLabs (narração, trilha e efeitos), como nos vídeos do agro. |
| sempre | **Nenhuma imagem gerada por IA.** Tudo é desenhado em código. |
| sempre | Elenco novo a cada história, sem copiar personagens de canal nenhum (estilo de referência: ZelvaStudio). |

## 0.00 Padrão atual: "mescla" (aprovado pelo editor em 01/12/2026, primeiro uso no filme do José)

Rosto no traço do "estilo referência v2" (§0.0) e cenário, corpo e roupa no estilo "cartum de contorno grosso". O
cartum foi medido num vídeo de referência de curiosidades históricas que o editor mandou; nada dele fica no
repositório.
- **Rosto (ref2):**
  - sombra preta sólida no queixo e no nariz;
  - pálpebra pesada;
  - sardas;
  - lábio salmão;
  - cabelo em mechas com fios. O José usa o cabelo "em pontas" (decisão do editor).
- **Cenário e corpo (cartum):**
  - contorno preto de 5 a 9 px;
  - cor chapada com uma sombra recortada, e degradê só no céu e na luz;
  - cenário cheio de detalhe;
  - luz âmbar nos interiores.
- **A ponte entre os dois:**
  - o contorno do rosto engrossado para 5 a 6 px;
  - a pele com a mesma luz âmbar do cenário (`elenco.quente`);
  - sem o contorno de luz (rim) do ref2, que fazia o personagem parecer uma figurinha colada.
- **Formato:** 16:9, 1920x1080. Legenda em blocos de até 4 palavras, branca com contorno preto e a palavra mais longa
  em ouro.
- **Código:**
  - `tools/video/novela-biblica/toon/cartum.py`: o kit e o cenário do salão;
  - `toon/mescla.py`: a prévia aprovada;
  - `jose/elenco.py`: cabeça e corpo parametrizados, com sprites nos estados normal, boca aberta e piscando;
  - `jose/cenarios.py`;
  - `jose/filme.py`: a lista de planos, a câmera, a legenda e o render.
- **Prévias aprovadas:** `previews/2026-12-01_mescla_v3_cabelo_anterior.jpg`.

## 0.0 Padrão atual: "estilo referência v2" (aprovado em 30/11/2026)

**Decisão do editor:** "Ficou muito bom." e "vamos utilizar esse novo padrão". O traço foi estudado quadro a quadro no
vídeo de referência, com cores medidas nos pixels. Ele vale para todos os episódios a partir de agora.

- **Código:** `tools/video/novela-biblica/toon/ref2.py`. Imagens de prova em `docs/video/novela-biblica/previews/`.
- **Render:** só no processador (CPU), sem GPU, com `toon/render_rapido.py` (`Acabamento` pré-calculado e
  `render_paralelo`, que manda os quadros crus direto para o ffmpeg, sem PNG). Medido em 01/12/2026 nesta máquina de
  4 vCPU: **0,14 s por quadro**, 2x mais rápido que o render antigo (0,29 s). Isso dá uns 5 a 6 minutos para 75 s de
  vídeo e uns 35 minutos para 8 minutos. O RunPod só entra se um dia usarmos o Blender com luz 3D.

| Item | Como é |
|---|---|
| Sombra | **preta sólida**: debaixo do queixo e no pescoço (em cunha), no lado do nariz na sombra e na gola |
| Rosto | anguloso de quadrinho (têmpora, maçã, ângulo do queixo); lado na sombra em tom mais escuro, de borda dura |
| Pele | rosa-clara **#e8989c** (medida na referência); sombra #c67a90; luz #f4b4ac |
| Olho | amendoado, com pálpebra pesada e traço grosso em cima; íris castanha meio coberta; brilho; vinco e bolsa em linha fina |
| Boca | lábio **salmão #f06e66**; ao falar, boca escura com dentes |
| Bochecha | círculo chapado e **muitas sardas** (#c8603e) |
| Cabelo | massa em **mechas** com fios por dentro e pontas que quebram o contorno; cabelo **cheio** por baixo do véu (nada de testa careca) |
| Roupa | gola com sombra preta, dobras em linha fina e **hachura** |
| Cenário | pintado e **desfocado**, com céu pêssego e lavanda, montes sumindo na névoa e raios de sol suaves |
| Luz | quente do lado do sol e fria do outro; **contorno de luz** na borda virada para o sol; poeira brilhando; brilho e grão fino |
| Câmera | close de cabeça e ombros; plano por cima do ombro com o outro personagem desfocado em primeiro plano |
| Legenda | amarelo-ouro (240, 192, 44), contorno escuro grosso e sombra deslocada |

**Ainda falta, para os próximos episódios:** corpo inteiro neste traço (o plano aberto ainda usa os corpos antigos) e um
rosto próprio para cada personagem.

## 0.1 Estilo anterior: "estilo referência" (aprovado em 30/11/2026; substituído pelo v2 acima)

Teste aprovado: `tools/video/novela-biblica/toon/estilo_ref.py`, um close de Pedro na fogueira com cerca de 50% de
semelhança com a referência. A paleta medida, a análise e os prompts estão em `PROMPT_ESTILO_REFERENCIA.md`. Onde as §1
a §3 falarem outra coisa, valem estas regras:

| Item | Estilo referência (vale) | Desenho antigo (substituído) |
|---|---|---|
| Tinta | **preto puro #0b0b0e**, fino e quase uniforme (`line()`: `taper` 0,12, `swell` 0,12, de 1 a 2,6 px) | sépia #170b08, pena com pressão |
| Pele | **rosa #d690a7**; envelhecida ou queimada #cc6a7f; sombra #b47390 | salmão #ef7a5a |
| Rosto | bochecha em **círculo chapado** #e8737f, **sardas** laranja #d9733f, rugas e vincos em linha fina, nariz só com o traço do lado da sombra | cabeça de caricatura e traço de massa |
| Olhos | branco, **íris azul** #5b9ad6, pupila e brilho, pálpebra pesada, sobrancelha com fios; no susto, disco branco com ponto preto | branco lilás e pupila preta |
| Proporção | **corpo de quadrinho** (cabeça de 1/6 a 1/7 da altura); caricatura e exagero só nos vilões e figurantes | cabeça de 30% a 45% da altura |
| Cabelo e barba | massa chapada com fios soltos por dentro e mechas que quebram o contorno | cachos e farpas |
| Luz no personagem | luz da cena por cima da figura: quente do lado da fonte, fria do outro (`warm_light`) | dois tons chapados |
| Cenário | **pintado com luz**: degradê de céu, brilho radial da fonte (fogueira, sol), névoa, **fundo desfocado** atrás de close, primeiro plano desfocado, faíscas, poeira e bloom | camadas chapadas |
| Acabamento | bloom suave e grão fino; **sem** o desalinhamento de cor do desenho antigo | `finish()` de desenho antigo |
| Legenda | amarelo-ouro (240, 192, 44) com contorno escuro grosso e sombra deslocada, de 1 a 3 palavras | amarelo #ffe21a |

**O que continua valendo:**
- cabeça presa ao corpo;
- paleta travada por episódio;
- teste de silhueta;
- expressões;
- câmera sempre em movimento;
- etapas de aprovação;
- som pelo ElevenLabs;
- nenhuma IA;
- o Jesus bonito e másculo (§0).

**Próximos ajustes já mapeados, para chegar perto de 60%:**
- cabelo com mechas soltas;
- dobras e costuras na roupa;
- mãos grandes e expressivas em quase todo plano;
- cenário menos regular e com mais atmosfera;
- gesto do corpo, não só câmera e respiração.

**Toda ficha nova** é desenhada neste estilo. "Duas fogueiras" já tinha sido aprovado ("Sim e gera logo o video inteiro
pula a prévia") e **entregue em 30/11/2026 no desenho antigo**, antes desta decisão (`pedro/`, commit e0611e4). Ele só é
refeito neste estilo se o editor pedir.

## 1. Traço
- Pena fina: cerca de **3 a 5 px a 1080 de largura**, desenhada com `kit.ink()`. O traço é um polígono de largura
  variável: suavização Catmull-Rom, pressão, pontas afinadas e leve tremor. **Nunca** usar o stroke do SVG nem contorno
  grosso e uniforme, de adesivo.
- Tinta sépia-preta **#170b08** (`INK`). Os traços mais finos ficam em vermelho-escuro **#4d140a** (`FINE`).
- Supersample 2x (`K = 2`). Semente fixa, ressemeada no começo de cada parte do corpo (`c.reseed(n)`), para que cada
  parte seja redesenhada igual em todos os quadros e só o que muda se mova.
- Textura só com tracinhos e pontos (`ticks`, `dots`, `dash_row`, `scroll_row`), **nunca hachura longa**. Lã e tecido
  grosso em fileiras de tracinhos; tecido rico com padrão de verdade (xadrez, brocado, medalhões); barba por fazer em
  cerdas.

## 2. Cor (paleta travada, a mesma em todos os episódios)

| Nome | Hex | Uso |
|---|---|---|
| AZUL | #5b6fd6 (escuro #3e4fb0) | roupa, sombra da noite |
| PELE | #ef7a5a (sombra #c3533f, luz #ffab8c) | todo o elenco |
| CREME | #f4e5c2 (escuro #d8c49a) | tecido claro, barba branca, papel |
| OURO | #e3a83a (escuro #b07d22) | metal, pão, sol, brilho |
| VERMELHO | #c63d2f (escuro #962a20) | manto, fogo, véu |

- Extras de apoio, já usados: lilás do branco do olho **#dccbf2**, boca **#3a0f0a**, língua **#d9675a**, cabelo
  **#3b2219**, brasa **#ff7a2a**, noite **#22264a**, corda **#b8925a**, lágrima e suor **#bcd3ef**.
- Cores chapadas, sem degradê no personagem.
- Luz em dois tons chapados, separados por diagonal dura (`hard_shadow`).
- **À noite:** superfície iluminada rosada, sombra em azul-cobalto, lua pálida com halo.
- **De dia:** céu azul-claro e sombra azul-violeta.
- **Interior:** um facho de luz quente entrando num ambiente frio.

## 3. Elenco (caricatura)
- **Cabeça:** de 30% a 45% da altura da figura, massa irregular, traços miúdos no meio do rosto.
- **Marca e porte:**
  - cada personagem tem **uma marca** reconhecível do outro lado da sala: nariz, barba, chapéu, cabelo, orelhas;
  - o porte varia no elenco: um enorme, um magro, um baixo.
- **Teste de silhueta:** o contorno é preenchido de preto e reduzido a 64 px. Se dois personagens se confundem, muda o
  corpo, o chapéu ou o cabelo, **nunca só a cor**. O teste entra na ficha.
- **Idade como estrutura:** papada, bolsas empilhadas, rugas que seguem o crânio.
- **Olhos:** pequenos, com pálpebra pesada, branco lilás e traço grosso de cílio.
- **Expressões:** no mínimo 5 cabeças por protagonista: neutro, pisca, falando, alegria e susto (ou medo), mais tristeza
  ou choro quando a história pedir.
  - **Boca aberta:** desenhada inteira, com lábio, interior escuro, língua e dentes um a um. O queixo cai de verdade, e a
    barba vai junto (`drop`).
  - **Susto:** discos lilás com pupila de alfinete.
  - **Raiva e acusação:** pontas de dentro das sobrancelhas descem.
- **Mãos:** duas, uma na luz e uma na sombra; dedos com almofada, vinco, unha curta e anel onde couber.
  - Mão que aponta: `point_hand`.
  - Mãos amarradas: `tied_hands`.
- **Figurino de época (século I):**
  - peças: túnica, manto, cinto de tecido ou corda, sandálias e franjas no manto do judeu observante;
  - o tecido diz a classe: o rico tem padrão, o pescador tem pano grosso;
  - **pendente:** pesquisa histórica com fonte, se o editor quiser rigor de figurino.
- **Cabeça presa (regra do editor):** `figure()` mede a caixa real da cabeça e encaixa o queixo na gola.
  - Âncoras usadas, em px, antes do K: gola 125; Pedro 230 (barba); pai 330 (barba longa); Jesus 190.
  - Rosto com véu ou cabelo comprido ancora pelo fundo do rosto, não pela caixa.
- **Ficha antes de animar:**
  - todos os figurinos na mesma escala;
  - 5 cabeças por protagonista;
  - objetos-chave;
  - paleta;
  - teste de silhueta.

  Modelos: `toon/prodigo_cast.py` e `toon/pedro_cast.py`.

## 4. Cenário e objetos
- Cada lugar sai da história (pátio, estrada, chiqueiro, praia, lago), montado em camadas (frente, meio, fundo, céu)
  para dar paralaxe.
- Todo substantivo do roteiro vira desenho (moeda, anel, galo, brasas, peixe, pão), nunca palavra escrita.
- Um brilho de faísca em lâmpada, moeda ou lâmina.
- Atrás de um close, o cenário fica desfocado.
- Sempre há algo se movendo ao fundo: fumaça, brasa, pássaro, água ou gente.

## 5. Acabamento de "desenho antigo" (`toon/render.py`, `finish(img, f)`)
Aplicado ao quadro inteiro já composto, **antes** da legenda:
1. amaciar a tinta (desfoque 0,9 px) + unsharp (raio 5, 60%);
2. croma mais borrado que o brilho (2,2 px) e fora de registro em ±2 px;
3. manchas lentas de 3% nas áreas chapadas;
4. bloom suave;
5. tom quente, pretos levantados para marrom;
6. vinheta leve e grão fino só no brilho.

## 6. Câmera, ritmo e legenda
- **Câmera:**
  - vertical 1080x1920, 30 fps;
  - a câmera nunca fica parada: aproxima, desliza, gira em volta do cenário, dá zoom de soco na revelação;
  - troca de lugar com chicote de 4 a 6 quadros;
  - **câmera presa aos limites do mundo** (`cam()` com clamp), para nunca mostrar a borda do cenário;
  - **não dar zoom em figura pequena** (fica borrada): corte para uma figura grande.
- **Planos:**
  - ciclo close, aberto, inserto de objeto, reação; nunca o mesmo enquadramento duas vezes seguidas;
  - um segundo personagem reagindo em pelo menos 1/4 dos planos;
  - a imagem muda a cada 2,3 s em média;
  - o rosto muda a cada 0,3 a 0,8 s quando há personagem em cena;
  - pose muda num quadro só, com mola.
- **Legenda:** Nunito 900, amarela **#ffe21a**, contorno escuro de 10 px e sombra deslocada.
  - Fica no meio de baixo (y = 1480).
  - Blocos de 1 a 3 palavras, no tempo de cada palavra lida pelo `scribe_v1`.
  - Cada bloco entra escurecido por 3 quadros.
  - Cabe na largura com ajuste automático do tamanho.
  - Números juntos ("Lucas 15:20"), sem aspas nem pontuação solta.
  - Comparar as palavras **por igualdade exata** depois de normalizar (o "Me" não pode casar com "comer").
- **Quadro 0 = capa:** título grande e branco com contorno, subtítulo amarelo e o personagem em close. Capa do YouTube à
  parte (`capa_youtube.png`).
- **Codificação:** libx264, CRF 17 por plano; versão leve para celular (cerca de 15 MB) e versão cheia.

## 7. Som (ElevenLabs; o proxy injeta a chave, use `xi-api-key: dummy`)
- **Narração:**
  - voz **Marcio** `plASsyS7JE6GCAvx9uIc`, modelo `eleven_multilingual_v2`, com `stability` 0,45, `similarity_boost`
    0,85 e `style` 0,25, uma semente por fala (`prodigo/gerar_vozes_v2.py`);
  - tratamento: `silenceremove` de pausas acima de 0,3 s e `atempo` 1.08;
  - conferência: transcrever com `scribe_v1` e comparar com o roteiro palavra por palavra. Se faltar palavra, refaça só
    aquela fala.
- **Vozes de personagem (sistema da novela):** uma voz por personagem, um falante por fala.
  - Ver `referencias/novela_rural/ELENCO_FIXO.md` para o método de escolha.
  - **Jesus tem voz própria, escolhida pelo editor** (decisão de 30/11/2026: "Jesus precisa de uma voz propria
    especial"). Perfil: homem adulto, grave e caloroso, calmo, sem tom teatral nem sotaque forçado, diferente do narrador
    e do resto do elenco. **Voz escolhida: Lair `4r3G9XKliGgVZLKMgjik`** (editor, 30/11/2026). Só fala o texto bíblico NTLH, letra por letra, sem introdução do narrador. Amostra de escolha:
    `eleven_multilingual_v2`, `stability` 0,6, `similarity_boost` 0,85, `style` 0,1, conferida no `scribe_v1`.
  - Elenco de vozes de "Duas fogueiras" (registro para não repetir em outra história): Pedro Adriano
    `hwnuNyWkl9DjdTFykrN6`, empregada Luana `rthJ5Dw4ng8Orz8mYafh`, guarda Matheus Moretti `F7823wtD50WK1gnmgBk5`,
    o outro Vagner de Souza `IlrWo5tGgTuxNTHyGhWD`. Samaritana (João 4): Livia `UZ8QqWVrz7tMdxiglcLh`. Personagens com `stability` 0,38 a 0,40 e `style` 0,40 a 0,45 (atuação).
- **Trilha:** `/v1/music` (`music_v1`), descrevendo só o som, sem nome de compositor nem de obra. Exemplo em
  `prodigo/gen_audio.py`: violão dedilhado, violoncelo, toque de oud, final em festa. Instrumental, sem voz.
- **Efeitos:** `/v1/sound-generation`, um por evento (chicote, moedas, susto, canto do galo, estalo de brasa), cerca de 8
  a cada 10 s, sempre por baixo da voz.
- **Mixagem:**
  - trilha normalizada em -30 LUFS;
  - mistura final em **-14,5 LUFS integrados e -1,5 dBTP** (`loudnorm`);
  - entrega medida: o filho pródigo saiu em -15,0 LUFS e -1,7 dBTP.

## 8. Etapas de aprovação (nunca pular)
1. Roteiro e 3 títulos.
2. Ficha do elenco, objetos e paleta.
3. Prévia curta (cerca de 10 s) ou lista de planos com um quadro parado de cada.
4. Filme completo.

Só se gera voz e render depois do "sim" da etapa anterior. Entregar também o arquivo do YouTube (título com o gancho nos
60 primeiros caracteres, 2 alternativas e descrição com o link da lição).

## 9. Nota honesta de fidelidade
Quando houver quadros de referência (prints do canal ZelvaStudio), compare lado a lado em 12 itens: traço, cor, rostos,
mãos, textura, cenário, acabamento, câmera, atuação, legenda e som. Dê uma porcentagem **sem arredondar para cima** e a
lista do que ainda denuncia a diferença.

Processo de checagem inspirado no projeto aberto **celshorts**: https://github.com/BaselAshraf81/celshorts

## 10. Registro: Brutalismo Mitológico (REPROVADO, só para não repetir)
- **Pedido testado:**
  - referências: Jen Zee (Hades), Tartakovsky (Primal) e Jorgensen/Earle (Banner Saga);
  - paleta preto, vermelho queimado, dourado envelhecido e azul profundo;
  - legenda serifada Cinzel dourada.
- **Avaliação própria:** cerca de 55% do caminho.
  - Os contornos ficaram retos demais.
  - Os rostos ficaram planos.
  - A corrida ficou travada, com só 3 poses.
- O editor reprovou e mandou voltar ao padrão de tinta antigo.
