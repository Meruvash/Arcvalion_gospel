"""Mede num roteiro o que mais acompanhou o sucesso nas 84 histórias da Jenny Hoyos (docs/video/pesquisa-jenny/RELATORIO.md):
obstáculos novos por minuto e presença da história B. Marque nas falas "obstaculo": true (ou 2, se a fala traz dois) e "b": true.
Uso: python3 tools/video/ritmo_obstaculos.py falas.json [curta]
Obstáculo novo = algo que impede ou piora o que o protagonista quer AGORA. Repetir o mesmo problema não conta.
Faixas da amostra (obstáculos por minuto): fracos 3,3; médios 4,0; fortes 6,1. É prioridade de revisão, não previsão de visualizações."""
import json, sys

def medir(F, curta=False):
    F = [f for f in F if not (curta and f.get("so_instagram"))]; t = 0; T = []; B = 0
    for f in F:
        T += [t] * int(f.get("obstaculo") or 0)
        B += bool(f.get("b")); t += len(f["texto"].split()) / 3.9 + .33
    n = len(T); r = 60 * n / t; vao = max([b - a for a, b in zip([0] + T, T + [t])])
    print(f"{t:.0f} s | {n} obstáculos | {r:.1f} por minuto | maior trecho sem obstáculo novo: {vao:.0f} s | história B em {B} falas")
    print("nível:", "forte (6 ou mais)" if r >= 6 else "médio (4 a 6)" if r >= 4 else "fraco (menos de 4): criar complicação nova"); return r

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    medir(json.load(open(sys.argv[1], encoding="utf-8")), "curta" in sys.argv)
