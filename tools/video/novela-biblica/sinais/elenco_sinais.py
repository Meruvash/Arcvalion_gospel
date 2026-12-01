"""Elenco de "Os 7 sinais de Jesus contados por quem recebeu", no padrão aprovado (mescla: rosto ref2 + corpo cartum).
Usa as funções de jose/elenco.py e acrescenta as personagens deste episódio.
Uso: python3 elenco.py -> ficha_elenco.png (conferência)"""
import math, os, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'jose'))
sys.path.insert(0, os.path.join(HERE, '..', 'toon'))
import elenco as J
from elenco import VERM, AZUL, VERDE, OCRE, LINHO

POBRE = ((150, 130, 100), (114, 96, 72))
CINZA = ((130, 124, 116), (96, 90, 84))
E = {
    # Jesus: bonito e másculo (decisão do editor de 30/11/2026), túnica clara e manto vermelho-terra
    'jesus':     dict(pele='morena', cabelo='longo', barba='media', cor_cabelo=(58, 34, 22), cor_cabelo_l=(110, 70, 44), cor_barba=(58, 34, 22),
                      iris=(70, 48, 30), roupa=LINHO, manto=((150, 52, 40), (108, 34, 28)), expr='sereno', sardas=8, seed=40),
    'maria':     dict(pele='morena', fem=True, cabelo='longo', cor_cabelo=(40, 26, 20), veu=(60, 96, 150), roupa=((196, 176, 140), (156, 136, 100)),
                      expr='sereno', sardas=0, seed=41),
    'madalena':  dict(pele='clara', fem=True, cabelo='longo', cor_cabelo=(80, 40, 24), veu=(150, 60, 70), roupa=((170, 120, 110), (130, 86, 80)),
                      expr='triste', sardas=24, seed=42),
    'marta':     dict(pele='morena', fem=True, cabelo='longo', cor_cabelo=(30, 20, 16), veu=(190, 150, 80), roupa=OCRE, expr='triste', sardas=0, seed=43),
    'empregado': dict(pele='morena', cabelo='pontas', cor_cabelo=(30, 20, 14), roupa=POBRE, cinto=(110, 70, 40), expr='riso', sardas=18, seed=44),
    'empregado2': dict(pele='escura', cabelo='calvo', cor_cabelo=(20, 14, 12), roupa=POBRE, cinto=(110, 70, 40), expr='riso', sardas=0, seed=45),
    'dirigente': dict(pele='clara', cabelo='cacheado', barba='media', cor_cabelo=(70, 44, 30), roupa=((120, 40, 80), (86, 26, 58)), cinto=(226, 176, 60),
                      expr='riso', seed=46),
    'noivo':     dict(pele='clara', cabelo='pontas', cor_cabelo=(60, 36, 22), roupa=LINHO, faixa=None, cinto=(196, 58, 40), expr='medo', sardas=30, seed=47),
    'oficial':   dict(pele='clara', cabelo='calvo', barba='curta', cor_cabelo=(50, 32, 22), roupa=((60, 70, 120), (40, 46, 84)), manto=VERM,
                      cinto=(226, 176, 60), expr='medo', seed=48),
    'filho':     dict(pele='clara', cabelo='pontas', cor_cabelo=(60, 36, 22), roupa=LINHO, expr='riso', sardas=40, seed=49),
    'paralitico': dict(pele='morena', cabelo='longo', barba='cheia', cor_cabelo=(70, 60, 54), cor_barba=(110, 100, 92), roupa=CINZA,
                      expr='triste', idade=0.6, sardas=10, seed=50),
    'menino':    dict(pele='morena', cabelo='cacheado', cor_cabelo=(40, 26, 18), roupa=((90, 130, 90), (64, 96, 64)), expr='riso', sardas=30, seed=51),
    'andre':     dict(pele='morena', cabelo='pontas', barba='curta', cor_cabelo=(50, 30, 20), roupa=((110, 120, 140), (80, 88, 104)), expr='neutro', seed=52),
    'pedro':     dict(pele='morena', cabelo='cacheado', barba='cheia', cor_cabelo=(44, 30, 22), cor_barba=(60, 44, 34), roupa=((120, 96, 70), (88, 68, 48)),
                      manto=AZUL, expr='neutro', idade=0.35, seed=53),
    'tome':      dict(pele='clara', cabelo='pontas', barba='curta', cor_cabelo=(90, 56, 34), cor_barba=(90, 56, 34), roupa=VERDE, expr='bravo', seed=54),
    'joao':      dict(pele='clara', cabelo='longo', cor_cabelo=(110, 70, 40), roupa=((170, 150, 110), (130, 112, 80)), expr='sereno', sardas=36, seed=55),
    'cego':      dict(pele='morena', cabelo='longo', barba='curta', cor_cabelo=(36, 24, 18), roupa=POBRE, expr='neutro', sardas=12, seed=56),
    'fariseu':   dict(pele='clara', cabelo='grisalho_longo', barba='longa', cor_cabelo=(120, 110, 100), cor_barba=(140, 130, 120),
                      veu=(236, 230, 214), faixa=(50, 80, 150), roupa=((60, 60, 90), (40, 40, 64)), manto=((236, 230, 214), (196, 188, 170)),
                      expr='bravo', idade=0.6, seed=57),
    'fariseu2':  dict(pele='morena', cabelo='longo', barba='longa', cor_cabelo=(30, 20, 16), veu=(214, 200, 170), faixa=(140, 40, 40),
                      roupa=((90, 50, 50), (64, 34, 34)), expr='bravo', idade=0.4, seed=58),
    'lazaro':    dict(pele='morena', cabelo='longo', cor_cabelo=(40, 26, 20), veu=(236, 232, 220), roupa=((236, 232, 220), (200, 194, 178)),
                      listras=(196, 188, 170), expr='sereno', sardas=0, seed=59),
    'hoje':      dict(pele='morena', cabelo='cacheado', cor_cabelo=(24, 16, 12), roupa=((40, 90, 160), (28, 62, 118)), expr='sereno', sardas=14, seed=60),
}
for k, v in E.items():
    v.pop('faixa', None) if v.get('faixa') is None else None
J.ELENCO.update(E)
sprite = J.sprite
ELENCO = J.ELENCO

def ficha():
    nomes = list(E)
    cols = 6; cw, ch = 360, 470
    sheet = Image.new('RGB', (cols*cw, math.ceil(len(nomes)/cols)*ch), (60, 40, 30))
    for i, n in enumerate(nomes):
        im = sprite(n, s=0.7, olhos='fechados' if n == 'cego' else 'abertos')
        im.thumbnail((cw - 20, ch - 50))
        x, y = (i % cols)*cw + (cw - im.width)//2, (i//cols)*ch + 10
        sheet.paste(im, (x, y), im)
        ImageDraw.Draw(sheet).text(((i % cols)*cw + 12, (i//cols)*ch + ch - 34), n, fill=(255, 230, 180))
    out = os.path.join(HERE, 'ficha_elenco.png'); sheet.save(out); print(out)

if __name__ == '__main__':
    ficha()
