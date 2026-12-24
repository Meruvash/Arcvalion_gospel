import cv2,numpy as np,os
def bk(p):
    b=p.replace(".png","_v1.png")
    if not os.path.exists(b): os.system(f"cp {p} {b}")
    return cv2.imread(b,-1)
i=bk("tx/n_irmao2.png"); h,w=i.shape[:2]
for fx,fy in((398,303),(617,302)):
    cx,cy=int(w*.25)+fx/2,int(h*.15)+fy/2; S=8; yy,xx=np.mgrid[0:h,0:w]; d=np.hypot(xx-cx,yy-cy); eye=((i[...,:3].min(2)>120)&(d<30)); eye=cv2.dilate(eye.astype(np.uint8),np.ones((3,3),np.uint8))
    a=np.clip(8.2-d,0,1)[...,None]*eye[...,None]; i[...,:3]=(i[...,:3]*(1-a)+np.array([18,20,30])*a).astype(np.uint8); a=np.clip(2.2-np.hypot(xx-cx+2.5,yy-cy+2.5),0,1)[...,None]; i[...,:3]=(i[...,:3]*(1-a)+240*a).astype(np.uint8)
cv2.imwrite("tx/n_irmao2.png",i); cv2.imwrite("f.jpg",i[int(h*.2):int(h*.38),int(w*.3):int(w*.7),:3])
raise SystemExit
t=cv2.imread("tx/w_topo.png",-1); al=t[...,3:] if t.shape[2]==4 else None; hsv=cv2.cvtColor(t[...,:3],cv2.COLOR_BGR2HSV).astype(np.float32); H,S_,V=hsv[...,0],hsv[...,1],hsv[...,2]
agua=((H>118)&(H<172)).astype(np.float32); telha=((H<9)&(S_>150)|(H>172)&(S_>120)).astype(np.float32); m=1-np.clip(cv2.GaussianBlur(np.maximum(agua,telha),(0,0),2),0,1)
G=cv2.cvtColor(np.dstack([np.clip(37+(H-15)*.35,33,52),np.clip(S_*.55+95,0,255),np.clip(V*.95+4,0,255)]).astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32); o=t[...,:3]*(1-m[...,None])+G*m[...,None]; o=np.clip(o,0,255).astype(np.uint8); cv2.imwrite("tx/w_topo_v.png",np.dstack([o,al]) if al is not None else o)
cv2.imwrite("g.jpg",np.hstack([cv2.resize(x,(900,int(900*t.shape[0]/t.shape[1]))) for x in (t[...,:3],o)])); print(t.shape)
