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
    m = ', '.join(x['marcas'] + [f'**abre** {l}' for l in x.get('abre', [])] + [f'**fecha** {l}' for l in x.get('fecha', [])])
    L.append(f"| {fmt(x['t0'])} | {x['rodada'] or ''} | {m} | {x['imagem']} | {' · '.join(voz) or '—'} |")
ab, fe = A.loops(rot['batidas'])
LP = '\n'.join(f"| {l} | {d['tipo']} | {d['pergunta']} | {fmt(ab.get(l, 0))} | {fmt(fe.get(l, 0))} |" for l, d in sorted(rot.get('loops', {}).items(), key=lambda kv: ab.get(kv[0], 0)))
aud = '\n'.join(f"- {'OK' if ok else 'FALHA'} {cod}: {info}" for cod, ok, p, info in res)
print(f"""## Loops abertos e fechados

| Loop | Tipo | Pergunta que fica na cabeça | Abre | Fecha |
|---|---|---|---|---|
""" + LP + f"""

## Roteiro (tempos estimados pelas palavras; a voz decide o tempo final)

| Tempo | Rodada | Marcas | Imagem | Voz |
|---|---|---|---|---|
""" + '\n'.join(L) + f"""

## Verificação matemática (`tools/video/roteiro_longo/auditar_longo.py`)

Duração estimada: **{T/60:.1f} min**. Nota **{nota:.2f}**, obrigatórias {'ok' if obrig else 'FALHARAM'}.

{aud}
""")
