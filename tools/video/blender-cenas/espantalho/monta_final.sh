#!/bin/bash
cd /tmp/claude-0/s/635884587547/scratchpad/espantalho
while ! grep -q FIM log/q4.log 2>/dev/null; do sleep 4; done
n=$(ls fr/*.png | wc -l); echo quadros $n; cat log/q?.log; [ $n = 1542 ] || exit 1
rm -f f/*.jpg; python3 mixa.py | head -40; python3 compoe.py | tail -1; ./cod.sh espantalho; ./cod.sh espantalho-leve 3400; python3 crivo.py espantalho.mp4 folha_fim.jpg | tail -16; date
