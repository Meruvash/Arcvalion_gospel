import json,urllib.request,subprocess,re,unicodedata
from concurrent.futures import ThreadPoolExecutor
L=[("n","O vizinho plantou e construiu dentro da sua terra? Pode ficar tudo pra você. Ou a sua terra pode ficar pra ele."),("n","A explicação está numa palavra: boa-fé."),("n","Se o vizinho sabia que a terra era sua, a regra é dura: quem planta ou constrói no que é dos outros, perde."),("n","O Código Civil diz: as plantas e as construções ficam com o dono da terra."),("v","Ué, eu achei que era meu!"),("n","Se ele achava mesmo, tem direito a indenização. E, se a obra vale muito mais que o chão, pode ficar com o seu pedaço, pagando o que o juiz fixar."),("d","Deixa pra lá. Depois eu falo com ele."),("e","Agora, o que quase ninguém conta: mesmo que ele soubesse, se você viu a obra e não reclamou, a lei presume má-fé sua também."),("d","Mas o barracão ficou pra mim!"),("e","Ficou. E a conta também. E, depois de um ano e um dia, você perde o caminho mais rápido na Justiça."),("n","Na sua divisa, alguém já plantou ou construiu do lado errado?"),("e","Eu sou o Dr. Pelicioni, advogado. Em terra invadida, quem demora a reclamar paga a conta. Me segue pra proteger o que é seu.")]
if __name__=="__main__":
    json.dump([dict(id=i,quem=q,texto=t,fala=t) for i,(q,t) in enumerate(L,1)],open("falas2.json","w"),ensure_ascii=False)
    P={"n":("plASsyS7JE6GCAvx9uIc","eleven_multilingual_v2",{"stability":.45,"similarity_boost":.85,"style":.25},""),"v":("ZAYPVq9zNssSHWCf6pko","eleven_v3",None,"[surprised, fake innocent, chuckling] "),"d":("zoe2cQFqDDW4DteHDEWI","eleven_v3",None,"[old countryside man] ")}
    N=lambda s:re.sub(r"[^a-z ]","",unicodedata.normalize("NFD",s.lower().replace("-"," ")).encode("ascii","ignore").decode()).split()
    def g(a):
        i,(q,t)=a; v,m,s,tag=P[q]; tag={7:"[dismissive, lazy sigh] ",9:"[overjoyed, proud] "}.get(i,tag); best=None
        for sd in (100*i,100*i+7,100*i+19):
            b={"text":tag+t,"model_id":m,"seed":sd}; 
            if s: b["voice_settings"]=s
            else: b["language_code"]="pt"
            r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128",json.dumps(b).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}); f=f"v2/voz/c{i}_{sd}.mp3"; open(f,"wb").write(urllib.request.urlopen(r,timeout=120).read())
            j=json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F",f"file=@{f}","https://api.elevenlabs.io/v1/speech-to-text"])).get("text","")
            if N(j)==N(t): subprocess.run(["cp",f,f"v2/voz/{i}.mp3"]); return i,sd,"confere"
            best=(sd,j)
        subprocess.run(["cp",f,f"v2/voz/{i}.mp3"]); return i,best
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(g,[(i,l) for i,l in enumerate(L,1) if l[0]!="e"]): print(r)
