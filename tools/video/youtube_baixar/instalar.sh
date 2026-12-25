#!/bin/sh
# Prepara o baixador em lote: yt-dlp (com o solucionador de JS dele), YouTube.js e, se pedido, Cobalt local e transcrição.
#   sh instalar.sh                 instala as versões testadas (requisitos.txt)
#   sh instalar.sh --cobalt        também sobe o Cobalt local (camada 2)
#   sh instalar.sh --transcricao   também instala o faster-whisper (transcreve quando o YouTube não dá legenda)
#   sh instalar.sh --atualizar     pega o yt-dlp mais novo do PyPI. Rode quando a camada ytdlp cair de repente: o YouTube muda
#                                  sempre, e versão com mais de 90 dias costuma falhar. Depois teste e atualize requisitos.txt.
# Nada aqui usa cookie, conta, chave ou plugin.
set -e
AQUI="$(cd "$(dirname "$0")" && pwd)"
CASA="${YOUTUBE_BAIXAR_CASA:-$HOME/.cache/youtube_baixar}"
for p in python3 node npm ffmpeg ffprobe; do command -v $p >/dev/null || { echo "falta $p no PATH"; exit 1; }; done
python3 -c 'import sys; sys.exit(sys.version_info < (3, 11))' || { echo "precisa de Python 3.11 ou mais novo"; exit 1; }
[ "$(node -p 'process.versions.node.split(".")[0]')" -ge 22 ] || { echo "precisa de Node 22 ou mais novo (o yt-dlp exige)"; exit 1; }
[ -x "$CASA/venv/bin/python" ] || python3 -m venv "$CASA/venv"
# --no-deps: só entram os dois pacotes que foram lidos; o yt-dlp funciona sem os opcionais.
# --require-hashes: se o arquivo do PyPI mudar, a instalação para.
"$CASA/venv/bin/pip" install -q --disable-pip-version-check --no-deps --require-hashes -r "$AQUI/requisitos.txt"
(cd "$AQUI" && npm install --no-audit --no-fund --ignore-scripts --silent)
for a in "$@"; do case "$a" in
  --atualizar) "$CASA/venv/bin/pip" install -q --disable-pip-version-check --no-deps -U yt-dlp yt-dlp-ejs ;;
  --cobalt) sh "$AQUI/instalar_cobalt.sh" ;;
  --transcricao) "$CASA/venv/bin/pip" install -q --disable-pip-version-check faster-whisper==1.2.1 ;;
  *) echo "opção desconhecida: $a"; exit 1 ;;
esac; done
echo "pronto: yt-dlp $("$CASA/venv/bin/python" -m yt_dlp --ignore-config --version) em $CASA/venv"
