"""três capas de "E se você apertasse pausa?" (recuperação judicial). python3 exemplo_pausa.py PASTA_TX SAIDA"""
import sys; from capa import *
T, O = sys.argv[1].rstrip("/")+"/", sys.argv[2].rstrip("/")+"/"; AZUL = (110, 215, 255); QUENTE = (255, 190, 70)
def gelo(n):
    a = np.asarray(abre(T+n+".png")).astype(np.float32); l = (a[..., :3]*np.array([.30, .59, .11])).sum(2, keepdims=True)/255; g = np.array([150, 214, 255])*(.25+.85*l)+l**3*60; a[..., :3] = np.clip(a[..., :3]*.2+g*.8, 0, 255); return Image.fromarray(a.astype(np.uint8))
def pausa(c, x, y, r):
    d = ImageDraw.Draw(c.im); X, Y, R = x*W, y*H, r*H; d.ellipse((X-R, Y-R, X+R, Y+R), fill=(14, 20, 44, 255), outline=AZUL+(255,), width=int(R*.13))
    for k in (-.36, .10): d.rounded_rectangle((X+k*R, Y-.45*R, X+(k+.27)*R, Y+.45*R), int(R*.05), fill=BRANCO)
def a():
    c = Capa(T+"w_faz.png", ay=.2, claro=.62, cor=(40, 90, 190), forca=.45, desfoque=6); c.vinheta(.5); c.clarao(.12, .5, .8, (255, 190, 70), .6)
    c.figura(gelo("di_cobra"), .70, .16, 1.15, luz=AZUL, claro=1.15); c.figura(gelo("ge_para"), .875, .20, 1.25, luz=AZUL, claro=1.15); c.figura(gelo("ad_cobra"), .545, .20, 1.2, luz=AZUL, claro=1.15); c.figura(T+"do_controle.png", .17, .13, 1.45, luz=QUENTE)
    pausa(c, .455, .22, .135); c.texto([("PAUSADO", AMARELO)], .765, .115, .115, 0); c.salva(O+"capa-A.jpg")
def b():
    e = Capa(T+"w_faz.png", ay=.25, claro=.7, cor=(255, 90, 40), forca=.35, desfoque=6); e.figura(T+"ge_para.png", .36, .24, 1.2, luz=QUENTE); e.figura(T+"ad_cobra.png", .15, .22, 1.3, luz=QUENTE)
    f = Capa(T+"w_col.png", ay=.25, claro=1.0, desfoque=5); f.figura(T+"tr_colhe_b.png", .71, .30, .72, luz=(255, 236, 150))
    m = Image.new("L", (W, H)); ImageDraw.Draw(m).polygon([(W*.53, 0), (W, 0), (W, H), (W*.47, H)], fill=255); e.im.paste(f.im, (0, 0), m); ImageDraw.Draw(e.im).line([(W*.53, -20), (W*.47, H+20)], fill=BRANCO, width=26)
    e.texto([("DIA 1", BRANCO)], .24, .115, .115); e.texto([("DIA 180", AMARELO)], .765, .115, .115); e.salva(O+"capa-B.jpg")
def d():
    c = Capa(T+"w_faz.png", ay=.25, claro=.66, cor=(40, 90, 190), forca=.25, desfoque=8); c.vinheta(.5); c.figura(T+"tr_lencol.png", .60, .17, .98, luz=QUENTE); c.figura(T+"ge_sofa.png", .47, .30, 1.35, luz=AZUL); c.figura(T+"do_bracos.png", .115, .24, 1.35, luz=QUENTE)
    c.texto([("“É UM ", BRANCO), ("SOFÁ”", AMARELO)], .62, .105, .11, 2); c.salva(O+"capa-C.jpg")
for k in (a, b, d): k()
prova_celular([O+f"capa-{x}.jpg" for x in "ABC"], O+"no-celular.png")
