import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
import subprocess; subprocess.run(["python3","corta.py","n_vendida"])
o=cv2.imread("tx/n_vendida.png",-1).astype(np.float32); H,W=o.shape[:2]; rng=np.random.default_rng(3)
f=ImageFont.truetype("../filho/Jost.ttf",300); f.set_variation_by_axes([900]); s=300
im=Image.new("L",(1000,560),0); d=ImageDraw.Draw(im); x0,y0,x1,y1=f.getbbox("VENDIDA"); t=Image.new("L",(x1-x0,y1-y0),0); ImageDraw.Draw(t).text((-x0,-y0),"VENDIDA",font=f,fill=255)
t=np.array(t); h,w=t.shape; cx=495; cy=443
q=np.float32([[cx-392,cy-122],[cx+390,cy-145],[cx+390,cy+145],[cx-392,cy+122]])   # leve perspectiva: cresce para a direita
M=cv2.warpPerspective(t,cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),q),(W,H),flags=cv2.INTER_AREA).astype(np.float32)/255
n=lambda sx,sy:(lambda z:(z-z.mean())/z.std())(cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy))
g=np.clip((n(16,1.2)*.7+n(3,2)*.6+1.55)*2.2,.12,1); M*=g*.94
l=o[...,:3].mean(2); vao=np.clip((l-70)/70,0,1); M*=vao; sh=np.clip(l/185,.6,1.1)[...,None]
o[...,:3]=o[...,:3]*(1-M[...,None])+np.array((26,20,160),np.float32)*sh*M[...,None]
cv2.imwrite("tx/n_vendida.png",np.clip(o,0,255).astype(np.uint8))
