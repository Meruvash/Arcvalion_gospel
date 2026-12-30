# Ligar o canal do YouTube ao Claude (27/12/2026)
Pedido do editor: "integração completa do YouTube... observar em que segundo que as pessoas estão saindo... terminar o vídeo aqui e você já entrar lá e publicar".

## Caminho escolhido: Windsor.ai, porque o editor só usa celular (27/12/2026)
> Editor: "eu não vou atrás de computador... Eu só tenho um celular aqui e muita esperança."

O programa próprio (abaixo) pede computador para instalar. O Claude em Chrome também: a página de ajuda diz que não funciona em celular. **O Windsor.ai liga por login.**

| Caminho | Curva de retenção | Publica | Liga pelo celular | Custo |
|---|---|---|---|---|
| **Windsor.ai** (conector) | sim, com o ponto em que saíram | sim, com capa e horário | sim, por login (a tela ainda não foi testada) | grátis: 1 canal, últimos 30 dias; US$ 19 por mês para mais |
| Programa próprio | sim, desde o 1º dia, com a frase | sim | não | grátis |
| vidIQ (conector) | fala em retenção, sem prometer a curva | sim | sim | grátis para ligar; gasta créditos |
| Metricool (conector) | não: só duração média | sim | sim | grátis até 20 posts por mês |
| "YouTube Insights" com API | não; é de anunciante, lista fechada | não | não | não informado |
| Programas não oficiais do Studio | alguns | alguns | não | pedem o cookie da conta: **não usar** |

"YouTube Insights" são duas coisas: o nome novo da aba Analytics do Studio (segundo o ppc.land, desde 13/11/2026) e uma ferramenta para anunciantes (03/12/2026). Não existe API oficial do YouTube Studio; as oficiais são Data, Analytics e Reporting. Cliques na capa só na Reporting. "Escolheu ver x deslizou" não está em nenhuma página lida.

> **LIGADO em 28/12/2026.** O editor pôs a chave na caixa segura (rede do ambiente, `mcp.windsor.ai`). Canal conferido. Vídeo privado e capa enviados com sucesso.
> Tudo por `python3 tools/video/canal/windsor.py`: `puxar PASTA`, `relatorio PASTA`, `publicar pedido.json` (pedido montado por `pedido.py`).
> **Aprendido no uso:** **o plano grátis permite 1 envio de vídeo por dia** (volta à meia-noite do Pacífico). Teste gasta o envio do dia: não testar em dia de publicação. Em 28/12 isso atrasou "O caseiro era o dono". a cota diária do YouTube é do Windsor inteiro, dividida com outros clientes, e acabou em 28/12 às 19h50 de Brasília; volta à meia-noite do Pacífico (5h de Brasília no horário de inverno de lá, 4h no de verão). Ler e publicar de manhã. Se a capa falhar por cota, o vídeo fica privado: não subir de novo, completar depois. o plano está em teste e lê 30 dias. Pedir `stopped_watching` faz a curva voltar vazia em vídeo pequeno. Copiar os números para o rascunho antes que saiam da janela de 30 dias.

**No celular:** (1) https://onboard.windsor.ai/app/youtube: entrar, autorizar o YouTube, escolher o canal; (2) https://onboard.windsor.ai/app/settings/account, parte "API Access": ligar "Enable write actions for Claude, ChatGPT & API"; (3) https://claude.ai/customize/connectors: Windsor.ai, Conectar, com a mesma conta.
**Limites do Windsor:** vídeo até 100 MB e capa até 2 MB, por endereço público; não tem campo de aviso de IA (marcar no app do Studio, quando precisar); o Windsor, uma empresa de fora, passa a ter acesso ao canal.
## Mais de um vídeo por dia (pesquisa de 28/12/2026)
> Editor: "postando uma vez só por dia não vai resolver meu problema".

| Caminho | Envios por dia | Custo | O que falta provar |
|---|---|---|---|
| **vidIQ (escolhido para testar)** | **3 no grátis**; sem teto do vidIQ no pago | grátis: envio custa 0 crédito, capa custa 5, e são 150 por mês; Boost, 1 canal: US$ 19 por mês | capa em Short e mais de um canal no mesmo plano |
| Windsor.ai | 1 no grátis; até 100 no pago | US$ 23 por mês, ou US$ 19 no anual | nada: já funciona |
| Metricool | 10 no grátis, com teto de 20 posts por mês; 20 no pago | a partir de US$ 20 por mês, até 10 marcas | se o conector aceita vídeo por link |
| Zapier | sem número publicado | grátis até 100 tarefas por mês | arquivo acima de 100 MB pode falhar |
| Buffer | sem número publicado | grátis até 3 canais, 10 agendados em cada | vídeo por link e capa no YouTube |

vidIQ aceita vídeo por link direto de até 299 MB. Para enviar vídeo novo, a ajuda manda usar o conector próprio, `https://mcp.vidiq.com/mcp`, com login. **Windsor continua para a retenção,** que os outros não mostram com certeza.
Fontes, 28/12/2026: support.vidiq.com/en/articles/15082430-vidiq-mcp, vidiq.com/pricing; windsor.ai/pricing e a mensagem de erro do próprio Windsor; help.metricool.com (daily-posting-limits, mcp-limits); zapier.com/pricing; buffer.com/pricing.

### vidIQ testado e funcionando (28/12/2026)
Publicou "O caseiro era o dono" (2 min, 84 MB) no canal certo, público, com a capa junto. A capa entrou no Short e o envio custou 0 crédito. Sobraram 2 envios no dia; a conta zera à meia-noite do Pacífico (5h de Brasília).
- Passos: `vidiq_video_upload` e `vidiq_upload_image` (links públicos), `vidiq_social_post_draft_create` (com `thumbnailImageId`), com `publishAt` marcado, mostrar ao editor assim que o vídeo ficar pronto, `vidiq_social_post_publish` (o aplicativo pede a confirmação dele; sem resposta, o pedido expira e nada sai), `vidiq_social_post_status`.
- O primeiro envio pede uma autorização do Google, feita pelo editor no celular por um link.
- A capa vai até 2 MB. O rascunho **não tem** o campo "conteúdo para crianças": conferir depois de publicar.
- Falta provar: mais de um canal no mesmo plano.
- **Também lê a retenção**, desde novembro (o Windsor só vê 30 dias): `vidiq_channel_analytics`, `report: audience_retention`, 5 créditos por vídeo dos 150 do mês; sem dado, não cobra.
- **Publicar pelo vidIQ; Windsor fica para a retenção e de reserva.** Antes de enviar por um, conferir se o outro já não enviou.

**Ordem de publicação:** subir privado, pôr a capa, conferir, só então abrir ou agendar. A ficha e o "pode postar" continuam obrigatórios.
Fontes, 27/12/2026: windsor.ai/data-field/youtube, /pricing, /documentation/actions/youtube/upload-video; vidiq.com/mcp; help.metricool.com/youtube-metrics-k8haa; developers.google.com/google-ads/api/docs/insights/creator-insights; ppc.land; support.claude.com/en/articles/12012173.

---
# Reserva: programa próprio (precisa de computador uma vez)
**Como funciona:** um programa roda na conta Google do dono do canal, a cada 10 minutos, com o computador desligado. Ele conversa com o Claude pela pasta "YouTube do canal", no Drive.

| Quem | Faz |
|---|---|
| Programa | lê os números uma vez por dia e grava `dados.json`; atende aos pedidos; grava `situacao.json` |
| Claude | lê `dados.json`, mostra o segundo e a frase em que as pessoas saem; deixa pedidos de publicar ou editar |
| Editor | aprova o vídeo final; pode desligar tudo com a função `desligar` |

Sem senha, sem chave, de graça. O programa nunca apaga vídeo.

## Passo a passo (uma vez só, no computador, uns 5 minutos)
Usar a conta Google que é dona do canal **e** está ligada ao Drive no Claude.
1. Abrir https://script.google.com e clicar em **Novo projeto**.
2. Apagar o que estiver na tela e colar o arquivo **1-programa**.
3. À esquerda, na engrenagem (**Configurações do projeto**), marcar **Mostrar arquivo de manifesto "appsscript.json" no editor**.
4. Voltar ao editor (`< >`), abrir **appsscript.json**, apagar tudo e colar o arquivo **2-permissoes**. Salvar.
5. Abrir **Código.gs**, escolher a função **ligar** no alto e clicar em **Executar**.
6. Autorizar, escolhendo **o canal**, se ele perguntar. O aviso "app não verificado" é esperado, porque o programa é do próprio editor: Avançado, depois Acessar.
7. Embaixo deve aparecer **LIGADO. Canal: (nome)**. Conferir se é o canal certo e avisar no chat.

**O que a permissão abrange:** gerenciar o canal (para subir vídeo, capa e legenda), ver os números e mexer no Drive. A do Drive é ampla, porque o Google não oferece uma só para uma pasta; o programa só usa a pasta "YouTube do canal".

**Se o canal e o Drive forem de contas diferentes:** parar no passo 1 e avisar.

## Primeiro teste
Já há um pedido de teste na pasta. Ligado o programa, em cerca de 30 minutos aparece no canal um vídeo **privado** de 8 segundos, "Teste privado do programa do canal", com capa amarela. Só o editor vê. Deu certo, pode apagar.

## Publicar um vídeo
1. Vídeo e capa no ramo `entregas-videos`; ficha `publicacao.json` com a frase de aprovação do editor em `aprovacao`.
2. `python3 tools/video/canal/pedido.py publicacao.json pedido-AAAAMMDD-nome.json`.
3. Pôr o pedido na pasta do Drive (conector, `application/json`, sem converter).
4. O programa sobe como privado, espera processar, põe capa e legenda e só então abre ou agenda. Se a capa falhar, nada vai ao ar.
5. Conferir em `situacao.json`.

Editar um vídeo no ar: pedido `{"tipo": "editar", "video": "ID", "titulo": ..., "aprovado_por_editor": true, "aprovacao": "..."}`; o texto antigo fica guardado em `situacao.json`. Ler de novo na hora: `{"tipo": "ler"}`.

**Travas:** só publica com aprovação escrita; só busca arquivo neste repositório, em endereço que não muda; só no canal em que foi ligado; o mesmo arquivo não sobe duas vezes; se a internet cair, retoma; se houver dúvida, para em vez de repetir.

## Ler a retenção
`python3 tools/video/canal/ler_retencao.py dados.json [respostas.json] [--video ID]`. Os dados brutos ficam no Drive e no rascunho, **nunca no repositório**, que é público.

## Limites
- Os números do YouTube demoram de 48 a 72 h. Vídeo com pouca visualização pode vir sem curva.
- São 100 pontos por vídeo: em 60 s, cada ponto vale 0,6 s.
- **Não vêm por aqui:** "escolheu ver x deslizou" (não está na API) e cliques na capa (só em outra API, que pede um projeto próprio no Google Cloud). Continuam no Studio. O mais perto é "passaram do 1º quadro".
- A API não fixa comentário: o programa publica, o editor fixa.
- É só YouTube. Instagram não entra.
- Testado com um Google simulado (`tests/canal_youtube_simulado.js`, 13 casos). O teste de verdade é o vídeo privado.

Fontes, lidas em 27/12/2026: [mudanças da API](https://developers.google.com/youtube/v3/revision_history) (envio por projeto não verificado pode ser público desde 02/11/2026; capa em Short desde 03/11/2026), [envio retomável](https://developers.google.com/youtube/v3/guides/using_resumable_upload_protocol), [métricas](https://developers.google.com/youtube/analytics/metrics), [limites do Apps Script](https://developers.google.com/apps-script/guides/services/quotas).
