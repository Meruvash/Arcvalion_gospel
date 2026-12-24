#!/bin/bash
# final.sh cena.py fala... : um processo por fala, em 1080x1920; retoma de onde parou
c=$1; shift; for l in "$@"; do ../bl/bin/python $c -- 1 4 1 fr $l > log/fin_$l.log 2>&1; echo "fala $l saida $? quadros $(ls fr/$(printf %02d $l)_*.png 2>/dev/null | wc -l) $(grep -c FALTA log/fin_$l.log) faltas"; done
