import cv2,sys,numpy as np
# ca_fo.py saida l:a:b:p ...
c,w=12,170; T=[]
for a in sys.argv[2:]:
    l,x,y,p=map(int,a.split(":"))
    for q in range(x,y,p):
        i=cv2.resize(cv2.imread(f"am_a/{l:02d}_{q:03d}.png"),(w,302)); cv2.putText(i,f"{l}_{q}",(3,16),0,.5,(255,255,255),2); T.append(i)
while len(T)%c: T.append(T[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[k:k+c]) for k in range(0,len(T),c)]))
