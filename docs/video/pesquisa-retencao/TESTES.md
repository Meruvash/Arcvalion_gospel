# Testes nossos sobre retenção (26/12/2026)
Pedido do editor: "Eu quero prova, eu quero evidência de que funciona. Eu não quero coisa inventada."
**O YouTube não mostra a retenção de vídeo dos outros.** Por fora só há visualização e a curva dos trechos mais revistos. Estes testes dizem o que dá para tirar disso, incluindo o que deu errado.

## 1. A curva "mais revistos": jogada fora nos vídeos longos
358 curvas colhidas, de 416 vídeos pedidos (Desmontando, IFNation, Zelva, Jenny, novelinhas).
| Duração | Vídeos com pico isolado |
|---|---|
| até 3 min | 0 de 154 |
| 3 a 8 min | 1 de 7 |
| mais de 8 min | **176 de 197** |

O intervalo comercial no meio só existe acima de 8 min. Os picos caem quase sempre perto da metade, em troca de cena. **Conclusão provável: é propaganda, não emoção.** Não achei a posição real dos comerciais para provar por completo. Nenhuma lição de roteiro sai dali.
Nos curtos, a curva não se ligou de forma firme às visualizações (16 testes; três ficaram abaixo de 5%, o que o acaso explica em boa parte).

## 2. Viradas de tom, como no estudo de Knight: não se repetiu
Conta por programa, em inglês, comparando cada criador com ele mesmo.
| | IFNation, 72 vídeos, idade descontada | Jenny, 44 vídeos |
|---|---|---|
| número de viradas | +0,05 (65% de ser acaso) | +0,07 (67%) |
| tamanho das viradas | +0,01 (91%) | −0,04 (76%) |
| "mas", "então" | +0,03 (80%) | +0,21 (17%) |
| linguagem negativa | +0,29 (1,3%) | +0,10 (53%) |

Foram 16 testes. O da linguagem negativa não resiste a essa conta. O estudo original tem milhares de obras e efeito pequeno; o nosso não teria força para vê-lo.

## 3. A tese, testada às cegas em 106 vídeos: não separou forte de fraco
Previsão escrita antes. Dois leitores marcaram, sem saber título nem número, 45 vídeos da Jenny, 22 do Zelva e 39 do Fazendeiro Raiz.
| Medida | Ligação com visualização, dentro do criador | Chance de ser acaso |
|---|---|---|
| pergunta aberta em mais trechos | +0,08 | 42% |
| mais mudanças de situação | −0,03 | 77% |
| resposta mais tarde | +0,05 | 59% |
| público sabe um segredo | −0,06 | 54% |

**A previsão falhou.** Dentro de quem já faz sucesso, isso não explica qual vídeo estoura.

## 4. Nós contra eles: diferença enorme
Mesma ficha, às cegas, com 19 vídeos nossos (outubro a dezembro) misturados a 18 deles.
| | Nós | Eles | Chance de ser acaso |
|---|---|---|---|
| Trechos com pergunta aberta (de 5) | 1,8 | 3,5 | menos de 0,1% |
| **Trechos em que a situação muda (de 5)** | **0,05** | **3,8** | menos de 0,1% |
| **Ponto em que a resposta chega** | **38%** do texto | **77%** | menos de 0,1% |
| Público sabe um segredo | nunca | metade | menos de 0,1% |
| Algo a perder, dito cedo | 76% | 67% | não separa |

Cada um deles mantém a pergunta viva. Nós respondíamos cedo e depois explicávamos.
**Limite:** canal, idioma, tema e tamanho também são diferentes. Isto mostra onde estamos fora do padrão, não prova que seja a causa. Dentro dos nossos 19, a posição da resposta não se ligou de forma firme às visualizações (+0,21; 39%): "O irmão vendeu" responde aos 45% e é o campeão.

## O que os testes 3 e 4 dizem juntos
É o que se espera de um **requisito**, não de um segredo: todos os que vencem têm, então entre eles não faz diferença; quem não tem fica de fora. É leitura minha e precisa da prova abaixo.

## A prova que falta, e dá para fazer sem produzir nada
Desde 25/11/2026 o YouTube Studio mostra a retenção segundo a segundo. Nos vídeos que já postamos eu sei o segundo exato em que a resposta é dada.
**Previsão, escrita antes de ver:** a curva cai mais rápido nos 10 s depois da resposta principal do que nos 10 s antes.
- **Apoia a tese:** acontece em pelo menos 14 de 20 vídeos (só o acaso daria isso em 6% das vezes).
- **Derruba:** em 10 ou menos.
- Entre os dois: sem conclusão.
Depois disso, o teste de verdade: a mesma história em duas versões, com a resposta cedo e tarde, em lote.

## 5. Tese contra tempo assistido de verdade: primeira rodada
Base pública SnapUGC (vídeos curtos do Snapchat; ECCV 2024), na cópia publicada no Hugging Face (`tcm03/SnapUGC_0`). Cada vídeo traz a nota 0, 1 ou 2, tirada do tempo assistido e de quantos pularam. Amostra sorteada; nesta rodada, 373 com nota 2 e 359 com nota 0. O limite de acesso do site fez mudar o tamanho planejado (350 e 350) e a ordem da coleta.
**Plano escrito antes de ver qualquer resultado:**
1. Entram só vídeos de 15 s ou mais, com 25 palavras ou mais de fala que não seja letra de música.
2. Dois leitores marcam às cegas, com a mesma ficha do teste 3: pergunta aberta, mudança de situação, ponto da resposta, segredo e perda.
3. **Previsão:** os que seguraram têm mais trechos com pergunta aberta e resposta mais tarde. Vale se a chance de ser acaso ficar abaixo de 1% (são cinco medidas).
4. Se der diferente, fica escrito que deu diferente.
**Limites:** Snapchat, não YouTube; 60 s no máximo; a nota junta duas medidas; a cópia não é a página dos autores.

### Resultado (26/12/2026)
115 textos marcados às cegas; saíram 12 de música. Ficaram 64 que seguraram e 39 que não, com duração parecida (39 e 38 s).
| | Seguraram | Não seguraram | Chance de ser acaso |
|---|---|---|---|
| **Pergunta concreta já no primeiro quinto** | **61%** | **42%** | 3,9% |
| Trechos com pergunta aberta (de 5) | 2,4 | 2,0 | 18% |
| Trechos em que a situação muda (de 5) | 1,7 | 1,3 | 16% |
| Ponto da resposta | 60% | 55% | 42% |
| Segredo | 6% | 10% | 57% |

**Não passou no corte que eu tinha escrito (1%).** Quatro das cinco medidas principais apontam para o lado previsto, mas isso ainda cabe no acaso. "Pergunta no início" foi medida extra, não estava nas cinco.
**Achado que eu não procurava:** nos vídeos de 15 s ou mais, 66% dos que seguraram têm fala de verdade, contra 39% dos que não seguraram (99 de 149; 50 de 129; menos de 0,1% de ser acaso). Pode ser a fala ou o tipo de vídeo que tem fala.

## 6. Confirmação, com uma só previsão (escrita antes)
**Vídeos novos, que ninguém marcou.** Previsão única: os que seguraram dão ao público uma pergunta concreta no primeiro quinto mais vezes que os que não seguraram. **Corte: 5%.** Meta: 80 ou mais de cada lado. Se não der, "pergunta no começo" volta a ser só hipótese.

### Resultado (26/12/2026): confirmou
165 vídeos novos, sorteados e sem rótulo à vista; dois leitores marcaram separados (concordaram em 94%). Tiradas as
músicas e as transcrições ilegíveis, sobraram 136.

| Pergunta concreta no primeiro quinto | Seguraram | Não seguraram | Chance de ser acaso |
|---|---|---|---|
| **Vídeos novos (a confirmação)** | **27%** de 70 | **9%** de 66 | **0,5%** (corte: 5%) |
| Só os em inglês | 27% de 66 | 11% de 54 | 2,1% |
| As duas rodadas juntas | 45% de 134 | 21% de 105 | menos de 0,1% |

A duração média é igual (38 s e 40 s).

**O que diminui a força disto:**
- Ficou abaixo da meta de 80 de cada lado (70 e 66, depois de tirar músicas).
- Na segunda fase, os que não seguraram foram coletados à parte, para completar o grupo. O sorteio é por grupo, não do todo.
- A ficha foi encurtada para duas perguntas, e o texto da pergunta mudou um pouco. Os leitores foram mais duros: 27% contra 61% na
  primeira rodada. Vale a diferença entre os grupos, não a porcentagem solta.
- **73% dos que seguraram não tinham a pergunta.** Ela ajuda; não é obrigatória nem basta.
- São vídeos de gente comum no Snapchat, quase todos em inglês. Não é experimento: não prova que a pergunta *causa* a permanência.

### Olhado depois, sem previsão (só pista)
- **Ponto de interrogação não segura ninguém.** Frase com "?" nas 12 primeiras palavras: 22% contra 19% (acaso). O que
  separa é ficar algo concreto por saber: entre os vídeos **sem** "?", 41% contra 19%.
- **Quem segura fala mais por minuto:** 177 contra 147 palavras (menos de 0,1% de acaso). Pode ser só menos silêncio, não
  fala mais rápida.
- Lidas as aberturas: as que seguraram põem um resultado perto de aparecer ("3 dólares ou o presente misterioso?", "raspa minha
  cabeça por 5 dólares?", "um milhão na conta: vão adivinhar?"). Nas que não seguraram também há pergunta boa ("mortal no
  pogo stick"), o que mostra que só abrir a pergunta não garante.

## 7. Os nossos vídeos têm a peça confirmada? Não (27/12/2026)
Mesma pergunta da ficha do teste 6, nos 37 textos do teste 4 (19 nossos, 18 da Jenny, do Zelva e do Fazendeiro Raiz), misturados e sem dono à vista. Dois leitores novos; concordaram em 95%.
| | Nossos 19 | Eles 18 |
|---|---|---|
| **Pergunta concreta no ar no primeiro quinto** | **5%** (1 vídeo) | **78%** |
| Parte em que a resposta chega (de 1 a 5; 6 é nunca) | **1,1** | **4,2** |

A diferença seria acaso em menos de 0,1% das vezes.
**Por que falhamos:** a abertura "Você sabia que..." já entrega a resposta dentro da própria pergunta, e a frase seguinte fecha o resto ("A explicação está numa palavra: posse").
**Como eles deixam no ar, trechos lidos:** aposta com prazo ("E até sábado eu provo", Fazendeiro Raiz 71; "antes do sol se pôr, é o senhor que vai vim pedir milho aqui", 33); desastre anunciado ("is about to lose a fortune over one dumb decision", Zelva 2); perigo sem saída à vista ("Go get help", Zelva 77); segredo que alguém ainda não sabe ("what she doesn't know is...", Jenny 15).
**O que contradiz e limita:** "O irmão vendeu" e "O caseiro", os nossos melhores, também respondem na abertura: o tema sozinho já levou gente. São canais, idiomas e tamanhos diferentes; é comparação, não prova de causa. Os textos já tinham sido usados no teste 4, então este não é uma confirmação independente.

## 8. A curva do nosso próprio canal (28/12/2026): primeira leitura
13 vídeos com 60 ou mais visualizações, de 29/11 a 27/12 (11 com fala e menos de 90 s). Porcentagem sobre quem começou a assistir. Olhado sem previsão escrita: são pistas, a confirmar nos próximos.

**A. O buraco fica entre 4 e 8 segundos.** Em 9 dos 11, a maior queda do vídeo está aí. É quando a primeira frase acaba. O lugar se repete em todos, então parte disso pode ser do próprio feed; o que muda é o tamanho:
| O que vem depois da primeira frase | Pontos perdidos em 3 s |
|---|---|
| a história continua andando ("Um golpista fez você assinar um papel"; "seu boi foge e você pula a cerca") | 8 a 9 |
| explicação ("A explicação está numa palavra: boa-fé"; "A explicação está...") | 18 e 23 |
| cena de diálogo sem dizer quem é quem (três vídeos bíblicos de 01/12) | 40 a 42 |

**B. Depois dos 10 s, a história segura e a explicação vaza.** De 10 a 50 s: "surdo", de 71% para 56% (15 pontos); "vizinho construiu na sua terra", de 71% para 25% (46 pontos). Os dois tinham os mesmos 71% aos 10 s. O "surdo" é o melhor contra vídeos do mesmo tamanho (0,76; o meio é 0,50).

**C. "Eu sou o Dr. Pelicioni, advogado" espanta.** Nos três vídeos em que deu para medir, a saída dispara nessa hora:
| | Perda por segundo antes | Durante a assinatura |
|---|---|---|
| toda terra que pisasse | 0,1 | 4,3 |
| vizinho construiu | 0,9 | 3,2 |
| surdo | 0,5 | 2,8 |

**O que limita:** poucos vídeos, um canal, temas diferentes. O fim de qualquer vídeo perde gente. B compara só dois vídeos. "Surdo" segura mais e nem por isso teve mais visualização que "toda terra".

**Não deu para testar ainda** a previsão da resposta (seção "A prova que falta"): ela pede 20 vídeos com curva. O plano grátis do Windsor só vê 30 dias, e os vídeos de novembro têm uma ou duas visualizações no período.

## 9. Segunda leitura, com os vídeos de novembro (29/12/2026)
O vidIQ lê a retenção desde novembro (o Windsor só via 30 dias). Entraram três curvas que não estavam na seção 8: o caseiro antigo, o irmão e a novela. Porcentagens sobre quem começou.

**A. "A explicação está em..." confirmada nos quatro vídeos que a usam.** É a frase dita quando o gancho acaba, e a queda vem nela:
| Vídeo | Frase | Pontos perdidos em 3 s |
|---|---|---|
| irmão vendeu | "A explicação está em três palavras: tanto por tanto" | 24 |
| caseiro (novembro) | "A explicação está numa palavra: posse" | 12 |
| os dois da seção 8 | "A explicação está..." | 18 e 23 |
| quando a história continua (seção 8) | | 8 a 9 |

**B. Aos 50 s, a história segura mais, com uma exceção.** Surdo 56%, novela 56%, toda terra 47%, espantalho 39%; os que explicam a lei: irmão 40%, caseiro 34%, vizinho construiu 25%. O espantalho é história e ficou no nível do irmão: história sozinha não basta.

**C. A assinatura falada, confirmada em mais dois:** caseiro e irmão perdem cerca de 5 pontos por segundo em "Eu sou o Dr. Pelicioni, advogado". São 5 de 5.

**D. O que mais acompanha a entrega é o primeiro instante.** Em 22 vídeos do canal, a parcela que passa do primeiro quadro (visualizações engajadas ÷ visualizações) acompanha o total de visualizações (0,64; chance de ser acaso, 0,1%). A porcentagem média assistida acompanha menos (0,41; 6%). Surdo e novela, os que mais seguram, não foram os mais entregues: só 52% e 43% passaram do primeiro quadro; em "toda terra", 64%.
**Limite de D:** análise feita sem previsão escrita; idades e temas diferentes; acompanhar não é causar.

**O caseiro novo ainda não tem curva:** o YouTube não devolve retenção com tão pouca gente. Nada aqui explica por que ele quase não foi entregue.
