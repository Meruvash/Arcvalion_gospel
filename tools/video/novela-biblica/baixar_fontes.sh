#!/usr/bin/env bash
# Fontes da legenda e da capa (licença SIL OFL), baixadas do npm (Fontsource). Ficam fora do git (.gitignore).
set -euo pipefail
cd "$(dirname "$0")/toon"
mkdir -p fonts && cd fonts
[ -f package/files/nunito-latin-900-normal.woff ] || { npm pack -q @fontsource/nunito@5.0.18 && tar xzf fontsource-nunito-5.0.18.tgz; }
[ -d cinzel ] || { npm pack -q @fontsource/cinzel@5.3.0 && mkdir -p cinzel && tar xzf fontsource-cinzel-5.3.0.tgz -C cinzel; }
ls package/files/nunito-latin-900-normal.woff package/files/nunito-latin-800-normal.woff
