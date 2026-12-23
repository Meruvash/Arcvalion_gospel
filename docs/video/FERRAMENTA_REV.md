# REV (Reverse Engineer Video): estudar uma referência e recriar o estilo em código

Escolhida pelo editor em 23/12/2026. Fonte: https://github.com/Bajanpunkw/reverse-engineer-video (licença MIT).
Fluxo: viabilidade → ficha do estilo → história (aprovação) → quadros de controle (aprovação) → render → som → conferência.
Copia-se a linguagem (ritmo, luz, câmera, paleta), nunca imagem, som ou personagem do original.

## Instalar neste ambiente (testado em 23/12/2026)
```sh
git clone --depth 1 https://github.com/Bajanpunkw/reverse-engineer-video rev && cd rev
PUPPETEER_SKIP_DOWNLOAD=1 npm i --no-audit --no-fund
python3 -m venv .venv && .venv/bin/pip install -q numpy pillow yt-dlp edge-tts
# Correção necessária: o pacote three não exporta package.json, e o render fica esperando para sempre
sed -i "s#try { return path.dirname(require.resolve('three/package.json')); } catch (e) { return null; }#return path.join(__dirname, '..', 'node_modules', 'three');#" scripts/render.cjs
export CHROME=/opt/pw-browsers/chromium FFMPEG=$(command -v ffmpeg)
node scripts/render.cjs examples/dice-loop/src saida --frames 1
```

## Medido
- Cena 2D (Kurzgesagt): 1 quadro em 1 s.
- Cena 3D (dados, 1080×1920, sombras, 1 processo): cerca de 4 s por quadro.
- Não testados aqui: download da referência (`fetch.sh`), narração (`tts.py`), som (`score.py`) e o crítico automático.

## O que não muda no nosso sistema
Copy, crivos e aprovações seguem `SISTEMA_COPY.md` e `GUIA_SESSAO_NOVA.md`. A voz sai do ElevenLabs, não do edge-tts.
