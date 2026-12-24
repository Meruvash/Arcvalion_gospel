from hein_ag9 import *
P="Mas quem te contou? O velho é surdo! O senhor respondeu, alto:"
J={f"s{k}":dict(text=t,model_id="eleven_multilingual_v2",previous_text=P,seed=sd,voice_settings=dict(stability=st,similarity_boost=.8,speed=sp)) for k,(t,sd,st,sp) in enumerate([("Hein?",14,.6,.7),("Hein?",21,.4,.7),("Hein?",7,.5,.75),("Hein?",101,.35,.7),("Heein?",103,.4,.7),("Heein?",31,.5,.8)])}
with ThreadPoolExecutor(2) as ex: list(ex.map(lambda i:tts(*i),J.items()))
def av(n):
    d=corta(n,O+n+".mp3"); return n,d,scribe(O+n+".wav")["text"],ctx(n)["text"][:60]
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(av,J): print(r[0],round(r[1],2),"|",r[2],"|",r[3],flush=True)
print(saldo())
