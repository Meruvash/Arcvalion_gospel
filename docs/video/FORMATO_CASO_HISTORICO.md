# Caso histórico de terra: o formato que se afasta da "persona de IA" (25/12/2026)

> **Detalhe de `BASE.md`** (26/12/2026). Se os dois discordarem, vale a base.

**Corrigido em 26/12/2026.** O editor apontou que o caso do Pará largava o que estava sendo construído. Vale o que diz a regra do YouTube e o cuidado com voz e assinatura. **Não vale mais** a parte que tirava o Dr. Pelicioni da história e suspendia "sem o advogado não se resolve": ele continua na história, agindo, sem explicar lei a quem assiste. Roteiro atual: `roteiros/um-real.md`.
> Editor: "não vamos interpretar a lei, nós vamos dar informações"; "Acredito que informação histórica fique melhor"; "A gente tem que se posicionar como um especialista que resolve problemas. Mas temos que nos distanciar dessa restrição do personagem"; "é a minha voz e sou eu".

**Regra do editor, 26/12/2026:** o Dr. Pelicioni age na história, sem explicar nem aconselhar, nem dentro da cena. Quem quiser conselho procura o editor no Instagram.

## O que a regra diz (lida na página do YouTube em 25/12/2026)
Vale para canais que usam "AI-generated personas to deliver information on sensitive topics", o que inclui "any content that presents itself as a human expert providing advice" sobre saúde, assuntos jurídicos, finanças ou política. Exemplo que não monetiza: "AI personas giving legal advice or interpreting laws". Fonte: https://support.google.com/youtube/answer/1311392?hl=en
- **Trata de monetização**, do canal inteiro. Não achamos fonte dizendo que corta a entrega.
- **Só chamar de jornalístico não resolve:** a regra fala em "entregar informação". O que afasta é não haver um especialista de IA.
- **A mesma página cita como permitido** usar IA para um personagem e uma história criados por nós, com enredo próprio.
- **Ninguém garante a decisão deles.** Este sistema diminui o risco; não zera.

## O sistema: três papéis que não se misturam
| Papel | Quem faz | Pode | Não pode |
|---|---|---|---|
| **A história** | desenho e narração | contar o que aconteceu, com data, lugar e fonte | dizer o que a lei manda ou o que a pessoa deve fazer |
| **Os personagens** | desenho | viver a história: quem engana, quem perde, quem descobre | ser advogado, doutor ou juiz que explica. O Dr. Pelicioni desenhado não entra neste formato |
| **O especialista** | Wan Anderson de verdade | assinar, comentar o caso, aparecer com o próprio rosto | ser trocado por desenho ou rosto de IA |

## Onde o especialista aparece
1. **Voz:** gravada por ele no celular, uma leitura por roteiro. É o passo mais forte: voz clonada é gerada por IA, mesmo sendo a dele, e é o ponto que um revisor poderia questionar. Também acaba com o problema de pronúncia.
2. **Descrição do canal e de cada vídeo:** nome real, "advogado", número da OAB, e "Eu narro e assino. Os desenhos são ilustração".
3. **Comentário fixado, escrito por ele:** o que ele, como profissional, viu naquele caso. Uma pergunta, sem oferta de serviço nem promessa (Provimento 205/2021 da OAB).
4. **De vez em quando, o rosto dele** por poucos segundos, ou um vídeo inteiro. Conselho e explicação da lei só aqui.

A autoridade vem do olhar: escolher o caso certo e mostrar a pista que ninguém viu. O público conclui sozinho que ele entende do assunto.

## Semáforo das frases
| | Exemplo |
|---|---|
| **Verde: aconteceu** | "Eles puxam a lista de antigos donos. Carlos Medeiros." |
| **Amarelo: regra geral, só na boca dele de verdade** | "A lei diz que..." |
| **Vermelho: conselho, nunca em voz ou rosto de IA** | "Você deve...", "Procure...", "Sua terra pode..." |

Conferência: `python3 tools/video/checar_persona.py roteiro.json`. Ela reprova conselho, explicação da lei, personagem especialista e fala sem fonte.

## Por que combina com o que funciona
- É o molde do **Zelva**: história real, narrada, em desenho. O pior dos 22 vídeos estudados tem 36 mil visualizações.
- Cumpre as duas regras de `REGRA_OU_OPCIONAL.md`: terra que se vê e primeira frase sem lei.
- **Risco:** virar aula de história. No YouTube, vídeos que explicam grilagem ficaram abaixo de 65 mil; os da revolta de 1957, abaixo de 35 mil. Contar um caso, nunca explicar um tema.
- Diálogo inventado não entra: é caso real.
- Cada caso tem enredo próprio. O YouTube também não paga a mesma situação repetida com o mesmo fim.

## Casos para o lote
| Caso | A imagem | Fonte | Estado |
|---|---|---|---|
| **O dono que não existia** (Pará, 1975) | terno e chapéu sem ninguém dentro, vendendo terra | Incra; ((o))eco | roteiro pronto |
| **O dia em que os colonos tomaram a cidade** (Paraná, 1957) | 6 mil colonos rasgando os papéis da companhia na rua | Tribuna do Paraná; IBGE | lida uma fonte; falta a segunda |
| **A caixa de grilos** | papel novo que sai velho da caixa | Incra, que apresenta como tradição ("Diz a história") | contar como tradição, não como fato |
| **A empresa dona de uma Bélgica e uma Holanda** (Xingu) | dois países dentro de uma fazenda | Incra | falta saber como terminou |
