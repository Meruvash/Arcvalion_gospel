cd "$(dirname "$0")"
grep -v '^$' ${1:-pedidos.txt} | tr '\n' '\0' | xargs -0 -P ${2:-4} -I{} bash -c 'IFS="|" read n r p <<< "$1"; [ -s img/$n.png ] || ./genk.sh $n "$p" $r; ' _ {} > log/lote.log 2>&1; echo FIM >> log/lote.log
