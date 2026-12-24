# Teste de movimento desenhado quadro a quadro
Meta: o personagem se mexe com fases desenhadas, em vez de 2 poses balançando. Prévia de 10 s, 24 qps.
1. MESTRE: o desenho aprovado do personagem vai em TODA geração como referência, junto com a ficha (img/f_*.png).
2. FOLHA: `./genc2.sh NOME "LANDSCAPE. ..." ref1 ref2` (Codex, sem custo). Folha 1536x1024 com 4 colunas e 1 linha: 4 fases, corpo INTEIRO em cada coluna, mesma altura, mesma linha de chão, sem encostar na vizinha, fundo verde liso, sem texto, sem grade. A 2ª folha leva a 1ª como referência. Descreva fases ABSOLUTAS (qual pé apoia, onde está cada mão), nunca "o próximo quadro".
3. TRAÇO: nanquim com contorno grosso, igual à ficha. Mesmo rosto, roupa, proporção e cores em todas as fases. Fase que foge é refeita sozinha.
4. RECORTE: use ag3/recorte2.py como base (não coma o contorno). Não use corta.py.
5. REGISTRO: uma escala só para todas as fases; alinhe pelo quadril e pelo chão, nunca pela caixa do recorte. O sobe e desce do corpo fica.
6. SAÍDA: mov/ACAO/00.png em diante, RGBA, todas na mesma tela, personagem com cerca de 1000 px de altura; mov/ACAO/info.json {"q_por_fase":[quadros de tela por fase], "ciclo":true|false}; mov/ACAO/folha.jpg com as fases lado a lado; mov/ACAO/teste.mp4 com 3 s em 24 qps sobre fundo claro.
7. Confira: olhe a folha e pelo menos 12 quadros seguidos do teste. Troca de perna de verdade (esquerda e direita alternam), mãos com 5 dedos, nada piscando de cor ou tamanho.
Não toque em tx/, fr/, cena_*.py: há render rodando. No máximo 1 processo pesado de CPU. Limite: 3 rodadas de geração.
Relatório em até 8 linhas: o que ficou bom, o que ainda falha, com honestidade.
