# Arquitetura B: a equipe montada a partir de quem já faz (26/12/2026)

**Ponto de partida:** quem montou sistema com os números do próprio canal, trabalha em lotes e aprova com gente. Os quatro que mais pesaram: Matt Wolfe, Kallaway, Dan Koe e George Blackman. Para história animada: The AI Bible, Neural Viz, Gossip Goblin e Felipe Brandt. Para medir: Grace Miller, Paddy Galloway e Jenny Hoyos.

## 1. Resposta curta
1. **As 22 funções existem, mas não como 22 agentes soltos ao mesmo tempo.** Nenhum criador conferido trabalha assim. Matt Wolfe usa 1 projeto e 2 receitas; Kallaway, 5 receitas. Aqui, as 22 funções rodam em **6 receitas, uma depois da outra**. Só 4 funções abrem em separado, sem ver a conversa: visões, conferente, leitor impaciente e fiscal.
2. **O dono decide em 5 pontos:** base, ideia, roteiro, folha de quadros e vídeo pronto. No fim do lote, aprova o que o sistema aprendeu.
3. **Primeiro lote: 10 vídeos, em duas metades de 5.** Antes de tirar regra dos nossos números, 20.
4. **O primeiro vídeo é feito passo a passo com o dono.** Só depois de aprovado o processo vira receita. É assim que Riley Brown diz fazer, e as receitas do Matt Wolfe também saíram de vídeos já prontos.
5. **Nenhum caso conferido prova que a IA aumentou visualizações.** Ela deu tempo, quantidade de opções e memória. Esta arquitetura melhora o modo de trabalhar; não garante 10 mil.

**Como ler as origens.** *Confirmado* = o processo e o público do criador foram conferidos. *Em parte* = o processo foi conferido, mas há ressalva no resultado, na venda ou na fonte. Stefan Georgi caiu e não foi usado. "Confirmado" vale para o processo, nunca para "a IA causou o sucesso".

## 2. O que estava errado na arquitetura antiga
| O que fizemos | O que eles fazem | Correção |
|---|---|---|
| Começamos caçando padrões por conta própria | Começam por um manual do processo, do público e da voz (Jenny: 50 páginas mais 2 sobre o canal) | O manual vem antes de qualquer agente |
| Dos 22, 4 buscam ou guardam vídeos, 12 analisam, 4 julgam e só 2 criam. Ninguém publica, mede os nossos vídeos ou guarda a lição | A maior parte do trabalho está em escolher, refazer e aprender com o próprio canal | 3 funções estudam os outros; as demais preparam, criam, conferem, publicam e aprendem |
| Nenhum ponto de decisão do dono no plano. Foi assim que nasceu a marca que ele reprovou | A pessoa escolhe ideia, texto e versão final | 5 paradas obrigatórias |
| Doze especialistas veem pedaços do mesmo vídeo | Koe desmonta a peça inteira, repete com 3 e junta num guia só | Um leitor por vídeo, do começo ao fim |
| "Juiz cego" adivinha vídeos de outros canais para aprovar uma regra | Nenhum caso conferido faz isso. Eles publicam e comparam com o próprio canal | Sai da linha principal. O julgamento é o lote |
| Regras em excesso (notas de 12, 16 e 23 pontos, que mudam toda semana). A viúva tirou 16/16 e 22/23 e fez 287 | Poucos documentos, corrigidos depois de cada vídeo | Um manual curto. Regra nova só entra se outra sair ou se um lote mostrar |
| A história saía da pesquisa ou da cabeça da IA | Ali fala a ideia; Blackman despeja tudo por voz; Jenny e Filipe tiram da vida | Cada lote começa com áudio do dono |
| Uma ideia só, já com roteiro pronto | 100 ideias para 1 (Jenny, Paddy); 50 ganchos e mais 50 (Ali) | Muita opção barata antes de desenhar |
| Agente dizia "cumpriu a regra" | Blackman: a IA diz que cumpriu e não cumpriu | Cada "sim" vem com a frase ou o segundo que prova |
| Vídeo julgado sozinho, sem previsão escrita | Paddy escreve a previsão antes; Grace Miller guarda hipótese e resultado | Ficha antes, lição depois |
| `PADRAO_PISO.md` diz: nenhum acima de 10 mil em 8 vídeos prova que o problema não é roteiro nem desenho | Grace Miller espera talvez 1 acerto em 10 | **Está errado na conta.** Se 1 em cada 10 vídeos passasse de 10 mil, um lote de 8 daria zero em 43% das vezes |

**O que estava certo e fica:** comparar o vídeo bom com o fraco do mesmo criador (Kallaway e Kane fazem isso); estudar só quem deu certo; a esteira de publicação com OK por lote (Ed Lawrence, Matt Wolfe); o conteúdo do piso: uma pessoa, um problema, tudo acontece, quase nada de explicação.

**Um choque a resolver.** `REGRA_OU_OPCIONAL.md` pede "título em pergunta útil". O dono decidiu que o Dr. não explica nem aconselha. Um título como "Quem mora de favor vira dono?" promete a resposta que o vídeo não pode dar. **Proposta:** o título promete um acontecimento, como "Ele alugou uma terra de um milhão por um real".

## 3. O desenho
```
A. BASE        1 Manual · 2 Entrevistador · 3 Público            >> DONO 1: base, marca, elenco, voz
B. ESTUDO      4 Radar · 5 Desmontador · 6 Nossos números
C. IDEIA       7 Visões · 8 Funil · 9 Títulos · 10 Abertura       >> DONO 2: escolhe as ideias
D. ROTEIRO     11 Estrutura · 12 Roteirista · 13 Conferente · 14 Leitor impaciente
                                                                  >> DONO 3: lê em voz alta e muda
E. VÍDEO       15 Elenco · 16 Voz · 17 Quadros                    >> DONO 4: folha de quadros
               18 Animador · 19 Som · 20 Fiscal                   >> DONO 5: vídeo e "pode postar"
F. PUBLICAR E APRENDER   21 Publicador · 22 Guardião dos testes   >> DONO: aprova a lição do lote
               a lição aprovada volta para o 1
```
**Quem roda onde.** Na conversa principal: 1 a 6, 8 a 12, 15 a 19, 21 e 22. O **5 não pode ir para subagente**: a regra do dono diz que leitura de subagente não vale como leitura. Em agente separado e sem contexto: 7, 13, 14 e 20, porque ali o olhar limpo ajuda. Quem fez não aprova o próprio trabalho.

**Regras comuns.** Coloque no começo de todos os comandos:
> Leia primeiro o MANUAL do canal. Regras fixas: (1) o produtor rural é quem fica protegido, com esperteza; quem tenta enganar é quem cai. (2) O Dr. age na cena e resolve; nunca explica lei, dá conselho ou oferece serviço. (3) Marca, nomes e elenco são do dono: se faltar algum, pare e pergunte; use [PRODUTOR], [VIZINHO], [DR.]. (4) Não copie história, personagem ou frase de outro canal; copie só o mecanismo. (5) História inventada é declarada como inventada; fato vem com link e data; nada que identifique cliente. (6) Todo "cumpriu" traz a frase ou o segundo que prova. (7) Não gaste crédito nem publique sem OK do dono. (8) Escreva em português simples.

## 4. As 22 funções

### A. Base

**1. Guardião do manual**
- **Origem:** Jenny Hoyos (confirmado). Apoio: Blackman, 5 documentos fixos (processo confirmado).
- **Recebe:** decisões do dono, `PADRAO_PISO.md`, `REGRA_OU_OPCIONAL.md`, guia do 5 e lições do 22.
- **Comando:** "Escreva o manual do canal em até 6 páginas: missão; para quem é; como o dono fala; o que nunca entra; como fazemos ideia, roteiro, imagem e som; 3 vídeos nossos com números. Aponte cada regra que contradiz outra e pergunte ao dono qual vale. Depois de cada lote, mostre só o que mudou: entra, sai, por quê."
- **Entrega:** `MANUAL.md` e a lista de contradições.
- **Ficou bom se:** o dono lê e diz "é isso"; não há duas regras que briguem; quem nunca viu o canal consegue explicá-lo depois de ler.

**2. Entrevistador do dono**
- **Origem:** Ali Abdaal e George Blackman (processos confirmados).
- **Recebe:** áudio do dono, de 5 a 10 minutos por caso.
- **Comando:** "Transcreva sem melhorar a fala. Depois pergunte, uma por vez, até 7 coisas: quem queria o quê? o que ele fez primeiro? o que piorou? qual detalhe só quem estava lá saberia? qual foi a jogada? quem se deu mal? o que ficou engraçado? Troque tudo o que identifique alguém. Não invente resposta: marque 'falta'."
- **Entrega:** ficha do causo e frases do dono, palavra por palavra.
- **Ficou bom se:** há pelo menos 3 detalhes que uma IA não inventaria e nenhum dado de cliente.

**3. Leitor do público**
- **Origem:** Blackman, retrato do público (processo confirmado). Apoio: The AI Bible, que tira pauta dos comentários (confirmado).
- **Recebe:** comentários dos vídeos da nossa lista e dos nossos, mais o que o dono ouve no atendimento, sem nomes.
- **Comando:** "Monte 2 páginas sobre quem assiste: do que ri, o que teme perder, que palavras usa, por que mandaria o vídeo a alguém. Cole o comentário que prova cada linha e o link. Separe 'li nos comentários' de 'é suposição'. Termine com 10 pedidos de história feitos por gente de verdade."
- **Entrega:** retrato do público.
- **Ficou bom se:** toda linha tem prova ou está marcada como suposição, e o dono reconhece o produtor dele ali.

**DONO 1.** Decide marca, nome do canal, elenco, voz, público único e aprova o manual. Sem isso, nada anda.

### B. Estudo

**4. Radar de sucessos**
- **Origem:** Paddy Galloway (confirmado): 20 mais vistos do último ano. Apoio em parte: Kallaway, que prefere canais de 10 mil a 250 mil seguidores, porque ali é a ideia que sobe, não a fama; Peter Jordan, com a régua de 3 e 5 vezes.
- **Recebe:** 10 a 20 canais de história animada e de história de roça, aprovados pelo dono.
- **Comando:** "Para cada canal, divida as visualizações de cada Short pela mediana dos últimos 30 do mesmo canal. Liste os que passam de 3 vezes, com link, data, idade, título e a primeira frase. Para cada um, traga também um vídeo fraco do mesmo canal, de idade parecida. Diga em uma linha qual é a história. Não traga canal que fracassou."
- **Entrega:** lista semanal de até 20 pares, bom e fraco do mesmo dono.
- **Ficou bom se:** toda linha abre no link, a conta confere e nenhum gigante entra só pela fama.

**5. Desmontador**
- **Origem:** Dan Koe (confirmado). Apoio em parte: Kane, que reduz tudo a 3 a 5 causas.
- **Recebe:** 3 vídeos fortes de um criador e 1 fraco dele, inteiros, com fala e quadros.
- **Comando:** "Leia e assista inteiro, fala por fala. Desmonte a estrutura para que eu possa refazê-la do zero: o que cada fala faz, por que funciona, o que a imagem mostra naquele segundo e que informação minha falta. Faça uma ficha por vídeo. Só depois junte num guia único, com no máximo 5 mecanismos, cada um com 3 trechos citados, e diga o que o vídeo fraco tem de diferente. Se não conseguiu assistir, pare e avise."
- **Entrega:** fichas e guia de uma página.
- **Ficou bom se:** outra pessoa consegue escrever uma história nova só com o guia, e `checar_estudo_referencia.py` passa.

**6. Leitor dos nossos números**
- **Origem:** Matt Wolfe, que criou as receitas a partir dos melhores Shorts do próprio canal (confirmado). Apoio em parte: Kallaway; Jenny, com a conta de cada métrica.
- **Recebe:** `PLACAR.md`, "viu ou deslizou", retenção e segundo da maior queda. A tela do Studio só o dono vê.
- **Comando:** "Compare os nossos vídeos na mesma idade. Mostre os 3 melhores e os 3 piores. Para cada um: quantos ficaram, em que segundo caiu mais e qual fala e imagem estavam ali. Com menos de 20 vídeos, chame tudo de pista, nunca de regra. Não misture Instagram com YouTube."
- **Entrega:** uma página por lote.
- **Ficou bom se:** toda queda aponta uma fala e nenhuma conclusão passa do que os números permitem.
- **Limite:** canal novo começa sem histórico. Até lá, os 16 Shorts antigos servem só como pista.

### C. Ideia

**7. Ideias por visões diferentes** *(5 agentes separados)*
- **Origem:** MrBeast (processo confirmado, sem resultado medido). Apoio: Jenny, 100 ideias em forma de pergunta (confirmado).
- **Recebe:** manual, retrato do público, 1 visão por agente, causos do 2 e lista do 4.
- **Comando:** "Você é [produtor de 60 anos / esposa que cuida das contas / filho que voltou da cidade / vizinho esperto / alguém que nunca pisou numa fazenda]. Escreva 20 ideias começando com 'O que acontece se...' ou 'É possível...'. Cada uma tem uma pessoa, uma coisa que se vê e que ela pode perder, e alguém tentando levar. A pergunta é só para pensar; não vai ao vídeo. Nada de crédito, prazo ou norma como assunto."
- **Entrega:** 100 ideias de uma linha.
- **Ficou bom se:** as listas são diferentes entre si e menos de 1 em 4 se repete.

**8. Funil**
- **Origem:** Paddy Galloway: 100, 10, 1, com critérios escritos (confirmado).
- **Recebe:** as 100, mais as do dono.
- **Comando:** "Tire as repetidas. Corte por 5 perguntas, sim ou não, com o motivo: entende-se sem saber lei? a primeira imagem se desenha? o Dr. é indispensável e age sem explicar? o produtor sai protegido? o motor é diferente dos últimos 10 vídeos? Para o lote, deixe 15: 12 apoiadas em história que já funcionou em algum canal, com link, e 3 originais. Cada uma em 5 linhas: quem, o que perde, a armadilha, a jogada, o fim."
- **Entrega:** 15 fichas.
- **Ficou bom se:** o dono aprova pelo menos 1 em cada 3 e nenhuma é cópia.

**9. Redator de títulos**
- **Origem:** Dan Koe, 20 a 30 títulos no padrão dos melhores (confirmado); Paddy, 10 títulos antes de gravar (confirmado). **Contraponto:** Ed Lawrence largou os títulos feitos por IA. Por isso o dono escolhe.
- **Recebe:** ficha da ideia e 15 títulos que foram bem na lista do 4.
- **Comando:** "Escreva 20 títulos de até 60 letras. Cada um conta um acontecimento que o vídeo mostra e deixa uma dúvida. Proibido: pergunta jurídica, promessa de direito, palavra de lei. Marque os 3 mais diferentes entre si e diga o que cada um promete."
- **Entrega:** 20 títulos, 3 marcados.
- **Ficou bom se:** o fim da história cumpre a promessa e alguém de fora diz do que é o vídeo só pelo título.

**10. Abertura: primeira frase e quadro zero**
- **Origem:** Ali Abdaal, 50, escolha, mais 50 (confirmado); Matt Wolfe, primeiro quadro com a coisa em ação (confirmado); MrBeast, teste de 1 segundo, que ele usa em capas (confirmado).
- **Recebe:** ideia, título e guia do 5.
- **Comando:** "Escreva 50 primeiras frases. Em todas, alguém faz ou perde algo que se vê. Nada de pergunta, 'e se' ou regra. O dono marca as preferidas; então escreva mais 50 nessa linha. Para as 3 finais, desenhe o quadro zero em esboço, com o personagem grande e a contradição visível."
- **Entrega:** 3 pares de frase e quadro.
- **Ficou bom se:** quem vê o quadro por 1 segundo diz o que está acontecendo.

**DONO 2.** Recebe as 15 fichas, com título e abertura, e dá visto ou X. Escolhe 10: 8 apoiadas e 2 originais, como Kallaway, que diz tirar de 70% a 80% de temas já provados. É a decisão mais barata e a que mais pesa.

### D. Roteiro

**11. Estrutura**
- **Origem:** George Blackman (processo confirmado). Apoio em parte: God Built That, corrente "então... mas agora...".
- **Recebe:** ideia aprovada e ficha do causo.
- **Comando:** "Antes de escrever, diga o que você precisa de mim. Depois escreva a história em 6 frases ligadas por 'então' ou 'mas agora'. O produtor tenta sozinho e piora. O Dr. entra na virada com uma ação que se vê. O último acontecimento fecha a história. Aponte a frase mais fraca."
- **Entrega:** 6 frases.
- **Ficou bom se:** sem o Dr. a história não se resolve; trocar duas frases de lugar quebra tudo; nenhuma frase é explicação.

**12. Roteirista**
- **Origem:** Blackman, IA na primeira versão (processo confirmado); Paddy, IA até 80% e gente nos 20% finais (confirmado). **Atenção:** nos casos confirmados de história animada (AI Bible, Neural Viz, Gossip Goblin), quem escreve é gente. O nosso processo se afasta deles; por isso o DONO 3 não pode ser pulado.
- **Recebe:** as 6 frases, falas do dono, guia do 5 e lista do que a nossa animação faz bem.
- **Comando:** "Escreva parte por parte, nunca tudo de uma vez. Cada frase é um acontecimento que se desenha. Use as palavras do dono quando existirem. De 140 a 175 palavras por minuto. No máximo 1 frase em 20 explica. O Dr. só diz fala de cena, como 'Me dá esse papel', nunca o que a lei manda. Acaba no último acontecimento, sem pergunta nem convite. Dê 3 versões da abertura e 3 do fim."
- **Entrega:** `roteiro.json`.
- **Ficou bom se:** `conferir_piso.py` e `checar_persona.py` passam e, lido em voz alta, parece gente contando. (No JSON, marque `"ficcao": true`; sem isso, o `checar_persona.py` reprova qualquer fala do Dr.)

**13. Conferente de fatos e limites** *(separado)*
- **Origem:** The AI Bible: pastores conferem o texto antes da imagem (confirmado). Apoio em parte: Jay Clouse, cada regra com a linha que prova. **A parte de OAB e regras do YouTube é "sem origem"** em criador; fica por obrigação.
- **Recebe:** só o roteiro e o manual.
- **Comando:** "Marque cada frase: OK, suavizar ou cortar, com motivo. Procure: fato sem fonte; jogada que não funcionaria de verdade; explicação de lei; conselho; promessa de resultado; oferta de serviço; pessoa reconhecível; mesma situação e mesmo fim de vídeo nosso anterior. Se depender da lei, leia na fonte e anote o link só na ficha interna. Dúvida jurídica vai ao dono."
- **Entrega:** tabela frase por frase.
- **Ficou bom se:** nenhuma linha diz "OK" sem prova e o dono, como advogado, não acha erro novo.

**14. Leitor impaciente** *(separado)*
- **Origem:** God Built That (em parte: canal de uma semana). Apoio em parte: Nate Herk, leitores sem contexto. **É a origem mais fraca da lista.** Fica porque é barata; sai se, em 10 vídeos, não apontar nenhuma queda real.
- **Recebe:** só o texto, sem manual.
- **Comando:** "Você está rolando Shorts no intervalo do serviço e não conhece o canal. Marque cada linha em que passaria para o próximo e diga por quê. Depois conte a história em 3 frases e diga o que não entendeu. Reescreva só as linhas marcadas."
- **Entrega:** linhas de saída e a história recontada.
- **Ficou bom se:** a história recontada é a que escrevemos e, depois de postar, as saídas previstas batem com a curva.

**DONO 3.** Lê em voz alta, troca o que não diria e mexe no fim. No máximo 2 rodadas de revisão: Blackman avisa que a IA sempre acha mais uma coisa para mudar.

### E. Vídeo

**15. Guardião do elenco**
- **Origem:** Nate Ziller, desenho-base e biblioteca de clipes (confirmado); Raony Phillips, personagem reaproveitada (confirmado). Apoio em parte: Daubrez, uma folha por estado.
- **Recebe:** elenco **decidido pelo dono**.
- **Comando:** "Faça uma ficha por personagem: frente, lado, costas, 6 expressões, mãos segurando objetos e estados (limpo, com barro, molhado). Mantenha medidas e cores fixas em código. Guarde toda pose aprovada na biblioteca, com nome. Nunca redesenhe do zero o que já existe."
- **Entrega:** fichas e biblioteca.
- **Ficou bom se:** alguém reconhece o personagem só pela silhueta e ele é igual do primeiro ao décimo vídeo.

**16. Voz**
- **Origem:** Neural Viz, a voz do criador trabalhada no ElevenLabs (confirmado); Ziller, desenho feito sobre a voz gravada (confirmado).
- **Recebe:** roteiro aprovado e a voz escolhida pelo dono, gravada por ele ou clonada.
- **Comando:** "Produza a narração inteira, em 2 tomadas, antes de desenhar. Passe pelo crivo de pronúncia. Entregue a melhor, com o tempo de cada palavra. Marque até 3 pausas: antes da virada, na virada e antes do fim."
- **Entrega:** áudio e tempos.
- **Ficou bom se:** `gravar_ate_passar.py` aprova e o dono não precisa ouvir fala por fala.

**17. Quadros**
- **Origem:** The AI Bible, quadros parados de todas as cenas antes de animar (confirmado); Neural Viz, desenho de cada plano (confirmado).
- **Recebe:** voz com tempos, roteiro, elenco e limites da nossa animação.
- **Comando:** "Faça um quadro parado por frase, em folha única, com o segundo e a fala. Em cada um: quem está grande, o que as mãos fazem, onde estamos, 3 cores. A cor muda quando a história vira. Se a cena exige algo que desenhamos mal, troque a cena, não o padrão. Não anime nada."
- **Entrega:** folha de quadros e os 3 primeiros segundos ampliados.
- **Ficou bom se:** a história se entende sem som, só pela folha.

**DONO 4.** Aprova a folha. Corrigir aqui custa um desenho; depois, custa a animação toda.

**18. Animador em código**
- **Origem:** Felipe Brandt, animação e edição com Claude dirigida por ele (confirmado). Apoio em parte: Zane Hoyer, tudo em código com referência real.
- **Recebe:** folha aprovada, biblioteca e voz.
- **Comando:** "Monte primeiro o vídeo inteiro em rascunho, no tempo da voz. Depois acabe cena por cena. Uma coisa importante se move por vez e o gesto cai na palavra. Reaproveite a biblioteca. Mudança pedida altera só o que foi pedido. Só diga 'corrigido' depois de ver o quadro."
- **Entrega:** versão 1 e versão 2, com a lista do que mudou.
- **Ficou bom se:** a parte visual do `conferir_piso.py` passa e a versão 2 é claramente melhor. **A versão 1 nunca vai ao ar.**

**19. Som**
- **Origem:** Felipe Brandt escolhe efeitos e trilha (confirmado); Matt Wolfe usa IA para música e efeitos (confirmado). Apoio em parte: God Built That, um som por ação.
- **Recebe:** vídeo e lista de ações com o segundo.
- **Comando:** "Ponha um som por ação visível, no quadro exato. Trilha baixa ou nenhuma: os criadores discordam, então escolha uma opção e mantenha-a no lote inteiro. A voz fica sempre na frente. Silêncio antes da virada."
- **Entrega:** mistura final e lista de sons com licença.
- **Ficou bom se:** toda palavra se entende no alto-falante do celular e nenhum som sobra.

**20. Fiscal de imagem e edição** *(separado)*
- **Origem:** Felipe Brandt, achar o erro na animação "que parecia boa" (confirmado); Gossip Goblin, conferir olhar, gesto e posição (confirmado); Ed Lawrence, lista de falhas da IA na edição (confirmado).
- **Recebe:** vídeo, folha aprovada e fichas do elenco.
- **Comando:** "Assista inteiro e depois veja 2 quadros por segundo. Liste defeitos com o segundo e o quadro: rosto, mão, olhar, personagem diferente da ficha, letreiro antes da fala, texto rápido demais, palavra cortada, tela parada, cara de IA. Não elogie. Separe 'conserta' de 'aceita'. Confira de novo depois do conserto."
- **Entrega:** lista e veredito.
- **Ficou bom se:** o dono não acha defeito grave que o fiscal deixou passar.

**DONO 5.** Vê o vídeo e a capa e diz "pode postar". O agendamento do lote só sai depois disso.

### F. Publicar e aprender

**21. Publicador**
- **Origem:** Ed Lawrence: subir, descrever, agendar e relatar (confirmado). Apoio em parte: Nate Herk: agente com permissão demais mandou 3 e-mails errados; tire a chave, não basta proibir no texto.
- **Recebe:** vídeo aprovado, título escolhido e `publicacao.json`.
- **Comando:** "Preencha a ficha, rode `checar_publicacao.py` e agende só o que tem OK escrito do dono. Primeiro teste com um vídeo privado. Não apague, não reposte, não responda comentário. Escreva o comentário fixado para o dono postar. Confirme com o link e a hora."
- **Entrega:** agendamento confirmado.
- **Ficou bom se:** capa, formato, aviso de ficção e horário chegaram certos e nada saiu sem OK.

**22. Guardião dos testes e da memória**
- **Origem:** Paddy, previsão escrita antes de postar (confirmado); Matt Wolfe, correção guardada e revisão mensal (confirmado); MrBeast, avisar do erro antes da próxima ideia (processo confirmado). Apoio em parte: Grace Miller, banco de testes.
- **Recebe:** previsões, números de 24 h, 48 h, 7 e 30 dias e correções do dono.
- **Comando antes:** "Registre: hipótese do lote, o que fica igual, previsão do dono e a sua, data do julgamento. Mostre os 3 vídeos nossos mais parecidos e o que pode dar errado de novo."
- **Comando depois:** "Compare previsão e resultado. Compare a primeira versão do roteiro com a final do dono e diga o que ele sempre muda. Escreva até 3 lições: 'vale sempre', 'vale só aqui' ou 'ainda é pista'. Proponha ao dono o que entra e o que sai do manual."
- **Entrega:** linha no banco e proposta de mudança.
- **Ficou bom se:** o mesmo erro não aparece duas vezes e o manual não engorda.

## 5. Origem: o que é forte, o que é fraco e o que saiu
| Situação | Funções |
|---|---|
| Processo com origem confirmada | 1 a 13 e 15 a 22 |
| Só origem em parte | **14** (leitor impaciente): sai se não acertar as quedas em 10 vídeos |
| Origem confirmada, mas de um criador só e sem resultado | **7** (visões): se as listas saírem iguais, vira uma lista só |
| Parte sem origem | **13**, limites da OAB e do YouTube: **fica**, por obrigação |
| Do plano antigo, sem origem achada: **devem sair** | estatístico com metade escondida, julgador cego A, julgador cego B e juiz final |
| Do plano antigo, juntadas | 3 caçadores no 4; analistas de frase, gancho, cena, arte, animação e som no 5; psicólogo no 3; estrategista no 6 e no 22 |

**Se o dono quiser uma equipe menor,** as seis receitas (A a F) já são ela. Ninguém comparou 5 agentes com 22; juntar é escolha de custo e simplicidade, não fato provado.

## 6. O primeiro lote: 10 vídeos
**Por que 10.** Kallaway trabalha em lotes de 10 e gasta os primeiros 20 a 30 vídeos testando assunto. Sherman, do YouTube, olha cerca de 10 vídeos lado a lado. Grace Miller espera, em 10 testes, 7 medianos, 2 falhas e talvez 1 acerto.

**A conta** (chance de pelo menos 1 vídeo passar de 10 mil, supondo vídeos independentes):
| Se a chance de cada vídeo for | 5 vídeos | 8 | **10** | 20 | 30 |
|---|---|---|---|---|---|
| 1 em 10 | 41% | 57% | **65%** | 88% | 96% |
| 2 em 10 | 67% | 83% | **89%** | 99% | quase 100% |

Não sabemos qual é a nossa chance: os 16 Shorts do agro nunca passaram de 2.139. A tabela mostra por que 5 é pouco e por que 10 zerados ainda não condenam o modelo.

**Como fazer**
1. **Vídeo 1, piloto:** "Um real", que já tem roteiro, se o dono confirmar. Passa por todas as etapas com ele. O que funcionar vira receita.
2. **Vídeos 2 a 5:** com as receitas. Pausa curta para corrigir **defeito** (letra, som, tempo, imagem), nunca para trocar a hipótese.
3. **Vídeos 6 a 10:** mesmo formato e elenco. Dhar Mann (em parte) alerta contra planejar 32 vídeos iguais de uma vez.
4. **Fica igual nos 10:** canal, elenco, desenho, voz, tamanho, tipo de título e horário. **Muda:** a história e o motor. O YouTube não monetiza a mesma situação repetida com o mesmo fim.
5. **Hipótese:** "História de terra, casa ou vizinho, com uma pessoa em risco e o Dr. resolvendo por ação, num canal de um assunto só, rende mais que os nossos Shorts anteriores."

**Como julgar** (faixas de 7 dias já definidas em `REGRA_OU_OPCIONAL.md`; a mediana antiga é 397)
| Resultado | O que fazer |
|---|---|
| Mediana acima de 2.200 aos 7 dias | Manter e fazer mais 10 |
| Entre 1.000 e 2.200 | Mais 10, mudando **uma** coisa. Muita gente deslizou: mudar título e abertura. Ficou e depois caiu: mudar a história |
| Abaixo de 1.000 e nenhum acima de 10 mil em 30 dias | Trocar a aposta: assunto ou formato, não só frases |
| Um ou mais acima de 10 mil em 30 dias | Estudar o vídeo inteiro contra o nosso mais fraco. No lote 2, cerca de 1 em 3 repete o mecanismo com outra história (proporção do Dan Koe) |

Um acerto prova que dá para chegar lá, não que se repete. **Só com 20 vídeos** a conta de cada métrica começa a servir. O 20 é limite nosso; Kallaway passa a usar os próprios dados entre 10 e 20.

## 7. Ordem de montagem
1. O dono responde o DONO 1 e grava 3 a 5 áudios de causos.
2. Escrever o manual, com as contradições resolvidas.
3. Desmontar 3 vídeos fortes e 1 fraco de cada molde já aprovado: Zelva, IFNation e Jenny. Aproveitar o que já foi lido no repositório.
4. Fazer o piloto à mão, com as 5 paradas.
5. Transformar o que deu certo nas 6 receitas. Fazer do 2 ao 5, corrigir, e do 6 ao 10.
6. Julgar, aprovar as lições e começar o lote 2.

## 8. O que falta o dono decidir agora
1. **Canal:** novo e só de histórias do campo, ou o atual? Hoje ele mistura agro, Bíblia, jogo e tributário.
2. **Marca, nome do canal e nomes do elenco.** Nada será inventado.
3. **Voz:** gravada por ele ou clonada? Os documentos do repositório mostram os dois caminhos.
4. **Título:** aceita trocar a pergunta jurídica por acontecimento?
5. **Piloto:** "Um real" é o primeiro?
6. **Causos:** ele grava os áudios? É o material que nenhum concorrente tem.

## 9. Limites
- Nenhum caso conferido é igual ao nosso: Short de história animada, em português, com advogado agindo. O mais próximo em técnica é o Felipe Brandt, que explica coisas; em história com elenco fixo, o Filipe Pereira (em parte), que não é desenho narrado.
- Quase todos vendem curso ou ferramenta. Sem venda ligada ao método, nas fontes lidas: Neural Viz, Gossip Goblin, Raony, Filipe, Hank Green e Dhar Mann.
- Os comandos acima são redação nossa, inspirada no que eles contaram. Nenhum foi testado ainda.
- Do Kallaway, li a entrevista inteira. O "50% de acerto" é palavra dele, e ele vende a ferramenta que mostra.
- `docs/video/canal/CANAL.md`, citado no `CLAUDE.md`, não está na pasta. A função 1 precisa saber se foi retirado de propósito.
- Alerta do público: Hank Green recuou depois que o texto soou como IA, e Dhar Mann (em parte) parou com vídeo gerado por IA. Por isso, a fala passa pelo dono e a versão 1 não vai ao ar.
