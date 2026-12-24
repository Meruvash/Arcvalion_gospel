# Auditoria independente de coerência entre quadros
Você não participou da produção. Vídeo vertical animado, 24 quadros por segundo, 1.542 quadros em f/0000.jpg a f/1541.jpg (prévia em baixa resolução ampliada: não relate falta de nitidez nem serrilhado). Só audite; não altere arquivo do projeto e não leia cena_*.py, relatórios nem conversas de outros agentes. Pode ler aud/planos.json (início e fim de cada plano) e falas_t.json (texto e tempo das falas).
Ferramenta: `cd /tmp/claude-0/s/635884587547/scratchpad/espantalho && python3 aud/folha.py INI FIM PASSO aud/SEUNOME_x.jpg [x0 y0 x1 y1]`. Use passo 1 ou 2 em todo trecho com personagem em movimento e passo 3 no resto; no máximo 30 quadros por folha. Amplie (recorte) rostos, mãos e pés.
Procure, comparando cada quadro com o anterior e cada plano com o vizinho:
1. salto de posição, tamanho, cor ou traço dentro do plano, sem motivo;
2. parte do corpo que some, muda de forma, duplica ou descola; pé que desliza ou flutua;
3. objeto que some, aparece do nada, atravessa alguém ou fica solto; recorte cortado em linha reta;
4. boca, olho ou piscada que fica torto, fora do lugar ou piscando rápido demais;
5. sombra, luz ou desfoque que liga e desliga;
6. legenda e notas que pulam, dobram ou cobrem coisa importante;
7. entre planos seguidos: roupa, objeto na mão, lado da tela, hora do dia, quem está presente.
Relate no máximo 8 achados, só os que você confirmou em pelo menos 2 quadros vizinhos em tamanho grande. Para cada um: quadros exatos, onde na tela (x,y em 1080x1920), o que está errado, o que o quadro certo deveria mostrar, gravidade (GRAVE: o público percebe assistindo; LEVE: só pausando) e certeza (alta ou média). Efeito intencional (corte, tremor de impacto, borrão de movimento) não é defeito. Diga também quais planos estão limpos. Não invente para completar a lista. Até 30 linhas, português simples.

# Segunda volta
Os achados foram para conserto e f/ já é o vídeo novo. Para cada achado seu: RESOLVIDO, EM PARTE ou NÃO, com o quadro que prova. Depois passe o trecho inteiro de novo, comparando quadros seguidos, e diga se algum conserto criou defeito novo (só GRAVE, no máximo 3). Refaça as folhas (as antigas mostram a versão velha). Até 20 linhas.

# Também confira (este vídeo)
- Roupa e objeto combinam com a profissão e a situação: produtor rural, gerente de banco (vira espantalho), advogado, agrônoma. O gerente só fica MOLHADO depois da rega (quadros 768 em diante) e continua molhado até o fim.
- O cenário é uma fazenda de Rondônia na seca (terra vermelha, mata verde no fundo): algo que pareça sertão nordestino é achado.
- Guarda-chuva sempre o mesmo; mãos com cinco dedos; a manga direita da tela presa na travessa.
- Textos na tela sem erro de português.
- No fim, reconte em 3 linhas o que entendeu só pelas imagens do seu trecho.
