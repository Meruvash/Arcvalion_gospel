# Regras para agentes neste repositório

- **Publicação automática** (ordem de Wan Anderson Pelicioni de Castro, responsável editorial, em 29/10/2026): as rotinas
  (skills `noticias`, `estudo`, `discipulado`) publicam sozinhas o que passa nos validadores, com
  `python3 tools/publicar.py aprovar <arquivo> --revisor anderson-pelicioni-de-castro --automatica`, que registra a
  aprovação como automática (não como leitura humana). A conferência é diária, pela verificação noturna das 21h (tarefa agendada) e
  pela skill `verificacao`; correção ou despublicação de matéria no ar segue com `tools/publicar.py`.
- **Todas as rotinas aprovam e publicam sozinhas** (reforçado pelo responsável editorial em 01/11/2026): notícias, estudos
  bíblicos, discipulado, verificação e comentários. Nenhuma rotina deixa item esperando aprovação humana nem em "revisão":
  o que passa nos validadores e nos crivos é aprovado com `--automatica` e publicado no mesmo push; o que não passa não sai.
- **Notícias em duas edições, com varredura completa** (regra de 12/11/2026, substitui a de 02/11): edição da madrugada (2h23) e da tarde (14h43). Meta do dia somado: **2 notícias gerais** (as editorias de sempre) e **pelo menos 5 na aba Agro**. Cada meta se completa na mesma ordem: 70 ou mais, depois 60 a 69, depois 50 a 59 e trilha atemporal, sem nunca afrouxar a verificação; nota geral além da 2ª só com 70 ou mais. Nenhuma edição fecha abaixo da meta sem cumprir as três rodadas de coleta (mais a rodada agro) e usar a janela até o horário-limite. Nunca trocar o user-agent para se passar por navegador. Ver `.claude/skills/noticias/SKILL.md`.
- **Linha editorial pentecostal** (pedido de 30/10/2026): o portal é cristão pentecostal e os estudos dizem onde estão (seção "Nossa posição", referência na Declaração de Fé das Assembleias de Deus), respeitando e relatando com fidelidade os outros lados. Ver `docs/PADRAO_EDITORIAL.md`, "Linha editorial pentecostal".
- **Sem menção à advocacia do editor** (decisão de 30/10/2026): nenhuma matéria diz que o editor é advogado nem oferece serviço ou contato profissional; o "Quem somos" e o Instagram dele bastam. Ver `docs/PADRAO_EDITORIAL.md`, "Sem menção à advocacia do editor".
- **Discipulado** (pedido de 30/10/2026): a aba Discipulado ocupa no menu o lugar da Agenda. Lições para novos convertidos
  pela skill `discipulado` (rotina diária às 15h17: 5 estudos, na ordem que completa as trilhas), com as regras de `docs/discipulado/` (padrão editorial e de escrita da coleção) e o material fixo de
  `conteudo/discipulado/base/`. Texto bíblico do aluno na NTLH, lido na fonte. Processo enxuto, sem auditoria por subagente (decisão do editor, 30/10/2026).
- **Agro** (pedido de 12/11/2026): aba `/chamada-agro/` com notícias para o produtor rural (alongamento e renegociação de dívida rural, crédito, seguro, normas do CMN, decisões da Justiça), eixo `agro` do crivo. Regras em `.claude/skills/noticias/SKILL.md`, seção "Agro". A análise de demanda jurídica fica em `curadoria.agro`, fora do site.
- Nada inventado: todo fato com fonte identificável (link + data); citação literal só de frase lida na fonte.
- Não edite HTML gerado: como no Elite, o site sai de `tools/build_home.py` (na raiz do repositório) a partir de `conteudo/`, `config/`, `pauta.json` e `consulta/index.html` (bloco RAW dos livros). O deploy publica a raiz sem os arquivos de trabalho (`tools/montar_publicacao.py`).
- Nunca use imagem gerada por IA em matéria. Nunca coloque segredo no repositório (ver `docs/DEPLOY.md`).
- Antes de commit: `python3 tools/noticias/checar_noticia.py`, `python3 tools/estudos/checar_estudo.py`, `python3 tools/discipulado/checar_licao.py`, `python3 -m unittest discover -s tests`, `python3 tools/checar_isolamento.py`.
- O workflow Deploy publica a cada push na main (aprovado em 29/10/2026); o que está em revisão fica só em /previa/.
- **Novela Bíblica: personagens aprovados antes do vídeo** (pedido do editor, 01/12/2026): antes de gerar qualquer vídeo,
  mande ao editor a foto de cada personagem, separada, e só gere vozes, render e cortes depois da aprovação. Os rostos do
  elenco v2 (`tools/video/novela-biblica/sinais/personagens.py`) foram aprovados. Os vídeos sempre abrem com uma cena,
  não com uma série de perguntas.
- **ElevenLabs só para voz** (decisão do editor, 01/12/2026): os créditos da ElevenLabs servem só para narração e falas
  (TTS e a conferência por transcrição). Nada de trilha (`/v1/music`) nem efeito sonoro (`/v1/sound-generation`) por lá.
  A trilha virá de um serviço que o editor vai assinar. Até lá, reaproveite as trilhas e os efeitos já gerados.
- Design: copiado do Elite Boardgamers com o preto trocado por azul (tools/estilo_elite.py). Mantenha classes e medidas.
- `exemplos/` é conteúdo FICTÍCIO só para prévia e testes: nunca copie dali para `conteudo/`.
- **Vídeos do agro: padrão MP 1.376, mais animação e menos documento** (pedido do editor, 10/11/2026): todo vídeo de agronegócio usa a skill `video-agro`. Roteiro "Você sabia" (`docs/video/PROMPT_VIDEO_AGRO.md`) e imagem conforme `docs/video/DIRECAO_VIDEO_AGRO.md`: pinturas animadas em código à maneira de mestres em domínio público (no mínimo 70% do tempo de tela), abertura bonita e próspera em cores vivas, documento oficial só como prova curta (2 a 3 inserções), segunda voz só se realmente necessária (padrão: sem), nenhuma imagem nem frase-fórmula repetida entre vídeos (registro em `docs/video/CENAS_USADAS.md`) (nada de "Parece erro. Mas não é." virar padrão), legenda amarela. Ferramentas em `tools/video/agro-arte/`.
- **Pauta dos vídeos do agro: pesquisa e originalidade** (pedido do editor, 12/11/2026): antes de qualquer roteiro, seguir `docs/video/PAUTA_AGRO.md`: no mínimo 5 pautas candidatas de 3 eixos ou mais, rodízio de eixos (dívida e crédito em no máximo 1 de cada 4 vídeos, nunca dois vídeos seguidos no mesmo eixo) e registro em `docs/video/PAUTAS_USADAS.md`.
