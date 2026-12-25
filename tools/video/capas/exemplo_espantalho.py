"""três capas para o mesmo vídeo, uma ideia diferente em cada uma (é o que o teste A/B do YouTube pede). python3 exemplo_espantalho.py PASTA_TX SAIDA"""
import sys; from capa import *
T, O = sys.argv[1].rstrip("/")+"/", sys.argv[2].rstrip("/")+"/"; SECO, FRIO = (255, 120, 30), (50, 120, 235)
def chuva(im, n=170, cor=(190, 225, 255), x0=0, x1=1, op=.75, seed=3):
    r = np.random.default_rng(seed); k = Image.new("RGBA", im.size); d = ImageDraw.Draw(k)
    for _ in range(n): x, y, l = r.uniform(x0-.1, x1)*W, r.uniform(-.1, 1)*H, r.uniform(.05, .12)*H; d.line((x, y, x-l*.22, y+l), fill=cor+(int(255*op*r.uniform(.5, 1)),), width=int(r.uniform(6, 13)))
    return Image.alpha_composite(im, k)
# A: a fala do gerente contra o que se vê
def a():
    c = Capa(T+"w_seca.png", ay=.36, claro=.78, cor=SECO, forca=.25, desfoque=5); c.clarao(.42, .30, .55, (255, 205, 80), .8); c.vinheta(.5)
    c.figura(T+"cb13/69.png", .675, -.03, 1.62, luz=(110, 215, 255)); c.figura(T+"do_ue.png", .155, .30, 2.15, luz=(255, 190, 70))
    c.texto([("“QUE ", BRANCO), ("SECA?”", AMARELO)], .30, .125, .106, 2); c.salva(O+"capa-A.jpg")
# B: dois mundos no mesmo quadro
def b():
    e = Capa(T+"w_seca.png", ax=.5, ay=.46, claro=.95, cor=SECO, forca=.35, desfoque=4); e.clarao(.12, .3, .8, (255, 215, 90), .8); e.figura(T+"do_fr.png", .245, .17, 2.35, luz=(255, 200, 80))
    f = Capa(T+"w_seca.png", ay=.46, claro=.55, cor=FRIO, forca=.85, desfoque=5); f.im = chuva(f.im); f.figura(T+"f_ge.png", .76, .15, 1.75, luz=(120, 215, 255)); f.im = chuva(f.im, 60, seed=9, op=.6)
    m = Image.new("L", (W, H)); ImageDraw.Draw(m).polygon([(W*.53, 0), (W, 0), (W, H), (W*.47, H)], fill=255); e.im.paste(f.im, (0, 0), m); ImageDraw.Draw(e.im).line([(W*.53, -20), (W*.47, H+20)], fill=BRANCO, width=26)
    e.texto([("VOCÊ VÊ", BRANCO)], .25, .10, .092); e.texto([("O BANCO VÊ", AMARELO)], .76, .10, .080); e.salva(O+"capa-B.jpg")
# C: quem mentiu foi pego
def d():
    c = Capa(T+"w_seca.png", ay=.36, claro=.68, cor=(230, 90, 60), forca=.3, desfoque=6); c.vinheta(.55); c.clarao(.44, .35, .5, (255, 190, 80), .7)
    c.figura(T+"es_medo.png", .70, .01, 1.75, luz=(110, 215, 255)); c.figura(T+"dr_dedo.png", .215, .17, 1.35, luz=(255, 190, 70))
    c.texto([("E ESSA ", BRANCO), ("ÁGUA?", AMARELO)], .315, .105, .10, 2); c.salva(O+"capa-C.jpg")
for f in (a, b, d): f()
prova_celular([O+f"capa-{x}.jpg" for x in "ABC"], O+"no-celular.png")
