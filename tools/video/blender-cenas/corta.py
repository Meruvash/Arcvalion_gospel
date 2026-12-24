import cv2,numpy as np,sys,glob,os
def corta(n):
    im=cv2.imread(f"img/{n}.png").astype(np.float32); b,g,r=cv2.split(im); bg=np.median(np.vstack([im[:8].reshape(-1,3),im[:,:8].reshape(-1,3),im[:,-8:].reshape(-1,3)]),0); k=g-np.maximum(b,r); al=np.clip(1-(k-24)/86,0,1); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3))),(0,0),.7); g=np.minimum(g,np.maximum(b,r)*1.02); a=al>.5
    ys,xs=np.where(a); y0,y1,x0,x1=max(0,ys.min()-4),ys.max()+5,max(0,xs.min()-4),xs.max()+5; c=np.dstack([b,g,r]); m=(al<.98).astype(np.uint8); d=cv2.inpaint(np.clip(c,0,255).astype(np.uint8),(al<.6).astype(np.uint8)&cv2.dilate((al>=.6).astype(np.uint8),np.ones((9,9))),3,cv2.INPAINT_TELEA) ; o=np.dstack([d,(al*255).astype(np.uint8)]); o[...,:3][al==0]=np.where(cv2.dilate((al>=.6).astype(np.uint8),np.ones((9,9)))[al==0][:,None]>0,o[...,:3][al==0],40); cv2.imwrite(f"tx/{n}.png",o[y0:y1,x0:x1]); return im[2,2].tolist(),(x1-x0,y1-y0)
for p in sorted(glob.glob("img/n_*.png")+glob.glob("img/dr_p_tq_fecha.png")+glob.glob("img/do_anda.png")+glob.glob("img/c_arv.png")+glob.glob("img/c_coq.png")+glob.glob("img/c_moinho.png")+[p for p in glob.glob("img/w_*.png") if not any(k in p for k in("pano","mesa","banco","salao"))]):
    n=os.path.basename(p)[:-4]
    if not os.path.exists(f"tx/{n}.png"): print(n,*corta(n))
for n in("b_mapa","b_sala","b_estr","w_pano1","w_pano2","w_mesa","w_banco","w_salao"):
    if os.path.exists(f"img/{n}.png"): cv2.imwrite(f"tx/{n}.png",cv2.cvtColor(cv2.imread(f"img/{n}.png"),cv2.COLOR_BGR2BGRA))
