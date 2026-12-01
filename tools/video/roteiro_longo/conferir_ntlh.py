"""Confere, letra por letra, as citações de um roteiro longo (JSON) contra páginas NTLH salvas do BibleGateway.
Uso: python3 conferir_ntlh.py roteiro.json pasta_com_html [...]
Cada citação precisa ser trecho exato do versículo (ou dos versículos) da referência; só espaços e o travessão de fala
do começo são ignorados; "…" marca um corte, e as partes têm de aparecer na ordem."""
import json, re, sys, html, glob, os
LIVROS = {'Gênesis': 'Gen', 'João': 'John', 'Apocalipse': 'Rev', 'Mateus': 'Matt', 'Marcos': 'Mark', 'Lucas': 'Luke',
          'Hebreus': 'Heb', 'Colossenses': 'Col', 'Zacarias': 'Zech', 'Jó': 'Job', '1 Crônicas': '1Chr', 'Salmos': 'Ps',
          '1 Pedro': '1Pet', 'Efésios': 'Eph', 'Tiago': 'Jas', 'Romanos': 'Rom', '1 João': '1John'}
def indice(pastas):
    V = {}
    for p in pastas:
        for f in glob.glob(os.path.join(p, '*.html')):
            t = open(f, encoding='utf-8', errors='ignore').read()
            i = t.find('passage-text'); j = t.find('class="footnotes"', i)
            t = t[i:j if j > 0 else None]
            t = re.sub(r'<sup[^>]*class=.(footnote|crossreference).*?</sup>', '', t, flags=re.S)
            t = re.sub(r'<sup class="versenum">.*?</sup>|<span class="chapternum">.*?</span>', '', t, flags=re.S)
            t = re.sub(r'<h3>.*?</h3>', '', t, flags=re.S)
            W = {}
            for m in re.finditer(r'<span[^>]*class="text ([\w]+)-(\d+)-(\d+)"[^>]*>(.*?)</span>(?=\s*(?:<span|</p>|<p|<br|</div>|$))', t, flags=re.S):
                k = (m.group(1), int(m.group(2)), int(m.group(3)))
                W[k] = W.get(k, '') + ' ' + html.unescape(re.sub(r'<.*?>', '', m.group(4))).replace('\xa0', ' ')
            for k, v in W.items(): V.setdefault(k, v.strip())
    return V
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'^[—–-]\s*', '', s.replace('\n', ' '))).strip()
sem_esp = lambda s: re.sub(r'\s+', '', s)
def em_ordem(txt, fonte):
    """Cada parte da citação (separadas por "…", que marca corte) aparece na fonte, na ordem; espaços não contam."""
    f, i = sem_esp(fonte), 0
    for parte in [sem_esp(norm(p)) for p in txt.split('…') if p.strip()]:
        j = f.find(parte, i)
        if j < 0: return False
        i = j + len(parte)
    return True
def conferir(rot, V):
    falhas = []
    for x in rot['batidas']:
        for ref, txt, _ in x.get('cit', []):
            m = re.match(r'(.+?) (\d+):(\d+)(?:-(\d+))?$', ref)
            liv = LIVROS.get(m.group(1)); c, v1 = int(m.group(2)), int(m.group(3)); v2 = int(m.group(4) or v1)
            fonte = ' '.join(norm(re.sub(r'\s—\s?', ' ', V.get((liv, c, v), ''))) for v in range(v1, v2 + 1))
            fonte = re.sub(r'\s+', ' ', fonte.replace('— ', ''))
            if not fonte: falhas.append((ref, 'versículo não está no cache'))
            elif not em_ordem(txt, fonte): falhas.append((ref, f'NÃO BATE\n   roteiro: {txt}\n   NTLH:    {fonte}'))
    return falhas
if __name__ == '__main__':
    rot = json.load(open(sys.argv[1], encoding='utf-8')); V = indice(sys.argv[2:])
    f = conferir(rot, V); n = sum(len(x.get('cit', [])) for x in rot['batidas'])
    for ref, e in f: print('FALHA', ref, e)
    print(f'{n} citações; {len(f)} falhas')
