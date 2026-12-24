import sys; sys.argv=['x','longa']; exec(open('compoe.py').read().split('if __name__')[0])
q=cv2.imread("fr/01_012.png")[...,:3].astype(np.float32); q=(q-128)*1.06+130; y=np.clip((yy-1120)/300,0,1)[...,None]; q*=1-.72*y
q=cola(q,texto("E SE TODA TERRA",J,104,900,(255,255,255,255),13),540,1290); q=cola(q,texto("QUE VOCÊ PISASSE",J,97,900,(255,255,255,255),13),540,1410); q=cola(q,texto("FOSSE SUA?",J,158,900,(255,214,40,255),16),540,1555)
q=np.clip(q,0,255).astype(np.uint8); cv2.imwrite("capa-9x16.jpg",q,[1,95]); cv2.imwrite("capa-4x5.jpg",q[330:1680],[1,95]); cv2.imwrite("f.jpg",cv2.resize(q,(540,960)))
