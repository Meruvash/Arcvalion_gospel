#!/bin/bash
# espera os renders em curso, faz o 12a novo, monta e codifica
while ps -eo args | grep -q "^/bin/bash ./final.sh"; do sleep 3; done
./final.sh cena_d.py 12; ./final.sh cena_b.py 5
n=$(ls fr/*.png | wc -l); echo quadros $n; [ $n = 1431 ] || exit 1
python3 compoe.py | tail -1; ./cod.sh surdo-v3; ./cod.sh surdo-v3-leve 3400; python3 crivo.py surdo-v3.mp4 folha_v3.jpg | tail -14; date; echo FIM
