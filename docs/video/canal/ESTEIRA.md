# Esteira de publicação (26/12/2026)
**Marca:** a definir pelo editor. O kit "Causos do Seu Jovino" foi inventado pelo agente sem perguntar, reprovado e retirado.
> Editor: "Você vai subir thumbnail, vai escrever descrição, tudo que der para fazer de gestão de social media para colocar um vídeo no ar, você vai fazer."

> **27/12/2026: caminho trocado.** YouTube sai pelo Windsor.ai, que o editor liga pelo celular; o programa próprio fica de reserva: `LIGAR_CANAL.md`. O Metricool fica como reserva e para o Instagram. O que segue vale no que não contrariar isso.

## Como o pessoal faz (lido em 26/12/2026)
| Caminho | Como funciona | Custo | Para nós |
|---|---|---|---|
| **Metricool** | conector oficial com o Claude; agenda YouTube (Shorts e longos), Instagram Reels e outras; lê os números | grátis até 20 posts por mês; Starter a partir de US$ 20 por mês no plano anual | **escolhido** |
| Zapier | conector com o Claude; sobe vídeo no YouTube com título, descrição, capa, etiquetas e horário | grátis limitado | reserva, se a capa falhar no Metricool |
| Buffer | conector com o Claude; agenda | grátis até 3 canais; pago a partir de US$ 5 por canal | reserva |
| API do YouTube direta | desde 02/11/2026 o vídeo enviado por projeto não verificado pode sair público | grátis | mais trabalho: exige criar projeto no Google e guardar chave |
| n8n, Upload-Post | montagem própria | varia | desnecessário |

Fontes: metricool.com/pricing; help.metricool.com (MCP limits and plan requirements; FAQs about the Metricool MCP); zapier.com/apps/youtube/integrations; buffer.com/pricing; developers.google.com/youtube/v3/revision_history.

**Conta dos 20 posts:** ainda não sei se um vídeo em duas redes conta 1 ou 2. O lote de 10 cabe nos dois casos (10 ou 20). Um vídeo por dia já pede o plano pago.

## Quem faz o quê
| Etapa | Claude | Editor |
|---|---|---|
| Roteiro, desenho, voz, vídeo | faz | aprova |
| Título, descrição, etiquetas, legenda do Instagram, capa | faz | |
| Guardar o vídeo num endereço público | ramo `entregas-videos` | |
| Publicar ou agendar no YouTube | faz pelo programa do canal | |
| Publicar no Instagram | só com o Metricool ligado | hoje, posta |
| Comentário fixado e respostas | escreve; o programa posta o primeiro | **fixa** o comentário e responde |
| Números em 24 h, 48 h e 7 dias | lê em `dados.json` e põe no `PLACAR.md` | |
| "Escolheu ver x deslizou" | tenta ler | olha no Studio, se o Metricool não mostrar |

## Ficha de cada vídeo
`publicacao.json`, conferida por `python3 tools/video/canal/checar_publicacao.py`:
título (até 100 letras), descrição com "história inventada" e o nome do editor, 1 a 3 hashtags, capa, "não é para crianças", aviso de IA, data e hora de Brasília (vazio: sai logo), legenda do Instagram e `aprovacao` com a frase do editor.

## Regras
- **Nada vai ao ar sem o "pode postar" do editor no vídeo ou no lote.** Dado o OK, o Claude publica sozinho.
- Teste antes do lote: um vídeo agendado como **privado**, para ver se capa, 9:16 e legenda chegam certos.
- Um post por rede e por vídeo. Nada de apagar e postar de novo.

## O que falta provar
Capa própria no Short pelo conector (a página fala em revisar a capa no planejador, não em enviá-la); o endereço do GitHub como origem do vídeo; e o que o Metricool mostra de retenção. Só dá para testar com a conta ligada.
