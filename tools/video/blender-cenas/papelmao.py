import cv2,numpy as np,glob
src=cv2.imread("tx/p_mat.png",-1)[60:-60,60:-60]; h,w=src.shape[:2]; base=cv2.imread("tx/dr_p_papel.png",-1); M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([[655,672],[934,656],[938,1090],[646,1094]])); t=cv2.warpPerspective(src,M,(base.shape[1],base.shape[0]),flags=cv2.INTER_AREA).astype(np.float32)
m=((base[...,:3].min(2)>225)&(t[...,3]>200)).astype(np.float32); m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3))),(0,0),.6)[...,None]; print(m.sum())
for f in glob.glob("tx/b/dr_p_papel_*.png")+["tx/dr_p_papel.png"]:
    i=cv2.imread(f,-1).astype(np.float32); i[...,:3]=i[...,:3]*(1-m)+t[...,:3]*m; cv2.imwrite(f,np.clip(i,0,255).astype(np.uint8)); r=i
cv2.imwrite("f.jpg",r[600:1150,500:1014,:3])
