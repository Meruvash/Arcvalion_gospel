import cv2,numpy as np
i=cv2.imread("img/w_mapa.png").astype(np.float32); h,w=i.shape[:2]; Y,X=np.mgrid[0:h,0:w]; l=i.mean(2,keepdims=True)
q=cv2.GaussianBlur(((X>686)&(X<844)&(Y>430)&(Y<590)).astype(np.float32),(0,0),.8)[...,None]
sep=np.array((150,186,214),np.float32)*(l/170)**.9; cru=np.clip(i*.12+sep*.88,0,255); v0=np.clip(i*.62+np.array((40,150,120),np.float32)*(l/150)*.62,0,255); ver=np.clip(i*np.array((.55,1.02,.72),np.float32)*.8+v0*.2+np.array((4,14,4),np.float32),0,255)*np.array((1.0,.86,.98),np.float32)
for n,o in(("mapa_cru",cru),("b_mapa",ver)): cv2.imwrite(f"tx/{n}.png",np.dstack([o*(1-q)+i*q,np.full((h,w),255.)]).astype(np.uint8))
