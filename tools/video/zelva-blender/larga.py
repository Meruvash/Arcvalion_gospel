import cv2,numpy as np,sys
for n in("m0","m9","m11","m15"):
    im=cv2.imread(f"img/{n}.png").astype(np.float32); T,B=170,130; H=im.shape[0]
    top=cv2.GaussianBlur(im[:160],(0,0),22)[::-1]; top=cv2.resize(top,(1024,T)); lin=np.median(im[:4],0); lin=cv2.GaussianBlur(lin[None],(0,0),70,borderType=cv2.BORDER_REPLICATE)[0]
    c=np.repeat(lin[None],T,0)*np.linspace(.86,1,T)[:,None,None]; bl=np.median(im[-8:],0); bl=cv2.GaussianBlur(bl[None],(0,0),40,borderType=cv2.BORDER_REPLICATE)[0]; b=np.repeat(bl[None],B,0)*np.linspace(1,.8,B)[:,None,None]
    o=np.concatenate([c,im,b],0)
    r=np.random.default_rng(1).normal(0,2.2,o.shape[:2]); r=cv2.GaussianBlur(r,(0,0),2)[...,None]*2; o[:T+20]+=r[:T+20]; cv2.imwrite(f"img/{n}L.png",np.clip(o,0,255))
