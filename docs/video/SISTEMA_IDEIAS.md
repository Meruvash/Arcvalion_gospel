# Motor de ideias (versão 2, 24/12/2026)

> **Histórico (26/12/2026).** Não use as regras de roteiro daqui. Vale `BASE.md`, que diz o que ficou e o que caiu (seção 15).


> **Aviso (24/12/2026):** este motor foi tirado de números, sem leitura prévia, e o roteiro que saiu dele foi reprovado. Vale primeiro `pesquisa-jenny/PADROES.md`, escrito depois de ler e assistir. A nota de leitores de IA não prova qualidade: eles deram 8,5 ao roteiro reprovado.

**Ideia não é formato.** O formato ("E se...?", desenho animado, Dr. Pelicioni na virada) já está escolhido. Este arquivo só escolhe **o que acontece** no vídeo.

**Por que a versão 1 foi descartada:** ela partia de uma ideia pronta, o crivo foi montado em torno dela e quem dava nota era quem tinha a ideia. As 100 premissas eram a mesma frase com outra mágica. O editor cobrou, com razão.

## 1. O padrão medido
Dois leitores sem acesso às visualizações classificaram 84 ideias da Jenny Hoyos. Só vale "sim" quando os dois concordam. Conta: `pesquisa-jenny/codigo/ideia.py`.

| A ideia tem... | Vídeos | Mediana com | Mediana sem | Força |
|---|---|---|---|---|
| **segredo**: faz algo escondido de uma pessoa, que pode descobrir | 13 | **3,5** | 0,8 | forte (p = 0,001; sem anúncios, 0,006) |
| **juiz**: a resposta é a reação de uma pessoa | 19 | 2,3 | 0,8 | boa (p = 0,009) |
| **proibido**: é uma travessura | 15 | 2,2 | 0,8 | média (some em parte sem os anúncios) |
| **próximo**: a pessoa é da família ou amiga | 26 | 2,1 | 0,8 | fraca sozinha (p = 0,08) |
| limite de dinheiro ou tempo | 23 | 1,1 | 0,8 | **não separa** |
| só informação ou teste | 29 | 0,8 | 0,8 | **não separa** |

Mediana = quantas vezes a média dos vídeos vizinhos do canal. **Limites:** o traço "segredo" nasceu de olhar estes mesmos dados, a amostra é de um canal só e tem de propósito mais vídeos fortes e fracos do que o normal, o que aumenta a distância. É aposta com base, não previsão.

## 2. A frase que gera ideia
> **E se você [fizesse uma coisa que não pode], escondido de [alguém próximo], [um pouco de cada vez], até [ele descobrir]?**

1. **Coisa proibida:** tomar, trocar, vender, esconder, fingir.
2. **Alguém próximo:** pai, irmão, vizinho, compadre, patrão, caseiro.
3. **Objeto que se desenha:** cerca, vaca, porteira, chave, cadeira, poço, trator.
4. **Conta que anda:** um palmo por noite, um boi por dia. O espectador acompanha sem ajuda.
5. **Motivo que se perdoa:** quem apronta precisa de alguma coisa, não é bandido.
6. **A descoberta muda tudo:** a pessoa já sabia, e a resposta dela não é a que se espera.
7. **A lei verdadeira** entra em uma frase, depois do clímax.

## 3. O processo
1. Escreva 20 ideias ou mais, com no máximo 3 da mesma família (mesma ação ou mesmo objeto).
2. Corte as que não têm segredo e juiz. Exceção só com motivo escrito.
3. Escreva 6 problemas em escada, cada um causado pelo conserto do anterior. Não saiu? Corte.
4. **Quem julga não é quem criou:** 3 leitores cegos (público do campo, público da cidade, produtor de Shorts) escolhem as 6 que veriam e as 6 que passariam. Ponha as ideias antigas no meio, sem avisar.
5. Confira a dor: autocomplete (`tools/video/buscas_reais.py`) e resultado dos nossos vídeos.
6. Roteiro, `ritmo_obstaculos.py` e nova leitura cega contra o melhor roteiro anterior. Só vai ao editor o que ganhar.

## 4. Primeira rodada (26 ideias, 9 motores)
| Ideia | Campo | Cidade | Produtor |
|---|---|---|---|
| **Mudar a cerca um palmo por noite, até o vizinho perceber** | 3º | 2º | 3º |
| O boi vendido três vezes no mesmo dia | 5º | 5º | 6º |
| Trocar o gado do pai, um por dia, até ele notar | repetida | 1º | ressalva |
| Herdei só a porteira | quase | não citou | 1º |
| *Controle:* a terra escreve o nome do dono | **passaria** | **passaria** | ressalva |
| *Controle:* a casa que só abre com todos os irmãos | **passaria** | **passaria** | ressalva |

A cerca e o boi foram as únicas escolhidas pelos três. As duas ideias antigas foram rejeitadas pelos dois públicos. A classificação da rodada e o padrão da seção 1 são independentes, e apontaram a mesma ideia. Leitores são IA: servem para derrubar ideia fraca, não para prever público.

**Prova nossa:** "O vizinho mudou a cerca?" fez 5.000 visualizações (editor, 01/12) e "O irmão vendeu sem avisar" passou de 5.000: nos dois, alguém próximo age escondido.

## 5. Banco no padrão (ainda sem leitura cega, fora as marcadas)
| Ideia | Escondido de | Conta que anda | Fim possível |
|---|---|---|---|
| **E se você roubasse a terra do vizinho, um palmo por noite?** (lida) | vizinho | 30 palmos | ele contou todos |
| E se você vendesse o mesmo boi três vezes no mesmo dia? (lida) | três compradores | 3 vendas | o boi volta sozinho para o dono verdadeiro |
| E se você trocasse o gado do seu pai, um por dia? (lida) | pai | 1 boi por dia | o pai trocava de volta |
| E se você vendesse a fazenda do seu pai com ele morando dentro? | pai | visitas do comprador | o comprador foi mandado pelo pai |
| E se você fingisse ser o caseiro da sua própria fazenda? | caseiro | dias de serviço | ele treinava você |
| E se você achasse o testamento e não contasse pro seu irmão? | irmão | um esconderijo por dia | o irmão tem outra cópia |
| E se você plantasse na terra do compadre enquanto ele viaja? | compadre | da semente à colheita | ele volta com a colheitadeira |

## 6. Aprender com cada vídeo
Com 7 dias: visualizações, compartilhamentos e retenção (só o editor vê). Compare os vídeos com e sem segredo. Se em 10 vídeos o segredo não separar, ele sai do motor.

## 7. O que a pesquisa de 24/12/2026 achou
**Estouro repetido: "quem mora e cuida da casa da herança fica com ela"** (Virlo)
| Perfil | Seguidores | Visualizações | Vezes |
|---|---|---|---|
| doutorserafim (TikTok) | 36.711 | 2.087.526 | 57 |
| deivisson.stefano (TikTok) | 8.434 | 777.210 | 92 |
| marilzaalvesadvogada (Instagram) | 40.191 | 220.994 | 5 |
| advogadodeinventarioo (TikTok) | 1.488 | 188.700 | 127 |
| RCutrimAdv (YouTube) | 412 | 68.305 | 166 |
| ellenfabianiadvogada (YouTube) | 6.840 | 52.958 | 8 |

- **Busca (Google):** "filho que cuidou do pai tem direito a casa", "filho que cuidou dos pais tem direito a herança", "filho que não cuidou do pai tem direito a herança", "filho que cuida dos pais tem direito a herança maior".
- **Briga justa, nos comentários do maior deles:** "ninguém que cuida, mas na hora da herança todos querem" (160 curtidas) contra "não concordo, pois é herança e todos têm direito" (82 curtidas, 32 respostas).
- **Os virais prometem demais.** Em 30/09/2026 o STJ noticiou que morar muitos anos no imóvel da família não basta: negou a usucapião a um casal (filha e genro) que estava lá havia 29 anos (4ª Turma, AREsp 2.983.084). É possível só em caso excepcional: posse exclusiva, como dono, pelo prazo da lei e sem oposição.
- **Histórias de fazenda** rodam forte com o "dono verdadeiro" revelado: "O vaqueiro que era o verdadeiro patrão", 1,4 milhão e 6.037 comentários.
- **Limites:** amostra do que o Virlo já tinha; não mostra retenção, e a maior parte é TikTok.

## Fontes
- Virlo, buscas e comentários de 24/12/2026; autocomplete do Google e do YouTube, 24/12/2026.
- STJ, notícia de 30/09/2026: https://www.stj.jus.br/sites/portalp/Paginas/Comunicacao/Noticias/2026/30092026-Ocupacao-prolongada-de-imovel-por-herdeiro-nao-basta-para-usucapiao.aspx
- Berger e Milkman, "What Makes Online Content Viral?" (2012): https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf
- Método do estouro (texto de empresa que vende a ferramenta): https://1of10.com/blog/viral-youtube-video-ideas-outlier-method/

## Rodada de 24/12/2026: banco e alongamento rural
Primeiro a busca, depois a ideia. Foram 12 premissas (menos que as 20 da regra) e 2 leitores simulados.
- **Venceu:** a seca levou a safra e o gerente jura que choveu, somada ao gerente fantasiado de espantalho (`roteiros/espantalho-do-banco.md`).
- **Reservas:** para pegar o custeio, comprar seguro, consórcio, título e até a caneta (venda casada); empréstimo novo para pagar o velho (mata-mata).
- **Aprendizado:** o produtor ri quando o ridículo é o banco e passa o dedo quando o ridículo é ele (morar no trator foi rejeitado). Trocadilho e "palavra mágica" soam a isca. Duas premissas fracas podem dar uma boa: uma traz a mentira, a outra a imagem.
