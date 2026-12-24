# Padrões do modelo Chuck
Tirados de 16 cenas lidas e assistidas inteiras: 8 de The Big Bang Theory, 7 de Two and a Half Men e 1 de Stuart Fails to Save the Universe (`fichas/`). As falas são citadas em trechos curtos, traduzidos. Copiamos o **mecanismo**, nunca a fala nem o personagem.

## Padrão 1: o personagem é a piada
Cada um tem UM modo fixo de ver o mundo, e a graça sai dele aplicado à situação errada. Ninguém tenta ser engraçado.
- `habilitacao`: discute com a prova do Detran porque quer ajudar o Detran.
- `piloto-irmaos`: o certinho flagra o irmão com uma mulher e só se preocupa com o carro parado atrás do dela.
- `mae`: conta um reator nuclear no galpão com voz de receita.
- `recepcionista`: nega tudo com carinho.
**Contraria:** `segredos`, em que a confusão pesa mais que as pessoas; é a mais difícil de acompanhar.

## Padrão 2: o público sabe antes
A cena entrega o segredo cedo. A risada é esperar a cara de quem ainda não sabe.
- `luminaria`: vemos o dinheiro escondido 50 s antes de o dono perceber.
- `namorada-mae`: garçom, irmão, empregada e público veem; ele não.
- `guardanapo`: sabemos do plano das cestas; ela, não.
- `segredos`: sabemos quem esconde o quê.
**Contraria:** `recrutadora`, que guarda a profissão dele para o fim.

## Padrão 3: a mentira precisa de outra maior
Quem mente é apertado com uma pergunta simples, e a segunda desculpa é pior que a primeira.
- `piloto-irmaos`: "telemarketing" / "que te chama de Homem-Macaco?" / "estou numa lista estranha".
- `charlie-terapia`: "uma taça no jantar" / "quantos jantares hoje?" / "três... até agora".
- `luminaria`: para reclamar do dinheiro, ele teria de confessar que tinha.
- `catedra`: "vim homenagear o professor... como é mesmo?"

## Padrão 4: frase longa, resposta curta
Discurso grande de um lado, uma a quatro palavras do outro. O tamanho é a piada.
- `recrutadora`: 13 s de fala solene / "Não."
- `habilitacao`: 25 palavras de física / "tá, e com 17?"
- `sobrinho`: "vocês me superestimam" / "erro meu".
- `catedra`: "amigos são para sempre" / "o cargo também".

## Padrão 5: a palavra que vira fica no fim
A informação que muda tudo é a última da frase ou da lista.
- `charlie-terapia`: bebida, jogo... "ou eu com a melhor amiga dela".
- `mae`: "o ingrediente secreto? Amor." / "Banha."
- `piloto-irmaos`: ameaça, ameaça, "eu te amo, Homem-Macaco".
- `terapia-irmaos`: a lista de perdas do irmão termina ofendendo a doutora.

## Padrão 6: três lances, e o terceiro muda
Dois iguais criam a regra; o terceiro quebra, encolhe ou exagera. Passou de três, troca o assunto.
- `recrutadora`: "Não"; digita e "Não"; "você nem digitou" / "nem precisava".
- `catedra`: triste, contente... e a terceira ele erra.
- `elevador`: a mesma escada três vezes, e o casal já está embaixo.
- `habilitacao`: a placa volta duas vezes; na última são só quatro palavras.

## Padrão 7: a volta, na boca de outro
Uma frase ou objeto do começo retorna quando parecia esquecido. É mais forte quando vem de quem não devia saber, e volta menor.
- `piloto-irmaos`: o apelido volta 4 minutos depois, da varanda.
- `namorada-mae`: o garçom repete a frase do cliente; o menino fecha com a ofensa que recebeu.
- `sobrinho`: "não aguento três meses" passa do tio para o menino.
- `mae`: o filhote de veado volta em "você não caça, né?".

## Padrão 8: tom pequeno para coisa enorme (e o contrário)
Contar a desgraça como recado, ou tratar bobagem como tragédia.
- `piloto-irmaos`: "nada de mais... perdi a vontade de viver".
- `elevador`: elevador consertado é "um pesadelo".
- `sogro`: "meu pai também quis atirar na TV... aí atirou".
- `mae`: o homem do governo explicou "com muito jeito".

## Padrão 9: gesto e silêncio fazem a maior risada
O ponto alto quase não tem palavra. Depois dele, a cena espera.
- `guardanapo`: ele volta com todas as cestas; depois, o abraço.
- `luminaria`: 45 s sem fala ao achar o dinheiro; 7 s de espera pelo grito.
- `terapia-irmaos`: as pancadas com o bastão de espuma.
- `namorada-mae`: a mesma roupa em outra cor.

## Padrão 10: uma pessoa sensata em cena
Alguém calmo olha, mede o absurdo e dá a resposta seca. É por ela que o público ri.
- `recrutadora`: a atendente ganha todas sem levantar a voz.
- `charlie-terapia`: a doutora pergunta baixo, e ele se entrega.
- `guardanapo`: "só estou te dando o guardanapo".
- `habilitacao`: o balcão não se abala.

## Padrão 11: por baixo tem um desejo sério
A cena trata de uma dor verdadeira. A piada abre caminho, e às vezes para por 3 a 5 s.
- `sogro`: o genro quer ser aceito; o outro nunca tomou uma cerveja com o pai.
- `charlie-terapia`: "quantos amigos você tem?"
- `guardanapo`: o frio que aprende a abraçar.
- `terapia-irmaos`: a raiva engolida por anos.

## Padrão 12: acaba no alto, sem lição
A última fala é curta, de quem não aprendeu ou de quem só assistia. Ninguém explica a moral.
- `habilitacao`: "Gabaritei."
- `luminaria`: "vou acender o charuto com uma de cem".
- `segunda-opcao`: os dois casais voltam correndo do blefe.
- `namorada-mae`: "quem me chama de lento?"

# Conferência com números (feita depois da leitura)
Risada da plateia medida no som, nas 15 cenas com plateia (`mede.py`). É medida automática: risada curta por baixo da fala pode escapar, e efeito sonoro pode entrar.

| Medida | Mediana | Faixa mais comum |
|---|---|---|
| Primeira risada | 8 s | 7 a 9 s |
| Risadas por minuto | 7 | 6 a 8 |
| Palavras entre uma risada e outra | 14 | 11 a 18 |
| Palavras da fala que faz rir | 7 | 5 a 8 |
| Duração da risada (pausa) | 1,6 s | 1,6 a 2 s |
| Maior trecho sem risada | 28 s | 19 a 30 s |

**O que os números confirmam:** a frase que faz rir é curta (padrões 4 e 5) e a pausa existe em toda cena (padrão 9). **O que eles não dizem:** se a piada é boa.
