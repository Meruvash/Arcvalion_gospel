#!/bin/bash
# gen.sh nome "prompt" refs...
unset OPENAI_API_KEY CODEX_API_KEY
n=$1; p=$2; shift 2; a=(); for r in "$@"; do a+=(-i "$PWD/$r"); done
mkdir -p tmp/$n; for k in 1 2; do
[ -s img/$n.png ] && break
{ cat stfundo.txt; echo "IMAGE: $p"; echo "Save as $n.png in the current directory."; } | timeout 400 /tmp/claude-0/s/635884587547/scratchpad/codex/node_modules/.bin/codex exec -s workspace-write --skip-git-repo-check -C tmp/$n "${a[@]}" - > log/$n.log 2>&1
[ -s tmp/$n/$n.png ] && cp tmp/$n/$n.png img/$n.png; done; ls img/$n.png 2>&1
