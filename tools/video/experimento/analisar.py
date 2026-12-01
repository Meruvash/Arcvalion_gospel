"""Análise do experimento das big ideas (docs/video/EXPERIMENTO_BIG_IDEAS.md).
Lê plano_videos.csv já preenchido com os números do YouTube Studio (7 dias depois de cada publicação) e estima o
efeito de cada big idea por mínimos quadrados, num modelo aditivo:
  log(views_7d) = b0 + soma(b_ideia * presença) + g1*ordem + g2*demanda + erro
(o termo de ordem absorve o crescimento do canal; a demanda é a do autocomplete, de 0 a 3).
Também faz o mesmo para o % assistido médio e para o % que viu em vez de pular (Shorts), com intervalo por bootstrap.
Uso: python3 analisar.py [plano_videos.csv]"""
import csv, sys, math
import numpy as np
IDEIAS = 'PCDMF'
NOME = {'P': 'outro ponto de vista', 'C': 'catálogo', 'D': 'detalhe escondido', 'M': 'pergunta que dá medo', 'F': 'fim dos tempos'}
def carrega(arq):
    rows = [r for r in csv.DictReader(open(arq)) if r.get('views_7d')]
    return rows
def matriz(rows):
    X = []
    for r in rows:
        x = [1.0] + [1.0 if i in r['ideias'] else 0.0 for i in IDEIAS[:-1]]   # 'F' é a referência (evita colinearidade)
        x += [float(r['ordem_publicacao']), float(r.get('demanda_autocomplete') or 0)]
        X.append(x)
    return np.array(X)
def ajusta(X, y):
    b, *_ = np.linalg.lstsq(X, y, rcond=None); return b
def relatorio(rows, campo, transf=lambda v: v, nome=''):
    y = np.array([transf(float(r[campo])) for r in rows if r.get(campo)])
    rows = [r for r in rows if r.get(campo)]
    if len(rows) < 7:
        print(f'{nome}: só {len(rows)} vídeos com dado; são precisos 7 ou mais para estimar 5 ideias + ordem + demanda'); return
    X = matriz(rows); b = ajusta(X, y)
    rng = np.random.default_rng(1); boot = []
    for _ in range(2000):
        k = rng.integers(0, len(y), len(y))
        try: boot.append(ajusta(X[k], y[k]))
        except Exception: pass
    boot = np.array(boot)
    print(f'\n{nome} (efeito em relação a "fim dos tempos"; intervalo de 80% por bootstrap)')
    efeitos = []
    for j, i in enumerate(IDEIAS[:-1], start=1):
        lo, hi = np.percentile(boot[:, j], [10, 90]); efeitos.append((b[j], i, lo, hi))
    efeitos.append((0.0, 'F', 0.0, 0.0))
    for e, i, lo, hi in sorted(efeitos, reverse=True):
        print(f'  {NOME[i]:24s} {e:+.3f}  [{lo:+.3f}, {hi:+.3f}]')
if __name__ == '__main__':
    rows = carrega(sys.argv[1] if len(sys.argv) > 1 else 'plano_videos.csv')
    print(f'{len(rows)} vídeos com dados de 7 dias')
    relatorio(rows, 'views_7d', lambda v: math.log(max(v, 1)), 'log(visualizações em 7 dias)')
    relatorio(rows, 'pct_assistido_medio', float, '% assistido médio')
    relatorio(rows, 'pct_viu_vs_pulou', float, '% que viu em vez de pular (Shorts)')
    relatorio(rows, 'ctr_7d', float, 'taxa de cliques (vídeo longo)')
