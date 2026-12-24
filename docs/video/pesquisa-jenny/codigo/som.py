import sys,json,numpy as np,librosa,warnings;warnings.filterwarnings("ignore")
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
for f in sys.argv[1:]:
    y,sr=librosa.load(f,sr=16000)
    g,_=m.transcribe(y,language="en",word_timestamps=True,beam_size=3,condition_on_previous_text=False)
    W=[(w.start,w.end,w.word.strip()) for s in g for w in s.words]
    f0=librosa.yin(y,fmin=90,fmax=600,sr=sr,hop_length=160); rms=librosa.feature.rms(y=y,frame_length=640,hop_length=160)[0]
    db=20*np.log10(rms+1e-6); ref=np.median(db[db>-45])
    # frases: quebra em pausa > .22 s ou pontuação
    P=[];c=[]
    for i,w in enumerate(W):
        c.append(w); nx=W[i+1][0] if i+1<len(W) else 1e9
        if nx-w[1]>.22 or w[2][-1:] in ".?!": P.append(c);c=[]
    if c:P.append(c)
    out=[]
    for k,c in enumerate(P):
        a,b=c[0][0],c[-1][1]; i,j=int(a*100),max(int(b*100),int(a*100)+5)
        fr=f0[i:j][db[i:j]>ref-12] if len(f0[i:j])==len(db[i:j]) else f0[i:j]
        gap=(P[k+1][0][0] if k+1<len(P) else len(y)/sr)-b
        out.append(dict(a=round(a,2),b=round(b,2),wps=round(len(c)/max(b-a,.15),1),f0=int(np.median(fr)) if len(fr) else 0,db=round(float(np.percentile(db[i:j],80)-ref),1),gap=round(gap,2),t=" ".join(x[2] for x in c)))
    json.dump(dict(dur=len(y)/sr,frases=out,db=[round(float(x),1) for x in db[::10]-ref]),open(f.replace(".wav",".json"),"w"))
    print(f,len(out),flush=True)
