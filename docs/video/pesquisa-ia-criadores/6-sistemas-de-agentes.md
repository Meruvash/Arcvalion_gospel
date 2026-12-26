# 6. Sistemas de agentes: como criadores com público de verdade montaram a IA

Leitura feita em 26/12/2026. Inscritos do YouTube conferidos por mim na página pública do canal nesse dia.
As falas vieram de transcrições publicadas (ViewRank, Modern Creator, Creator Science, Podscripts), a maioria legenda automática. **Eu li; não assisti aos vídeos.** O minuto é o da transcrição.

## O que se repete em quase todos (a resposta curta)

1. **Quase ninguém tem dezenas de agentes.** Têm **uma conversa principal** que chama **2 a 8 "skills"** (receitas de uma tarefa só). "Subagente" serve para ler muita coisa em paralelo ou para criticar com olhos limpos. Exceção: Alex Finn, com vários agentes com nome.
2. **O material vem antes do agente.** Todos começam dando à IA: os melhores vídeos do próprio canal (com números), transcrições de quem já deu certo, um arquivo de voz/marca e o que o dono salvou.
3. **A receita nasce de um trabalho bem feito, não de um plano.** Fazem à mão com a IA, acertam, dizem "transforme isto em skill" e só depois automatizam.
4. **Toda correção volta para a receita.** Isso é o "aprendizado" do sistema.
5. **O dono decide ideia e aprovação final.** IA entrega opções; a pessoa escolhe, muda e aprova.
6. **O laço fecha com número:** uma vez por mês, ver quais vídeos estouraram e corrigir as receitas.

---

## 1. Matt Wolfe (o caso mais parecido com o nosso: Shorts)

**Quem é e prova.** Canal @mreflow, 1,05 milhão de inscritos (conferido). Diz ter 17 anos de edição.
**Fonte.** "How I Get Claude To Edit My Videos", nov/2026, https://www.youtube.com/watch?v=ep4psgAFOqc (transcrição inteira: https://moderncreator.app/2026-11-04-matt-wolfe-how-i-get-claude-to-edit-my-videos-no-code-needed). **Patrocinado pelo vidIQ**; ele diz que já usava antes.

**Arquitetura: 1 projeto, 2 skills, nenhum time de agentes.**
- Skill 1, **roteiro**. Skill 2, **edição**. As duas foram escritas pelo Claude depois de estudar os melhores Shorts do próprio canal.
- Ferramentas ligadas: vidIQ (números e transcrições), HyperFrames (animação), Blender (3D), ElevenLabs (música, efeitos, transcrição), FFmpeg (corte).

**Ordem.**
1. Ele acha o assunto e cola um link.
2. A IA vê os vídeos que foram bem no tema, dá nota à ideia, prevê uma faixa de visualizações, escreve roteiro, títulos e lista de imagens.
3. **Humano:** lê, corrige ou recusa. Grava com as próprias palavras.
4. A IA corta erros e pausas, põe imagens, legenda, música; revisa os quadros.
5. **Humano:** assiste e reclama. Manda gravar a correção na skill.
6. Uma vez por mês: rever os últimos Shorts, retenção e comentários, e atualizar as duas skills.

**Comando que criou o sistema (11:21 a 11:50, resumido):** olhe os Shorts de melhor desempenho do meu canal, "figure out what makes them perform well. Look at both the script and the visuals", e crie uma skill de roteiro e outra de edição.
**Detalhe técnico útil (12:28):** cortar usando transcrição **e** forma de onda, senão a IA corta a palavra no meio.
**O que a IA achou no canal dele:** 1ª frase fixa da série; máquina fazendo algo surpreendente; gente discutindo se é real; imagem trocando a cada 1,8 a 3,6 s. No laço mensal: o primeiro quadro deve ser a coisa em ação, nunca tela parada.

**O que ele não entrega à IA.** O achado do assunto, a fala final e o vídeo longo.
- "personally i don't totally love ai generated scripts i feel like you can still tell they're ai generated so i use the script as sort of like a guideline" (2:56 a 3:35)
- "that's where more and more of my value has come in [...] trying to be somebody that's constantly finding cool stuff" (30:37 a 30:52, trecho com corte)

**Resultado.** Ele mostra Shorts editados por IA com 1,8 milhão, 174 mil e 159 mil; o do Tesla e os mais novos foram, segundo ele, todos editados por IA.
**Minha conferência (página pública, 26/12):** do Tesla até hoje, 56 Shorts, mediana de cerca de **18 mil**; nos 136 anteriores, cerca de **16 mil**. Acima de 50 mil: 9 de 56 contra 11 de 136. Limites: não sei se todos depois de novembro seguem editados por IA; vídeos novos ainda somam views; assunto também muda. **Leitura honesta: a IA manteve o nível e deu ritmo diário. Não há prova de que, sozinha, aumentou a visualização. Os que estouram são carro voador e robô guarda-costas: o assunto.**

**Serve para nós.** Copiar inteiro: duas receitas, link/caso na entrada, nota da ideia antes do roteiro, conserto gravado na receita, revisão mensal.

---

## 2. Riley Brown

**Quem é e prova.** 334 mil inscritos no YouTube (conferido); diz ter 1,5 a 2 milhões somando redes (número dele). Primeiro vídeo dele sobre ChatGPT no TikTok: 20 milhões de views, segundo ele, porque foi dos primeiros a falar do tema.
**Fontes lidas inteiras.**
- Creator Science (início de 2026): https://creatorscience.com/podcast/riley-brown/ (cópia em `ia/rb.txt`; os nomes dos falantes saíram trocados na transcrição).
- 8 skills, mai/2026: https://www.youtube.com/watch?v=sL_KBnYB17I
- Entrevista a Peter Yang, ago/2026: https://www.youtube.com/watch?v=N34zz1-RSGw
- Pilha atual, out/2026: https://www.youtube.com/watch?v=YT0u2eQ-Aj4

**Mudou de ideia em 2026, e isso ensina.** No início do ano: "using AI heavily in content has provided no real benefit" (Creator Science, por volta de 41 min) e "the more you use AI for writing your scripts, the more you're going to sound like AI" (42:37). Em maio já tinha 8 skills. Ou seja: **não passou a deixar a IA inventar; passou a dar referência a ela.**

**Arquitetura: 1 conversa principal + 8 skills; subagente só para acelerar pesquisa.**
1. Pesquisador do YouTube: puxa transcrições. 2. Segundo cérebro: tudo o que ele salvou (Readwise). 3. Diagramas. 4. Paper (desenho e capas). 5. Remotion/HyperFrames (animação). 6. Gerador de imagem que ele e a IA usam na mesma tela. 7. E-mail e patrocínio. 8. Buffer: guarda ideias.
Em outubro: um **coordenador por projeto** (Claude para criar e editar; Codex para tarefas administrativas).

**Ordem de um vídeo longo.** Assunto pelo gosto dele > fala solta de 10 min ditada > IA organiza em cerca de 9 quadros (aproveita uns 80%) > ele grava > **a abertura é feita por último**: IA lê a transcrição, acha uma abertura de vídeo que foi bem, tira a estrutura e aplica > capa: cerca de 100 capas boas na mesa, troca o rosto, gera 7, ele escolhe (e ainda paga um designer que faz teste A/B).

**Comandos.** "Hook outline": condensar a abertura e o resto de um vídeo que foi bem e pôr as minhas ideias nessa estrutura. Segundo cérebro: 30 ideias a partir do que salvei **com o link de origem de cada uma**, todo dia às 8h.

**Frases.**
- "Do a useful thing [...] say, please turn this into a skill" (sL_KBnYB17I, 17:04, trecho; só depois de testar ele automatiza).
- "I wanna take it the final 10% because that's where all the value is." (mesmo vídeo, 40:36)
- "the moat is quality over a long period of time versus batching. Batching will make it soulless over time." (N34zz1-RSGw, 23:01)
- "I've never looked at a skill file once. It's test-based." (32:14)

**O que largou.** Modelos GPT para puxar transcrição (recusavam por direito autoral). Edição por IA: em agosto "isn't there yet"; em outubro já tinha dois vídeos "fully edited by AI", com idas e vindas. Problema aberto: memória que passe de uma ferramenta a outra.
**Resultado.** Crescimento é alegação dele; não há antes e depois que isole a IA. Uma animação feita com Claude teve 160 mil views no X, segundo ele. Vende produto de agentes (Chorus).
**Serve para nós.** Dar referência antes de pedir; abertura refeita no fim; fonte colada em cada ideia; teste da receita em conversa nova. **Não** copiar: tirar o rosto de capa alheia.

---

## 3. Sabrina Ramonov

**Quem é e prova.** 487 mil no YouTube (conferido). Diz ter mais de 4 milhões somando redes e 41,9 milhões de views em 30 dias com menos de 20 ideias (Facebook 21,8 mi; Instagram 8,3 mi; TikTok 7,7 mi; YouTube 2,9 mi). **Número dela, no site da empresa dela (Blotato), que vende o publicador.** https://www.blotato.com/blog/41-million-views-in-30-days
**Fontes.** https://www.youtube.com/watch?v=mh4Z9U-oaps (mai/2026) e https://www.youtube.com/watch?v=063ufyVdq4E (set/2026), lidas inteiras; https://www.blotato.com/blog/claude-skills-social-media

**Arquitetura: 1 coordenadora + 4 no começo; hoje 7 ou 8 skills em fila.**
`content-coach` (coordena e puxa o ângulo) > `brand-brief` (entrevista única: voz, público, oferta) > `post-writer` > `post-grader` (nota e 3 consertos) > `post-scheduler` (portão de qualidade e agenda). Depois: `viral-hooks` (100 modelos de abertura) e `repurpose` (1 conteúdo vira vários).

**Exemplo real do nota-e-conserto:** rascunho 6,3/10; ela aceita os 3 consertos; sobe para 8,7/10 (8:07 a 8:51). **A nota é da própria IA; não prova audiência.**
**Comandos.** "ask me clarifying questions until you are 95% confident you can complete the task successfully" (063ufyVdq4E, 14:42). Crítico: "what are my blind spots? [...] What would a really smart, rational person object to in my post?" (12:49 a 13:01).
**Humano decide.** Ideia original, gravação, escolha entre 3 versões e aprovação: "I check every single piece of content before it goes out" (mh4Z9U-oaps, 17:42).
**O que rejeita.** Pacote com 100 skills: "you don't know how to use all those skills" (3:09). Cortou skill que se sobrepunha.
**Serve para nós.** O avaliador separado de quem escreve, com lista de regras por formato, e o portão antes de agendar. Poucas ideias, bem distribuídas.

---

## 4. Kallaway (skills; o podcast já estava lido por outro agente)

**Prova.** 507 mil inscritos em @kallawaymarketing (conferido); diz ter 1 milhão somando redes.
**Fonte lida inteira.** https://www.youtube.com/watch?v=Cnk9NQ8JpCs (jul/2026). **Patrocinado pela Anthropic**; várias skills dependem do Sandcastles, ferramenta paga que ele promove.

**Arquitetura: pastas + 5 skills, todas de estratégia, nenhuma de roteiro pronto.**
- Base: 4 arquivos, `como eu falo`, `como você trabalha`, `quem eu sou` e `claude.md`, feitos por uma entrevista de 10 a 15 min. Cada frente com pastas: arquivo, materiais, referências, skills, vídeos.
1. **Análise do canal**: temas, aberturas, formatos e padrões que não são óbvios.
2. **Alvo de público**: 5 anéis, do nicho ao geral. A cada 7 vídeos: 3 no nicho, 2 no meio, 2 mais largos; nenhum no mais geral.
3. **Radar diário (7h)**: vídeos de concorrentes acima de 25 mil views e acima da média do canal.
4. **Virada do criador**: acha o vídeo exato em que alguém começou a crescer.
5. **Máquina de aberturas**: tira as aberturas reais, agrupa, vira régua de 15 a 20 regras, escreve e dá nota; também corrige a abertura que a pessoa escreveu.

**Frase.** "I like to analyze my entire channel, it has both the winners and losers to differentiate the insights from the winners" (8:58). Combina com a ordem do editor: comparar a pessoa com ela mesma.
**Resultado.** Diz que rodou a análise, fez o que ela mandou e "my growth has really picked up" (10:55). Sem número.
**Serve para nós.** As funções 1, 4 e 5 e a regra 3-2-2. Dá para fazer com dado público, sem o serviço pago, com menos detalhe.

---

## 5. Dan Koe

**Prova.** 1,47 milhão no YouTube (conferido).
**Fonte lida inteira.** Podcast de Greg Isenberg, fim de 2025: https://www.youtube.com/watch?v=HhspudqFSvU (texto: https://viewrankai.com/tools/youtube-transcript/HhspudqFSvU). Pode ter mudado desde então.

**Arquitetura: zero agentes. 3 comandos fixos + 1 comando que cria comandos.**
1. **Títulos**: alimentado com os cerca de 15 melhores títulos dele; dá 20 a 30; ele risca e refaz. Se o vídeo não anda em 2 semanas, troca o título.
2. **Peças de ideia**: do texto da semana tira paradoxos, frases, transformação, problema central, exemplos.
3. **60 ideias** baseadas no que já foi bem.

**Como ele fabrica um comando (o melhor método que achei para tirar padrão).**
1. Colar uma peça de sucesso: "break down the structure of this post so that I can recreate it from scratch. break down why it works, the psychological patterns involved, what context is needed from me" (33:22).
2. Repetir com **3 peças**. 3. Juntar num guia único. 4. Perguntar o que a IA precisa saber de mim. 5. Virar comando em duas fases: **primeiro me entrevista, depois escreve**, 3 versões de cada tipo.

**Humano.** "I don't have the LLM write for me, like the actual newsletter." (10:00). Duas horas por dia escrevendo. Ideia testada no X antes de virar vídeo.
**Proporção.** 1 de 3 posts repete o que já funcionou; 2 de 3 experimentam até achar outro.
**Resultado.** Não separa o efeito da IA.
**Serve para nós.** Os 5 passos acima para Zelva, IFNation e Jenny; e testar a ideia barata antes de animar.

---

## 6. Nate Herk

**Prova.** 1,19 milhão no YouTube (conferido). Vende comunidade de automação.
**Fontes lidas inteiras.** Sistema (mai/2026) https://www.youtube.com/watch?v=0WDkwMxj13s ; subagentes (jun) https://www.youtube.com/watch?v=e18sdZLwP7o ; "I deleted all my Claude skills" (ago) https://www.youtube.com/watch?v=XNQBCRcwXV4

**Arquitetura: 1 sistema em pastas, com um "YouTube OS" separado dentro.** Quatro camadas, nessa ordem: **contexto > conexões > capacidades (skills) > cadência (agendado)**. Roteiro em tópicos e diagramas do vídeo saem dali.

**Quando usar subagente (a regra mais clara que encontrei):**
- Usa: muita leitura que ninguém vai reler; tarefas independentes em paralelo; **avaliador sem contexto**. Exemplo: 5 leitores com perfis diferentes criticando o livro dele (iniciante de 58 anos, engenheiro, dona de negócio, editor, executivo).
- Não usa: edição rápida; passos que dependem um do outro; quando precisa da conversa toda.
- "if you're forcing too many sub agents, you're gonna get worse results" (e18sdZLwP7o, 25:12).

**O que deu errado.** Agente da equipe mandou 3 e-mails errados para mais de 150 mil caixas porque tinha permissão (0WDkwMxj13s, 16:03). Lição: proibir no texto não basta; tirar a chave. Um teste criou 210 subagentes e queimou o limite de uso.
**O que aprendeu a largar.** Receita detalhada demais. Sem skills, o conteúdo do guia saiu melhor e a forma pior: "I like the content of this version better, which had no skills" (XNQBCRcwXV4, 5:24). Não apagou tudo: guarda marca, cor e onde estão as coisas; solta o "como".
**Humano.** "you can outsource your thinking, but you cannot outsource your understanding" (0WDkwMxj13s, 25:11, citação que ele repete). Uma skill pode levar umas 50 tentativas.
**Resultado.** Não mede efeito nas visualizações.
**Serve para nós.** Regra de quando abrir agente; leitor "produtor rural" sem contexto; **enxugar o nosso CLAUDE.md e as skills**, que estão enormes.

---

## 7. Alex Finn (o único com time de agentes com nome) — LEITURA PARCIAL

**Prova.** 259 mil no YouTube (conferido).
**Fonte.** Podcast Moonshots 237, 2026: https://podscripts.co/podcasts/moonshots-with-peter-diamandis/openclaw-explained-baby-agi-security-threats-and-how-a-mac-mini-became-everyones-supercomputer-237 . Li só os trechos de 34:47 a 40:14 e 46:25 a 49:02, não o episódio todo.

**Arquitetura da parte de conteúdo: 3 a 4 agentes em fila, num canal do Discord.**
1. **Scout**, a cada 2 h: posts mais quentes do nicho. 2. Outro: descobre **a história por trás** do post. 3. **Quill**: escolhe o que dá vídeo e escreve roteiro. 4. **Humano: visto ou X.** 5. Só com o visto saem ideias de capa.
Ele fala só com o chefe, Henry.
**Frase.** "I can literally give a checkmark to say, oh, I like this one or an X to say I don't like this one." (47:39)
**O que falhou.** Um agente fraco trabalhou 8 h sozinho e o jogo saiu "completely broken"; com outro vigiando, funcionou (38:09).
**Resultado.** Nenhum número de audiência ligado ao sistema.
**Serve para nós.** Aprovação com um toque **antes** de gastar com imagem, e o passo "qual é a história por trás?".

---

## O que eu copiaria para o canal (proposta minha, não fala deles)

**Uma conversa principal, 5 receitas e 2 leitores sem contexto. Não 22 agentes ao mesmo tempo.** As 22 funções podem existir como itens dessas receitas.

| Ordem | Peça | Recebe | Entrega | De quem veio |
|---|---|---|---|---|
| 0 | Base (arquivos) | voz do editor, produtor rural, limites da OAB, melhores e piores vídeos do canal com números | 3 ou 4 arquivos curtos | Kallaway, Sabrina, Nate |
| 1 | Desmontador | 3 vídeos de sucesso por criador, transcrição inteira e quadros; e o vídeo fraco **do mesmo criador** | guia único + régua | Dan Koe, Kallaway |
| 2 | Radar | dúvidas do produtor, casos, vídeos acima da média | ideias com link, história por trás e nota | Riley, Finn, Wolfe |
| **OK 1** | **Editor: visto ou X na ideia, com a 1ª frase e o quadro zero** | | | Finn |
| 3 | Roteirista | ideia aprovada + guia + entrevista curta com o editor | 3 aberturas e 1 roteiro | Koe, Sabrina |
| 4 | 2 leitores separados | só o roteiro | produtor rural: onde parou de entender; crítico: nota e 3 consertos | Nate, Sabrina |
| **OK 2** | **Editor: roteiro, nas palavras dele** | | | Wolfe |
| 5 | Animação e edição | roteiro + lista de imagens + estilo | vídeo; conserto volta para a receita | Wolfe |
| **OK 3** | **Editor: vídeo e capa, antes de agendar** | | | Sabrina |
| Mensal | Laço | retenção, comentários, estouros do canal | mudanças nas receitas 1, 3 e 5 | Wolfe |

## Limites desta pesquisa
- **Nenhum deles prova, com antes e depois limpo, que a IA aumentou as visualizações.** O ganho mostrado é ritmo, custo e pesquisa. Isso não garante 10 mil views.
- Quase todos ensinam IA para quem quer IA e vendem algo. Nenhum faz animação narrada para produtor rural; o mais próximo é Wolfe, pelo formato Shorts.
- Não achei fonte primária completa sobre o sistema de conteúdo de Greg Isenberg (ele entrevista os outros). Não pesquisei Justin Welsh e Allie K. Miller: não deu tempo, então não há conclusão sobre eles. De Dickie Bush e Nicolas Cole só achei resumo e resenha de curso pago: fora.
- Um artigo japonês (note.com/zero_one_sns) fala em 6 agentes e 5 milhões de ienes por mês no YouTube; sem canal verificável, não li nem usei.
- Posts do X não abriram sem login.
