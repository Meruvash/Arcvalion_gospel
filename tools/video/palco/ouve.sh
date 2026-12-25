cd "$(dirname "$0")"; AQUI=$PWD; export OMP_NUM_THREADS=3
until ! pgrep -x ffmpeg >/dev/null; do sleep 2; done
python3 recorta.py pausa-longo.mp4 L aL; python3 recorta.py pausa-curto.mp4 V aV
PY=${PY:-python3}; C=$AQUI/../auditoria-som   # SOM_MODELOS e HF_HOME: pasta dos modelos (auditoria-som/LEIAME.md)
cd $C; for M in V L; do $PY crivo_pronuncia.py $AQUI/a$M/falas.json $AQUI/a$M > $AQUI/som_$M.txt 2>&1; done
