# erros plantados: (id, voz, texto escrito no roteiro, texto falado de propósito errado, palavra errada) e controles certos
import json,urllib.request,urllib.error,os,time
from concurrent.futures import ThreadPoolExecutor
N="plASsyS7JE6GCAvx9uIc"; G="zhza6dIY7yb1xz5MKTvQ"; V="zoe2cQFqDDW4DteHDEWI"; A="y3X5crcIDtFawPx7bcNq"
C=[("a dívida vencia sexta","a dívita vencia sexta","dívida"),("a seca levou a safra","a seca levou a sáfia","safra"),("o gerente negou o prazo","o gerente negou o prásio","prazo"),("eu não tenho espantalho","eu não tenho espantário","espantalho"),("a agrônoma mediu a lavoura","a agronôma mediu a lavôra","lavoura"),("preciso alongar a dívida","preciso alogar a dívida","alongar"),("choveu muito aqui","xoveu munto aqui","muito"),("o banco cobrou o produtor","o blanco cobrou o produtor","banco"),("procura um advogado","procura um adevocado","advogado"),("foi uma chuva discreta","foi uma chuva discleta","discreta"),("o laudo prova a perda","o lado prova a perda","laudo"),("o prazo novo saiu antes","o prazo nove saiu antes","novo")]
def t(a):
    n,v,x=a; o=f"plant/{n}.mp3"
    if os.path.exists(o) and os.path.getsize(o)>3000: return
    for k in range(7):
        try: r=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{v}?output_format=mp3_44100_128",json.dumps(dict(text=x+".",model_id="eleven_v3",language_code="pt",seed=5,voice_settings=dict(stability=.5))).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}); d=urllib.request.urlopen(r,timeout=60).read(); open(o,"wb").write(d); return
        except urllib.error.HTTPError as e:
            if e.code!=429: print(n,e.code,e.read()[:200]); return
            time.sleep(2+2*k)
os.makedirs("plant",exist_ok=True); VS=[G,A,V,N]; J=[]
for i,(c,e,p) in enumerate(C): J+=[(f"c{i}",VS[i%4],c),(f"e{i}",VS[i%4],e)]
with ThreadPoolExecutor(2) as ex: list(ex.map(t,J))
json.dump(C,open("plant/c.json","w"),ensure_ascii=False); print(len(os.listdir("plant")))
