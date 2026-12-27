# Ligar o canal do YouTube ao Claude (27/12/2026)
Pedido do editor: "integração completa do YouTube... observar em que segundo que as pessoas estão saindo... terminar o vídeo aqui e você já entrar lá e publicar".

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
