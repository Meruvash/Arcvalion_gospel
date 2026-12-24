import json,subprocess,numpy as np,wave,os,math
S=48000
ESC={1:"voz/f1_0",2:"voz/f2_0",3:"voz/f3_1",4:"voz/f4_0",5:"voz/f5_0",6:"voz/f6_0",7:"voz/f7_0",8:"voz/f8_1",9:"voz/f9_0",10:"ed10,12/voz/cand/fala10_c1",11:"voz/f11_1",12:"ed10,12/voz/fala12",13:"voz/f13_0",15:"ed15,17/voz/fala15",16:"voz/f16_0",17:"ed15,17/voz/fala17",18:"voz/f18_0",19:"ed19,21/voz/fala19",20:"voz/f20_0",21:"ed19,21/voz/fala21",22:"voz/f22_0",23:"ed23/voz/fala23",24:"voz/f24_1",25:"voz/f25_0"}
PAUSA={1:.14,2:.12,3:.14,4:.10,5:.45,6:.10,7:.55,8:.25,9:.35,10:.10,11:.12,12:.12,13:2.45,15:.14,16:.45,17:.15,18:.12,19:.14,20:.10,21:.18,22:.22,23:.25,24:.20,25:.85}
F=json.load(open("falas.json")); D={f["id"]:f for f in F}
VEL={1:1.05,2:1.16,6:1.09,7:1.04,17:1.05,19:1.07,21:1.05,23:1.07}
ler=lambda p,v=1:np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,"-af",f"atempo={v}","-f","f32le","-ac","1","-ar","48000","-"]),np.float32).copy()
def stt(p):
    o="voz/t_"+p.replace("/","_")+".json"
    if not os.path.exists(o):
        d=json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F",f"file=@{p}.mp3;type=audio/mpeg","https://api.elevenlabs.io/v1/speech-to-text"]) if "," not in p else subprocess.check_output(f'cp "{p}.mp3" /tmp/claude-0/s/635884587547/scratchpad/espantalho/tmp/x.mp3; curl -s -H "xi-api-key: dummy" -F model_id=scribe_v1 -F language_code=por -F file=@tmp/x.mp3 https://api.elevenlabs.io/v1/speech-to-text',shell=True)); assert "words" in d,d; json.dump(d,open(o,"w"))
    return json.load(open(o))
T={};FT={};q=0
for l,p in ESC.items():
    v=VEL.get(l,1); y=ler(p+".mp3",v); h=240; e=np.array([np.sqrt((y[max(0,i-480):i+480]**2).mean()) for i in range(0,len(y),h)]); a=np.where(20*np.log10(e/e.max()+1e-9)>-38)[0]; i=max(0,a[0]*h-int(.03*S)); j=min(len(y),a[-1]*h+int(.07*S)); z=y[i:j].copy(); z[:384]*=np.linspace(0,1,384); f=int(.04*S); z[-f:]*=np.linspace(1,0,f)
    m=np.abs(z)>.02*abs(z).max(); z*=10**(-17/20)/np.sqrt((z[m]**2).mean()); z=np.tanh(z*1.0/.8)*.8
    w=wave.open(f"vz/p{l}.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes((np.clip(z,-1,1)*32767).astype("<i2").tobytes()); w.close()
    ps=D[l]["texto"].split(); W=[x for x in stt(p)["words"] if x["type"]=="word"]; W=[x for x in W if any(c.isalnum() for c in x["text"])]
    if len(W)!=len(ps): print("CONFERIR",l,ps,[x["text"] for x in W]); 
    t0=i/S; dur=len(z)/S; tt=[(max(0,x["start"]/v-t0),min(dur,x["end"]/v-t0)) for x in W]
    if len(W)!=len(ps): g=np.linspace(tt[0][0],tt[-1][1],len(ps)+1); tt=list(zip(g[:-1],g[1:]))
    n=math.ceil((dur+.02+PAUSA[l])*24); T[l]=dict(quem=D[l]["quem"],texto=D[l]["texto"],ini=q,n=n,fala_s=round(dur,3)); FT[l]=dict(dur=round(dur,3),w=[[a,round(b,2),round(c,2)] for a,(b,c) in zip(ps,tt)]); q+=n
json.dump(T,open("tempo.json","w"),ensure_ascii=False,indent=0); json.dump(FT,open("falas_t.json","w"),ensure_ascii=False); print("quadros",q,"s",q/24)
for l in T: print(l,T[l]["quem"][:4],T[l]["ini"],T[l]["n"],round(T[l]["ini"]/24,2),T[l]["fala_s"],end=" | ")
RH="../rhu/Rhubarb-Lip-Sync-1.14.0-Linux/rhubarb"
from concurrent.futures import ThreadPoolExecutor
def r(l): subprocess.run([RH,"-q","-r","phonetic","-f","json","--extendedShapes","GHX","-o",f"lip/{l}.json",f"vz/p{l}.wav"],check=True)
with ThreadPoolExecutor(4) as ex: list(ex.map(r,[l for l in T if T[l]["quem"]!="narrador"]))
