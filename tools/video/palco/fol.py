import cv2,sys,json,numpy as np
M,a,b,p,c,w,o=sys.argv[1],*[int(x) for x in sys.argv[2:7]],sys.argv[7]; S=json.load(open(f"seq_{M}.json")); T=[]
for i in range(a,b,p):
    q=cv2.imread(f"f{M}/{i:05d}.jpg"); l=next(l for l,j,n in S if j<=i<j+n); q=cv2.resize(q,(w,int(w*q.shape[0]/q.shape[1])),interpolation=cv2.INTER_AREA); cv2.putText(q,f"q{i} f{l}",(4,15),0,.45,(0,0,0),3); cv2.putText(q,f"q{i} f{l}",(4,15),0,.45,(0,255,0),1); T.append(q)
while len(T)%c: T.append(T[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]))
