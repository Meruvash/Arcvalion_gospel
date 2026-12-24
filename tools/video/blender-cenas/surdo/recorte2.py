# recorte sem erosão: contorno inteiro, cor de dentro intacta; o verde só sai da franja de 2 px
import cv2,numpy as np
def chave(n):
    I=cv2.imread(f'img/{n}.png').astype(np.float32); b,g,r=cv2.split(I)
    k=g-np.maximum(b,r); al0=np.clip(1-(k-24)/86,0,1); al0=cv2.GaussianBlur(cv2.erode(al0,np.ones((3,3))),(0,0),.7)
    ys,xs=np.where(al0>.5); cx=(max(0,ys.min()-4),ys.max()+5,max(0,xs.min()-4),xs.max()+5)   # caixa do recorte antigo
    al=np.clip(1-(k-12)/200,0,1); al[al<.06]=0
    fr=cv2.dilate((al<.97).astype(np.uint8),np.ones((5,5)))>0
    bg=cv2.blur(np.dstack([I*(al==0)[...,None],(al==0).astype(np.float32)]),(41,41)); bg=bg[...,:3]/np.maximum(bg[...,3:],1e-3); bg[bg.sum(2)<1]=(3,249,3)
    A=al[...,None]; F=np.clip((I-(1-A)*bg)/np.maximum(A,.25),0,255); gm=np.maximum(F[...,0],F[...,2]); F[...,1]=np.minimum(F[...,1],gm)
    o=np.where(fr[...,None],F,I)
    # pixel quase transparente: cor do vizinho opaco
    s=(al>.6).astype(np.float32)[...,None]; q=cv2.GaussianBlur(np.dstack([o*s,s]),(0,0),1.5); viz=q[...,:3]/np.maximum(q[...,3:],1e-4); o=np.where((al<.35)[...,None],np.where(q[...,3:]>1e-3,viz,20),o)
    return np.dstack([o,al*255]).astype(np.float32),cx
def salva(n,o): cv2.imwrite(f'tx/{n}.png',np.clip(o+.5,0,255).astype(np.uint8))
G=dict(cad_1=(511,16,1478),cad_2=(510,13,1473),cad_3=(513,32,1477),cad_4=(506,31,1480),cad_5=(511.5,15,1474),dr_senta_papel=(511,15,1474))
for n in 'cad_1 cad_2 cad_3 cad_4 cad_5 dr_senta_papel dr_mesa dr_plano dr_plano_g dr_tel dr_carimbo dr_fim'.split():
    o,(y0,y1,x0,x1)=chave(n)
    if n in G:
        cx,t,p=G[n]; s=1460/(p-t); al=o[...,3:]/255; w=cv2.warpAffine(np.dstack([o[...,:3]*al,o[...,3]]),np.float32([[s,0,530-cx*s],[0,s,20-t*s]]),(1060,1532),flags=cv2.INTER_CUBIC); wa=np.clip(w[...,3:]/255,0,1); o=np.dstack([np.where(wa>.02,w[...,:3]/np.maximum(wa,.02),20),wa*255])
    else: o=o[y0:y1,x0:x1]
    v=cv2.imread(f'ag3/antes/{n}.png',-1); assert v.shape==o.shape,(n,v.shape,o.shape); salva(n,o)
    a=o[...,3]/255; B,Gc,R=cv2.split(o[...,:3].astype(np.float32)); print(n,o.shape,'verde',int(((Gc>np.maximum(B,R)+12)&(a>.1)).sum()),'meio-transp dentro',int(((a<.97)&(cv2.erode((a>.5).astype(np.uint8),np.ones((9,9)))>0)).sum()))
# aro vazio dos óculos (fio amarelo) e restinho de verde em fio de cabelo
for n in 'cad_1 cad_2 cad_3 cad_4 cad_5 dr_senta_papel dr_mesa dr_plano dr_plano_g dr_tel dr_carimbo dr_fim'.split():
    o=cv2.imread(f'tx/{n}.png',-1).astype(np.float32); B,Gc,R,a=cv2.split(o); perto=cv2.dilate((a<250).astype(np.uint8),np.ones((17,17)))>0
    m=perto&(Gc>np.maximum(B,R)); Gc[m]=np.maximum(B,R)[m]; k=int(m.sum())
    if n in('dr_plano','dr_plano_g'):
        x0,x1,y0,y1=(325,372,175,270) if n=='dr_plano' else (250,322,325,465); z=np.zeros(a.shape,bool); z[y0:y1,x0:x1]=1; z&=(R>B+15)&(Gc>.72*R); Gc[z]=.64*R[z]; k=(k,int(z.sum()))
    print(n,'franja',k); salva(n,np.dstack([B,Gc,R,a]))
