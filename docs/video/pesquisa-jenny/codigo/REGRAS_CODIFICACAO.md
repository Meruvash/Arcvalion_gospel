# Regras de codificação (cega: você NÃO sabe e NÃO deve procurar o desempenho dos vídeos)
Para cada item do lote: (1) chame mcp__Virlo__raw_transcript com platform "youtube" e id; UMA chamada por vídeo, nunca repita (custa crédito); (2) abra com Read a `folha` (4 quadros: o 1º é o PRIMEIRO quadro real; os outros 3 são de cerca de 25%, 50% e 75% do vídeo); (3) codifique.
Não pesquise o vídeo na web, não abra outros arquivos da pasta. Sem transcrição: "sem_fala": true e codifique só a parte visual. Não invente: use null.
Grave um JSON (lista de objetos) no arquivo de saída, salvando a cada 7 vídeos.

Campos:
- cod, sem_fala
- categoria: comida_preco | comida_receita | desafio | pegadinha | teste_curiosidade | dinheiro_dica | jogo | viagem_lugar | presente_familia | outro
- formato: "busca_objetivo" (quer algo e enfrenta obstáculos) | "comparacao" (A x B) | "teste" (será que funciona?) | "lista" | "esquete" | "explicacao"
- pergunta_central (até 15 palavras, pt), desejo, obstaculo, resultado (até 10 palavras cada)
- Notas 0 a 10, com âncoras: 0 = ausente, 3 = fraco, 5 = presente mas comum, 7 = forte, 10 = extremo raro. Use a escala inteira.
  novidade; incerteza (dá para adivinhar o fim no gancho? 10 = impossível); lacuna (pergunta que incomoda sem resposta); complexidade (10 = muitas regras); facilidade (criança de 8 anos entende em 3 s = 10); familiaridade (marcas, comida, família conhecidas); originalidade; contraste (barato x caro, pequeno x enorme); restricao (limite explícito: $1, 1 hora, sem X); conflito; emocao; visual (a ideia se entende só na imagem); objetivo (meta concreta e verificável); tendencia; compartilhavel; personagem (mãe, avó, amigos com papel na história)
- Tempos em segundos (use os segments; null se não houver): fim_gancho (fim da 1ª frase completa que apresenta a premissa), foreshadow (1ª vez que antecipa o fim ou promete algo adiante), objetivo_t, primeiro_obstaculo, reviravolta, climax, payoff (instante em que a pergunta central é respondida), fim_fala (fim do último segment)
- obstaculos_t: lista de instantes de cada obstáculo ou complicação nova
- viradas_t: lista de instantes de cada mudança narrativa (nova informação que muda a direção)
- promessas: lista de [abertura_s, fechamento_s ou null]
- trans_mas, trans_entao, trans_e: nº de transições entre acontecimentos que são de oposição (mas), de consequência (por isso/então, mesmo que implícita) e de simples sequência (e depois)
- historia_b: true/false (fio emocional ou de relação além do desafio); historia_b_t: lista de instantes em que ela aparece
- perguntas: nº de perguntas ditas; surpresas: nº de afirmações surpreendentes; infos: nº de informações novas
- Visual do 1º quadro: q1_pessoas, q1_objetos (relevantes), q1_focos (pontos que disputam o olhar), q1_rosto_pct (% da área com rostos, estimado), q1_objeto_pct, q1_plano (close|medio|aberto), q1_texto_palavras, q1_acao_incomum (true/false), q1_clareza (0-10: entende a situação sem som), q1_objeto_do_titulo (true se o objeto da ideia já aparece), q1_expressao (neutra|surpresa|alegria|tristeza|raiva|sem_rosto)
- cenarios: nº de cenários diferentes nos 4 quadros
