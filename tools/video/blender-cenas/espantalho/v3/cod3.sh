#!/bin/bash
# junta f/0000.jpg a 1626.jpg com o som. uso: ./cod.sh saida [kbps máximo=9000] [som=mix3.wav]   -> saida.mp4
o=${1:?uso: ./cod.sh saida [kbps] [som.wav]}; b=${2:-9000}; m=${3:-mix3.wav}; N=1627
n=$(ls f | grep -cE '^[0-9]{4}\.jpg$'); [ "$n" = $N ] || { echo "PARE: f/ tem $n quadros, faltam ou sobram (precisa $N)"; exit 1; }
[ -f "$m" ] || { echo "PARE: não achei o som $m"; exit 1; }
ffmpeg -v error -y -framerate 24 -i f/%04d.jpg -i "$m" -map 0:v -map 1:a -vf "scale=1080:1920:in_range=pc:in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setsar=1" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv \
 -c:v libx264 -threads 4 -preset ${PRE:-medium} -profile:v high -crf 18 -maxrate ${b}k -bufsize $((b*2))k -g 48 -frames:v $N -af "aresample=48000,apad,atrim=0:67.7917" -c:a aac -b:a 256k -ar 48000 -ac 2 -movflags +faststart "$o.mp4" && echo "$o.mp4 ok $(du -h "$o.mp4" | cut -f1)"
