"""folha de contato: python3 folha.py am_a saida.jpg [linha_ini linha_fim] [colunas]"""
import cv2,glob,sys,numpy as np
d,s=sys.argv[1:3]; a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,99); c=int(sys.argv[5]) if len(sys.argv)>5 else 10; T=[]
for f in [f for f in sorted(glob.glob(d+"/*.png")) if a<=int(f.split("/")[-1][:2])<=b]:
    i=cv2.resize(cv2.imread(f)[...,:3],(216,384)); cv2.putText(i,f.split("/")[-1][:-4],(4,18),0,.55,(255,255,255),2); T.append(i)
while len(T)%c: T.append(T[0]*0)
cv2.imwrite(s,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]))
