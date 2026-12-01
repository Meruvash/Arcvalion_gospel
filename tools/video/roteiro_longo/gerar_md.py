"""Gera o .md legível do roteiro longo a partir do JSON (com tempos estimados pelo auditar_longo)."""
import json, sys, os, io, contextlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import auditar_longo as A
arq = sys.argv[1]; rot = json.load(open(arq, encoding='utf-8'))
T, res, nota, obrig = A.auditar(rot)
fmt = lambda s: f"{int(s//60)}:{int(s%60):02d}"
L = []
for x in rot['batidas']:
    voz = []
    if x['narr']: voz.append('NARR: ' + x['narr'])
    for ref, txt, quem in x['cit']: voz.append(f'{quem.upper()}: "{txt}" ({ref})')
    m = ', '.join(x['marcas'])
    L.append(f"| {fmt(x['t0'])} | {x['rodada'] or ''} | {m} | {x['imagem']} | {' · '.join(voz) or '—'} |")
aud = '\n'.join(f"- {'OK' if ok else 'FALHA'} {cod}: {info}" for cod, ok, p, info in res)
print(f"""## Roteiro (tempos estimados pelas palavras; a voz decide o tempo final)

| Tempo | Rodada | Marcas | Imagem | Voz |
|---|---|---|---|---|
""" + '\n'.join(L) + f"""

## Verificação matemática (`tools/video/roteiro_longo/auditar_longo.py`)

Duração estimada: **{T/60:.1f} min**. Nota **{nota:.2f}**, obrigatórias {'ok' if obrig else 'FALHARAM'}.

{aud}
""")
