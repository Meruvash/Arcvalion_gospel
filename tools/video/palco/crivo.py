"""Crivo do vídeo final. uso: python3 crivo.py video.mp4 [folha.jpg]   (sai com erro 1 se algo reprovar)
A folha (1 quadro a cada 0,5 s) sai em partes de 30 quadros: folha_1.jpg, folha_2.jpg..."""
import cv2,numpy as np,json,subprocess,sys,re
M=sys.argv[3]; v=sys.argv[1]; fo="cz_"+M; S=json.load(open(f"seq_{M}.json")); N,FPS=S[-1][1]+S[-1][2],24; ruim=[]; T={l:dict(ini=i,n=n) for l,i,n in S}
onde=lambda i:next(f"fala {l} +{(i-x['ini'])/FPS:.2f}s" for l,x in T.items() if x["ini"]<=i<x["ini"]+x["n"]) if i<N else "além do fim"
def item(n,ok,d): print(("ok      " if ok else "REPROVA ")+n+": "+str(d)); ok or ruim.append(n)
j=json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",v])); V=[s for s in j["streams"] if s["codec_type"]=="video"]; A=[s for s in j["streams"] if s["codec_type"]=="audio"]
V=V[0]; item("resolução",(V["width"],V["height"])==((1920,1080) if M=="L" else (1080,1920)),f"{V['width']}x{V['height']}"); item("quadros por segundo",V["r_frame_rate"]=="24/1"==V["avg_frame_rate"],V["avg_frame_rate"]); item("formato",V["codec_name"]=="h264" and V["pix_fmt"]=="yuv420p",f"{V['codec_name']} {V['pix_fmt']} cor {V.get('color_space')}")
d=float(j["format"]["duration"]); item("duração",abs(d-N/FPS)<.06,f"{d:.3f} s (esperado {N/FPS:.3f})"); item("tem som",len(A)==1,len(A))
if A:
    a=A[0]; item("som em 48 kHz",a["sample_rate"]=="48000",f"{a['sample_rate']} Hz, {a['channels']} canais, {a['codec_name']}"); da=float(a.get("duration",0)); item("som do tamanho da imagem",abs(da-N/FPS)<.08,f"{da:.3f} s")
    t=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",v,"-map","0:a","-af","ebur128=peak=true,silencedetect=n=-50dB:d=0.7","-f","null","-"],capture_output=True,text=True).stderr; r=t[t.rfind("Summary:"):]; g=lambda p:float((re.search(p,r) or [0,"-99"])[1].replace("-inf","-99"))
    I,P=g(r"I:\s+(\S+) LUFS"),g(r"Peak:\s+(\S+) dBFS"); item("volume",-16<=I<=-13,f"{I} LUFS (entre -16 e -13)"); item("pico",P<=-.8,f"{P} dBTP (até -0,8)"); s=re.findall(r"silence_start: (\S+)",t); item("sem buraco mudo",not s,"nenhum" if not s else "mudo em "+", ".join(s))
c=cv2.VideoCapture(v); n=0; pre=[]; rep=[]; ini=0; ant=None; F=[]; prox=0
while True:
    ok,q=c.read()
    if not ok: break
    g=cv2.resize((q[:900,420:1500] if M=="L" else q[340:1420]),(270,270),interpolation=cv2.INTER_AREA).astype(np.float32)   # só a cena, sem relógio nem legenda
    if cv2.resize(q,(54,96),interpolation=cv2.INTER_AREA).mean()<12: pre.append(n)
    if ant is not None:
        df=cv2.absdiff(g,ant); parado=df.mean()<.25 and np.percentile(df,99.5)<4
        if not parado:
            if n-ini>.4*FPS: rep.append((ini,n-ini))
            ini=n
    ant=g
    if n%12==0: i=cv2.resize(q,(270,480),interpolation=cv2.INTER_AREA); cv2.putText(i,f"{n/FPS:.1f}s q{n}",(5,470),0,.55,(0,0,0),4); cv2.putText(i,f"{n/FPS:.1f}s q{n}",(5,470),0,.55,(0,255,0),1); F.append(i)
    n+=1
if n-ini>.4*FPS: rep.append((ini,n-ini))
item("quadros",n==N,n); item("quadros pretos",not pre,len(pre) and f"{len(pre)}: {pre[:10]}"); item("imagem parada por mais de 0,4 s",not rep,"nenhuma" if not rep else "; ".join(f"q{a} {onde(a)} por {k/FPS:.2f}s" for a,k in rep))
for p in range(0,len(F),30):
    L=F[p:p+30]; L+=[F[0]*0]*(-len(L)%10); cv2.imwrite(f"{fo}_{p//30+1}.jpg",np.vstack([np.hstack(L[i:i+10]) for i in range(0,len(L),10)]),[1,88])
print("folhas:",fo+"_1.."+str((len(F)+29)//30)+".jpg"); print("RESULTADO:","APROVADO" if not ruim else "REPROVADO em "+", ".join(ruim)); sys.exit(bool(ruim))
