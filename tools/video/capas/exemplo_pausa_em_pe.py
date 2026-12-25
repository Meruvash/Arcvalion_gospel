"""capa em pé (1080x1920) de "E se você apertasse pausa?": o essencial fica dentro do 4:5 central, que é o que aparece na grade"""
import sys; sys.path.insert(0,"/home/user/Arcvalion_gospel/tools/video/capas"); import capa; capa.W,capa.H=2160,3840
src=open("/home/user/Arcvalion_gospel/tools/video/capas/exemplo_pausa.py").read().split("def a():")[0].replace("sys.argv[1]","'tx'").replace("sys.argv[2]","'capas'"); exec(src); W,H=2160,3840
c=Capa(T+"w_faz.png",ax=.5,ay=.2,claro=.62,cor=(40,90,190),forca=.45,desfoque=6); c.vinheta(.5); c.clarao(.2,.75,.5,(255,190,70),.6)
c.figura(gelo("di_cobra"),.50,.20,.50,luz=AZUL,claro=1.15); c.figura(gelo("ge_para"),.80,.235,.56,luz=AZUL,claro=1.15); c.figura(gelo("ad_cobra"),.27,.225,.54,luz=AZUL,claro=1.15); c.figura(T+"do_controle.png",.40,.46,.62,luz=QUENTE)
pausa(c,.80,.60,.075); c.texto([("PAUSADO",AMARELO)],.5,.805,.068,0); c.im=c.im.resize((1080,1920),Image.LANCZOS); c.salva("capas/capa-em-pe.jpg")
