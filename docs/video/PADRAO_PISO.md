# O piso: o que Zelva, IFNation e Jenny têm sempre (26/12/2026)

> **Detalhe de `BASE.md`** (26/12/2026). Se os dois discordarem, vale a base.

**Correção de 26/12/2026:** duas regras daqui caíram. O canal brasileiro mais parecido com o nosso, com 32 de 34 Shorts acima de 1 milhão, explica o tempo todo, começa com "Se você" e termina com convite (`ANCORA_DESMONTANDO.md`). Vale: explicar **só depois** que o problema apareceu na tela. A régua `conferir_piso.py` serve apenas para história no molde do Zelva.
> Editor: "o nosso padrão é aquilo que foi validado pelo Zelva, pelo IfNation e pela Jenny. Eu quero que você continue trabalhando até conseguirmos fixar os pontos mais relevantes de roteiro e de visual para a gente conseguir bater a barreira de 10.000 visualizações."

`REGRA_OU_OPCIONAL.md` comparou o forte com o fraco **dentro** de cada canal, e quase nada separou. Aqui a pergunta é outra: **o que os três têm em todos os vídeos, fortes e fracos, e nós não temos?** O pior vídeo do Zelva tem 36 mil visualizações.

## Como foi medido
- **Texto:** 45 vídeos (10 Zelva, 6 IFNation, 10 Jenny, 10 brasileiros, 9 nossos), frase por frase, por dois leitores que não sabiam de quem era cada um. Concordaram em 95% das 1.063 frases.
- **Imagem e som:** 90 vídeos, até 60 s de cada, por programa. Dados e contas em `pesquisa-piso/`.

## Roteiro
| O que se mede (mediana) | Zelva | IFNation | Jenny | Brasileiros | **Nossos** |
|---|---|---|---|---|---|
| Frases que explicam | 0% | 5% | 0% | 3% | **61%** |
| Explicação nas 6 primeiras frases | 0% | 0% | 0% | 0% | **83%** |
| Frases em que algo acontece | 74% | 72% | 71% | 92% | **4%** |
| Pergunta a quem assiste e convite | 0% | 0% | 5% | 0% | **22%** |
| Uma pessoa seguida do começo ao fim | 9 de 10 | 6 de 6 | 7 de 10 | 10 de 10 | **3 de 9** |

Os nossos de novembro e o do vizinho são aulas. **Terra pisada, surdo e espantalho já têm história** (59% a 79% de acontecimento), e mesmo assim não passaram de 2.139. Então o texto sozinho não basta.

### As 5 regras de roteiro
1. **Uma pessoa, um problema, do começo ao fim.**
2. **A 1ª frase é alguém fazendo alguma coisa.** Nunca pergunta, nunca "E se", nunca regra.
3. **Cada frase é um acontecimento novo.** Explicação: no máximo 1 frase em 20.
4. **Acabou a história, acabou o vídeo.** Sem pergunta, assinatura nem "me segue" falados.
5. **Fala calma:** 140 a 175 palavras por minuto nos canais de desenho. Três dos nossos quatro novos passam de 200.

## Visual
| O que se mede | Zelva (menor a maior) | Nossos 4 de dezembro | |
|---|---|---|---|
| Quanto a cor muda de cena para cena | 58 a 77 | 43 a 52 | **todos fora** |
| Desenho e detalhe no terço de cima | 2 a 13 | 10 a 18 | 3 de 4 fora |
| Quanto a luz varia | 17 a 44 | 13 a 21 | 2 de 4 fora |
| Palavras por minuto | 148 a 179 | 151 a 213 | 3 de 4 fora |
| Movimento | 15 a 24 | 15 a 21 | já igual |

Os quadrados de novembro ficavam parados em 63% do tempo; o Zelva, em 1%. Esse defeito já foi corrigido em dezembro. **Mais corte e mais movimento não são o que falta.**

### As 5 regras de imagem
1. **A cor conta a história.** Cada momento tem a sua paleta: golpe em laranja, perda em cinza, descoberta em azul, revelação em vermelho. Nunca o mesmo pôr do sol do começo ao fim.
2. **Três cores por quadro.** O personagem é o mais claro e nítido; o fundo é da cor oposta.
3. **Fundo simples, sem traço e um pouco fora de foco.** Uma ou duas coisas, e não a fazenda inteira.
4. **As mãos fazem algo em todo quadro.** Ninguém posando de braços cruzados, ninguém explicando para a câmera.
5. **O lugar muda.** No Zelva, a história anda por vários lugares em 50 s.
Papel e texto na tela só quando são a coisa disputada. Nada de artigo de lei na imagem.

Os itens 2, 4 e 5 são leitura minha das folhas de quadros; o 1 e o 3 foram medidos. **O IFNation e a Jenny não seguem todos:** a cor muda menos neles (49 e 45). O padrão visual é o do Zelva, que é o nosso formato.

## Régua
`python3 tools/video/conferir_piso.py roteiro.json [video.mp4]`: 8 itens de texto e 3 de imagem. Reprovou, não vai ao editor.

## O que isto não garante
- **Ninguém garante 10 mil.** O piso é o que os três têm em comum; quem fracassou fazendo igual não aparece na amostra.
- A diferença entre nós e eles também passa por língua, tamanho do canal, tema e tempo no ar.
- O nosso canal mistura públicos (`REGRA_OU_OPCIONAL.md`), e o roteiro não conserta isso.
- Prova: lote de 8 vídeos no piso. **Funcionou** se a metade passar de 10 mil em 30 dias. Se nenhum passar em 8, o problema não está no roteiro nem no desenho.
