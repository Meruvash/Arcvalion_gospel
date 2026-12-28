"""assinatura falsa e linhas nos papéis do leiloeiro; porta de código"""
import cv2,numpy as np,math
from PIL import Image,ImageDraw
def assina(d,x,y,l,cor=(30,40,120),w=7):
    # rabisco enfeitado: laço grande, ondas e risco embaixo
    P=[]
    for i in range(260):
        t=i/259; a=t*2*math.pi*5.2; r=(1-.55*t); P.append((x+l*(.02+.90*t)+l*.075*r*math.cos(a*1.0+2.2),y-l*(.16*math.exp(-((t-.08)/.12)**2)+.10*math.exp(-((t-.55)/.10)**2))-l*.085*r*math.sin(a)))
    d.line(P,fill=cor,width=w,joint="curve"); Q=[(x+l*(.95-1.0*k/60),y+l*(.10+.035*math.sin(k/60*7))) for k in range(61)]; d.line(Q,fill=cor,width=w-1,joint="curve")
def faz(n,x0,y0,x1,y1,sk):
    im=cv2.imread(f"tx/{n}.png",-1); m=((im[...,:3].min(2)>205)&(im[...,3]>200)).astype(np.uint8); k,l,s,_=cv2.connectedComponentsWithStats(m); i=1+s[1:,4].argmax(); m=(l==i)
    c=Image.fromarray(cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2RGB)); d=ImageDraw.Draw(c); L=x1-x0; g=(176,166,160)
    d.rectangle((x0-60,y0-60,x1+60,y1+60),fill=(255,250,236)); d.line((x0+L*.2,y0+45,x1-L*.2,y0+42),fill=(40,40,60),width=16)
    for j in range(5): y=y0+110+j*48; d.line((x0+30,y,x1-30-(j*47)%90,y+sk),fill=g,width=9)
    yb=y1-105; d.line((x0+40,yb+42,x1-40,yb+42+sk),fill=(60,50,60),width=5); assina(d,x0+55,yb+8,L-110)
    o=cv2.cvtColor(np.array(c),cv2.COLOR_RGB2BGR); im[...,:3]=np.where(m[...,None],o,im[...,:3]); cv2.imwrite(f"tx/{n}.png",im)
import subprocess; subprocess.run(["python3","corta.py","le_papel","le_olha"],stdout=subprocess.DEVNULL)
faz("le_papel",85,605,465,1215,-6); faz("le_olha",110,612,452,1078,0)
# folha da assinatura de perto
im=Image.new("RGBA",(1000,700)); d=ImageDraw.Draw(im); d.rounded_rectangle((8,8,992,692),10,fill=(255,250,236),outline=(20,12,16),width=10)
for j in range(4): d.line((90,90+j*62,900-(j*97)%180,90+j*62),fill=(186,176,168),width=13)
d.line((110,560,890,560),fill=(60,50,60),width=8); assina(d,150,500,680,w=15); o=np.array(im)[...,[2,1,0,3]]; cv2.imwrite("tx/n_assin.png",o)
# porta
im=Image.new("RGBA",(620,1300)); d=ImageDraw.Draw(im); K=(20,12,16)
d.rectangle((6,6,614,1296),fill=(250,214,120),outline=K,width=12); d.rectangle((60,60,560,1296),fill=(122,40,52),outline=K,width=12)
for x in(100,330):
    for y,h in((110,420),(580,640)): d.rectangle((x,y,x+190,y+h),fill=(146,54,62),outline=K,width=8); d.line((x+14,y+h-14,x+176,y+h-14),fill=(92,26,40),width=10)
d.ellipse((490,690,540,740),fill=(255,206,70),outline=K,width=8); cv2.imwrite("tx/n_portar.png",np.array(im)[...,[2,1,0,3]])
# retrato oval da placa
im=cv2.imread("tx/n_arco.png",-1); h,w=im.shape[:2]; cx,cy=int(w*.505),int(h*.195); r=int(w*.19); c=im[cy-r:cy+r,cx-r:cx+r].copy(); Y,X=np.mgrid[-r:r,-r:r]; k=np.clip((1-np.hypot(X/(r*1.),Y/(r*1.0)))*r,0,1); c=cv2.resize(c,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); cv2.imwrite("a_ret.png",c); print(im.shape,r)
