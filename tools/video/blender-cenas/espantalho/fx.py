import json,urllib.request,urllib.error,os,time
D="dry, close, isolated sound effect, no music, no voice"
J=dict(poeira=("dusty old umbrella shaken once, soft puff",.7),moedas=("small sack of coins sliding and jingling",1.0),carimbao=("heavy rubber stamp slammed on a wooden desk, one thud",.6),folha=("calendar page flipped quickly",.6),grilos=("quiet night crickets in a field",5.0),pontape=("tiptoe footsteps on dry leaves, four careful steps",2.0),janela=("light switch click and window opening creak",.9),lanterna=("metal flashlight falling on dry earth",.7),agua=("watering can pouring water on a straw hat, splashing",2.0),pinga=("few water drops dripping on dry ground",1.2),trovao=("close thunder crack followed by rumble",2.4),temporal=("heavy sudden rain downpour outdoors",5.5),brisa=("light dry wind in dead corn stalks",5.0),lata=("tin watering can handle squeak and small clank",.8))
for n,(t,d) in J.items():
    o=f"fx/{n}.mp3"
    for k in range(8):
        if os.path.exists(o): break
        try: r=urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128",json.dumps(dict(text=t+", "+D,duration_seconds=d,prompt_influence=.6)).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"}); b=urllib.request.urlopen(r,timeout=90).read(); open(o,"wb").write(b); print(n,flush=True)
        except urllib.error.HTTPError as e:
            if e.code!=429: print(n,e.code,e.read()[:150]); break
            time.sleep(3+3*k)
