from monta3 import *
import cv2
def faz(w,h,fx,fy,b,ys,arq):
    im=cv2.imread("img/e2.png").astype(np.float32); M=np.float32([[b,0,w/2-fx*b],[0,b,h/2-fy*b]]); q=cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if h==1920: cor=np.median(q[240:330,820:1060].reshape(-1,3),0); y=np.arange(260); k=np.clip((235-y)/190,0,1)[:,None,None]; k=k*k*(3-2*k); q[:260]=q[:260]*(1-k)+cor*k
    y0,y1=ys[0]-150,ys[0]+120; g=np.clip((np.arange(h)-y0)/(y1-y0),0,1)[:,None,None]; q=q*(1-.80*g)
    def c(t,cy):
        nonlocal q; H_,W_=t.shape[:2]; X=int((w-W_)/2); Y=int(cy-H_/2); s=q[Y:Y+H_,max(0,X):X+W_]; t=t[:,max(0,-X):max(0,-X)+s.shape[1]]; s[:]=s*(1-t[...,3:]/255)+t[...,:3]
    c(texto("O VIZINHO CONSTRUIU","../filho/Jost.ttf",80,900,(255,255,255),10),ys[0]); c(texto("NA SUA TERRA?","../filho/Jost.ttf",114,900,(255,214,40),12),ys[1])
    t=texto("fica pra você ou fica pra ele","../filho/Jost.ttf",54,700,(255,236,214),6); c(t,ys[2]); cv2.imwrite(arq,np.clip(q,0,255).astype(np.uint8),[1,95])
faz(1080,1920,512,700,1.075,(1335,1455,1575),"v2/capa-9x16.jpg"); faz(1080,1350,512,700,1.06,(1010,1130,1245),"v2/capa-4x5.jpg")
a=cv2.imread("v2/capa-9x16.jpg"); b=cv2.imread("v2/capa-4x5.jpg"); o=np.zeros((800,1720,3),np.uint8); o[:,:450]=cv2.resize(a,(450,800)); o[:,460:1060]=cv2.resize(a[240:1680],(600,800)); o[:,1070:1710]=cv2.resize(b,(640,800)); cv2.imwrite("f.jpg",o)
