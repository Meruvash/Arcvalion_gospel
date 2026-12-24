import cv2,sys,numpy as np
a=[]
for n in sys.argv[2:]:
    i=cv2.imread(f"tx/{n}.png",-1); k=i[...,3:]/255.; i=(i[...,:3]*k+np.array((200,60,200))*(1-k)).astype(np.uint8)
    s=min(1000/i.shape[0],1000/i.shape[1]); i=cv2.resize(i,None,fx=s,fy=s); c=np.zeros((1010,i.shape[1]+10,3),np.uint8); c[:i.shape[0],:i.shape[1]]=i; a.append(c)
cv2.imwrite(sys.argv[1],np.hstack(a))
