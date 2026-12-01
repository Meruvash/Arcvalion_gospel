"""Verificador do padrão matemático de roteiro longo (docs/video/PADRAO_MATEMATICO_ROTEIRO.md).
Entrada: roteiro em JSON com 'batidas'. Cada batida tem:
  rodada (int ou null), marcas (lista), narr (texto do narrador), cit (lista de [referência, texto, voz]), pausa (s).
Marcas reconhecidas: gancho, promessa, rodada_inicio, vitoria_aparente, virada, re_gancho, segredo_meio, falsa_vitoria,
virada_principal, pico, sentenca, convite, rima, riso, licao, aplicacao.
O tempo de cada batida sai das palavras (narração a NARR_WPS palavras/s, citação a CIT_WPS) mais a pausa.
Uso: python3 auditar_longo.py roteiro.json"""
import json, re, sys, statistics
NARR_WPS, CIT_WPS = 2.4, 2.3
def pal(s): return len(re.findall(r"[\wÀ-ú]+", s or ''))
def tempos(b):
    t = 0.0
    for x in b:
        x['t0'] = t
        d = pal(x.get('narr'))/NARR_WPS + sum(pal(c[1])/CIT_WPS + 0.4 for c in x.get('cit', [])) + x.get('pausa', 0.6)
        x['dur'] = d; t += d
    return t
def auditar(rot):
    b = rot['batidas']; T = tempos(b)
    pos = lambda m: [x['t0']/T for x in b if m in x.get('marcas', [])]
    res = []
    def r(cod, ok, peso, info): res.append((cod, bool(ok), peso, info))
    g = [x for x in b if 'gancho' in x.get('marcas', [])]
    gfim = max(x['t0'] + x['dur'] for x in g) if g else 0
    r('L1', g and gfim <= max(30, 0.03*T), 'obrig', f'gancho termina em {gfim:.0f} s')
    q = sum((x.get('narr') or '').count('?') for x in g)
    r('L2', q >= 4 and gfim/max(q, 1) <= 15, 1.0, f'{q} perguntas no gancho ({gfim/max(q, 1):.0f} s por pergunta)')
    r('L3', pos('promessa') and pos('promessa')[0] <= gfim/T + 0.01, 1.0, 'promessa no gancho' if pos('promessa') else 'sem promessa')
    rodadas = sorted({x['rodada'] for x in b if x.get('rodada')})
    r('L4', 8 <= len(rodadas) <= 16, 1.0, f'{len(rodadas)} rodadas')
    ini = {k: min(x['t0'] for x in b if x.get('rodada') == k) for k in rodadas}
    fim = {k: max(x['t0'] + x['dur'] for x in b if x.get('rodada') == k) for k in rodadas}
    dur = {k: fim[k] - ini[k] for k in rodadas}
    r('L5', sum(1 for k in rodadas if ini[k]/T < 0.20) >= 3, 0.8, f"{sum(1 for k in rodadas if ini[k]/T < 0.20)} rodadas antes de 20%")
    med = statistics.median(dur.values()) if dur else 0
    pil = [k for k in rodadas if dur[k] >= 1.5*med and ini[k]/T >= 0.35]
    r('L6', len(pil) >= 2, 0.8, f'rodadas-pilar depois de 35%: {pil} (mediana {med:.0f} s)')
    fr = []
    for k in rodadas:
        v = [x['t0'] for x in b if x.get('rodada') == k and ('virada' in x.get('marcas', []) or 'virada_principal' in x.get('marcas', []))]
        if v and dur[k] > 0: fr.append((v[0] - ini[k])/dur[k])
    mv = statistics.median(fr) if fr else 0
    r('L7', 0.5 <= mv <= 0.8, 0.8, f'virada a {mv:.2f} da rodada (mediana de {len(fr)})')
    sm = pos('segredo_meio'); r('L8', sm and 0.45 <= sm[0] <= 0.58, 0.7, f'segredo do meio a {sm[0]:.2f}' if sm else 'sem segredo do meio')
    fv = pos('falsa_vitoria'); r('L9', fv and 0.58 <= fv[0] <= 0.70, 1.0, f'falsa vitória a {fv[0]:.2f}' if fv else 'sem falsa vitória')
    vp = pos('virada_principal'); r('L10', fv and vp and 0 < vp[0] - fv[0] <= 0.08, 1.0, f'virada principal a {vp[0]:.2f}' if vp else 'sem virada principal')
    pc = pos('pico'); r('L11', pc and 0.70 <= pc[0] <= 0.88, 0.8, f'pico a {pc[0]:.2f}' if pc else 'sem pico')
    st = pos('sentenca'); r('L12', st and 0.92 <= st[0] <= 0.97, 0.7, f'sentença a {st[0]:.2f}' if st else 'sem sentença')
    cv = pos('convite'); r('L13', cv and cv[0] >= 0.95, 'obrig', f'convite a {cv[0]:.2f}' if cv else 'sem convite')
    r('L14', len(pos('rima')) >= 1, 0.6, f"{len(pos('rima'))} rimas")
    rg = sorted([x['t0'] for x in b if 're_gancho' in x.get('marcas', []) or 'rodada_inicio' in x.get('marcas', [])] + [0, T])
    gap = max(b2 - a for a, b2 in zip(rg, rg[1:]))
    r('L15', gap <= 90, 1.0, f'maior intervalo sem re-gancho: {gap:.0f} s')
    words = sum(pal(x.get('narr')) + sum(pal(c[1]) for c in x.get('cit', [])) for x in b)
    wpm = words/(T/60); r('L16', 120 <= wpm <= 160, 0.6, f'{wpm:.0f} palavras/min')
    sem_ref = [c for x in b for c in x.get('cit', []) if not re.search(r'\d+:\d+', c[0])]
    r('L17', not sem_ref, 'obrig', f'{len(sem_ref)} citações sem referência')
    ri = pos('riso'); r('L18', ri and 0.35 <= ri[0] <= 0.75, 0.4, f'riso a {ri[0]:.2f}' if ri else 'sem riso')
    li = pos('licao'); ap = pos('aplicacao')
    r('L19', len(li) >= 3 and ap and 0.85 <= ap[0] <= 0.95, 0.8, f'{len(li)} pontos da lição; aplicação a {ap[0]:.2f}' if ap else f'{len(li)} pontos da lição; sem aplicação')
    pesos = [p for _, _, p, _ in res if p != 'obrig']
    nota = sum(p for _, ok, p, _ in res if ok and p != 'obrig')/sum(pesos)
    obrig = all(ok for _, ok, p, _ in res if p == 'obrig')
    return T, res, nota, obrig
if __name__ == '__main__':
    rot = json.load(open(sys.argv[1], encoding='utf-8'))
    T, res, nota, obrig = auditar(rot)
    print(f'duração estimada: {T/60:.1f} min')
    for cod, ok, p, info in res: print(f"{'OK ' if ok else 'FALHA'} {cod} ({p}): {info}")
    print(f'nota {nota:.2f}; obrigatórias {"ok" if obrig else "FALHARAM"}; {"APROVADO" if nota >= 0.85 and obrig else "REPROVADO"}')
