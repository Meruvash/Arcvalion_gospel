---
name: youtube-baixar
description: Baixa um ou muitos vídeos públicos do YouTube e prepara para análise (MP4 até 1080p, WAV 16 kHz, quadros, transcrição e ficha em JSON). Usa yt-dlp e, quando ele falha, troca sozinho para Cobalt local, YouTube.js e servidores públicos, sem login nem cookies. Use quando pedirem "baixa esse vídeo do YouTube", "baixa esses Shorts", "baixa os vídeos do canal", "trecho do YouTube pro react", "download do YouTube".
---

# Baixar vídeo do YouTube

Ferramenta em `tools/video/youtube_baixar/`. Leia o `LEIAME.md` de lá.

## Fluxo
1. Uma vez por máquina: `sh tools/video/youtube_baixar/instalar.sh --cobalt --transcricao`.
2. Faça a lista (um endereço por linha; `URL | endereço em outro site` se houver) e rode
   `python3 tools/video/youtube_baixar/lote.py lista.txt --saida <pasta fora do repositório>`. Para um canal:
   `--canal @nome --max 10`. Lote grande: rode em segundo plano; é um por vez, de propósito.
3. Leia o fim da saída e `<pasta>/registro/<ID>.json`:
   - `situacao: ok`: está em `pasta`. **Só então** diga que baixou.
   - `falhou` ou `impossivel`: diga o tipo e o motivo de `erro`, sem amenizar.
   - código 3 (alerta) ou 4 (parou): mostre a tabela do `--relatorio` ao editor.
4. Rodar de novo continua de onde parou e não baixa o que já tem.
5. Se `ytdlp` cair em tudo com 403, rode `instalar.sh --atualizar`, teste com 1 vídeo e só depois atualize `requisitos.txt`.
6. Trecho: `ffmpeg -ss INI -to FIM -i video.mp4 -c:v libx264 -crf 16 -c:a aac trecho.mp4`.

Só um vídeo, sem preparo: `node tools/video/youtube_baixar/baixar.mjs "<URL>" --pasta "<destino>" --json`.

## Não fazer
- Usar cookies, senha, conta, proxy, token de robô, CAPTCHA, API paga ou plugin do yt-dlp. O yt-dlp é permitido (editor,
  25/12/2026), **sem** isso. Essas camadas estão desligadas; ligar depende do OK expresso do editor.
- Contornar vídeo privado, pago, de membros, com idade ou DRM.
- Pôr em `servidores.json` servidor que peça verificação, ou pôr vídeo não listado na lista.
- Rodar dois lotes ao mesmo tempo, ou tirar as pausas.
- Guardar vídeo no repositório (é público) ou republicar o que foi baixado.
