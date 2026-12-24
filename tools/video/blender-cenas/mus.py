import json,urllib.request,sys
T=json.load(open("tempo.json")); 
def ini(v,l): 
    t=0
    for i,q in T[v]:
        if i==l: return round(t/24,1)
        t+=q
for v in("longa","curta"):
    a,b,c=ini(v,9),ini(v,20),ini(v,27); tot=sum(q for _,q in T[v])/24; print(v,a,b,c,tot)
    p=f"""Instrumental only, no vocals, no choir, no humming. Original modern Brazilian 'agronejo' film score, acoustic: viola caipira plucked hook, steel guitar strumming, accordion, soft cajon, hand claps, upright bass. Underscore for a cartoon tale, leaves room for a narrator. 0 to {a:.0f} seconds: playful, bouncy, growing bigger and more triumphant, D major, 100 bpm. At {a:.0f} seconds a sudden short stop, then mischievous tense pulse with low bass and muted viola until {b:.0f} seconds. From {b:.0f} to {c:.0f} seconds: sparse, lonely, slow accordion and a single viola. From {c:.0f} seconds to the end: warm, tender, hopeful full return of the main hook, clear resolved ending. Do not imitate any existing song."""
    r=urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128",json.dumps({"prompt":p,"music_length_ms":int(tot*1000)+300,"model_id":"music_v1"}).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}); open(f"trilha_{v}.mp3","wb").write(urllib.request.urlopen(r,timeout=300).read()); print("ok",v)
