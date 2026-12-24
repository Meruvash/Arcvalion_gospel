# registro das fases pelo cinto, uma escala só; saída RGBA + info + folha + teste
import cv2,numpy as np,json,os,subprocess,glob
def chave(I):   # recorte sem comer o contorno (base: ag3/recorte2.py)
    I=I.astype(np.float32); b,g,r=cv2.split(I); k=g-np.maximum(b,r); al=np.clip(1-(k-12)/200,0,1); al[al<.06]=0
    fr=cv2.dilate((al<.97).astype(np.uint8),np.ones((5,5)))>0; bg=cv2.blur(np.dstack([I*(al==0)[...,None],(al==0).astype(np.float32)]),(41,41)); bg=bg[...,:3]/np.maximum(bg[...,3:],1e-3); bg[bg.sum(2)<1]=(3,249,3)
    A=al[...,None]; F=np.clip((I-(1-A)*bg)/np.maximum(A,.25),0,255); F[...,1]=np.minimum(F[...,1],np.maximum(F[...,0],F[...,2])); o=np.where(fr[...,None],F,I)
    s=(al>.6).astype(np.float32)[...,None]; q=cv2.GaussianBlur(np.dstack([o*s,s]),(0,0),1.5); viz=q[...,:3]/np.maximum(q[...,3:],1e-4); o=np.where((al<.35)[...,None],np.where(q[...,3:]>1e-3,viz,20),o)
    N,L,st,_=cv2.connectedComponentsWithStats((al>.3).astype(np.uint8)); m=1+np.argmax(st[1:,4]); al*=cv2.dilate((L==m).astype(np.uint8),np.ones((5,5))); return np.dstack([o,al*255]).astype(np.float32)
def fivela(o):  # moldura dourada da fivela: centro e altura
    h=cv2.cvtColor(np.clip(o[...,:3],0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); H,W=h.shape[:2]; m=((h[...,0]>14)&(h[...,0]<28)&(h[...,1]>90)&(h[...,2]>170)&(o[...,3]>200)).astype(np.uint8); m[:int(H*.70)]=0; m[int(H*.87):]=0; m[:,:int(W*.36)]=0; m[:,int(W*.66):]=0; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)))
    N,L,st,c=cv2.connectedComponentsWithStats(m); c_=[(st[j,4],j) for j in range(1,N) if .6<st[j,2]/st[j,3]<1.9]; j=max(c_)[1]; x,y,w,hh=st[j][:4]; return x+w/2,y+hh/2,w,hh
if __name__=="__main__":
    fs=[f'img/hein_{i}.png' for i in range(1,8)]+['img/do_orelha.png']; O=[chave(cv2.imread(f)) for f in fs]; B=[fivela(o) for o in O]
    for f,b,o in zip(fs,B,O): ys,xs=np.where(o[...,3]>128); print(f,o.shape,'fivela',[round(float(v)) for v in b],'topo',ys.min(),'fundo',ys.max(),'x',xs.min(),xs.max())
    # escala: a razão chapéu-fivela de cada fase vem das folhas da rodada 1 (corpo do mesmo tamanho nas 8 colunas)
    a,b=[chave_ for chave_ in (cv2.imread('img/hein_a.png'),cv2.imread('img/hein_b.png'))]; cel=[(a,10,375),(a,385,745),(a,752,1112),(a,1115,1520),(b,0,383),(b,385,765),(b,770,1150),(b,1153,1536)]; ref=[]
    for i,x0,x1 in cel: o=chave(i[165:835,x0:x1].copy()); f=fivela(o); ref.append(f[1]-np.where((o[...,3]>128).sum(1)>3)[0].min())
    print('folha chapéu-fivela',[round(float(r)) for r in ref]); topo=[np.where((o[...,3]>128).sum(1)>3)[0].min() for o in O]
    W,H=860,1040; S8=1000/(1535-topo[7]); alvo=(B[7][1]-topo[7])*S8; CX,CY=470,20+alvo; T=[]
    for i,o in enumerate(O):
        s=S8 if i>=5 else alvo*ref[i]/ref[7]/(B[i][1]-topo[i]); bx,by=(B[7][0],B[7][1]) if i>=5 else B[i][:2]
        al=o[...,3:]/255; w=cv2.warpAffine(np.dstack([o[...,:3]*al,o[...,3]]),np.float32([[s,0,CX-bx*s],[0,s,CY-by*s]]),(W,H),flags=cv2.INTER_AREA if s<.5 else cv2.INTER_LINEAR); wa=np.clip(w[...,3:]/255,0,1); o2=np.dstack([np.where(wa>.02,w[...,:3]/np.maximum(wa,.02),20),wa*255]); o2[int(20+1000)-2:]=[20,20,20,0]; T.append(o2); print(i+1,'escala',round(float(s),3))
    # cor: leva as fases 1 a 5 (e o rosto da 6 e da 7) à paleta do mestre, por medianas de cada material
    def pal(o):
        m=cv2.erode((o[...,3]>250).astype(np.uint8),np.ones((5,5)))>0; c=o[...,:3].clip(0,255).astype(np.uint8); h,S_,v=cv2.split(cv2.cvtColor(c,cv2.COLOR_BGR2HSV)); q=v>60; K=[(h>5)&(h<13)&(S_>150)&(v>190),(h>120)&(h<165)&(S_>60)&(v>145),(h>120)&(h<150)&(S_>90)&(v<=170)&(v>90),((h<16)|(h>170))&(S_>40)&(S_<120)&(v>225),(h>100)&(h<120)&(S_>60)&(v>80),(h>15)&(h<26)&(S_>130)&(v>200),(v<45),(h<12)&(S_>150)&(v>70)&(v<150)]
        return np.array([np.median(o[...,:3][m&k],0) for k in K])
    PM=pal(T[7])
    for i in range(5):
        P_=pal(T[i]); A_=np.hstack([P_,np.full((8,1),255.)]); R_=np.linalg.solve(A_.T@A_+400*np.eye(4),A_.T@(PM-P_)); n=T[i][...,:3]; n=n+(np.dstack([n,np.full(n.shape[:2],255.,np.float32)])@R_).astype(np.float32); print(i+1,'erro de cor antes',np.abs(PM-P_).mean().round(1),end=' '); T[i]=np.dstack([n.clip(0,255),T[i][...,3]]).astype(np.float32); print('depois',np.abs(PM-pal(T[i])).mean().round(1))
    # fases 6 e 7: só o rosto muda; o corpo é o do mestre
    M=np.zeros((H,W),np.float32); r=lambda x,y:(int(CX+(x-B[7][0])*S8),int(CY+(y-B[7][1])*S8))
    cv2.fillPoly(M,[np.array([r(*p) for p in((398,215),(470,188),(600,188),(640,240),(658,330),(655,430),(625,515),(520,530),(432,470),(405,415),(400,330))],np.int32)],1.); M=cv2.GaussianBlur(M,(0,0),3)[...,None]
    for i in(5,6):
        d=np.abs(T[i][...,:3]-T[7][...,:3]).mean(2)*(T[7][...,3]>250); print(i+1,'diferença fora do rosto',round(float(d[M[...,0]<.01].sum()/((T[7][...,3]>250)&(M[...,0]<.01)).sum()),2)); T[i+0]=np.dstack([T[i][...,:3]*M+T[7][...,:3]*(1-M),T[7][...,3]])
    for i,o in enumerate(T):
        m=o[...,3]>250; h=cv2.cvtColor(o[...,:3].clip(0,255).astype(np.uint8),cv2.COLOR_BGR2HSV); sh=m&(h[...,0]>120)&(h[...,0]<160)&(h[...,1]>60); sk=m&(h[...,0]>6)&(h[...,0]<13)&(h[...,1]>150)&(h[...,2]>150); print(i+1,'roxo',np.median(o[sh][:,:3],0).round().astype(int),'pele',np.median(o[sk][:,:3],0).round().astype(int))
        cv2.imwrite(f'mov/hein/{i:02d}.png',np.clip(o+.5,0,255).astype(np.uint8))
    Q=[14,2,2,2,2,20,4,26]; json.dump(dict(q_por_fase=Q,ciclo=False),open('mov/hein/info.json','w'))
    F=[]; 
    for o in T: al=o[...,3:]/255; F.append((o[...,:3]*al+np.float32([205,225,238])*(1-al)).clip(0,255).astype(np.uint8))
    cv2.imwrite('mov/hein/folha.jpg',np.vstack([np.hstack([cv2.resize(f,(430,520),interpolation=cv2.INTER_AREA) for f in F[j:j+4]]) for j in(0,4)]))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-threads','1','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','mov/hein/teste.mp4'],stdin=subprocess.PIPE)
    for i,n in enumerate(Q):
        for _ in range(n): p.stdin.write(F[i].tobytes())
    p.stdin.close(); p.wait(); print('quadros',sum(Q))
