# Sistema: da ideia ao storyboard

Junta três coisas: a dor provada (`../SISTEMA_IDEIAS.md`), o formato (`../FORMULA_ROTEIRO.md`) e o ritmo medido aqui.
Só princípios. **Nada de roteiro, personagem, imagem ou cena da Jenny.**

## Especificação do roteiro curto (45 a 60 s)
| Parte | Posição | Regra | Base |
|---|---|---|---|
| Gancho | até 3 s | a premissa inteira em uma frase | hábito medido |
| Antecipação | até 7% | mostra o que está em jogo | hábito medido |
| Obstáculos | um a cada 8 a 12 s, sem buraco de mais de 15 s | cada um piora o anterior; ligação por "mas" ou "então" | **associado ao desempenho** |
| Meio (50 a 60%) | obrigatório | um problema novo aqui; é onde os fracos param | mapa temporal |
| História B | 3 aparições ou mais | uma relação, com resposta própria no fim | associada |
| Resposta | 87 a 95% | responde à pergunta do gancho | hábito medido |
| Sobra | até 4 s | no nosso caso, pergunta e assinatura | hábito medido |

Medir: `python3 tools/video/ritmo_obstaculos.py falas.json` (alvo de 6 por minuto; mínimo 4) e depois `formula_roteiro.py conferir`.

## Especificação da imagem curta
| Item | Regra | Base |
|---|---|---|
| 1º quadro | a situação se entende sem som, com o objeto da ideia já em cena (81% dela) | associação fraca |
| Pontos de foco | até 3 | hábito medido |
| Texto na tela | cerca de 3 palavras por vez | hábito medido |
| Cor e brilho | os que a história pedir | sem associação |
| Obstáculo | cada um muda a imagem: lugar, tamanho ou objeto | hipótese nossa |
| Ritmo de corte | **sem dado**; siga o nosso padrão de plano | indisponível |

## Prompt 1: gerador de ideias
```
Tema: {tema}. Público: {público}.
1. Liste 5 dores com prova: busca real no autocomplete e 3 perfis em que o assunto estourou. Sem prova, escreva "sem prova".
2. Para cada dor, leia comentários e escreva a briga: lado A e lado B, os dois com razão.
3. Gere 100 premissas em uma frase. Proibido copiar criador, personagem ou cena existente.
4. Dê 0, 1 ou 2 em: obstáculos que a ideia gera sozinha (escreva 4; se não conseguir, 0), personagem próximo com papel, 1º quadro claro sem som, fácil para uma criança, novidade, dor provada, briga justa.
5. Elimine as que têm 0 em obstáculos ou menos de 2 em 1º quadro.
6. Nota = soma ponderada (0,40; 0,33; 0,23; 0,25; 0,26; 0,23; 0,23) sobre o máximo, em 100. É prioridade, não previsão.
7. Das 10 melhores: 5 ganchos cada, 2 formas de antecipar o fim e 2 desfechos. Escolha uma combinação e diga por quê.
```

## Prompt 2: gerador de roteiro
```
Premissa: {premissa}. Duração: {segundos}. História B: {relação}. Fatos com fonte: {fatos}.
Antes de escrever: liste os obstáculos em escada (N = duração / 10), cada um causado pelo anterior.
Tabela: início em s | fim | voz | fala | função | obstáculo (0, 1, 2) | história B (sim ou não) | o que muda na imagem.
Regras: premissa até 3 s; problema novo entre 50 e 60%; nenhum trecho de mais de 15 s sem problema novo; resposta entre 87 e 95%; frases de até 10 palavras em 70% dos casos; ligar fatos por "mas" ou "então".
Não invente fato, lei ou número. Falta fonte: escreva "falta fonte".
No fim: obstáculos por minuto, maior trecho vazio e aparições da história B.
```

## Prompt 3: gerador de storyboard
```
Roteiro: {tabela}. Para cada fala: plano (fechado, médio, aberto), ângulo, o que se move, o que mudou desde o quadro anterior, quando a imagem entra em relação à fala (antes, junto, depois) e a função (antecipar, confirmar, contrastar, provocar, resolver).
1º quadro: descreva para quem está sem som. Até 3 pontos de foco e o objeto da ideia em cena.
Cada obstáculo muda lugar, tamanho ou objeto. Nada passa na frente do personagem. Câmera não gira em volta de figura plana.
```

## Demonstração no agro
`IDEIAS-100.md` tem 100 premissas; 18 foram eliminadas por não se entenderem no 1º quadro. Ganchos para três reservas:

**E se a casa do pai só abrisse com todos os irmãos juntos?** Obstáculos: um irmão mora longe, outro não fala com ninguém, o terceiro vendeu a chave, chega o comprador.
1. E se a casa do seu pai só abrisse com todos os irmãos na porta?
2. A chave gira, e nada: falta um irmão.
3. São quatro irmãos, uma porta e onze anos sem se falar.
4. O comprador está no portão. A casa não abre.
5. Você bate, empurra, arromba. A porta só pergunta: cadê os outros?

**E se a foto da família apagasse quem vendeu a parte dele?**
1. E se a foto da família apagasse quem vende a terra?
2. Seu irmão assina, e some do retrato.
3. A foto tinha seis pessoas. Hoje tem duas.
4. Você jura que não vendeu. A sua mão já sumiu.
5. A sua mãe olha o retrato e pergunta: quem ficava aqui?

**E se o irmão que foi embora sentisse o cansaço do que ficou?**
1. E se quem foi embora sentisse o cansaço de quem ficou?
2. São quatro da manhã na cidade, e as suas mãos doem de ordenha.
3. Na reunião, você cai de sono. Lá na roça, seu irmão tirou leite.
4. O médico não acha nada. A sua mãe acha.
5. No domingo, o cansaço para. E isso assusta mais.

## Vídeo longo (8, 12, 20 e 30 min): **hipótese**
**Não multiplique o ritmo do Short.** Nos cinco vídeos de 19 min medidos em `../FORMULA_ROTEIRO.md`, há um degrau novo a cada 23 a 40 s, contra um obstáculo a cada 12 s no Short. O longo respira de 2 a 3 vezes mais.

| | 8 min | 12 min | 20 min | 30 min |
|---|---|---|---|---|
| Degraus grandes, N = 3 + 3,6 × ln(min) | 10 | 12 | 14 | 15 |
| Capítulos | 4 | 5 | 6 | 7 |
| Pares de plantar e colher, 1 + 2 × ln(min) | 5 | 6 | 7 | 8 |
| Virada (37%) | 2:58 | 4:27 | 7:25 | 11:08 |
| Fundo (71%) | 5:38 | 8:28 | 14:06 | 21:09 |
| Palco (77%) | 6:09 | 9:13 | 15:22 | 23:02 |
| Gesto (91%) | 7:17 | 10:55 | 18:12 | 27:18 |

- **Gancho global:** a premissa inteira em até 30 s, com o fim antecipado.
- **Cada capítulo é um Short por dentro:** pergunta própria, 2 ou 3 degraus, resposta parcial que abre a próxima.
- **História B atravessa tudo** e se resolve depois da A.
- **Validação:** posições e degraus vêm de 5 vídeos de um canal, todos perto de 19 min. Para 8, 12 e 30 min é extrapolação. Capítulos e troca de imagem não têm dado. Antes de usar como regra, medir 20 vídeos longos do nosso tipo.

## Antes de mostrar o roteiro: leitura às cegas
Dois leitores sem contexto (um como o público, outro como editor duro) leem só as falas, sem saber qual é a versão nova, e dizem: o que entenderam, onde passariam, o que se contradiz, se adivinharam o fim. Corrija o que os dois apontarem.
Perguntas que derrubam roteiro: o que o protagonista quer está dito até a 3ª fala? Cada problema causa o próximo? O final estava plantado? A mágica segue a mesma regra até o fim?

## Protocolo de teste nos nossos vídeos
1. **Antes de postar**, anote: obstáculos por minuto, maior trecho vazio, história B (sim ou não), nota da ideia e a aposta (acima ou abaixo da mediana).
2. **Mude uma coisa por vez.** Primeiro teste: 6 ou mais obstáculos por minuto contra 4.
3. **Com 7 dias e 30 dias**, anote visualizações, retenção média, "viu ou passou" e compartilhamentos.
4. **Desempenho = visualizações ÷ mediana dos nossos 10 vídeos vizinhos**, na mesma rede.
5. **Só conclua com 20 vídeos.** Com o tamanho de efeito daqui (0,40), 20 ainda é pouco para certeza; 46 dariam 80% de chance de enxergar.
6. **Repostagem:** troque só o gancho e compare com a queda típica de 8,6 vezes. Uma segunda postagem fraca não prova que o gancho novo é pior.
