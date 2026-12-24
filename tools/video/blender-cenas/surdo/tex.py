import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
R=lambda n:(lambda i:i if i.shape[2]==4 else cv2.cvtColor(i,cv2.COLOR_BGR2BGRA))(cv2.imread(f"tx/{n}.png",-1))
S=lambda n,o:cv2.imwrite(f"tx/{n}.png",np.clip(o,0,255).astype(np.uint8))
def bor(n,s,fim):
    o=R(n).astype(np.float32); p=int(3*s); o=cv2.copyMakeBorder(o,p,p,p,p,cv2.BORDER_CONSTANT,value=(0,0,0,0)); a=o[...,3:]/255; q=cv2.GaussianBlur(np.dstack([o[...,:3]*a,o[...,3]]),(0,0),s); a=q[...,3:]/255; S(f"{n}_{fim}",np.dstack([q[...,:3]/np.maximum(a,.01),q[...,3]]))
for n,s,f in [("c_tufo",6,"d"),("c_tufo",16,"dd"),("n_cerca",5,"d"),("n_cerca",14,"dd"),("c_casa",6,"d"),("do_co",9,"d"),("do_tc",10,"d"),("n_tocos",7,"d"),("n_tocos",20,"dd"),("n_castical",11,"d"),("n_panela",8,"d"),("n_familia",5,"d"),("n_estrada",7,"d"),("n_cadeado",10,"d"),("n_envelope",12,"d"),("n_caminhao",7,"d"),("n_lote",6,"d"),("co_co",12,"d"),("b_sala",9,"d"),("dr_co",8,"d"),("do_fr",6,"d"),("n_prefeito",7,"d"),("n_porta",5,"d")]: bor(n,s,f)
# terra que passa a ser dele: verde dourado
c=R("b_chao").astype(np.float32); h=cv2.cvtColor(c[...,:3].astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); l=c[...,:3].mean(2,keepdims=True); m=np.array((74,176,170),np.float32)*(l/l.mean())**1.1; S("chao_meu",np.dstack([m*.9+c[...,:3]*.1,c[...,3]]))
b=R("b_mapa").astype(np.float32); hs=cv2.cvtColor(b[...,:3].astype(np.uint8),cv2.COLOR_BGR2HSV); rio=cv2.dilate(((b[...,0]>b[...,1]-4)&(b[...,0]>120)).astype(np.uint8),np.ones((5,5)))>0; verde=(~rio)[...,None]; l=b[...,:3].mean(2,keepdims=True); S("mapa_cru",np.dstack([np.where(verde&(l<165),np.array((168,208,232),np.float32)*(l/118)**.55,b[...,:3]),b[...,3]]))
ys,xs=np.where((hs[...,1]<95)&(hs[...,2]>200)); q=(xs>300)&(xs<800); print("lote cru",np.median(xs[q]),np.median(ys[q]),b.shape)
# papéis
F=lambda t,p="../filho/Jost.ttf",w=700: (lambda f:(f.set_variation_by_axes([w]),f)[1])(ImageFont.truetype(p,t))
def papel(n,L,cor=(250,240,220),w=1000,h=1300,sel=True):
    im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((8,8,w-8,h-8),14,fill=cor+(255,),outline=(26,18,24,255),width=9); d.rectangle((46,46,w-46,h-46),outline=(120,86,70,255),width=4)
    for t,y,s,c,fonte in L:
        f=F(s,"../filho/Cinzel.ttf" if fonte=="c" else "../filho/Jost.ttf",800); d.text((w/2,y),t,font=f,fill=c+(255,),anchor="mm")
    for y in (range(560,h-330,62) if sel=="linhas" else ()): d.line((110,y,w-110,y),fill=(150,120,104,255),width=5)
    if sel:
        d.ellipse((w-290,h-300,w-110,h-120),fill=(176,24,30,255),outline=(40,8,14,255),width=8); d.ellipse((w-255,h-265,w-145,h-155),outline=(240,120,100,255),width=5)
    im.save(f"tx/{n}.png")
K=(36,24,30); papel("esc_a",[("ESCRITURA",150,120,K,"c"),("DONO",330,70,(120,86,70),"j"),("O VIZINHO",450,130,K,"j")],sel="linhas"); papel("esc_b",[("ESCRITURA",150,120,K,"c"),("DONO",330,70,(120,86,70),"j"),("VOCÊ",450,170,(176,24,30),"j")],sel="linhas")
papel("p_itr",[("IMPOSTO",190,140,K,"c"),("ATRASADO",350,140,(176,24,30),"j")],sel="linhas"); papel("p_mat",[("MATRÍCULA",190,125,K,"c"),("DO IMÓVEL",330,90,(120,86,70),"j")],sel="linhas"); papel("p_emb",[("EMBARGO?",190,130,(176,24,30),"c"),("IBAMA",340,120,K,"j")],sel="linhas")
# linha da divisa
im=Image.new("RGBA",(1600,60),(0,0,0,0)); d=ImageDraw.Draw(im); [d.rounded_rectangle((x,14,x+110,46),14,fill=(255,236,190,255),outline=(40,20,24,255),width=6) for x in range(20,1600,170)]; im.save("tx/divisa.png")
# folha ¾ com texto no papel dele
o=R("dr_p_papel"); print(o.shape)
import glob,os
for p in glob.glob("tx/w_*.png"):
    n=os.path.basename(p)[:-4]
    if n[-2:]=="_d" or n[-3:]=="_dd" or any(k in n for k in("pano","mesa","banco","salao","chao","topo")): continue
    bor(n,2.6,"d")
bor("w_flor",13,"dd"); bor("w_milho",13,"dd")
for n in("w_banco","w_salao"): S(n+"_d",np.dstack([cv2.GaussianBlur(R(n)[...,:3],(0,0),2.2),R(n)[...,3]]))
for n in("w_chao","w_chao2","w_topo"):
    if os.path.exists(f"img/{n}.png"): S(n,cv2.cvtColor(cv2.imread(f"img/{n}.png"),cv2.COLOR_BGR2BGRA))
