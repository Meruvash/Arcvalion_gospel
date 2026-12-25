import json,glob,os,re,statistics as st
LEI=r"(?i)\b(lei|direito|contrato|cláusula|jurídic\w*|judicial|usucapião|escritura|matrícula|cartório|registro|artigo|código|prescri\w*|execu\w*|penhora\w*|resolução|imóvel|posse|herdeir\w*|procuração|credor\w*|recuperação|law|legal|court|contract)\b"
LIG=r"(?i)\b(but|so|because|until|then|when|mas|então|porque|até|quando|só que|aí|e se)\b"
R={}
for p in sorted(glob.glob("t/*.json")):
    d=json.load(open(p)); w=d["w"]; 
    if len(w)<30: continue
    L=min(w[-1][2],60); w60=[x for x in w if x[1]<60]; T=" ".join(x[0] for x in w60); s=[x for x in re.split(r"(?<=[.?!])\s+",T) if x]; g=[b[1]-a[2] for a,b in zip(w60,w60[1:])]
    n=len(w60); q=[len(x.split()) for x in s]
    R[os.path.basename(p)[:-5]]=dict(pal_min=n/L*60,pal_frase=st.mean(q),frases_ate5=sum(x<=5 for x in q)/len(q)*100,frases_min=len(s)/L*60,frase_max=max(q),inicio_fala=w[0][1],pausas07_min=sum(x>.7 for x in g)/L*60,fala_pct=sum(x[2]-x[1] for x in w60)/L*100,perguntas_min=T.count("?")/L*60,termos_lei_100=len(re.findall(LEI,T))/n*100,lei_15s=len(re.findall(LEI," ".join(x[0] for x in w if x[1]<15))),ligacoes_100=len(re.findall(LIG,T))/n*100,numeros_100=len(re.findall(r"\d+",T))/n*100,fim_mudo=d["dur"]-w[-1][2])
json.dump(R,open("txt.json","w"))
