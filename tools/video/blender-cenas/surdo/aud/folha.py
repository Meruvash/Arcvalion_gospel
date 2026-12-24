"""python3 aud/folha.py INI FIM PASSO SAIDA.jpg [x0 y0 x1 y1]  -> quadros numerados do vídeo montado, em ordem; recorte opcional em pixels de 1080x1920"""
import cv2,sys,numpy as np
a,b,p=map(int,sys.argv[1:4]); r=list(map(int,sys.argv[5:9])) or [0,0,1080,1920]; t=[]
for i in range(a,b+1,p):
    x=cv2.imread(f"f/{i:04d}.jpg")[r[1]:r[3],r[0]:r[2]]; h=430; x=cv2.resize(x,(int(x.shape[1]*h/x.shape[0]),h),interpolation=3); x=cv2.copyMakeBorder(x,22,0,0,4,0,value=(255,255,255)); cv2.putText(x,str(i),(4,17),0,.55,(0,0,0),1); t.append(x)
c=max(1,min(10,2440//t[0].shape[1]))
while len(t)%c: t.append(t[0]*0+255)
cv2.imwrite(sys.argv[4],np.vstack([np.hstack(t[k:k+c]) for k in range(0,len(t),c)]))
