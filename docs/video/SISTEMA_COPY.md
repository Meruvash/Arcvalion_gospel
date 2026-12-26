# Sistema de copy que funcionou (para levar a qualquer sessão)

> **Histórico (26/12/2026).** Não use as regras de roteiro daqui. Vale `BASE.md`, que diz o que ficou e o que caiu (seção 15).


Pedido do editor em 23/12/2026: juntar num arquivo só o sistema de roteiro e gancho dos vídeos aprovados e bem vistos. Este é
o resumo; o detalhe está em `PADRAO_CASEIRO.md`, `AUDITORIA_PADRAO_OURO.md`, `PAUTA_AGRO.md`, `DIRECAO_ARTISTICA.md` e
`DIRECAO_MOTION.md`. As ferramentas estão em `tools/video/agro-arte/`.

## 1. Resultados (números informados pelo editor)

| Vídeo | Resultado | Molde do gancho | Palavra-chave |
|---|---|---|---|
| O irmão vendeu sem avisar | quase 9.000 (20/11) | você sabia | tanto por tanto |
| O vizinho mudou a cerca? | 5.000 (01/12) | pergunta + resposta seca | ano e dia |
| O caseiro e o vizinho | 2.200 (17/11) | você sabia | posse |
| O irmão vira dono da herança? | cerca de 2.000 (20/11) | molde do ouro | sem chave |
| O vizinho fechou a estrada? | "um sucesso", sem número | ordem contrária | servidão |
| A porta e o porteiro (EUDR) | quase nada | número de mercado | siglas |
| O banco leiloa a sua fazenda sem juiz? | não distribuído no YouTube | mito × ameaça | tinha vídeo de terceiros |
| Comprou a terra e não é dono? | fraco | condição longa | registro |
| Seu pai morreu: sua mãe pode vender a fazenda? | flopou | ordem contrária | meação |
| Terra arrendada: pode perder a área? | sem retorno ainda | imagina | perda do imóvel |

**Limite:** são poucos vídeos e não temos retenção nem tempo assistido. As causas abaixo são hipóteses tiradas da comparação dos
roteiros, não prova. A mais importante: **o que separa sucesso de fracasso é o roteiro**; todos os vídeos, até os fracos,
passavam no teste técnico de imagem.

## 2. O que os que deram certo têm em comum
1. **Uma pessoa próxima** (irmão, vizinho, caseiro) nas 8 primeiras palavras.
2. **Algo que é de quem assiste, em risco de perda:** "sua fazenda", "sua terra". Não um prejuízo menor.
3. **Virada dentro da 1ª frase:** desfaz o que todos acham e abre uma ameaça ou um poder novo.
4. **Adversário de fora e concreto:** o estranho, o vizinho. Nunca banco, órgão ou família contra família.
5. **Uma palavra-chave na fala 2,** fácil de repetir no balcão.
6. **Prazo ou escada de números** (180 dias; ano e dia; 15, 10, 5 anos).
7. **Pergunta final sobre alguém da vida de quem assiste.**
8. **Tom de indignação,** não de aula nem de luto.

## 3. Estrutura de 10 falas (160 a 195 palavras, 50 a 62 s)

| Fala | Trabalho | Molde |
|---|---|---|
| 1 | Gancho: pessoa + bem seu + virada. Até 30 palavras, sem sigla nem número | um dos 5 moldes abaixo |
| 2 | Palavra-chave, em até 10 palavras | "A explicação está em três palavras: ano e dia." |
| 3 | A regra em linguagem de conversa; a pessoa da fala 1 volta | "Se o vizinho acabou de avançar…" |
| 4 | A prova | "A lei diz…" ou "O Código Civil diz…" |
| 5 e 6 | Segunda revelação e o número | "…em até 180 dias." |
| 7 ou 8 | A virada, sempre com "Agora," | "Agora, cuidado:…" / "Agora, o lado que pouca gente conta:…" |
| 9 | Pergunta sobre a vida de quem assiste | "Na sua família, alguém já…?" |
| 10 | Fecho: quem fala + moral sobre tempo ou omissão + convite | "Eu sou o Dr. Pelicioni, advogado. Em X, prazo perdido não volta. Me segue pra…" |

A fala 1 não responde ao próprio gancho: a resposta completa só chega depois da fala 4.

### Os 5 moldes de gancho (não repetir o mesmo em dois vídeos seguidos)
1. **Você sabia:** "Você sabia que [pessoa] não pode…, mas [estranho] pode?"
2. **Pergunta + resposta seca:** "[Pessoa] mudou a cerca pra dentro da sua terra? Pode desfazer. Mas só se for logo."
3. **Ordem contrária:** "[Pessoa] fechou a sua estrada? Não arrebenta a porteira. A lei pode estar do seu lado."
4. **Suspense:** a ameaça e, em seguida, a causa escondida: "E tudo por causa de uma assinatura."
5. **Imagina:** "Imagina: você plantou a safra inteira e mesmo assim pode perder a área."

### Capa, título e legenda
- **Capa:** 2 a 4 palavras em pergunta, com pessoa e verbo de perda ("O VIZINHO MUDOU A CERCA?"), etiqueta amarela com o tema.
- **Título:** a pergunta da capa + a virada, com a pergunta nos primeiros 50 caracteres.
- **Legenda do post:** repete o gancho, 2 parágrafos curtos, a pergunta da fala 9 e as fontes.

## 4. Processo
1. **Tendência primeiro:** autocomplete do Google e do YouTube, vídeos fortes no Virlo e notícias da semana. O tema sai daí, nunca só
   do rodízio.
2. **Cinco pautas candidatas** com nota no Crivo do Caseiro (12 ou mais de 16), sem repetir ângulo de vídeo que foi mal.
3. **Fonte primária lida,** com link e data. Nada inventado.
4. **Roteiro e auditoria:** `python3 tools/video/agro-arte/auditar_roteiro.py falas.json` (21/23 ou mais).
5. **Dois quadros de estilo** com o roteiro, e **espera da aprovação do editor.**
6. **Produção, crivos e entrega** com link direto (`GUIA_SESSAO_NOVA.md`, seções 4 a 6.1).

## 5. Imagem que acompanhou os acertos
- **Abertura ao ar livre,** paisagem viva, com o objeto da disputa no foco. Nada de papel, mesa ou interior.
- **Pintura animada em código,** quadro completo: foco nos terços, linhas que conduzem, 4 planos, luz com direção, paleta única.
- **Todo movimento tem função** (localizar, revelar, comparar, transformar, medir, causa e efeito, enfatizar). Uma coisa por vez.
- **Mapa ou 3D só para espaço com informação,** até cerca de 12 s.
- **Fecho no mesmo quadro da abertura,** transformado (cerca torta → cerca no lugar).
- **Legenda** de até 3 palavras, preta sobre amarelo, no tempo da fala.
- **Código de referência:** `cenas/sv_scenes.js` e `montar_exemplo_servidao.py` (servidão); `cenas/dv_scenes.js` e
  `montar_exemplo_cerca.py` (cerca).

## 6. O que derrubou vídeo
- Abrir com órgão, sigla, país, percentual ou número de mercado.
- Abrir com documento ou em interior; luto na 1ª frase; família contra família; 24 s de mapa (tudo junto na viúva).
- "Verdade" que já é ditado conhecido; vídeo de uma ideia só; pergunta final de sim ou não.
- Imagem de terceiros; gente gerada por IA deformada.
- Mudar várias coisas ao mesmo tempo. **Uma variável nova por vídeo.**

## 7. Os roteiros que deram certo, na íntegra

### O irmão vendeu sem avisar (quase 9.000)
1. "Você sabia que, se o seu irmão vender a parte dele da fazenda da herança pra um estranho sem te avisar, você pode tomar o negócio pra você?"
2. "A explicação está em três palavras: tanto por tanto."
3. "Enquanto a herança não é dividida, a fazenda é de todos os irmãos juntos, como num condomínio."
4. "E o Código Civil diz: um herdeiro não pode vender a parte dele a um estranho, se outro herdeiro quiser pagar o mesmo preço."
5. "Se ninguém te avisou, você pode depositar o mesmo valor e ficar com a parte vendida, em até 180 dias."
6. "E tem mais: nenhum irmão pode arrendar ou emprestar a fazenda pra um estranho sem o acordo dos outros."
7. "Agora, o lado que pouca gente conta: se a fazenda não pode ser dividida e vocês não chegam a um acordo, ela pode ser vendida, e o dinheiro repartido."
8. "E mesmo nessa venda, em condições iguais, irmão tem preferência sobre estranho."
9. "Na sua família, alguém já vendeu parte da herança sem avisar?"
10. **Dr. Pelicioni:** "Eu sou o Dr. Pelicioni, advogado. Em herança de fazenda, prazo perdido não volta. Me segue pra proteger o que é da sua família."

### O vizinho mudou a cerca? (5.000)
1. "O vizinho mudou a cerca pra dentro da sua terra? Pode desfazer você mesmo. Mas só se for logo, senão o relógio vira contra você."
2. "A explicação está em três palavras: ano e dia."
3. "Se o vizinho acabou de avançar, a lei deixa você se defender com as próprias forças, contanto que seja logo e só no indispensável."
4. "A lei diz: entrando na Justiça em até um ano e um dia, o juiz pode mandar devolver a área no começo, até sem ouvir o vizinho."
5. "Depois de um ano e um dia, o direito continua, mas o processo vai pelo caminho comum, sem aquele rito rápido."
6. "E não adianta ele dizer que é dono: na briga pela posse, isso não impede a sua volta."
7. "Se o marco da divisa sumiu, o vizinho é obrigado a demarcar com você, dividindo a despesa."
8. "Agora, cuidado: divisa confusa e ninguém provando a posse? O pedaço em briga pode ser dividido ao meio."
9. "Na sua região, alguém já viu a cerca da divisa andar sozinha?"
10. **Dr. Pelicioni:** "Eu sou o Dr. Pelicioni, advogado. Na cerca da divisa, cada dia de espera conta contra você. Me segue pra proteger a sua terra."

### O caseiro e o vizinho (2.200)
1. "Você sabia que o caseiro que mora há vinte anos na sua fazenda não pode ficar com ela, mas um estranho que entra num pedaço dela pode?"
2. "A explicação está numa palavra: posse."
3. "O caseiro cuida da terra em nome do patrão. Pra lei, ele é detentor, não possuidor."
4. "O Código Civil diz que detentor é quem conserva a posse em nome de outro, cumprindo ordens dele. E só quem possui como dono pode pedir usucapião."
5. "O mesmo vale pra quem usa a sua terra por favor seu: permissão e tolerância não geram posse."
6. "Agora, quem entra num pedaço da sua terra, cerca, planta e age como dono, sem ninguém se opor, começa a contar tempo pra virar dono."
7. "São quinze anos, ou dez se ele morar ali ou produzir."
8. "E se ele não tiver outro imóvel, morar e produzir numa área de até cinquenta hectares, bastam cinco anos."
9. "Tem alguém usando um pedaço da sua terra sem você dizer nada?"
10. **Dr. Pelicioni:** "Eu sou o Dr. Pelicioni, advogado. Na usucapião, ficar calado conta tempo contra você. Me segue pra proteger o que é seu."

### O vizinho fechou a estrada? (sucesso)
1. "O vizinho fechou a estrada que você usa há anos pra chegar na sua fazenda? Não arrebenta a porteira. A lei pode estar do seu lado."
2. "A explicação está numa palavra: servidão."
3. "Se o caminho pela terra do vizinho é usado há muito tempo e tem marca visível, como cascalho ou ponte, a lei protege quem passa."
4. "A lei diz que o dono do terreno não pode atrapalhar de modo algum o uso legítimo da servidão."
5. "E quem usa esse caminho visível sem ninguém contestar pode registrar o direito de passar: dez anos com documento, vinte sem."
6. "E se a sua fazenda não tem nenhuma outra saída pra estrada, o vizinho é obrigado a deixar você passar."
7. "Agora, cuidado: nesse caso de terra sem saída, a lei manda pagar uma indenização ao vizinho."
8. "E quem tem a servidão pode pedir na Justiça que o caminho seja reaberto, mesmo sem registro no cartório."
9. "Na sua região, alguém já teve a passagem fechada pelo vizinho de uma hora pra outra?"
10. **Dr. Pelicioni:** "Eu sou o Dr. Pelicioni, advogado. Na servidão de passagem, o tempo de uso conta a seu favor. Me segue pra proteger a sua terra."

## 8. Levar para outro tema (ex.: o jogo Arcvalion)
Adaptação ainda **não testada**: use como ponto de partida e meça.
- **Pessoa próxima** vira um personagem que se reconhece em 1 segundo (o purificador, o último guarda).
- **O bem em risco** vira algo que o espectador sente como dele: a vila, a última casa, a escolha da jogada.
- **O adversário de fora** é a bruma, o vulto.
- **A palavra-chave** é o nome da mecânica, numa palavra.
- **O prazo** vira contagem visível: turnos, casas que faltam.
- **A pergunta final** pede uma decisão: "Você salvava a igreja ou a ponte?"
- **O que não migra:** o fecho do Dr. Pelicioni, a prova em lei e o público do agro. No jogo, nada de prometer recurso que ele não tem.
- O 1º teste em Three.js está em `Meruvash/elite-boardgamers`, ramo `claude/webdoc-ai-studio-research-fvo7ty`, pasta
  `prototipos/arcvalion/reels/`.

## 9. Codex e OpenAI (testado em 23/12/2026)
O ambiente "Default" do editor tem `OPENAI_API_KEY`. Testado: `codex exec` respondeu e a conta lista `gpt-5.3-codex` e os modelos
`gpt-image-2.5` e `gpt-image-2.6`. A geração de imagem não foi testada.
```sh
mkdir -p ~/codex && cd ~/codex && npm init -y && npm i @openai/codex     # testado com a 0.180.0
CODEX_API_KEY="$OPENAI_API_KEY" ./node_modules/.bin/codex exec -m gpt-5.3-codex -s read-only --skip-git-repo-check "tarefa" </dev/null
```
- **Gasta crédito da API do editor.** Diga o custo estimado e peça o OK antes de gerar imagens ou rodar tarefas longas. Em 28/10/2026 ele
  desligou a geração de imagem paga nas resenhas do Elite; aquela trava continua valendo lá.
- Nunca imprimir nem gravar a chave.
