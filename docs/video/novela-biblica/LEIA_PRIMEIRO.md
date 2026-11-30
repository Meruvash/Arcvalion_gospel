# Novela Bíblica: leia primeiro

**O que é:** histórias bíblicas em desenho animado de tinta antiga (Shorts e Reels verticais de 60 a 90 s). Cada uma
responde a uma dúvida real e termina com o link de uma lição do Discipulado do Paladino
(`https://opaladino.com.br/discipulado/<slug>/`).

**De onde vem:** pacote montado em 30/11/2026, juntando a conversa em que foram feitos o teste do Zaqueu, o filme do
filho pródigo e o roteiro e a ficha de "Duas fogueiras" com as regras da novelinha rural (ramo
`claude/hexfield-novela-roteiro-parte2-swiidk`).

## Ordem de leitura
1. `SISTEMA_ROTEIRO.md`: como o roteiro é feito (pauta + "Você sabia" do agro + novela), a tradução da novela rural para
   a Bíblia e a lista de episódios.
2. `PADRAO_GRAFICO.md`: todas as regras de imagem e som, as decisões do editor (cabeça presa, Brutalismo reprovado,
   ElevenLabs) e as etapas de aprovação.
3. `docs/video/PAUTA_DISCIPULADO.md`: pesquisa de pauta e registro dos vídeos.
4. Roteiros prontos: `docs/video/roteiros/discipulado-filho-prodigo-arrepender-se.md` (entregue) e
   `docs/video/roteiros/discipulado-pedro-duas-fogueiras.md` (aguarda o editor).
5. Referências em `referencias/`:
   - **Prompt de estilo:** `TOON_GUIDE_prompt_original.md`, o prompt colado pelo editor.
   - **Novela rural**, em `novela_rural/`:
     - `REGRAS_ROTEIRO`, `FORMULAS_NOVELA`, `PADRAO_OURO_NOVELA`, `FORMATO_CENA`, `ANALISE_MODELO`, `AUDITORIA_V2C`;
     - `SINCRONIA`, `ELENCO_FIXO`, `NOVELAS_USADAS`, `PERSONAGEM_DR_PELICIONI`, a skill `SKILL_novela`;
     - roteiros Drama da V2c e da V3.
   - **Pesquisa do formato Reel de novela:** `reel_novela/`.
   - **Direção do agro:** `DIRECAO_ARTISTICA`, `DIRECAO_MOTION`, `PADRAO_CASEIRO`, `AUDITORIA_PADRAO_OURO`.

   Os originais completos da novelinha rural (folhas de personagem, vozes, roteiros, produções V1 a V3 e as ferramentas
   `tools/video/novela/`, com a skill `novela` e os testes) foram trazidos para a main em 30/11/2026, em
   `docs/video/novela/`. A cópia em `referencias/` é um atalho de leitura.

## Código (`tools/video/novela-biblica/`)

| Arquivo | O que faz |
|---|---|
| `baixar_fontes.sh` | baixa Nunito e Cinzel (OFL) pelo npm. **Rode antes de tudo.** |
| `toon/kit.py` | o kit de tinta: `Canvas` (K=2), `ink`, `poly`, `ticks`, `dots`, `dash_row`, `hard_shadow`, `mask_with`, `catmull` |
| `toon/render.py` | teste do Zaqueu; contém `finish(img, f)`, o acabamento de desenho antigo usado em todos os filmes |
| `toon/zaqueu.py` | personagens e cenário do teste de 10 s |
| `toon/prodigo_cast.py` | ficha do filho pródigo: `head`, `body`, `hand`, `figure` com cabeça ancorada, `pig`, paleta |
| `toon/pedro_cast.py` | ficha de "Duas fogueiras": Pedro, Jesus, os 3 acusadores, `point_hand`, `tied_hands`, `fogueira`, `galo` |
| `toon/ref2.py` | **padrão atual (estilo referência v2)**: `jesus_close`, `mulher_close`, roupas, pote, fundo pintado, `luz`, `poeira`, `acabamento`, legenda |
| `toon/estilo_ref.py` | teste aprovado do estilo referência (close de Pedro na fogueira) |
| `toon/samaritana_cast.py` | ficha da samaritana no estilo referência: `head`, `body` (corpo de quadrinho, braços com cotovelo e punho, mãos grandes), `figure`, `pote`, `poco`, `cenario_poco`, `luz` |
| `toon/brut_REPROVADO.py` | teste do Brutalismo, só para registro (não usar) |
| `prodigo/previa.py` | prévia de 10 s: cenários `patio` e `chiqueiro`, `put`, `cam`, `capa_text`, legenda por palavra |
| `prodigo/filme.py` | filme completo de 22 planos: estrada, cidade, festa, bezerro, cartelas, câmera limitada, mixagem |
| `prodigo/gen_audio.py` | trilha (`/v1/music`) e efeitos (`/v1/sound-generation`) |
| `prodigo/gerar_vozes_v2.py` | narração ElevenLabs por fala (`falas.json`) |
| `prodigo/youtube_exemplo.md` | modelo do pacote do YouTube |
| `samaritana/` | 1º episódio no estilo referência: `falas.json`, `gerar_vozes.py`, `processar_vozes.py`, `gen_audio.py`, `filme.py` (28 planos), `capa_youtube.py`, `youtube.md` |
| `pedro/` | "Duas fogueiras": `falas.json`, `gerar_vozes.py` (6 vozes), `processar_vozes.py` (tratamento e `scribe_v1`), `gen_audio.py`, `filme.py` (34 planos), `youtube.md` |

**Arquivos gerados** (`previa.py` e `filme.py` só rodam depois de gerar as vozes em `voz/proc/`; vozes, `*.pkl`, quadros, mp4) não vão para o git; recrie com os scripts. Para um episódio novo,
copie `prodigo/` para `<episodio>/` e troque o elenco (`import pedro_cast as PC`), os cenários, `falas.json` e os
planos.

## Regras que não mudam
- **Imagem:** nenhuma imagem gerada por IA. Elenco novo a cada história, sem copiar canal nenhum.
- **Texto bíblico:** NTLH lido na fonte e citado letra por letra. Todo fato tem fonte e data. Sem trocar o user-agent e
  respeitando o robots.txt.
- **Aprovação:** roteiro → ficha → prévia → filme. Nada de voz ou render antes do "sim".
- **Editor:**
  - nenhuma menção à advocacia do editor;
  - linha editorial pentecostal (`docs/PADRAO_EDITORIAL.md`);
  - público de adultos e jovens, nada infantil.
- **Repositório e publicação:**
  - commit na `main` (ver `CLAUDE.md`), nunca force push, nunca segredo no repositório;
  - as chaves do ElevenLabs são injetadas pelo proxy (use `xi-api-key: dummy`);
  - entregar o vídeo e a capa ao editor como arquivo (no repositório entram só roteiros e código).

## Pendências com o editor (30/11/2026)
1. ~~Aprovar o roteiro de "Duas fogueiras"~~: **aprovado em 30/11**, com Jesus em voz própria.
2. ~~Escolher a voz de Jesus~~: **Lair `4r3G9XKliGgVZLKMgjik`**, escolhida em 30/11.
3. ~~Aprovar a ficha~~: **aprovada em 30/11**; vídeo completo de "Duas fogueiras" entregue sem prévia, a pedido do editor.
   Falta só o editor escolher o título do YouTube (3 propostas em `pedro/youtube.md`).
4. Prints do canal ZelvaStudio, se quiser a nota de fidelidade no pixel (`PADRAO_GRAFICO.md` §9).
5. Pesquisa histórica de figurino com fonte: opcional, se quiser rigor.
6. ~~Samaritana: roteiro, ficha e voz~~: **aprovados em 30/11** (voz Livia, íris castanha). Vídeo entregue; falta escolher o título (`samaritana/youtube.md`).
