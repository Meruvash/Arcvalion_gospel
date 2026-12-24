#!/bin/bash
# espera os 1431 quadros, monta, codifica e confere
t=$(date +%s); while [ $(ls fr/*.png | wc -l) -lt 1431 ] || [ -n "$(pgrep -x python -a | grep 'cena_[a-d]')" ]; do sleep 5; [ $(($(date +%s)-t)) -gt 6000 ] && { echo tempo esgotado; exit 1; }; done
python3 mixa.py | tail -1; python3 compoe.py | tail -1; ./cod.sh surdo-v2; ./cod.sh surdo-v2-leve 3400; python3 crivo.py surdo-v2.mp4 folha_v2.jpg | tail -14; date
