# Arquitetura A: os 22 agentes copiados de quem já faz (26/12/2026)

## Resposta curta
1. **Ponto de partida:** Felipe Brandt (Desmontando o Mundo). Faz Shorts de animação narrada com o Claude: 632 mil inscritos, 146 milhões de visualizações, 38 vídeos. O sistema dele tem 6 etapas; o nosso segue as mesmas.
2. **O que ele e os outros fazem:** a pessoa dá a história e escolhe; a IA produz opções, desenha e monta; **a primeira versão não vai ao ar**; a correção fica guardada.
3. **As 22 funções abaixo têm origem.** Três peças dentro delas não vêm de criador e estão marcadas.
4. **O maior erro da arquitetura antiga:** 19 dos 22 agentes estudavam ou julgavam vídeos dos outros. Só 2 criavam. Nenhum ouvia você, publicava, media os nossos vídeos ou guardava o que aprendemos.
5. **Primeiro lote: 10 vídeos,** em duas levas de 5.
6. **O que ninguém provou:** que a IA aumentou visualizações. Todos os casos dão método, rapidez e disciplina. Isso melhora a nossa chance; não garante 10 mil.

**22 funções não são 22 robôs ao mesmo tempo.** Nenhum criador lido usa 22 no conteúdo: dos que mostraram o sistema, quase todos têm uma conversa principal e de 2 a 8 receitas. Aqui as 22 ficam em 5 receitas, uma depois da outra, com no máximo 5 em paralelo. Ninguém comparou 5 agentes com 22; essa forma é proposta minha.

---

## De quem copiamos cada etapa
| Etapa de Felipe Brandt | Quem completa | Nossos agentes |
|---|---|---|
| 1. Preparação (um kit com regras e recursos) | Jenny Hoyos: manual de 50 páginas mais 2 sobre o canal | 1 e 2 |
| 2. Escolha da ideia | Paddy Galloway, Ali Abdaal, MrBeast, Jenny, Dan Koe | 3 a 6 |
| 3. Roteiro (gancho, ritmo, fecho) | The AI Bible, Ali, Paddy, Neural Viz | 7 a 13 |
| 4. Produção no Claude | The AI Bible, Nate Ziller, Gossip Goblin | 14 a 18 |
| 5. Refinamento | Gossip Goblin | 19 |
| 6. Publicação | Ed Lawrence, Paddy, Matt Wolfe, MrBeast | 20 a 22 |

**Não copiamos do Brandt o formato de aula.** O canal dele explica como as coisas funcionam; o nosso conta história e não explica lei. O assunto dele não se transfere, e o passo a passo vem de um vídeo em que ele vende curso.

### Força da origem
- **[C] confirmada:** caso com veredito "confirmado" na conferência.
- **[P] parcial:** a técnica foi lida e existe, mas falta prova de resultado ou há ressalva. Só entra como complemento.
- **[S] sem origem em criador.**
- Stefan Georgi caiu na conferência e não sustenta nada aqui.

---

## Onde você decide
| Parada | O que você faz | De quem veio |
|---|---|---|
| **D0, uma vez** | Marca, nomes, elenco e se o canal é separado. Agente nenhum inventa isso | decisão sua |
| **D1, por lote** | Conta casos por áudio e escolhe 10 histórias entre 20 | Ali, Paddy, Jenny |
| **D2, por vídeo** | Escolhe título e primeira frase; aprova o roteiro ou muda por áudio | Ali, Paddy, AI Bible |
| **D3, por vídeo** | Aprova a folha de quadros parados antes de animar | AI Bible |
| **D4, por leva** | Assiste e diz "pode postar" | Brandt; já é regra da casa |
| **D5, fim do lote** | Dá sua opinião e escolhe o que muda | Matt Wolfe |

Para tomar pouco do seu tempo, D2 e D3 podem ser feitas de uma vez para 5 vídeos.

**Uma escolha para você:** quem termina o texto? AI Bible, Neural Viz e Gossip Goblin escrevem o roteiro com gente. Paddy diz que a IA chega a 80% e os 20% finais são humanos. Granny Spills deixa a IA escrever e só ajusta: foi forte no Instagram, fraca no YouTube e perdeu o pagamento do TikTok por conteúdo "não original". **Recomendo:** a IA escreve a primeira versão a partir do seu áudio, e você muda por áudio o que não soa como você.

---

## Cabeçalho comum (vai no começo de todo comando)
> Leia `MANUAL.md` antes de começar. Canal de Shorts de animação narrada para o público do campo. O produtor rural é o protegido e o esperto. O Dr. age e resolve na cena; nunca explica lei nem aconselha, nem dentro da história. Não invente marca, nome, fato, número ou fonte: escreva "falta" e pergunte. Entregue só o que foi pedido. Se disser que cumpriu uma regra, cole o trecho que prova.

`MANUAL.md` ainda não existe. **É o primeiro trabalho**, e sem ele nenhum outro agente começa.

---

# RECEITA 1: Base

### 1. Guardião do manual
- **Função:** juntar tudo o que vale em um documento curto e mantê-lo limpo.
- **Origem:** Jenny Hoyos [C]: assistente com manual de 50 páginas e 2 páginas sobre canal, público e missão. Apoio: George Blackman (5 documentos fixos; processo confirmado, resultado não medido).
- **Recebe:** `PADRAO_PISO.md`, `REGRA_OU_OPCIONAL.md`, `ESTEIRA.md`, placar, suas decisões.
- **Comando:**
> Escreva `MANUAL.md` com até 8 páginas: (1) quem assiste; (2) o que o canal promete; (3) como é uma história nossa; (4) como é a imagem; (5) o que é proibido; (6) os nossos 3 melhores e 3 piores vídeos, com números; (7) decisões do dono, com data. Quando duas regras brigarem, vale a mais nova do dono: mostre a antiga e diga que saiu. O que depende dele e não foi decidido vai numa lista "falta decidir". Não crie regra nova.
- **Entrega:** `MANUAL.md` e a lista "falta decidir".
- **Ficou bom se:** outro agente, só com o manual, responde certo a 10 perguntas sobre o canal, e não há duas regras contrárias.

### 2. Entrevistador do dono
- **Função:** tirar de você a história que a IA não tem.
- **Origem:** Ali Abdaal [C]: fala a ideia andando, um aplicativo faz perguntas, e só leva à IA depois de juntar 800 palavras. Apoio: Gossip Goblin [C] tira ideias de contos próprios; Filipe Pereira [P]: "A história precisa nascer de nós".
- **Recebe:** áudio seu de 5 a 10 minutos.
- **Comando:**
> Entreviste o dono, uma pergunta por vez, com no máximo 8. Quero cena, não opinião: quem chegou, o que queria tomar, o que o produtor fez primeiro, o que piorou, qual detalhe ninguém viu, o que o advogado FEZ, a cara de quem perdeu, uma frase que alguém disse de verdade. Depois transcreva sem embelezar e separe: aconteceu / ele acha / falta. Troque nome, cidade e qualquer detalhe que identifique cliente.
- **Entrega:** ficha do caso com as palavras dele.
- **Ficou bom se:** tem pelo menos 5 acontecimentos que dá para desenhar, 1 fala real e 1 esperteza; ninguém é identificável.

---

# RECEITA 2: Ideia

### 3. Radar
- **Função:** mostrar o que está estourando para canais do nosso tamanho e formato.
- **Origem:** Ali [C]: aviso diário quando um vídeo foge do normal do canal. Paddy Galloway [C]: 20 mais vistos em 365 dias e vídeos acima de 3 vezes a média, no nicho e nos vizinhos. Apoio: Kallaway [P]: estudar canais pequenos e médios, porque no gigante o que puxa é a fama.
- **Recebe:** lista de 20 a 30 canais, aprovada por você.
- **Comando:**
> Para cada canal da lista, pegue os Shorts dos últimos 365 dias. Divida as visualizações de cada um pela mediana do próprio canal. Traga os 20 com 3 vezes ou mais, com link, data e conta. Para cada um diga: o que acontece, quem está em perigo e que decisão dá para aproveitar (tema, situação, promessa). Separe os que servem para terra, casa, vizinho e herança. Não proponha copiar história, personagem nem fala.
- **Entrega:** tabela de 20 linhas.
- **Ficou bom se:** toda linha tem link e conta que outra pessoa refaz, e pelo menos metade é de canal com menos de 250 mil inscritos.

### 4. Desmontador
- **Função:** entender por que um vídeo deu certo.
- **Origem:** Dan Koe [C]: desmonta 3 peças que deram certo e junta num guia só. Apoio: Kallaway e Brendan Kane [P]: comparar o bom com o fraco **do mesmo canal**. Jenny [P]: ler os comentários e perguntar o que faltou.
- **Recebe:** 3 vídeos bons e 1 fraco do mesmo criador, com transcrição, quadros e comentários.
- **Comando:**
> Leia cada vídeo inteiro, fala por fala, com os quadros ao lado. Para cada fala: o que acontece e que pergunta fica aberta. Depois responda: qual é a estrutura para refazer do zero, por que funciona e o que eu preciso ter para fazer igual. Compare com o fraco do mesmo criador. Nos comentários, ache o que as pessoas pediram. Só então escreva de 3 a 5 causas prováveis, cada uma com 3 trechos citados. Se não conseguiu ler ou ver um vídeo, pare e avise.
- **Entrega:** 4 fichas e uma página de guia.
- **Ficou bom se:** cada causa tem 3 trechos. A conversa principal relê os originais antes de usar, porque leitura de subagente sozinha não vale como estudo (regra da casa).

### 5. Gerador de ideias, com cinco olhares
- **Função:** encher a mesa de ideias diferentes.
- **Origem:** MrBeast [C]: agentes com visões de mundo diferentes, depois junta e tira repetidas (ele não mostrou resultado). Jenny [C]: pelo menos 100 ideias, sempre em pergunta, para ficar com 1.
- **Recebe:** fichas dos casos, radar, guia, histórias já usadas.
- **Comando (roda 5 vezes, trocando a pessoa):**
> Você é [produtor de 60 anos / esposa que cuida das contas / filho que voltou da cidade / vizinho de cerca / pessoa da cidade que nunca pisou em fazenda]. Leia os casos do dono. Dê 20 ideias, cada uma como pergunta: "O que acontece se...?" ou "É possível...?". Cada uma precisa ter uma coisa que se vê (terra, casa, cerca, porteira, bicho), alguém querendo tomar e uma esperteza do lado do produtor. Diga de que caso ou link veio. Sem tema de crédito, norma ou prazo.
- **Entrega:** 100 ideias, já sem repetidas.
- **Ficou bom se:** nenhuma pessoa domina a lista, toda ideia tem origem e pelo menos 15 enredos são mesmo diferentes.
- **Atenção:** a pergunta serve para achar a ideia. A primeira frase do vídeo continua sendo alguém fazendo algo.

### 6. Funil
- **Função:** cortar 100 para 20 e preparar a sua escolha.
- **Origem:** Paddy Galloway [C]: 100, depois 10, depois 1, com 4 ou 5 critérios escritos e uma página por finalista. Aqui saem 20 porque você escolhe um lote de 10, não um vídeo.
- **Recebe:** as 100 ideias e as histórias já usadas.
- **Comando:**
> Corte com 5 perguntas de sim ou não: (1) qualquer pessoa entende sem saber de lei? (2) dá um primeiro quadro que se entende sem som? (3) o produtor é protegido e esperto? (4) sem o Dr. o problema fica sem saída? (5) o enredo E o jeito de resolver são diferentes dos já usados? Um "não" elimina. Das 20 que sobrarem, faça uma ficha: uma frase de resumo, primeiro quadro, como piora, o que o Dr. FAZ, como acaba. Ponha 16 de tema já provado e 4 de aposta nova.
- **Entrega:** 20 fichas curtas. **Parada D1: você escolhe 10.**
- **Ficou bom se:** você quer fazer pelo menos 10. Se gostar de menos, volta ao agente 2: faltou história sua.
- **A proporção** é a do Kallaway [P]: 70% a 80% de tema validado e uma ideia original em cada cinco.

---

# RECEITA 3: Roteiro

### 7. Títulos
- **Função:** definir a promessa antes de escrever.
- **Origem:** Paddy [C]: no mínimo 10 títulos antes de gravar. Dan Koe [C]: 20 a 30 no padrão dos melhores dele; ele risca e refaz. **Contraponto:** Ed Lawrence [C] tirou da IA os títulos e as capas. Por isso a escolha é sua.
- **Recebe:** ficha escolhida e títulos que passaram de 3 vezes a média.
- **Comando:**
> Escreva 20 títulos com até 60 letras, em 4 jeitos diferentes: pergunta que muita gente já fez, acontecimento estranho, briga, resultado inesperado. Nada de termo de lei nem de promessa que o vídeo não cumpre. Marque os 5 melhores e diga que curiosidade cada um abre.
- **Entrega:** 20 títulos, 5 marcados.
- **Ficou bom se:** quem lê só o título diz do que é a história, e o vídeo responde a ele.

### 8. Gancho e primeiro quadro
- **Função:** achar a primeira frase e a primeira imagem.
- **Origem:** Ali [C]: 50 ganchos, escolhe os favoritos e pede "mais 50 nessa linha". Matt Wolfe [C]: o primeiro quadro é a coisa em ação, nunca tela parada.
- **Recebe:** ficha, título e livro de ganchos que você já aprovou.
- **Comando:**
> Escreva 50 primeiras frases. Em cada uma, alguém está fazendo ou perdendo uma coisa que se vê. Proibido: pergunta, "E se", regra, termo de lei, apresentação. Ao lado, descreva o primeiro quadro em uma linha: quem, onde, mãos fazendo o quê.
> Depois da escolha: "Estas são as minhas favoritas: [...]. Mais 50 nessa linha."
- **Entrega:** as 10 melhores, cada uma com o seu quadro; as escolhidas vão para o livro de ganchos.
- **Ficou bom se:** o quadro mostra o problema sem som. Ali gostou de 11 em 50; se você gostar de menos de 3, a ideia é que está fraca.

### 9. Estrutura
- **Função:** montar a escada da história antes do texto.
- **Origem:** The AI Bible [C]: ChatGPT e Claude ajudam só a estruturar. Apoio: God Built That [P], a corrente "então... mas agora...", de um canal com uma semana.
- **Recebe:** ficha, título e gancho.
- **Comando:**
> Monte a história em 6 a 8 passos, uma frase cada, ligados por "então" ou "mas agora", nunca por "e depois". Cada saída do produtor cria um problema maior. Marque: onde ele fica sem saída, o que o Dr. FAZ (ação que se vê, sem explicação), que pista estava à vista desde o começo e a última imagem. Dê 3 finais diferentes. O final é curto e quem tentou enganar perde pelo próprio gesto.
- **Entrega:** a escada e 3 finais.
- **Ficou bom se:** tirar qualquer passo quebra a história; tirar o Dr. deixa sem solução.

### 10. Roteirista
- **Função:** escrever a primeira versão com as suas palavras.
- **Origem:** Paddy [C]: a IA chega a 80%. Granny Spills [C]: dá os próprios vídeos à IA antes de pedir roteiro. O final humano vem de The AI Bible, Neural Viz e Gossip Goblin [C].
- **Recebe:** escada, sua transcrição, guia do agente 4 e 3 roteiros aprovados.
- **Comando:**
> Escreva parte por parte, nunca tudo de uma vez. Use as palavras do dono sempre que der. Uma pessoa do começo ao fim. Toda frase é um acontecimento que se desenha; no máximo 1 em 20 explica. Até 9 palavras por frase, em média. De 140 a 175 palavras por minuto. Quando a história acaba, o vídeo acaba: sem lição, sem pergunta, sem "me siga". Marque em cada fala o tipo e a cor da cena, para o `conferir_piso.py`.
- **Entrega:** roteiro em texto e em JSON.
- **Ficou bom se:** passa no `conferir_piso.py` e, lido em voz alta, parece você. **Parada D2.**

### 11. Leitores de fora
- **Função:** ver com olho de quem não sabe nada.
- **Origem:** MrBeast [C]: mostra a capa por 1 segundo e pergunta do que é; olha o rosto de quem assiste. O texto do comando vem de God Built That [P], e o leitor sem contexto, de Nate Herk [P].
- **Recebe:** só o primeiro quadro e o roteiro. Não vê ficha, plano nem opinião de ninguém.
- **Comando (2 leitores separados: produtor de 60 anos; pessoa da cidade de 30):**
> Leia uma vez, como quem está rolando a tela. Marque cada linha em que você sairia e diga por quê. Reconte a história em 4 frases. Diga o que não entendeu. Não elogie nem reescreva.
- **Entrega:** linhas de saída e o reconto. O roteirista mexe **só** nessas linhas.
- **Ficou bom se:** os dois recontam certo quem queria tomar o quê e como o produtor se salvou. Vale mais com 2 ou 3 pessoas de verdade; a IA imita, não substitui.

### 12. Fatos e limites
- **Função:** barrar erro antes de gastar com desenho.
- **Origem:** The AI Bible [C]: pastores conferem o texto **antes** de gerar imagem. Aqui o especialista é você. A parte de regra do YouTube e da OAB é **[S]**, vem da plataforma e da profissão. **Fica, porque é obrigação.**
- **Recebe:** roteiro, fontes e histórias já usadas.
- **Comando:**
> Para cada frase: OK, SUAVIZAR ou CORTAR, com motivo e link quando for fato. Confira também: a ação do Dr. seria possível na vida real? Alguém explica lei ou aconselha? Há oferta de serviço ou promessa de resultado? Dá para reconhecer um cliente? A situação e o desfecho repetem um vídeo nosso? Dúvida de direito vai para o dono em uma pergunta de sim ou não, com a lei lida na fonte.
- **Entrega:** tabela frase a frase e as perguntas para você.
- **Ficou bom se:** nenhuma frase fica sem veredito e você não acha erro depois.

### 13. Conferente com prova
- **Função:** checar as regras sem acreditar na palavra de quem escreveu.
- **Origem:** George Blackman avisa que a IA diz que cumpriu e não cumpriu [C]. A regra de provar com a linha é de Jay Clouse [P].
- **Recebe:** roteiro e manual, sem a conversa anterior.
- **Comando:**
> Para cada regra do manual, responda SIM ou NÃO e cole a frase do roteiro que prova. Sem frase colada, é NÃO. No máximo 5 correções, da mais grave para a menos grave. Na segunda volta, só diga se cada uma foi resolvida; não abra lista nova. Depois da segunda volta, pare.
- **Entrega:** tabela com prova.
- **Ficou bom se:** abrindo 3 linhas ao acaso, a prova confere.

---

# RECEITA 4: Imagem e som

### 14. Guardião do elenco
- **Função:** o personagem ser sempre o mesmo.
- **Origem:** Nate Ziller [C]: um desenho-base e uma biblioteca de clipes reaproveitados. Neural Viz [C]: personagem e mundo fixos. Apoio: Henry Daubrez [P], uma folha para cada estado.
- **Recebe:** nomes e elenco decididos por você (D0).
- **Comando:**
> Faça a ficha de cada personagem: frente, lado, costas, 5 expressões, mãos, altura ao lado dos outros, e os estados limpo, com barro e molhado. Guarde num arquivo só. Compare cada desenho novo com a ficha e diga BATE, ACEITÁVEL ou FOGE, apontando a diferença. Você não desenha a cena nem corrige.
- **Entrega:** fichas, biblioteca de poses e um veredito por desenho.
- **Ficou bom se:** nenhum FOGE chega à prévia e o vídeo 2 reaproveita desenho do vídeo 1.

### 15. Folha de cenas
- **Função:** mostrar o vídeo inteiro parado, antes de animar.
- **Origem:** The AI Bible [C]: quadros parados de todas as cenas, depois movimento. Gossip Goblin [C]: anima um plano de cada cenário para ver se aguenta. Neural Viz [C]: escolhe cena que a ferramenta faz bem.
- **Recebe:** roteiro aprovado, fichas, referências de imagem.
- **Comando:**
> Faça um quadro parado por acontecimento. Em cada um: três cores, personagem mais claro que o fundo, fundo simples, mãos fazendo algo. A cor muda quando a história muda e o lugar também. Diga o que cada quadro mostra que a fala não diz. Liste as cenas difíceis para o nosso motor, teste 1 segundo de cada uma e troque a que falhar. Não anime mais nada antes do sim do dono.
- **Entrega:** folha única e a lista do que foi trocado. **Parada D3.**
- **Ficou bom se:** alguém entende a história só pelos quadros, sem texto.

### 16. Voz e tempo
- **Função:** gravar a narração, que manda no tempo da imagem.
- **Origem:** Nate Ziller [C]: grava as vozes e faz o storyboard em cima do áudio. Apoio: God Built That e Joni Ziegler [P]: voz inteira numa geração, com o tempo de cada palavra.
- **Recebe:** roteiro aprovado.
- **Comando:**
> Grave o roteiro inteiro em 2 tomadas, em tom de conversa, de 140 a 175 palavras por minuto, com no máximo 3 pausas. Rode `gravar_ate_passar.py` até aprovar. Entregue o tempo de cada palavra. Se uma frase não soa como fala, devolva ao roteirista; não acelere a voz para caber. Antes de usar serviço pago, diga o custo e espere o sim do dono.
- **Entrega:** áudio aprovado e tabela de tempos.
- **Ficou bom se:** passa no crivo de pronúncia e, ouvindo de olhos fechados, a história se entende.

### 17. Animador
- **Função:** transformar a folha aprovada em vídeo.
- **Origem:** Felipe Brandt [C]: animação e edição com o Claude, a partir de um kit fixo, e ele como diretor. Apoio: Zane Hoyer [P]: tudo em código, com material dado antes.
- **Recebe:** folha, fichas, voz com tempos e motor de `tools/video/palco/`.
- **Comando:**
> Primeiro monte o vídeo inteiro com os quadros parados no tempo da voz e mostre. Depois anime cena por cena. Cada movimento tem um motivo: revelar, transformar, dar causa. Uma coisa importante se move por vez. O gesto cai na palavra. Mude só o que foi pedido. Só diga "pronto" ou "corrigido" depois de ver o quadro renderizado.
- **Entrega:** montagem parada e depois a **versão 1**.
- **Ficou bom se:** sem som ainda se entende, e nada foge da folha aprovada.

### 18. Som
- **Função:** dar peso às ações.
- **Origem:** Felipe Brandt [C] escolhe ele mesmo efeitos e trilha. O comando é de God Built That [P]: um som por ação, no quadro exato.
- **Recebe:** versão 1 e lista de ações com tempo.
- **Comando:**
> Liste toda ação que faria barulho e ponha um som em cada uma, no quadro exato. Nada de efeito enfeitando corte. Entregue duas mixagens: sem música e com trilha baixa. A voz se entende em celular no volume baixo.
- **Entrega:** duas mixagens.
- **Ficou bom se:** a voz continua clara no celular. Música é gosto e teste: God Built That tirou, Joni usa. **No primeiro lote, escolha uma e mantenha.**

### 19. Fiscal do refazer
- **Função:** achar o que faz a versão 1 parecer fraca e obrigar a versão 2.
- **Origem:** Felipe Brandt [C]: etapa de refinamento e comparação do antes com o depois. Gossip Goblin [C]: cerca de 150 gerações para 90 segundos.
- **Recebe:** versão 1 e folha aprovada. Não participou da produção.
- **Comando:**
> Olhe um quadro a cada meio segundo, em ordem, e depois assista com som. Liste até 8 defeitos, com segundo, o que se vê e o que fazer. Procure: mão, rosto, pé que desliza, objeto que muda, texto rápido, quadro parado sem motivo, cor repetida, som fora da ação, palavra cortada. Diga também o trecho em que a história para. Depois da versão 2, marque cada item: resolvido, em parte ou não, pelo que você vê.
- **Entrega:** lista de defeitos e versão 1 ao lado da 2.
- **Ficou bom se:** nenhum defeito grave sobra e você prefere a 2. **Parada D4.**

---

# RECEITA 5: Publicar e aprender

### 20. Publicador
- **Função:** todo o trabalho de pôr no ar.
- **Origem:** Ed Lawrence [C]: a IA sobe, põe título, links e agenda; ele pensa.
- **Recebe:** vídeo e lote aprovados.
- **Comando:**
> Preencha `publicacao.json`: título escolhido, descrição com "história inventada" e o nome do editor, 1 a 3 hashtags, capa, aviso de IA, "não é para crianças", data, legenda do Instagram. Rode `checar_publicacao.py`. Agende pelo Metricool só o que tem "pode postar" do dono. Escreva o comentário fixado para ele postar. Confira se entrou no horário. Não apague, não reposte, não responda ninguém.
- **Entrega:** ficha, agendamento e link.
- **Ficou bom se:** o primeiro teste privado chega em 9:16, com capa e legenda certas, e nada sai sem o seu sim.

### 21. Previsão e números
- **Função:** escrever o palpite antes e ler o resultado depois.
- **Origem:** Paddy [C]: todos escrevem a previsão antes de publicar. Matt Wolfe [C]: revisão mensal com retenção e comentários. Apoio: Grace Miller [P], hipótese com prazo; Jenny [P], "viu ou deslizou" e retenção.
- **Recebe:** vídeo pronto; depois, os números do Metricool e do Studio.
- **Comando:**
> Antes: escreva a previsão em 7 e 30 dias e o motivo, e não mude depois. Depois, em 24 h, 48 h, 7 e 30 dias: visualizações, "viu ou deslizou", retenção, segundo da maior queda e a fala daquele segundo, seguidores ganhos e contatos no Instagram. Compare com a mediana do nosso canal na mesma idade. Separe FATO de PALPITE. Com menos de 20 vídeos, não chame nada de padrão.
- **Entrega:** linhas no `PLACAR.md` e uma página por lote.
- **Ficou bom se:** toda leitura tem previsão anterior e nenhum veredito sai de um vídeo só.
- **Por que contatos:** Kallaway [P] põe contato e seguidor na frente de visualização. Um vídeo de 5 mil que traz produtor pode valer mais que um de 50 mil que não traz.

### 22. Memória
- **Função:** o sistema não errar duas vezes.
- **Origem:** MrBeast e Shiva Rajaraman [C]: você joga a ideia e o sistema avisa os cuidados; cada lição recebe voto e a marca "vale para tudo" ou "só aqui". A ferramenta deles tem poucos meses, sem resultado medido. Apoio: Blackman, que devolve a versão editada e pede o que mudou.
- **Recebe:** roteiro da IA e o seu final, versões 1 e 2, suas opiniões e os números.
- **Comando:**
> Depois de cada vídeo: compare o roteiro da IA com o final do dono e a versão 1 com a 2. Escreva no máximo 3 lições, cada uma com a prova e a marca "vale sempre" ou "vale só aqui". Peça ao dono sim ou não para cada uma. Só com o sim ela entra no manual, e uma regra velha sai se brigar com a nova.
> Antes de cada ideia: mostre os 3 vídeos nossos mais parecidos, o resultado e o que pode dar errado de novo.
- **Entrega:** lições votadas e manual atualizado.
- **Ficou bom se:** as suas correções do vídeo 6 não repetem as do vídeo 1, e o manual não passa de 8 páginas.

---

## O que está sem origem
| Peça | Onde está | Sai? |
|---|---|---|
| Regra do YouTube sobre persona de IA e enredo repetido | agente 12 | **Não.** Vem da página oficial |
| Limites da OAB e sigilo do cliente | agentes 2 e 12 | **Não.** É obrigação sua |
| "Sem o Dr. não se resolve" | agentes 6 e 9 | **Não.** É decisão de marca. Não há prova de que ajude ou atrapalhe a visualização |

**Risco que nasce daí:** se todo vídeo acaba com o Dr. resolvendo do mesmo jeito, vira o "mesmo enredo com o mesmo final", que o YouTube cita como não monetizável. Por isso o agente 6 exige também um **jeito de resolver** diferente.

---

## O que estava errado na arquitetura antiga
Base: `PLANO_22_AGENTES.md`.

| Erro | À luz de quem | Correção |
|---|---|---|
| 19 de 22 estudavam ou julgavam os outros; 2 criavam; 1 era juiz | Brandt, AI Bible | 6 agentes para base e ideia, 13 para fazer, 3 para publicar e aprender |
| Você não aparecia em nenhuma função | Ali, Gossip Goblin | agente 2 e paradas D0 a D5 |
| O padrão tinha de ser descoberto **antes** de lançar | Matt Wolfe e Paddy corrigem com os próprios vídeos | estudo curto e lote no ar |
| A prova era adivinhar vídeos alheios escondidos | não achei criador que faça isso | a prova é o nosso resultado contra a previsão escrita |
| Oito especialistas ou mais fatiavam o mesmo vídeo: título, gancho, frase, cor, som | Dan Koe desmonta a peça inteira e faz um guia | agente 4, com a obra completa |
| Ninguém cuidava do tema, que a nossa pesquisa aponta como maior freio | Paddy, Jenny | agentes 3, 5 e 6 |
| Não havia manual único: as regras estão em dezenas de arquivos, algumas contrárias | Jenny | agente 1 |
| Não havia folha parada aprovada nem versão 2 obrigatória | AI Bible, Brandt | agentes 15 e 19 |
| Ninguém publicava, media os nossos nem guardava lição | Ed, Wolfe, MrBeast | agentes 20 a 22 |
| Marca e história criadas sem perguntar a você | nos casos confirmados, a pessoa escolhe a história | D0 e o cabeçalho "não invente" |

### Para onde vai cada função antiga
| Antiga | Destino |
|---|---|
| 1 a 3, caçadores | agente 3 |
| 4, arquivista | ferramenta `youtube_baixar`, não agente |
| 5, títulos; 6, gancho | agentes 7 e 8, agora escrevendo, não só analisando |
| 7 a 9, estrutura, frase e retenção | agentes 9, 10 e 11 |
| 10 a 14, cena, arte, animação, som e personagem | agentes 14 a 19 |
| 15, psicólogo | comentários no agente 4 e pessoas no agente 5 |
| 16, estrategista de canal | **sai como agente**; vira pergunta para o agente 3 e decisão sua |
| 17, estatístico | contas simples no agente 21 |
| 18 e 19, julgadores cegos | **saem: sem origem em criador** |
| 20, roteirista-chefe; 21, diretor de imagem | agentes 10 e 15 |
| 22, juiz final | agentes 13 e 19, com prova e limite de voltas |

**O que estava certo e fica:** aprender só com sucesso, comparar o bom com o fraco do mesmo criador, elenco fixo, piso de roteiro e imagem, esteira do Metricool e "nada vai ao ar sem o seu sim".

---

## O primeiro lote: 10 vídeos
**Por que 10:**
- Kallaway [P] trabalha em lotes de 10 e trata os primeiros 20 a 30 vídeos como teste.
- Grace Miller [P]: em 10 testes, uns 7 ficam na média, 2 falham e talvez 1 acerta.
- A nossa pesquisa já pedia de 8 a 10.

**O que a conta diz:**
| Se a chance real de cada vídeo passar de 10 mil for | Chance de pelo menos 1 em 5 | em 8 | em 10 | em 20 |
|---|---|---|---|---|
| 10% | 41% | 57% | 65% | 88% |
| 20% | 67% | 83% | 89% | 99% |
| 30% | 83% | 94% | 97% | quase 100% |

É conta de probabilidade, como se um vídeo não influísse no outro. Não sabemos qual é a nossa chance: hoje, nenhum dos 16 do agro no YouTube passou de 5 mil.

**Como fazer**
1. **Antes:** D0 decidido, manual pronto e um vídeo de teste agendado como privado. Ele não conta no lote.
2. **Leva 1: 5 vídeos.** Conserta-se só defeito de fabricação: voz, desenho, frase que ninguém entendeu. **Não se troca de ideia pelos números dos 5.**
3. **Leva 2: 5 vídeos,** com os consertos.
4. **O que fica igual nos 10:** formato, elenco, voz, tipo de som e temas (terra, casa, vizinho, herança). **O que muda:** a história e o jeito de resolver.
5. **Ritmo sugerido:** 1 por dia, começando com os 5 primeiros prontos. É o ritmo dos canais brasileiros parecidos; não há prova de que o ritmo cause o resultado.

**Como julgar**
| Quando | O que olhar | Decisão |
|---|---|---|
| 7 dias depois do último | mediana dos 10, cada um aos 7 dias | acima de 2.200, melhorou; abaixo de 1.000, trocar a aposta; no meio, sem conclusão |
| 30 dias | quantos passaram de 10 mil | 5 ou mais: funcionou, repetir. De 1 a 4: estudar esses contra os nossos fracos e fazer mais 10. Nenhum: mudar tema ou formato, não só palavra |

Os cortes de 2.200 e 1.000 vieram do canal atual (`REGRA_OU_OPCIONAL.md`). Em canal novo, valem como referência fraca. Zero em 10 indica chance real provavelmente abaixo de 26% por vídeo; não prova que a ideia é ruim.

**Padrão nosso, com nome de padrão, só depois de 20 a 30 vídeos.**

---

## Ordem para começar
1. Você decide D0: marca, nomes e canal separado ou não.
2. O agente 1 escreve o manual; você corrige.
3. Você grava os primeiros casos por áudio; o agente 2 entrevista.
4. Os agentes 3 a 6 trazem 20 histórias; você escolhe 10.
5. **Um vídeo só passa pelas receitas 3 e 4 inteiras.** O que travar é consertado no comando.
6. Só então a leva de 5. É o que Riley Brown [P] ensina: primeiro fazer bem uma vez, depois transformar em receita.

## Limites
- Os casos foram achados porque deram certo. Quem fez igual e não cresceu não aparece.
- Quase nenhum criador publicou os comandos completos. **Os comandos daqui são redação minha,** a partir do que eles contam e das nossas regras. Nenhum foi testado ainda.
- Nenhum dos casos é de advogado nem de animação para produtor rural. The AI Bible faz vídeos longos com equipe; o Brandt explica como as coisas funcionam.
- Muitos vendem curso ou ferramenta. Dos que mais pesam aqui, Gossip Goblin e Neural Viz não vendem nada ligado ao método, nas fontes lidas.
- Dhar Mann [P], que faz histórias encenadas parecidas com as nossas, testou imagem de IA que imita gente, foi mal recebido e parou. O nosso é desenho, mas a cara genérica de IA continua sendo risco.
