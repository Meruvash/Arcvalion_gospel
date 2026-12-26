# Baixar vídeo público do YouTube para análise

**Resumo**
1. `lote.py` recebe uma lista e entrega cada vídeo pronto para estudo: MP4, áudio WAV, quadros, transcrição e ficha.
2. Começa pelo **yt-dlp**. Se falhar, passa sozinho para Cobalt local, YouTube.js e servidores públicos de Cobalt.
3. Só vale arquivo que abre e decodifica do começo ao fim. O que já está pronto não é baixado de novo.
4. Sem cookie, senha, CAPTCHA, token de robô ou gasto. As camadas que pedem isso estão desligadas e sem código.
5. Ponto fraco: quando o YouTube bloqueia o IP da nuvem, tudo depende de servidor público de terceiros, que pode cair sem aviso.

## Usar
```sh
cd tools/video/youtube_baixar
sh instalar.sh --cobalt --transcricao     # uma vez por máquina (a nuvem apaga tudo ao fechar)
python3 lote.py lista.txt --saida ~/videos
python3 lote.py --canal @ZelvaStudio --max 10 --saida ~/videos
python3 lote.py --relatorio --saida ~/videos
```
Lista: um endereço ou ID por linha. `#` comenta. `URL | https://www.tiktok.com/@autor/video/1` informa o mesmo vídeo em outro
site, que vira mais uma camada.

Precisa de Python 3.11+, Node 22+, FFmpeg e ffprobe. O Deno não é necessário: o Node faz o papel dele. Outras opções:
`--refazer` (refaz ficha, áudio, quadros e transcrição sem baixar), `--insistir` (tenta de novo os impossíveis),
`--transcrever nao|small|medium`.

| Saída | Significado |
|---|---|
| 0 | tudo pronto |
| 1 | algum vídeo falhou, ou linha inválida na lista |
| 2 | uso errado, canal não listado ou outro lote na mesma pasta |
| 3 | **alerta**: mais de 30% de falha nos últimos 10 vídeos (mínimo de 4) |
| 4 | **parou**: 4 vídeos seguidos falharam em tudo |

## O que sai
```
~/videos/
  zelva/2026-12-21_HSxJah-b38E_she-survived-her-own-execution_99s/   data_ID_título_duração
    video.mp4            até 1080p pelo menor lado (Short: 1080x1920)
    audio_16k.wav        16 kHz, mono
    quadros/q_0000.37s.jpg   a cada 0,33 s até 3 s; depois 1 por segundo. O nome é o tempo real do quadro
    miniatura.jpg
    dados.json           título, canal, data, números, ficha do arquivo, transcrição com tempos, lista de quadros
    SHA256SUMS           confira com: sha256sum -c SHA256SUMS
  registro/ID.json       situação, método, tempo, erro e cada tentativa
  tentativas.jsonl       uma linha por tentativa (base do relatório)
  alertas.jsonl
```
Fps e tamanho dos quadros, tempos-limite, pausas e limites de alerta: `camadas.json`. Qualidade e legendas: `yt-dlp.conf`.
Campo que o YouTube não informou fica vazio (`null`), nunca inventado. Transcrição: primeiro a legenda do YouTube; sem ela,
faster-whisper na máquina, que **pode errar palavra**.

## Camadas ligadas
| Ordem | Camada | Quando entra | Sinal de falha | Custo |
|---|---|---|---|---|
| 1 | `ytdlp` | sempre a primeira | "not a bot", 403, 429, vazio, tempo esgotado | grátis |
| 2 | `cobalt` (local, porta 9000) | a anterior falhou | 0 byte, "login", fora do ar | grátis |
| 2 | `youtubejs` | idem | 403 no fluxo, "LOGIN_REQUIRED" | grátis |
| 2 | `servidor:…` (`servidores.json`) | idem | erro do servidor, pedido de verificação | grátis, de terceiros |
| 2 | `outro_site:…` | a lista trouxe um segundo endereço | igual ao Cobalt | grátis |

As de ordem 2 giram a cada vídeo, para não pesar sempre na mesma. As três primeiras saem do **mesmo IP**: quando ele é
bloqueado, costumam cair juntas. O servidor de fora recebe só o endereço do vídeo, e só depois que o YouTube confirma (oEmbed)
que ele abre sem login. O oEmbed não separa vídeo *não listado* de público: não ponha não listado na lista.

**Descanso.** Fonte que falha por culpa dela descansa 1, 2, 4… até 60 minutos (`~/.cache/youtube_baixar/saude.json`). Entre
vídeos há pausa de 4 a 9 s, e é um download por vez.

**Param na hora, sem tentar contornar:** vídeo privado, pago, só para membros, com restrição de idade ou DRM.

## Camadas desligadas (dependem do OK do editor)
Não têm código aqui; escrever o nome delas em `camadas.json` dá erro. Preços vistos em 25/12/2026, em páginas de venda: conferir
antes.

| Camada | Ajuda em quê | Risco | Custo |
|---|---|---|---|
| Cookies do navegador (`--cookies`) | passa por "não sou um robô" | o Google pode suspender a conta; quem tiver o arquivo entra nela | grátis |
| Proxy residencial/SOCKS5 (`--proxy`) | troca o IP bloqueado | contorna o bloqueio; há rede que usa a internet de gente sem saber | cerca de US$ 1 a 10 por GB; 40 Shorts dão perto de 1,5 GB |
| Plugin de token (PO Token) | o YouTube libera o fluxo | é gerar prova falsa de que não é robô; quebra sempre | grátis |
| Sites num navegador (loader.to, notube, y2down) | mais uma reserva de terceiros | páginas cheias de anúncio; código no ramo `claude/baixador-youtube-playwright` | grátis |
| API paga (Apify, RapidAPI) | o serviço cuida do bloqueio | exige conta e chave; o serviço também cai | Apify: de US$ 0,03 a 0,25 por vídeo nos anúncios vistos; RapidAPI não consultado |
| Gravar a tela | último recurso | tempo real, qualidade menor, e o player pode ser bloqueado igual | grátis |

**Alternativa sem risco de conta:** rodar isto no computador do editor. IP de casa costuma ser menos bloqueado (não testado).

Instância pública de Invidious e Piped: testadas antes neste projeto e recusadas por programa ou fora do ar. Ficaram de fora.

## Problemas
| Erro | Causa | Camada | Correção |
|---|---|---|---|
| `robo` | IP marcado pelo YouTube | todas as locais | automático: passa à próxima. Se durar, esperar ou rodar em casa |
| `limite_429` | pedidos demais | locais | aumentar as pausas em `camadas.json`; esperar 1 hora |
| `fluxo_403` | o YouTube nega o fluxo sem token, ou yt-dlp velho | ytdlp, youtubejs | `sh instalar.sh --atualizar` |
| `vazio` | o Cobalt recebeu 403 e devolveu 0 byte | cobalt | automático |
| `rede` | servidor caído ou sem internet | qualquer | Cobalt local religa sozinho; tirar servidor morto de `servidores.json` |
| `exige_verificacao` | o servidor passou a pedir CAPTCHA ou chave | servidor | tirar da lista |
| `verificacao` | arquivo cortado, falso ou de duração errada | qualquer | automático: descarta e segue |
| `ferramenta` | falta instalar | - | `sh instalar.sh` |
| `restrito` | privado, pago, membros, idade ou DRM | - | não se baixa |
| `indisponivel` | duas fontes dizem que não existe | - | conferir no navegador; `--insistir` |
| `em_descanso` | todas as fontes falharam há pouco | - | esperar e rodar de novo: continua de onde parou |
| `preparo` | FFmpeg ou disco | - | rodar de novo: não baixa outra vez |

## Uso legal, com honestidade
- **Termos do YouTube:** proíbem baixar e acessar por robô, salvo autorização do serviço ou permissão por escrito do YouTube e,
  se for o caso, do dono do vídeo ([termos](https://www.youtube.com/static?template=terms), lidos em 25/12/2026). Esta ferramenta
  **contraria os termos**, mesmo para estudo. O risco prático é bloqueio do IP ou medida contra a conta.
- **Direito autoral:** o vídeo continua sendo do autor. O art. 46 da Lei 9.610/1998 permite citar passagens para estudo ou
  crítica, com autor e origem; não autoriza guardar acervo inteiro nem republicar.
- **Na prática:** usar só para análise, não publicar os arquivos, apagar o que não serve mais e nunca pôr vídeo no repositório.
- Não é parecer; a avaliação final é do editor.

## O que foi lido antes de instalar (25/12/2026)
| Projeto | Licença | O que foi visto |
|---|---|---|
| yt-dlp 2026.12.12 (PyPI) | Unlicense | Busca nos pontos sensíveis, não leitura linha a linha (são 1.748 extratores). Sem instalador próprio. Executa FFmpeg e um motor de JS; só roda comando arbitrário com `--exec`; plugins e código remoto existem e foram desligados. Não traz gerador de token. Apresenta-se ao YouTube como aplicativo ou navegador, por padrão dele |
| yt-dlp-ejs 0.9.0 (PyPI) | Unlicense, MIT, ISC | Dois scripts minificados que resolvem o cálculo do player. Rodam no Node com permissão restrita. Busca por chamadas de rede e disco: nada suspeito |
| faster-whisper 1.2.1 | MIT | Já usado no projeto. Traz cerca de 25 dependências, **não lidas**. Opcional |
| Cobalt e YouTube.js | AGPL-3.0 e MIT | já em uso; versões na tabela do fim |

O yt-dlp e o ejs são instalados com versão e soma (`requisitos.txt`) e sem dependências extras.

**Manutenção:** o yt-dlp lança versão quase todo mês e é preciso acompanhar. O Cobalt não recebe mudança no ramo principal desde
6/4/2026: funciona, mas está parado.

## Testes
`python3 -m unittest tests.test_baixador` (na raiz, sem internet): derruba cada camada de um jeito diferente e prova que a
próxima entra; confere arquivo falso, cortado, repetição, alerta e parada.

## Prova real de 25/12/2026
10 Shorts mais novos de @ZelvaStudio, na nuvem, com o YouTube **bloqueando o IP**. Dois numa primeira execução e oito na seguinte.

| Camada | Tentou | Baixou | Tempo médio | Erros |
|---|---|---|---|---|
| `servidor:api.cobalt.liubquanti.click` | 11 | **10** | 16,6 s | 1 (respondeu 404; passou na 2ª rodada) |
| `ytdlp` | 3 | 0 | 11,5 s | robo 3 |
| `youtubejs` | 3 | 0 | 2,2 s | fluxo_403 3 |
| `cobalt` local | 4 | 0 | 4,3 s | vazio 2, rede 2 |
| `servidor:rue-cobalt.xenon.zone` | 3 | 0 | 0,9 s | robo 3 |

- **10 de 10 prontos**, todos 1080x1920, somas conferidas. Rodar de novo: nenhum download.
- **Um único servidor de terceiros entregou os 10.** Sem ele, o resultado seria zero nesse dia.
- O yt-dlp ainda **não baixou nenhum vídeo real aqui**; só listou o canal e leu fichas e legendas. O caminho de sucesso dele não foi provado.
- 4 dos 10 ficaram sem data, descrição e números, porque o YouTube também negou a ficha. Rodar o lote de novo tenta completar só isso.
- Transcrição: 2 pela legenda do YouTube, 8 pelo faster-whisper.
- Duração comparada com a do YouTube só quando ele a informa (`duracao_conferida_com_youtube`). Sem ela, valem a leitura do
  arquivo inteiro e a diferença entre som e imagem.
- `outro_site` não foi testado com vídeo real.

---
# Parte antiga: um vídeo por vez e histórico

## Um vídeo só: `baixar.mjs`
```sh
node baixar.mjs "https://www.youtube.com/watch?v=ID" --pasta ~/videos --qualidade 1080
node baixar.mjs URL --motor youtubejs --json      # só o YouTube.js, saída em JSON
node baixar.mjs URL --cobalt http://localhost:9000/
```

### Como ele troca de fonte
Ordem de cada rodada: Cobalt local → YouTube.js → endereços de `--tambem` → servidores de `servidores.json`. São até 3 rodadas (`--rodadas`), com pausa de 8 e 16 s; login ou limite de pedidos encerra na hora. Cobalt parado religa sozinho se estiver em `~/cobalt` ou em `COBALT_DIR`.
```sh
node baixar.mjs "https://youtu.be/ID" --tambem "https://www.tiktok.com/@autor/video/123" --json
```
**Testado em 25/12/2026:** 27 de 31 Shorts da lista principal na 1ª rodada; TikTok direto, sim; religar sozinho, sim. J37, J69 e N03 falharam nas três rodadas. `--tambem` como resgate de um vídeo que falhou ainda não foi testado. Os servidores públicos do Invidious recusam o acesso por programa (403).

**Rodízio de fontes (editor, 25/12/2026: "não ficar baixando num lugar só"):** cada vídeo começa por uma fonte diferente, e a que falhou há menos de 10 minutos vai para o fim. `servidores.json` tem dois servidores públicos do Cobalt que aceitam acesso anônimo. Com o YouTube recusando as duas fontes locais, `api.cobalt.liubquanti.click` baixou 12 vídeos seguidos. Outros 13 servidores testados exigem verificação e ficaram de fora. Servidor público cai sem aviso: testar antes de lote grande.


| Código de saída | Significado |
|---|---|
| 0 | baixado e **verificado** |
| 2 | o YouTube exige login ou verificação "não sou um robô" (ou o vídeo tem restrição de idade) |
| 3 | os formatos aparecem, mas o servidor de vídeo responde 403: exigência de **PO Token** ou bloqueio do IP |
| 4 | limite de pedidos ou bloqueio do IP (429) |
| 5 | vídeo privado, removido, bloqueado na região, ao vivo ou com DRM |
| 6 | instância do Cobalt fora do ar (e o YouTube.js também falhou) |
| 1 | outro erro (detalhe na saída e no registro) |

Cada execução grava um registro JSON por linha em `<pasta>/.youtube_baixar.log`, com cada cliente tentado e a resposta
recebida.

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

## Só a legenda e os quadros, sem baixar o vídeo (26/12/2026)
Para estudar muitos vídeos de uma vez. Sem login, cookie nem token. Na pesquisa das novelinhas, 49 vídeos saíram em menos de 3 minutos.
```
node tools/video/youtube_baixar/legendas.mjs PASTA ID1 ID2 ...
python3 tools/video/youtube_baixar/legenda_texto.py PASTA/legendas/ID1.xml --passo 30
```
- `PASTA/legendas/ID.xml`: legenda automática do YouTube. Erra nomes e às vezes junta duas pessoas; `>>` marca troca de quem fala.
- `PASTA/quadros/ID_N.jpg`: as folhas de miniaturas que o próprio YouTube usa na barra de tempo. Servem para ver a imagem, não para medir movimento nem som.
