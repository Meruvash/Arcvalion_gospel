import cv2,sys,numpy as np
T=[]
for n in sys.argv[2:]:
    i=cv2.imread(f"tx/{n}.png",-1)
    if i is None: continue
    if i.shape[2]==4: a=i[...,3:]/255.; i=(i[...,:3]*a+np.array([205,205,205])*(1-a)).astype(np.uint8)
    s=min(440/i.shape[1],560/i.shape[0]); i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); c=np.full((590,450,3),205,np.uint8); c[25:25+i.shape[0],5:5+i.shape[1]]=i; cv2.putText(c,n,(5,18),0,.6,(0,0,200),2); T.append(c)
while len(T)%4: T.append(T[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[k:k+4]) for k in range(0,len(T),4)]))
