#!/bin/bash
# cena:fala ... 4 ao mesmo tempo
printf '%s\n' "$@" | xargs -P 4 -I{} bash -c 'c=${1%%:*}; l=${1##*:}; ../bl/bin/python cena_${c}3.py -- 1 4 1 fr3 $l > v3/log/$l.log 2>&1; echo "fala $l saida $? quadros $(ls fr3/$(printf %02d $l)_*.png | wc -l) faltas $(grep -c FALTA v3/log/$l.log)"' _ {} > v3/fila.log 2>&1; echo FIM >> v3/fila.log
