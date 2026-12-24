# Baixar vídeo público do YouTube (sem login, sem cookies, sem yt-dlp)

`baixar.mjs` recebe uma URL do YouTube e tenta três motores, nesta ordem:
1. **Cobalt local** (imputnet/cobalt, AGPL-3.0). É uma instância própria, em `http://localhost:9000/`; não usa serviço de
   terceiros.
2. **YouTube.js** (LuanRT/YouTube.js, MIT). Escolhe o melhor vídeo até a qualidade pedida (1080p por padrão, ou `max`),
   prefere H.264 e AAC, baixa em pedaços de 10 MB e junta vídeo e áudio com FFmpeg. Áudio Opus vira AAC para caber no
   MP4.
3. **Sites públicos de download** (`por_sites.mjs`), abertos num Chromium sem tela com Playwright: loader.to, notube.net e
   y2down.cc. É o que resolve na nuvem. Foi liberado pelo responsável editorial em 24/12/2026, em lugar da antiga
   proibição de serviço de terceiros. O **link do vídeo vai para o site**; nenhum outro dado é enviado.

O arquivo só é dado como pronto depois do **ffprobe**: precisa ter vídeo, áudio e duração. Só então o programa imprime
`VERIFICADO: …`. Nada de login Google, exportação de cookies ou yt-dlp.

## Instalação
```sh
cd tools/video/youtube_baixar
npm install                      # youtubei.js 18.3.0 e undici 6
sh instalar_cobalt.sh            # opcional (motor 1): clona o commit testado, instala com pnpm e sobe na porta 9000
```
Precisa de Node 18 ou mais novo (testado no 22.24), FFmpeg e ffprobe no PATH, e git e pnpm 9 para o Cobalt. O motor 3 usa o
Playwright e o Chromium que já vêm na nuvem do Claude Code (não rode `playwright install` lá).

Testes, sem rede: `npm test`.

## Uso
```sh
node baixar.mjs "https://www.youtube.com/watch?v=ID" --pasta ~/videos --qualidade 1080
node baixar.mjs URL --motor youtubejs --json      # só o YouTube.js, saída em JSON
node baixar.mjs URL --cobalt http://localhost:9000/
node baixar.mjs URL --motor sites --json          # vai direto aos sites
node por_sites.mjs URL1 URL2 URL3 --pausa 20 --pasta ~/videos --json   # lote, com pausa entre os vídeos
node por_sites.mjs URL --site notube --limite 420  # força um site e espera até 420 s pela conversão
```

| Código de saída | Significado |
|---|---|
| 0 | baixado e **verificado** |
| 2 | o YouTube exige login ou verificação "não sou um robô" (ou o vídeo tem restrição de idade) |
| 3 | os formatos aparecem, mas o servidor de vídeo responde 403: exigência de **PO Token** ou bloqueio do IP |
| 4 | limite de pedidos ou bloqueio do IP (429) |
| 5 | vídeo privado, removido, bloqueado na região, ao vivo ou com DRM |
| 6 | instância do Cobalt fora do ar (e o YouTube.js também falhou) |
| 7 | nenhum site entregou (o motivo de cada um vai em `falhas[].tentativas`) |
| 1 | outro erro (detalhe na saída e no registro) |

Cada execução grava um registro JSON por linha em `<pasta>/.youtube_baixar.log`, com cada cliente tentado e a resposta
recebida.

## Motor 3: sites públicos

Um vídeo devolve o mesmo JSON do `baixar.mjs`, com `site`, `segundos` e `tentativas` a mais; vários devolvem
`{ ok, itens: [...] }`. Num Short, `altura` é a do quadro em pé (1920) e o nome do arquivo usa o lado menor (1080p).

**O que ele faz para se proteger**
- Consulta o oEmbed do YouTube antes: vídeo privado, removido ou inexistente para ali, e o link não vai a site nenhum. O
  oEmbed não separa vídeo *não listado* de público, então não passe link não listado.
- Se o site pedir verificação de robô, passa para o próximo. Não resolve CAPTCHA nem troca o user-agent.
- Fecha pop-ups, barra desvio da página e não aceita download pelo navegador.
- Só busca o arquivo no domínio esperado de cada site, exige que comece como MP4, limita a 4 GB, regrava apenas a trilha de
  vídeo e a de áudio (sem recodificar) e confere com o ffprobe: vídeo, áudio, resolução e duração.
- A duração esperada só é conferida quando o YouTube.js chega a lê-la ou quando se passa `--duracao` (`duracao_conferida` no
  JSON). Sem ela, valem o tamanho informado pelo servidor e a diferença entre as trilhas de vídeo e áudio.

**Sobre o Turnstile no loader.to e no y2down.** As duas páginas carregam uma rede de anúncios (tinyadz/apitiny) que abre
um Turnstile para uso dela. Ele falha sozinho, ninguém o resolve, e a conversão termina do mesmo jeito. O programa só
considera "verificação do site" o desafio visível que pertence à própria página; se loader.to passar a exigir um, ele
é pulado. O script da página também faz uma pequena conta (prova de trabalho) antes de cada pedido; é o próprio site que a
executa no navegador.

### Sites testados em 24/12/2026, na nuvem do Claude Code
Short `5WxDZ2YpBJ0` (10 s) e vídeo longo `nXckk5vAk2w` (11 min 47 s). Tempo total, da abertura do site ao arquivo conferido.

| Site | Short | Vídeo longo | Observação |
|---|---|---|---|
| **loader.to** | 1080×1920, 11 s | 1920×1080, 39 s (195 MB) | usado, 1º. Servidor savenow.to |
| **notube.net** | 1080×1920, 33 s (na 1ª vez passou de 80 s) | 1920×1080, 49 s; antes passou de 55 s | usado, 2º. Servidor próprio, às vezes lento |
| **y2down.cc** | 1080×1920, 14 s | 1920×1080, 42 s | usado, 3º. Mesmo servidor do loader.to: se um cair, o outro deve cair junto |
| snapany.com | falhou | não testado | lista até 4K, mas entrega link do googlevideo assinado para o IP dele: 403 daqui |
| tubeninja.net | falhou | não testado | igual ao snapany, só 360p: 403 |
| ssvid.net | não usado | não usado | exige marcar "li e aceito os Termos", declarando ter autorização; o programa não declara isso por ninguém |
| yt5s.biz, yt1d.one, publer.com, qdownloader.cc | falhou | não testado | pedem verificação de robô |
| ytdown.to, turboscribe.ai, ytsave.to | falhou | não testado | verificação da Cloudflare já na entrada |
| clipto.com, vidssave.com, ssyoutube.com | falhou | não testado | bloqueiam o acesso automático |
| 9xbuddy.site, tubemp4.is, y2-mate.sc, ytmp3.click, savethevideo.net | falhou | não testado | erro do próprio site |
| savefrom.net, getindevice.com | falhou | não testado | savefrom não atende os EUA; getindevice não aceita YouTube |
| ddownr.com, cnvmp3.com, 10downloader.com, ytb.rip | não abriu | não abriu | a conexão pelo proxy do ambiente falhou |

**Lote de 5 Shorts** (`por_sites.mjs`, pausa de 15 s): 5 de 5, h264 1080x1920, h264 576x1024 com áudio AAC, todos pelo loader.to, de 16 a 25 s cada.

**O acesso direto é intermitente.** No mesmo dia o motor 2 (YouTube.js) acertou 2 de 8 tentativas; as outras deram 403 ou pedido de
login. Por isso ele continua antes dos sites: custa uns 2 s e, quando passa, o link não sai para terceiros.

### Projetos abertos consultados
- `@ernestoyoofi/yt.loader-to` 1.9.2 (npm): chama a API do loader.to direto, sem navegador. Lido e não usado: pula a página,
  que é o caminho pedido.
- `tools/youtube/baixar.mjs`, deste repositório (na `main`): já usa o loader.to com Playwright. Serviu de base; tem um
  site só, sem troca, sem lote e sem a checagem de MP4 antes de gravar.
- Nenhum projeto aberto encontrado na busca faz isso com Playwright e vários sites.

### Se um site mudar
O motivo `layout` nas tentativas indica seletor quebrado. Os seletores ficam na lista `SITES`, no começo de `por_sites.mjs`.

## Teste de 17/11/2026, na nuvem do Claude Code (IP de datacenter)
- **Vídeos:** `JRYKhPZGAPU` (reportagem do Canal do Boi) e `jNQXAC9IVRw` ("Me at the zoo"). Os dois públicos.
- **Cobalt 11.7.1 local:** aceitou o pedido e devolveu um túnel de 1080p H.264, mas o túnel entregou **0 byte**.
- **YouTube.js 18.3.0:**
  - os clientes IOS e MWEB listaram os formatos (até 1080p);
  - o servidor de vídeo (googlevideo) respondeu **403** a todos;
  - o cliente WEB não tinha URL a decifrar;
  - o cliente TV veio como UNPLAYABLE.
- **Resultado:** código 3. O YouTube exige PO Token para entregar o fluxo a clientes anônimos neste IP, ou bloqueia o IP.
  **Nenhum arquivo foi baixado**, e o programa disse isso.
- **PO Token:** gerar um PO Token anônimo (BotGuard, pelo BgUtils) foi barrado pelo controle de permissões da sessão, e
  não foi contornado.
- **Caminhos possíveis, a decidir pelo editor:**
  - (resolvido em 24/12/2026 pelo motor 3, acima)
  - rodar estas mesmas ferramentas no computador dele (IP residencial costuma ter menos bloqueio);
  - configurar no Cobalt o `YOUTUBE_SESSION_SERVER` com o yt-session-generator da própria imput, depois de avaliar.
- **Caminho de sucesso:** junção com FFmpeg e verificação de um download que chegue inteiro. Ainda **não foi exercitado de
  ponta a ponta** com um vídeo do YouTube, porque nenhum fluxo chegou.

## Compatibilidade (consultada em 17/11/2026)
| Projeto | Versão | Observação |
|---|---|---|
| imputnet/cobalt (API) | 11.7.1, commit `a636575` (6/4/2026) | Node ≥ 18.17; pnpm 9. Depende de `youtubei.js` **17.0.1** (fixo) e de `isolated-vm` 6 (módulo nativo, compilou no Node 22). PO Token só com `YOUTUBE_SESSION_SERVER`. Cookies são opcionais (`COOKIE_PATH`) e **não** são usados aqui |
| LuanRT/YouTube.js (`youtubei.js`) | 18.3.0 (23/10/2026) | Usado direto no motor 2. Precisa de `Platform.shim.eval` para os scripts do player |
| FFmpeg / ffprobe | do sistema | Junção e verificação |
