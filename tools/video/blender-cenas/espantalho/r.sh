#!/bin/bash
# prévia com fila: no máximo 4 renders ao mesmo tempo na máquina. uso: ./r.sh cena_a.py am_a t1 t2 ...   (t = 5 quadros por plano; sem t = todos)
c=$1; o=$2; shift 2
for l in "$@"; do while :; do for s in 1 2 3 4; do exec 9>/tmp/claude-0/s/635884587547/scratchpad/espantalho/.slot$s; if flock -n 9; then timeout 170 ../bl/bin/python $c -- ${ESC:-.3} 4 1 $o $l 2>&1 | grep -E "^ok|FALTA|Error|error|line " | sort | uniq -c | head -20; flock -u 9; break 2; fi; done; sleep 1; done; done
