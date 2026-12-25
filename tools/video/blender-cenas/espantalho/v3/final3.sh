#!/bin/bash
cd /tmp/claude-0/s/635884587547/scratchpad/espantalho
while ! grep -q FIM v3/fila.log 2>/dev/null; do sleep 4; done
cat v3/fila.log; n=$(ls fr3/*.png | wc -l); echo quadros $n; [ $n = 1627 ] || exit 1
python3 mixa3.py | head -14; python3 compoe3.py | tail -1; ./cod3.sh espantalho-v3; ./cod3.sh espantalho-v3-leve 3400; python3 crivo3.py espantalho-v3.mp4 folha3.jpg | tail -16
cd ../pron; mkdir -p daudio; python3 - <<'P'
# audita o som que saiu DENTRO do vídeo: cada fala recortada do mp4 (com trilha) e a voz limpa
import json,subprocess
T=json.load(open("../espantalho/v3/tempo.json"))
for l,t in T.items(): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t["ini"]/24),"-t",str(min(t["n"]/24+.02,t["fala_s"]+.12)),"-i","../espantalho/espantalho-v3.mp4","-ac","1","-ar","48000",f"daudio/p{l}.wav"])
P
mkdir -p mod; ln -sfn ../ptm mod/ptm; ln -sf ../ptbr.txt mod/ptbr.txt; export HF_HOME=$PWD/hf SOM_MODELOS=$PWD/mod
v/bin/python /home/user/Arcvalion_gospel/tools/video/auditoria-som/crivo_pronuncia.py ../espantalho/falas.json ../espantalho/v3/vz 2>&1 | grep -v Load
echo ---- DENTRO DO VIDEO; v/bin/python /home/user/Arcvalion_gospel/tools/video/auditoria-som/crivo_pronuncia.py ../espantalho/falas.json daudio 2>&1 | grep -v Load; date
