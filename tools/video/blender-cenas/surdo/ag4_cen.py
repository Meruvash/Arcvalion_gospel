import cv2,sys,numpy as np
for n in sys.argv[1:]:
    i=cv2.imread(f"img/{n}.png"); o=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2BGRA); cv2.imwrite(f"tx/{n}.png",o(i))
    if n[0]=="w": cv2.imwrite(f"tx/{n}_d.png",o(cv2.GaussianBlur(i,(0,0),2.5)))
