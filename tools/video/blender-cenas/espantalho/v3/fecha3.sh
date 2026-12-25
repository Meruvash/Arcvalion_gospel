cd /tmp/claude-0/s/635884587547/scratchpad/espantalho
for x in espantalho-v3 espantalho-v3-leve; do ffmpeg -v error -y -i $x.mp4 -i mix3.wav -map 0:v -map 1:a -c:v copy -af "aresample=48000,apad,atrim=0:67.7917" -c:a aac -b:a 256k -ar 48000 -ac 2 -movflags +faststart $x-ok.mp4; done
python3 crivo3.py espantalho-v3-ok.mp4 folha3.jpg | grep -E "REPROVA|volume|pico|RESULT"
python3 recorta.py espantalho-v3-ok.mp4; cd ../pron; export HF_HOME=$PWD/hf SOM_MODELOS=$PWD/mod; v/bin/python /home/user/Arcvalion_gospel/tools/video/auditoria-som/crivo_pronuncia.py ../espantalho/falas.json daudio 2>&1 | grep -E "REPROVA|RESULT"; echo ACABOU
