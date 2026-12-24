"""texturas próprias do bloco B (prefixo cb_): desfoques, carimbo e interrogação"""
import cv2,numpy as np,os
from PIL import Image,ImageDraw,ImageFont
def desf(n,s,o):
    p=f"tx/{n}.png"
    if not os.path.exists(p): print("falta",n); return
    i=cv2.imread(p,-1).astype(np.float32)
    if i.shape[2]==3: i=np.dstack([i,np.full(i.shape[:2],255,np.float32)])
    m=int(s*3); op=i[...,3].min()>250; i=cv2.copyMakeBorder(i,m,m,m,m,cv2.BORDER_REPLICATE) if op else cv2.copyMakeBorder(i,m,m,m,m,cv2.BORDER_CONSTANT)
    a=i[...,3:]/255; c=cv2.GaussianBlur(i[...,:3]*a,(0,0),s); b=cv2.GaussianBlur(a,(0,0),s); r=np.dstack([c/np.maximum(b[...,None],1e-3),b*255])
    if op: r=r[m:-m,m:-m]
    cv2.imwrite(f"tx/{o}.png",np.clip(r,0,255).astype(np.uint8))
desf("w_escr",5,"cb_escr_d"); desf("dr_plano",9,"cb_drplano_d"); desf("do_co",7,"cb_doco_d"); desf("dr_co",7,"cb_drco_d"); desf("cad_1",10,"cb_cad_d")
F="../filho/Cinzel.ttf"
def f(s):
    q=ImageFont.truetype(F,s)
    try: q.set_variation_by_axes([900])
    except Exception: pass
    return q
im=Image.new("RGBA",(900,330)); d=ImageDraw.Draw(im); v=(196,22,26,255); d.rounded_rectangle((14,14,886,316),34,fill=(255,238,214,235),outline=v,width=22); d.rounded_rectangle((50,50,850,280),18,outline=v,width=7); q=f(112); b=d.textbbox((0,0),"CANCELADA",font=q); d.text((450-(b[0]+b[2])/2,165-(b[1]+b[3])/2),"CANCELADA",font=q,fill=v); im.save("tx/cb_carimbo.png")
im=Image.new("RGBA",(520,760)); d=ImageDraw.Draw(im); q=f(700); b=d.textbbox((0,0),"?",font=q,stroke_width=34); d.text((260-(b[0]+b[2])/2,380-(b[1]+b[3])/2),"?",font=q,fill=(255,206,40,255),stroke_width=34,stroke_fill=(24,16,22,255)); im.save("tx/cb_int.png")
y,x=np.mgrid[-1:1:400j,-1:1:400j]; r=np.hypot(x,y); al=np.clip((1-r)/.75,0,1)**.8; al=np.where(abs(r-.72)<.045,1,al*.8); cv2.imwrite("tx/cb_halo.png",np.dstack([np.full_like(r,70),np.full_like(r,225),np.full_like(r,255),al*255*(r<1)]).astype(np.uint8))
