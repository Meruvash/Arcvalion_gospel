"""python3 filma.py folha SAIDA [falas] : 3 quadros por plano, pequenos"""
import sys; from planos import *; from compoe import legenda
if __name__=="__main__":
    Fs=[int(x) for x in sys.argv[2:]] or list(T); I=[]
    for l in Fs:
        for L,a,b,f in P:
            if L!=l: continue
            a,b=val(a),val(b); b=T[l]["n"]/24 if b>=9 else b
            for x in(.06,.5,.94):
                k=min(T[l]["n"]-1,int(math.ceil((a+x*(b-a))*24-1e-6))); q=quadro(l,k).copy(); legenda(q,l,k); q=cv2.resize(np.clip(q,0,255).astype(np.uint8),(270,480),interpolation=cv2.INTER_AREA); cv2.putText(q,f"{l} {k/24:.1f}",(4,16),0,.5,(0,0,0),3); cv2.putText(q,f"{l} {k/24:.1f}",(4,16),0,.5,(0,255,0),1); I.append(q)
    while len(I)%9: I.append(I[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[i:i+9]) for i in range(0,len(I),9)]),[1,85])
