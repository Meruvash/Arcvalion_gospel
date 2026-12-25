# O que passa de 100 mil e de 1 milhão em português (25/12/2026)

**Resumo**
1. **O teto não parece ser da terra nem do direito, e sim da forma de aula.** Aula de direito rural: mediana de 354 visualizações, nenhum vídeo com 1 milhão entre 58. História com terra e escritura: 5,6 milhões e 2,9 milhões.
2. **Já existe, em português, um canal com o nosso formato que funciona:** [É o TGB](https://youtu.be/WlTa5W4r_n0), desenho simples, vilão fixo (Urubu), vítima fixa (Capivara) e um "doutor" (Jabuti) que resolve com a lei. Mediana de 93 mil; o pior vídeo listado tem 1.700.
3. **A mesma ideia jurídica, contada de dois jeitos:** "a árvore da escritura caiu" fez [cerca de 1.200](https://youtu.be/VSFhPhVmuDQ) como aula e [5,6 milhões](https://youtu.be/PjkYhAcOFLQ) como briga. São canais diferentes, então isso é pista forte, não prova.
4. **Das 5 hipóteses, nenhuma saiu provada como regra.** A mais apoiada é "alguém conhecido prejudica". "Sem termo jurídico" cai no título. "Plano que parece loucura" ficou sem prova, mas está no maior vídeo de todos.
5. **Nada disso garante um vídeo.** Dentro de um mesmo canal, com a mesma receita, os vídeos vão de 48 mil a 11 milhões.

## Como foi feito
- 82 buscas diferentes em português, 9.001 vídeos em mercado.csv (não guardado). As buscas trazem ruído (música, desenho infantil, outro idioma); não conte os 9.001 como "do nicho".
- 19 canais com os Shorts listados (até 432 por canal); 10 deles comparados a fundo.
- **O que foi visto de verdade:** fala inteira de 16 vídeos, transcrita por máquina; quadros ao longo do vídeo em 5; primeiro quadro de 24. **Todo o resto foi lido só pelo título.** A coluna `analise` diz qual é qual.
- **Viés:** os canais foram escolhidos porque apareceram bem na busca. Por isso a tabela de assuntos abaixo tira esses canais da conta.
- Não vi retenção, origem do tráfego, anúncio pago nem se um canal já existia com outro nome.

## 1. Existe teto do nicho?
Shorts achados na busca, com 7 dias ou mais, **sem** os 19 canais escolhidos. A separação por assunto é por palavras do título.

| Assunto | Vídeos | Mediana | Passam de 100 mil | Passam de 1 milhão |
|---|---|---|---|---|
| Direito rural técnico (crédito, dívida, arrendamento, reserva) | 58 | **354** | 2% | 0 |
| Banco e dívida | 93 | 923 | 5% | 1 |
| Patrão e CLT | 62 | 1.350 | 11% | 3 |
| Vizinho, muro, divisa | 189 | 1.600 | 10% | 3 |
| Herança, inventário | 179 | 1.700 | 10% | 3 |
| Causo da roça | 41 | 2.500 | 5% | 0 |
| "E se você…" | 35 | 2.941 | **40%** | **10** |
| Usucapião | 62 | 4.750 | 11% | 1 |
| Achar petróleo ou ouro no terreno | 77 | 9.400 | **30%** | **10** |
| Drama de roça (humilhou, riu, expulsou) | 31 | **21.000** | **29%** | 2 |

- O único de direito rural técnico acima de 100 mil é [notícia de fraude da PF](https://youtu.be/-sYorcW07A4) (390 mil), não aula.
- **A mediana comum também é baixa:** 2.200 em todos os 2.207 Shorts dessa conta. Nossos 200 a 2.100 estão perto do que acontece com quase todo mundo, não abaixo de um padrão do nicho.
- "E se você" é loteria: muitos em 3 mil e muitos em milhões. Drama de roça é o que tem o piso mais alto.

## 2. Canais: os 10% de cima contra a metade de baixo
| Canal | O que é | Shorts | Mediana | 10% de cima | Metade de baixo |
|---|---|---|---|---|---|
| [O Fazendeiro Raiz](https://www.youtube.com/@DaFazenda51) | novelinha de roça, atores de IA | 74 | 620 mil | 4,2 mi | 270 mil |
| [Madrazzo](https://www.youtube.com/@Madrazzo_MF) | macaco explica dinheiro e lei | 150 | 425 mil | 2,1 mi | 138 mil |
| [Primos Agro](https://www.youtube.com/@PrimosAgro) | humor de roça, gente real | 432 | 235 mil | 1,3 mi | 110 mil |
| [Crânio Sabido](https://www.youtube.com/@macraniosabido) | "E se você…" | 32 | 207 mil | 3,7 mi | 86 mil |
| [Lógica Macaquista](https://www.youtube.com/@logica.macaquista) | macaco explica lei e política | 250 | 191 mil | 976 mil | 105 mil |
| É o TGB | capivara e direitos | 111 | 93 mil | 534 mil | 43 mil |
| [Eduardo Bitencourt](https://www.youtube.com/@quaismeusdireitos) | advogado reage a cena real | 432 | 87 mil | 899 mil | 34 mil |
| [Histórias que Abraçam](https://www.youtube.com/@historiasqueabracam2) | drama de humilhação | 139 | 61 mil | 880 mil | 17 mil |
| [Seus Direitos](https://www.youtube.com/@SeusDireitos) | advogado reage a foto e vídeo | 432 | 30 mil | 1,3 mi | 10 mil |
| [O Vô Avisou](https://www.youtube.com/@o_vo_avisou) | conselho da roça animado | 51 | 22 mil | 2,0 mi | 9 mil |

Valores das duas últimas colunas são medianas do grupo.

**O que separa, dentro do mesmo canal.** O índice compara cada vídeo com os 20 vizinhos de data (1,0 = normal). Isso reduz o efeito de vídeo velho e de canal que cresceu.

| Canal | Quem sobe | Índice com / sem | Chance de ser acaso |
|---|---|---|---|
| Seus Direitos | vizinho e muro (15 vídeos) | 4,7 / 0,95 | menos de 1% |
| O Vô Avisou | perigo no corpo ou em casa: carrapato, cobra, panela (16) | 2,35 / 0,68 | 1% |
| Histórias que Abraçam | humilharam, riram, barraram (55) | 1,6 / 0,64 | menos de 1% |
| Histórias que Abraçam | "parte 1" contra as continuações (44) | 2,0 / 0,74 | menos de 1% |
| Eduardo Bitencourt | polícia (211) | 1,3 / 0,82 | menos de 1% |
| Clessi Bulgarelli (família) | alguém conhecido no título (221) | 1,25 / 0,80 | menos de 1% |
| O Fazendeiro Raiz | terra, água, escritura, venda (14) | 1,6 / 0,93 | 10%: só pista |

Fiz quase 40 testes. Dois ou três "acertos" podem ser sorte; confie só nos de menos de 1%.

- **Assunto:** em cima ficam vizinho, perigo, polícia, humilhação e dinheiro que falta. Embaixo, no Lógica Macaquista, aparecem calendário sazonal, criptomoeda e CNPJ.
- **Forma do título:** pergunta com "?" ajudou em Seus Direitos (1%), e não ficou provada nos outros três testados. Comprimento do título não separou de forma constante.
- **Promessa:** nos títulos de drama, a segunda metade abre uma falta: "sem saber o que a escritura dizia".
- **Duração não separa** nos dois canais mais fortes: 172 s em cima e 164 s embaixo no Fazendeiro Raiz; 61 s e 61 s no Madrazzo. No TGB (65 s contra 82 s) e no Vô (66 s contra 140 s) os de cima são mais curtos, mas também mais antigos.

## 3. O primeiro quadro (24 vistos: 20 vencedores e 4 de comparação)
| O que aparece | Exemplos |
|---|---|
| Duas pessoas frente a frente, já no conflito, e a briga escrita em letra amarela | [jabuticabeira](https://youtu.be/PjkYhAcOFLQ), [chuva](https://youtu.be/L5KZZldiF8Q), [água cortada](https://youtu.be/kBH-zBGn95E) |
| Personagem grande e tema em 1 a 3 palavras enormes | [usucapião](https://youtu.be/lgCn9temyBg), [herança](https://youtu.be/3AAsU6MeA6I), [lavagem](https://youtu.be/t8ibR3vUUt0) |
| Foto da coisa disputada e rosto do advogado reagindo | [parede do vizinho](https://youtu.be/VJZCmxP_-vs), [fruta](https://youtu.be/B5vQz0UYZ7I), [muro](https://youtu.be/g2qj3HGTJvY) |
| Coisa estranha ou perigosa, bem de perto | [caveira](https://youtu.be/HQWZe6le0WY), [carrapato](https://youtu.be/1s-W1mHzn98) |

- **Em 12 dos 20 vencedores há título grande escrito no quadro zero.** Entende-se sem som.
- **Mas o quadro zero sozinho não explica o sucesso:** os fracos do Fazendeiro Raiz ([78 mil](https://youtu.be/v7GOqjUoduU), [48 mil](https://youtu.be/YOR35HfBfK8)) têm o mesmo quadro, com a mesma letra.
- Desenho sofisticado não é exigência: o de usucapião (1,6 milhão) parece feito no Paint.

## 4. As hipóteses contra esses dados
| Hipótese | Veredito | Prova |
|---|---|---|
| **(a)** Entende em uma frase, sem termo jurídico | **Metade cai** | Título com termo jurídico não foi claramente pior em nenhum dos 6 canais testados. Madrazzo fez 3 milhões com ["Acordo extrajudicial"](https://youtu.be/QWHjnEjL7OM). Nos que ouvi, a **primeira fala** é simples: "quer ficar com uma casa que não é dele, sem invadir, sem roubar e sem comprar". O termo só recebe nome depois |
| **(b)** Desejo ou medo de todo mundo | **Apoiada, sem ser prova** | Petróleo no quintal, "E se você", vizinho e perigo passam muito mais que assunto só de produtor. A classificação é minha e feita pelo título |
| **(c)** Alguém conhecido prejudica | **A mais apoiada** | Subiu com segurança em Clessi (menos de 1%) e Miriane Ferreira (2%); pista em Seus Direitos (6%). Em Lógica, TGB e Bitencourt não fez diferença. No Fazendeiro Raiz, briga de **família** foi pior que patrão contra velho (0,39 contra 1,17; 6%) |
| **(d)** Plano que parece loucura | **Sem prova** | Dois dos 16 que li giram em torno disso: o velho aposta que vai chover (11,6 milhões, o maior) e o [retireiro que promete arrumar comprador](https://youtu.be/u9EzZob-CpY) e é ele mesmo (3,6 milhões). O que mais se repete é o **plano escondido**, revelado depois: 4 dos 16, todos acima de 180 mil. É pouco para virar regra. Títulos com "riu", "apostou", "zombou": 1,24 contra 0,95, com 59% de chance de acaso |
| **(e)** "E se você…" | **Opcional, arriscada** | 40% passam de 100 mil, mas a mediana é 2.941. Funciona com desejo ou situação extrema (último homem da terra, petróleo). Dentro do Crânio Sabido, "E se você **fosse**…" é só pista (7%) |

## 5. O que os roteiros mostram (16 falas lidas)
Leitura minha, em poucos vídeos. Serve para hipótese, não para lei.

1. **A lei é a virada, não o assunto.** [Jabuticabeira](https://youtu.be/PjkYhAcOFLQ), [nascente cercada](https://youtu.be/kBH-zBGn95E) e [cerca que anda](https://youtu.be/CunowW3JAD0) têm o mesmo miolo: a escritura velha diz onde é a divisa. Fizeram 5,6 milhões, 2,9 milhões e 393 mil. **O mesmo tema, no mesmo canal, varia 14 vezes.**
2. **A primeira fala já é a briga:** "Pode cortar, patrão, mas amanhã essa terra não é mais sua."
3. **Tem prazo e perda na mesa:** até o sol se pôr, amanhã cedo, ou perde a casa.
4. **O vilão fala, debocha e perde em cena.** No TGB o Urubu termina fritando os pastéis.
5. **Quem resolve entra no meio, como gente:** "Desculpa me meter", diz o Jabuti. Não se apresenta nem oferece serviço.
6. **Os 8 do Fazendeiro Raiz e do Vô que li terminam com pergunta ou convite a quem vê,** fortes e fracos. Logo, isso não separa um do outro.
7. **A aula de 1.200 visualizações** abre bem ("o ipê caiu"), mas aos poucos segundos vira medição, certificação, cartório e propaganda da empresa.

**Contra a nossa proposta:** receita copiada também fracassa. Uma [cópia da água cortada](https://youtu.be/gzE3o-cg0Xk) fez 8.500, contra 2,9 milhões. Dos 36 dramas de roça da busca (com os canais escolhidos), 14 passaram de 100 mil e 22 não.

## 6. O que eu faria com isso
**Tratar como regra** (aposta mais bem apoiada, não garantia):
- Contar uma briga entre pessoas, nunca uma aula. A lei entra como a virada.
- Escolher o que qualquer pessoa entende: vizinho, terra tomada, casa, água, patrão. Crédito rural e alongamento só escondidos dentro da história.
- Quadro zero com os dois lados e a briga escrita em até 8 palavras.

**Tratar como opcional:** "E se você", plano que parece loucura, pergunta no fim, termo jurídico no título, duração entre 60 e 178 s.

**Teste que decide:** manter o nosso desenho e o elenco fixos (produtor, vilão que volta, Dr. Pelicioni) e publicar pelo menos 8 a 10 histórias de terra nesse molde. Com variação de 14 vezes no mesmo tema, um ou três vídeos não provam nada. Comparar a mediana, não o melhor.

**Cuidados:** não conferi se a lei contada nesses vídeos está certa; copiar o mecanismo, nunca a fala nem o personagem. Fazendeiro Raiz e Histórias que Abraçam parecem usar gente feita por IA, o que nossa regra não permite sem pedido do editor. O TGB e os macacos mostram que desenho simples basta.
