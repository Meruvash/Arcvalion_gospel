"""Capa: python3 capa.py -> capa-9x16.jpg (1080x1920) e capa-4x5.jpg (1080x1350), mais capa_mini.jpg (as duas em 200 px de largura, para conferir)."""
import cv2,numpy as np,os
from compoe import cola,texto,J,W
import compoe
def papel(t):                                     # escreve PROCURAÇÃO no papel em branco que o golpista segura
    from PIL import Image,ImageDraw; im=Image.new("L",(1200,1720),255); d=ImageDraw.Draw(im); d.text((600,190),"PROCURAÇÃO",font=compoe.fonte(compoe.C_,134,900),fill=25,anchor="mm"); d.line((90,300,1110,300),fill=60,width=12)
    for i,y in enumerate(range(430,1300,118)): d.line((110,y,(1090 if y<650 else 800)-(i%3)*50,y),fill=150,width=20)
    d.line((110,1560,700,1560),fill=60,width=10); d.line([(150+k*8,1500+np.sin(k*.55)*(52-k*.5)) for k in range(62)],fill=70,width=13,joint="curve")
    M=cv2.getPerspectiveTransform(np.float32([(0,0),(1200,0),(1200,1720),(0,1720)]),np.float32([(657,152),(948,150),(910,572),(628,565)])); k=cv2.warpPerspective(cv2.GaussianBlur(np.array(im),(0,0),1.6),M,(t.shape[1],t.shape[0]),flags=cv2.INTER_AREA,borderValue=255)[...,None]/255.
    m=(t[...,:3].min(2)>205)[...,None]; t[...,:3]=np.where(m,t[...,:3]*k,t[...,:3]); return t
def rec(n,e,gira=0,luz=1.):
    t=cv2.imread(f"tx/{n}.png",-1).astype(np.float32)
    if n=="cp_go": t=papel(t)
    t[...,:3]*=t[...,3:]/255*luz; h,w=t.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),gira,e); c,s=abs(M[0,0]),abs(M[0,1]); w2,h2=int(w*c+h*s),int(w*s+h*c); M[:,2]+=(w2/2-w/2,h2/2-h/2); return cv2.warpAffine(t,M,(w2,h2),flags=cv2.INTER_CUBIC if e>1 else cv2.INTER_AREA).clip(0,255)
def poe(q,t,x,y,sombra=34,filete=0):               # x,y = canto; sombra projetada atrás e filete claro em volta
    H=q.shape[0]; p=80; T=cv2.copyMakeBorder(t,p,p,p,p,cv2.BORDER_CONSTANT); a=T[...,3]
    s=cv2.GaussianBlur(a,(0,0),sombra)*.62; z=np.zeros_like(T); z[...,3]=s; compoe.H=H; cola(q,z,x+t.shape[1]/2+16,y+t.shape[0]/2+22)
    if filete: k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*filete+1,)*2); f=cv2.GaussianBlur(cv2.dilate(a,k),(0,0),1.2); z=np.dstack([f*.86,f*.97,f,f]); cola(q,z,x+t.shape[1]/2,y+t.shape[0]/2)
    cola(q,t,x+t.shape[1]/2,y+t.shape[0]/2)
GO="cp_go" if os.path.exists("tx/cp_go.png") else "go_caneta"
def capa(H,do,go,tit,arq):
    b=cv2.imread("tx/w_cart.png")[...,:3][60:760]; e=max(1080/b.shape[1],H/b.shape[0]); b=cv2.resize(b,None,fx=e,fy=e,interpolation=cv2.INTER_CUBIC); x=(b.shape[1]-1080)//2; q=cv2.GaussianBlur(b[:H,x:x+1080],(0,0),7).astype(np.float32)
    yy,xx=np.mgrid[0:H,0:1080].astype(np.float32); q=q*np.array((.80,.66,.62),np.float32); g=np.exp(-((xx-do[3])**2+(yy-do[4])**2)/(2*430**2))[...,None]; q=q*(1-.75*g)+np.array((120,205,255),np.float32)*.75*g
    poe(q,rec(GO,go[0],go[3],.97),go[1],go[2],30); poe(q,rec("do_orelha",do[0]),do[1],do[2],40,9)
    y=np.clip((yy-(tit-250))/330,0,1)[...,None]; q[:]=q*(1-.80*y)+np.array((26,10,18),np.float32)*.80*y; compoe.H=H
    cola(q,texto("SURDO?",J,228,900,(255,214,40,255),22),540,tit); cola(q,texto("o golpista acreditou",J,96,800,(255,255,255,255),13),540,tit+184)
    cv2.imwrite(arq,np.clip((q-128)*1.05+130,0,255).astype(np.uint8),[1,95]); return q
if __name__=="__main__":
    capa(1920,(1.52,-190,560,520,850),(1.0,50,70,0),1370,"capa-9x16.jpg")
    capa(1350,(1.20,-100,340,480,570),(.72,300,10,0),1045,"capa-4x5.jpg")
    a,b=[cv2.resize(cv2.imread(f"capa-{n}.jpg"),(200,h),interpolation=cv2.INTER_AREA) for n,h in(("9x16",356),("4x5",250))]; m=np.full((356,420,3),90,np.uint8); m[:,:200]=a; m[:250,220:]=b; cv2.imwrite("capa_mini.jpg",m); print("ok",GO)
