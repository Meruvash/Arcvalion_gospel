# Novela Bíblica: sistema de roteiro

O roteiro junta três sistemas já testados:

| Sistema | Arquivo | O que dá ao roteiro |
|---|---|---|
| Pesquisa de pauta | `docs/video/PAUTA_DISCIPULADO.md` | o que as pessoas procuram (autocomplete do YouTube e do Google), a nota de 6 critérios, a lição publicada que leva o link e o registro do que já foi feito |
| "Você sabia" do agro | `docs/video/PROMPT_VIDEO_AGRO.md` e `docs/video/DIRECAO_VIDEO_AGRO.md` | as 10 batidas (Pergunta-gancho, Dado, Confirmação, Com você, Virada, Lista F, Custo, Como, Pergunta final, Conclusão), voz em torno de 3 palavras por segundo, nenhuma frase-fórmula repetida e o pacote do YouTube |
| Novelinha (Vila do Jatobá) | `referencias/novela_rural/` | gancho com o corpo, escada de tensão, vilão que pensa, previsão que se cumpre, a fórmula medida (F1 a F10, O1 a O9), o padrão ouro (Amado, Dostoiévski, João Emanuel Carneiro), o passe de julgamento e o teste da história |

## Tradução da novela rural para a Bíblia

| Novela rural | Novela Bíblica |
|---|---|
| Dr. Pelicioni chega na virada e resolve com a lei lida na fonte | **Deus ou Jesus** agem na virada. A "lei com fonte" é o **texto NTLH lido na fonte, citado letra por letra**. O narrador não põe palavra na boca de Jesus além do texto bíblico |
| A previsão do doutor se cumpre | Profecia ou palavra de Jesus que se cumpre (ex.: "antes que o galo cante") |
| O vilão com uma "faca" plausível | O acusador, a tentação ou a pressão do grupo, com argumento crível tirado do texto ("também é galileu") |
| O objeto-prova desprezado e depois decisivo | O objeto que volta e muda de sentido (as brasas; a melhor roupa e o anel) |
| A frase solta vira prova | A bravata do personagem volta contra ele ("Estou pronto para… morrer com o senhor!") |
| Assinatura sensorial rara | Um som ou cheiro de cada história (o estalo das brasas, o canto do galo), no máximo 1 vez cada |
| Batida de riso (o bobo) | Um momento leve e verdadeiro do texto, entre 35% e 75% (Pedro pulando no lago de capa) |
| Confissão entre 70% e 88% | O arrependimento ou a declaração do personagem, com vocabulário moral do texto |
| Gancho final "PARTE 2" | Gancho congelado no rosto de quem ouve, seguido da **cartela com o link da lição** |
| Aviso "dramatização" (O1) | Na descrição: "texto bíblico NTLH; desenho feito em código, sem IA; narração sintética" |
| Limites da OAB (O9) | A linha editorial pentecostal: o que for disputado entre igrejas vira pergunta, nunca afirmação; nada de sensacionalismo; público adulto e jovem |

## Passo a passo
1. **Pesquisa de pauta.**
   - Siga `PAUTA_DISCIPULADO.md`: pelo menos 5 pautas, nota de 6 critérios e as 3 melhores ao editor.
   - Confira o registro: nada de repetir história, gancho ou frase.
2. **Fato do "Você sabia".**
   - Tem de vir do próprio texto bíblico (ou do original grego e hebraico), com fonte e data.
   - Exemplo: *anthrakiá*, Strong 439, só em João 18:18 e 21:9, conferido em https://biblehub.com/greek/439.htm.
3. **Texto NTLH lido na fonte.**
   - A fonte é a Bíblia Online. Ela responde 403, então use a reserva, o BibleGateway, com `version=NTLH`.
   - Use curl simples, sem trocar o user-agent.
4. **Roteiro em tabela** (nº, tempo, batida, imagem, voz), com:
   - a tabela "de onde veio cada peça";
   - o **teste da história** em 3 frases (novela §10);
   - as medidas: palavras, palavras por segundo, posição da virada (48% a 81%), da ruptura, do riso e da confissão;
   - o **passe de julgamento** (novela §9, 9 perguntas);
   - 3 títulos.
5. **Ficha do elenco** (`PADRAO_GRAFICO.md` §3), e parar à espera da aprovação.
6. Depois do "sim": vozes, conferência no `scribe_v1`, trilha e efeitos, prévia, filme e pacote do YouTube.
7. **Registro** no `PAUTA_DISCIPULADO.md` (tabela §5) e roteiro em `docs/video/roteiros/discipulado-<história>-<lição>.md`.

## Episódios
| Episódio | Lição | Situação | Roteiro |
|---|---|---|---|
| Zaqueu (teste de 10 s) | — | teste de estilo aprovado com a correção da cabeça presa | — |
| "Ele voltou pedindo emprego e ganhou uma festa" (filho pródigo) | arrepender-se | **entregue em 30/11/2026**, com o filme completo, a versão leve e o pacote do YouTube | `docs/video/roteiros/discipulado-filho-prodigo-arrepender-se.md` |
| "Duas fogueiras" (Pedro) | deus-me-aceita-de-volta | **vídeo completo entregue em 30/11/2026** (roteiro, voz de Jesus e ficha aprovados; título escolhido pelo editor no final) | `docs/video/roteiros/discipulado-pedro-duas-fogueiras.md` |
| "Ela foi buscar água e voltou sem o pote" (a samaritana) | adoracao | **vídeo completo entregue em 30/11/2026**; 1º episódio no estilo referência; título escolhido no final | `docs/video/roteiros/discipulado-samaritana-adoracao.md` |

**Próximas pautas da pesquisa de 30/11:**
- Pedro afunda (vencer-o-medo);
- dez curados (gratidao).

**Sugestões de lição nova:**
- Advento;
- semeador.
