# Fórmula de roteiro para histórias (24/12/2026)

Pedido do editor: tirar de um vídeo de sucesso o padrão de roteiro daqui para a frente, em fórmulas que dão base e deixam espaço para criar.

**Referência:** "What If You Were a God Pretending to Be a Normal Student?", canal IFNation, https://youtu.be/crhAQXO3EdQ. Lido em 24/12/2026: 1.198 s, publicado em 21/12, 408.142 visualizações, 2.462 curtidas, canal com 92.100 inscritos.
**Como foi medido:** transcrição com tempos (Virlo), 3.131 palavras, por código. A posição é a fração do texto; nos pontos conferidos com o tempo real, o desvio foi de até 14 s em 1.198.
**Limites:** é um vídeo só, sem retenção. O download foi bloqueado pelo YouTube, então imagem, câmera e som não foram analisados. A fórmula descreve o que ele faz; não prova que é por isso que funciona.

## 1. As sete fórmulas
`T` = duração em segundos. `p` = posição (0 a 1). O tempo de cada batida é `t = p × T`.

**F1. Relógio das viradas**
| p | Batida | Na referência |
|---|---|---|
| 0 | Cena zero: ação já em curso, com injustiça | a bola no rosto |
| 0,037 | Premissa em uma frase | "você é um deus fingindo ser aluno" |
| 0,045 | Começa a escada | o telefone da amiga |
| 0,194 | Sobe de nível | "então fica maior" |
| 0,357 | Adversário junta as pistas | o homem do terno cinza |
| 0,454 | Ruptura: perde o controle | as janelas explodem |
| 0,504 | Custo íntimo | "o que você é?" |
| 0,532 | Solução errada | apaga a memória do amigo |
| 0,691 | O inocente paga | acusam o amigo |
| 0,799 | Escolha: a saída segura existe e é recusada | "ninguém veria" |
| 0,877 | Revelação em público | "sempre fui eu" |
| 0,920 | Gesto pequeno | a mãe fecha o casaco dele |
| 0,940 | Colheita | o que foi plantado volta |
| 0,996 | Pergunta | "você ia querer?" |

**F2. Escada:** `E(k+1) > E(k)`, sempre. Alcance na referência: 1 pessoa, 1 casa, a escola, a cidade, vários estados, 31 crianças, 50 mil pessoas. Intervalo médio entre degraus: 39 s.
Número de degraus: `N = 3 + 2,3 × ln(T/60)`, no mínimo 3 (dá 10 na referência). O piso de 3 é escolha nossa.

**F3. Preço:** `ganho(k) → preço(k)`. Cada vitória para os outros cobra algo do protagonista logo depois (tira C, tira D, leva a bolada, finge não saber). Degrau sem preço é corte.

**F4. Plantar e colher:** `pares = 1 + 1,33 × ln(T/60)`, no mínimo 1 (5 na referência: 41 inscritos, idade do sol, "me deixa ganhar", carro sem gasolina, bolada). Planta em `p ≤ 0,65`, colhe em `p ≥ 0,94`, com o **sentido trocado** (41 vira 41 milhões). A última cena repete a primeira.

**F5. Contraste do clímax:** `maior escala ÷ menor gesto → máximo`. Trinta mil pessoas de joelhos, e a mãe pergunta do casaco. O maior momento nunca é respondido com outro maior.

**F6. Linguagem:** média de 8 palavras por frase; 73% das frases com até 10; só 2% com mais de 20; 34% falam com "você"; quase nenhum advérbio ou adjetivo forte. Mostra o fato, não diz o que sentir.

**F7. Âncoras de verdade:** 1 fato real com fonte a cada 300 s, posto no momento em que a cena precisa dele. Data ou hora a cada 33 s para o tempo andar sem explicação.

## 2. Pontuação do roteiro (decisão nossa)
`Nota = 2·F1 + 2·F2 + 2·F3 + 2·F4 + 2·F5 + F6 + F7`, cada fator de 0 a 1. Máximo 12, aprovação com 9.
F2 a F5 pesam dobrado por serem a emoção. F6 pesa menos porque **não separou os nossos acertos dos erros**: "O irmão vendeu sem avisar" (quase 9.000) e a viúva (flopou) tiraram 3 de 6 na mesma medida.

## 3. O que é livre
Personagem, lugar, tipo de poder ou problema, adversário, objeto plantado, gesto final e tom. A batida pode andar ±0,05 em `p`.

## 4. O que não entra
- **Os 20 minutos:** o formato longo é dele. A fórmula usa posições, então serve a qualquer duração.
- **Protagonista que é Deus e multidão ajoelhada para ele:** conflita com a linha do editor. Fica só o mecanismo do segredo.
- **Apagar a memória dos outros sem reparo:** na nossa versão, o erro é assumido e consertado em cena.
- **Premissa só aos 44 s:** no curto, vem nos primeiros 5 s (`p` = 0,05).
- **Personagens, falas e cenas dele:** nada se copia.

## 5. Uso por formato
- **História (Arcvalion, bíblica, novela):** fórmula inteira. 90 s é melhor que 60: em 60 s, 11 batidas dão cerca de 5 s cada.
- **Agro:** continua valendo a `AUDITORIA_PADRAO_OURO.md`. Desta fórmula entram F2, F3, F4 e F5. Premissa e lei ficam no gancho.

Ferramenta: `python3 tools/video/formula_roteiro.py plano 90` e `python3 tools/video/formula_roteiro.py medir roteiro.txt 90`.
