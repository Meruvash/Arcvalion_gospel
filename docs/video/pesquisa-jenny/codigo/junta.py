# junta: transcrições (dos registros das ferramentas), codificação cega e desempenho
from base import *
import glob,sys
def sil(p):
    p=re.sub(r"[^a-z]","",p.lower()); 
    if len(p)<=3: return 1
    p=re.sub(r"(?:[^laeiouy]es|[^laeiouydt]ed|[^laeiouy]e)$","",p); p=re.sub(r"^y","",p); return max(1,len(re.findall(r"[aeiouy]{1,2}",p)))
def fk(s,nf): w=s.split(); return .39*len(w)/nf+11.8*sum(map(sil,w))/len(w)-15.59   # Flesch-Kincaid com contador de sílabas por regra

D="/root/.claude/projects/-home-user-Arcvalion-gospel/78ca0083-4dab-5c6d-996c-2576d45d360e/subagents/"
T={}
def cava(o):
    if isinstance(o,dict):
        if "video_id" in o and "segments" in o: T[o["video_id"]]=o
        for v in o.values(): cava(v)
    elif isinstance(o,list): [cava(v) for v in o]
    elif isinstance(o,str) and '"segments"' in o:
        for k in ([o] if o.lstrip().startswith("{") else [o[o.find("{"):]]):
            try: cava(json.JSONDecoder().raw_decode(k)[0])
            except Exception: pass
for p in glob.glob(D+"*.jsonl"):
    for l in open(p,encoding="utf8"):
        if "segments" in l:
            try: cava(json.loads(l))
            except Exception as e: pass
json.dump(T,open("transc.json","w"),ensure_ascii=False)
A=json.load(open("amostra.json")); K={}
for a in (1,2,3):
    try: K.update({x["cod"]:x for x in json.load(open(f"cod/saida{a}.json"))})
    except Exception as e: print("falta",a,e)
def frases(s): return [x for x in re.split(r"(?<=[.?!])\s+",s) if x.strip()]
def num(v): return v if isinstance(v,(int,float)) and not isinstance(v,bool) else (int(v) if isinstance(v,bool) else None)
R=[]
for x in A:
    k=K.get(x["cod"]); t=T.get(x["id"]); 
    if not k: continue
    d=dict(x); d.update({a:b for a,b in ((("contraste_ideia" if a=="contraste" else a),b) for a,b in k.items()) if a!="cod"}); d["tem_transcricao"]=bool(t and t.get("has_transcript"))
    if d["tem_transcricao"]:
        s=t["text"]; g=t["segments"] or []; w=s.split(); dur=g[-1]["end_seconds"] if g else None; ini=g[0]["start_seconds"] if g else None
        d.update(palavras=len(w),dur_fala=dur,inicio_fala=ini); 
        if dur: d.update(wpm=len(w)/(dur-ini)*60 if dur>ini else None)
        f=frases(s); d["pontuada"]=len(f)>=3
        if d["pontuada"]: d.update(palavras_frase=len(w)/len(f),fk=fk(s,len(f)))
        d["silabas"]=sum(map(sil,w))/max(1,len(w)); L=s.lower(); d["liga_mas"]=100*len(re.findall(r"\bbut\b|\bhowever\b|\buntil\b|\bunfortunately\b",L))/len(w); d["liga_entao"]=100*len(re.findall(r"\bso\b|\bbecause\b|\bwhich means\b|\btherefore\b",L))/len(w); d["liga_e"]=100*len(re.findall(r"\band\b|\bthen\b",L))/len(w); d["voce"]=100*len(re.findall(r"\byou\b|\byour\b",L))/len(w)
        if dur:
            z=[0]*10
            for q in g:
                m=(q["start_seconds"]+q["end_seconds"])/2/dur; z[min(9,int(m*10))]+=len(q["text"].split())
            d["dec_palavras"]=z
            for c in("fim_gancho","foreshadow","objetivo_t","primeiro_obstaculo","reviravolta","climax","payoff"):
                v=num(k.get(c)); d[c+"_pct"]=100*v/dur if v is not None and dur else None
            for c in("obstaculos_t","viradas_t","historia_b_t"):
                v=[a for a in (k.get(c) or []) if isinstance(a,(int,float))]; d["n_"+c]=len(v); d[c+"_min"]=60*len(v)/dur; q=[0]*10
                for a in v: q[min(9,max(0,int(a/dur*10)))]+=1
                d["dec_"+c]=q
            d["depois_payoff"]=dur-num(k["payoff"]) if num(k.get("payoff")) is not None else None
            pr=[p for p in (k.get("promessas") or []) if isinstance(p,list) and p]; fe=[p[1]-p[0] for p in pr if len(p)>1 and num(p[1]) is not None and num(p[0]) is not None]; d["n_promessas"]=len(pr); d["tempo_promessa"]=st.mean(fe) if fe else None; d["promessas_abertas"]=sum(len(p)<2 or p[1] is None for p in pr); d["infos_s"]=num(k.get("infos") or 0)/dur
    a,b,c=[num(k.get(q)) or 0 for q in("trans_mas","trans_entao","trans_e")]; d["causal"]=100*(a+b)/(a+b+c) if a+b+c else None; d["mas_pct"]=100*a/(a+b+c) if a+b+c else None
    for q in("historia_b","q1_acao_incomum","q1_objeto_do_titulo","sem_fala"): d[q]=int(bool(k.get(q)))
    R.append(d)
json.dump(R,open("dados.json","w"),ensure_ascii=False,indent=0); print(len(R),"codificados |",sum(d["tem_transcricao"] for d in R),"com transcrição |",sum(bool(d.get("pontuada")) for d in R),"pontuadas | transcrições achadas",len(T))
