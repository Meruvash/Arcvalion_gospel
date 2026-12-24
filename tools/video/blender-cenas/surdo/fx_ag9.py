import json,urllib.request,urllib.error,os,time
from concurrent.futures import ThreadPoolExecutor
D="dry, close, isolated sound effect, no music, no voice"
J=dict(caneta=("ballpoint pen signing quickly on paper on a wooden desk",1.0),placa=("wooden sign post hammered once into the dirt ground, one solid thud with wood knock",.8),rasga=("sheet of paper being torn in half, one long crisp rip",.9),freio=("pickup truck arriving fast on a gravel dirt road and braking to a stop, tires skidding on gravel",2.0),pop=("single cute cartoon bubble pop",.5),tv=("old CRT television switched on, click and short static crackle",.9),fone=("old telephone handset picked up, click, then one short ring tone in the earpiece",1.2),passos=("confident boots walking on a wooden floor, four steps",1.8),giro=("large leather swivel office chair slowly turning around, long leather creak and wooden swivel squeak, suspenseful, quiet room",2.0),hein=("tiny cute comic cartoon mouth-harp boing, single, soft",.7),virada=("fast cartoon whoosh, short",.5))
def g(i):
    n,(t,d)=i; o=f"fx/{n}.mp3"
    if os.path.exists(o): return
    for k in range(8):
        try:
            r=urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128",json.dumps(dict(text=t+", "+D,duration_seconds=d,prompt_influence=.6)).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}); open(o,"wb").write(urllib.request.urlopen(r,timeout=90).read()); print(n,flush=True); return
        except urllib.error.HTTPError as e:
            if e.code!=429: print(n,e.code,e.read()[:200]); return
            time.sleep(3+3*k)
with ThreadPoolExecutor(1) as ex: list(ex.map(g,J.items()))
