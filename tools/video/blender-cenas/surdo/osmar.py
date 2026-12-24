import cv2,numpy as np
src=open("ag3/recorte2.py").read().split("def salva")[0]; exec(src)
v=cv2.imread("tx/n_osmar.png",-1); _,a=chave("n_osmar"); o,b=chave("n_osmar2"); y0,y1,x0,x1=b; o=o[y0:y1,x0:x1]
B,G,R,A=cv2.split(o); per=cv2.dilate((A<250).astype(np.uint8),np.ones((11,11)))>0; m=per&(G>np.maximum(B,R)); G[m]=np.maximum(B,R)[m]; o=np.dstack([B,G,R,A]); cv2.imwrite("tx/mv_osmar.png",np.clip(o+.5,0,255).astype(np.uint8))
esc=1.10/v.shape[0]; print("antigo",v.shape,a,"novo",o.shape,b); alt=esc*(y1-y0); dx=((x0+x1)-(a[2]+a[3]))/2*esc; print("alt",round(alt,4),"dx",round(dx,4))
s=open("cena_c.py").read(); s=s.replace('o=carta("n_osmar",1.10,(.17,0,-1.08),None)',f'o=carta("mv_osmar",{alt:.4f},({.17+dx:.4f},0,-1.08),None)').replace("o.location.x=.17+dx",f"o.location.x={.17+dx:.4f}+dx"); i=s.index('T="zc_zc_mercado_d"'); j=s.index("\n",i); s=s[:i]+'T="zc_w_osmar_d"'+s[j:]; open("cena_c.py","w").write(s)
