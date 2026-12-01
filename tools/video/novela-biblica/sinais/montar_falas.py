"""Monta falas.json a partir do roteiro aprovado (docs/video/roteiros/os-7-sinais-de-jesus.json, aprovado pelo editor em
01/12/2026): a narração de cada batida em frases, e cada citação bíblica na voz de quem fala.
Uso: python3 montar_falas.py"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
ROT = json.load(open(os.path.join(HERE, '..', '..', '..', '..', 'docs', 'video', 'roteiros', 'os-7-sinais-de-jesus.json'), encoding='utf-8'))
def frases(s):
    partes = [p.strip() for p in re.split(r'(?<=[.!?])\s+', s) if p.strip()]
    out = []
    for p in partes:                                   # frase curta (até 4 palavras) vai junto com a seguinte
        if out and len(out[-1].split()) <= 4 and not out[-1].endswith(':'):
            out[-1] += ' ' + p
        else:
            out.append(p)
    if len(out) > 1 and len(out[-1].split()) <= 3:
        last = out.pop(); out[-1] += " " + last
    return out
# citações que juntam a fala da personagem e a narração do evangelista: cada parte na sua voz
PARTES = {'João 19:30': [('jesus', 'Tudo está completado!'), ('narrador', 'Então baixou a cabeça e morreu.')],
          'João 9:34': [('fariseu', 'Você nasceu cheio de pecado e é você que quer nos ensinar?'), ('narrador', 'E o expulsaram da sinagoga.')]}
F = []
for bi, x in enumerate(ROT['batidas']):
    for fr in frases(x['narr'] or ''):
        F.append(dict(id=len(F) + 1, batida=bi, quem='narrador', fala=fr))
    for ref, txt, quem in x['cit']:
        for q, t in PARTES.get(ref, [(quem, txt)]):
            F.append(dict(id=len(F) + 1, batida=bi, quem=q, fala=t, ref=ref))
for f in F:                                           # ajuste de fala para a voz não engolir o plural
    if f['fala'] == 'Queriam um Jesus que desse pão.': f['fala'] = 'Eles queriam um Jesus que desse pão.'
json.dump(F, open(os.path.join(HERE, 'falas.json'), 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print(len(F), 'falas', Counter(f['quem'] for f in F))
