import cv2,numpy as np,json,subprocess,os
src=open("ag3/recorte2.py").read().split("def salva")[0]; exec(src)
O="mov/golpista/"; E=1.2; W,H=560,1090; BX=300
S0={"gw4":273/493,"gw5":1/1.7,"gw6":1/1.7}; BY=[311,335,322,300,309,335,321,297]
F=[("gw1",312,311),("gw1",698,335),("gw1",1092,322),("gw4",515,510),("gw5",561,539),("gw6",534,582),("gw2",1094,321),("gw2",1478,297)]
C={}
def fig(n,bx,by):
    if n not in C: C[n]=chave(n)[0]
    o=C[n]; a=(o[...,3]>40).astype(np.uint8); _,L=cv2.connectedComponents(a); m=L==L[by,bx]
    m=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0; q=o.copy(); q[...,3]*=m
    y0,y1,x0,x1=by-14,by+15,bx-14,bx+15; r=q[y0:y1,x0:x1]; am=(r[...,2]>180)&(r[...,1]>130)&(r[...,0]<120); Y,X=np.where(am); return q,X.mean()+x0,Y.mean()+y0
Q=[fig(*f) for f in F]
def ap(q,s,tx,ty):
    al=q[...,3:]/255; w=cv2.warpAffine(np.dstack([q[...,:3]*al,q[...,3]]).astype(np.float32),np.float32([[s,0,tx],[0,s,ty]]),(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC)
    if s<1: w=cv2.GaussianBlur(w,(0,0),.45)
    wa=np.clip(w[...,3:]/255,0,1); return np.dstack([np.where(wa>.02,w[...,:3]/np.maximum(wa,.02),20),wa*255])
cz=lambda o:(o[...,:3].mean(2)*o[...,3]/255+128*(1-o[...,3]/255)).astype(np.float32)
def topo(q): return np.where((q[...,3]>128).any(1))[0][0]
# escala de cada fase pela cabeça da fase 0
b=[]; ref=None
for i,(q,x,y) in enumerate(Q):
    s=E*S0.get(F[i][0],1)
    A=ap(q,s,BX-x*s,400-y*s)
    t0=topo(A); h=cz(A)[t0:t0+165,BX-75:BX+65]
    if ref is None: ref=h
    best=(-1,)
    for k in np.arange(.94,1.061,.005):
        r=cv2.resize(cz(A)[max(0,t0-25):t0+215,BX-115:BX+105],None,fx=k,fy=k); m=cv2.matchTemplate(r,ref,cv2.TM_CCOEFF_NORMED).max()
        if m>best[0]: best=(m,k)
    b.append((s*best[1],best)); print(i,"cabeca",best)
Ytop=[33,55,43,27,33,55,43,27]
R=[]
for i,(q,x,y) in enumerate(Q):
    s=b[i][0]; by=BY[i]*E+18; R.append(ap(q,s,BX-x*s,by-y*s))
def cor(o):
    a=o[...,3]>250; B,G,Rr=[o[...,c] for c in range(3)]; nav=a&(B>70)&(B<130)&(Rr<70); pel=a&(Rr>225)&(G>110)&(G<160)&(B<90); return o[nav][:,:3].mean(0),o[pel][:,:3].mean(0)
for i,o in enumerate(R):
    n,p=cor(o); print(i,"terno",n.round(),"pele",p.round(),"topo",topo(o),"pe",np.where((o[...,3]>128).any(1))[0][-1]); cv2.imwrite(f"{O}{i:02d}.png",np.clip(o+.5,0,255).astype(np.uint8))
json.dump({"q_por_fase":[3]*8,"ciclo":True},open(O+"info.json","w"))
bg=lambda o:(o[...,:3]*(o[...,3:]/255)+np.array((225,232,238))*(1-o[...,3:]/255)).clip(0,255).astype(np.uint8)
S=[bg(cv2.imread(f"{O}{i:02d}.png",-1).astype(np.float32)) for i in range(8)]
cv2.imwrite(O+"folha.jpg",np.hstack([cv2.line(s.copy(),(0,int(840*E+18)),(W,int(840*E+18)),(150,150,150),1) for s in S]))
p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -pix_fmt yuv420p -crf 16 {O}teste.mp4".split(),stdin=subprocess.PIPE)
for q in range(72): p.stdin.write(S[(q//3)%8].tobytes())
p.stdin.close(); p.wait()
