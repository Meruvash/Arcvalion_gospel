#!/bin/bash
# fila.sh log cena.py falas... : 4 falas ao mesmo tempo
L=$1; C=$2; shift 2; printf '%s\n' "$@" | xargs -P 4 -I{} ./final.sh $C {} > log/$L.log 2>&1; echo FIM >> log/$L.log
