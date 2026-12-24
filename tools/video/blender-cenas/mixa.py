import subprocess,json,sys
V=sys.argv[1]; T=json.load(open("tempo.json"))[V]; INI={};a=0
for l,q in T: INI[l]=a/24; a+=q
TOT=a/24; Q=dict(T); W=json.load(open("falas_t.json"))
E={1:[("pulo",.55,.55),("bota",.93,1.25),("magia",1.5,.5)],2:[("bez",.05,.55),("pulo",1.9,.5),("bota",4.2,.7),("magia",4.35,.4),("carimbo",5.35,.7)],3:[("magia",.1,.3)],4:[("papel",.25,.4),("magia",.5,.25)],6:[("magia",.2,.45),("papel",1.75,.35)],7:[("cadeira",.4,.45)],8:[("lapis",.1,.5)],9:[("papel",.45,.5)],10:[("caminhao",.25,.6)],12:[("corrente",.1,.5)],13:[("papel",.55,.7)],14:[("corrente",.05,.75)],15:[("janela",.1,.6)],16:[("galope",0,.6),("queda",1.9,.7)],18:[("papel",1.2,.25)],19:[("papel",.2,.4),("papel",1.8,.4)],20:[("serrote",0,.7),("sino",.2,.25)],21:[("martelo",1.5,.6)],22:[("familia",0,.45)],24:[("panela",0,.55)],25:[("serrote",0,.5)],27:[("mesa",.2,.5)],28:[("familia",0,.55)],29:[("bez",.35,.6)],30:[]}
inp=["-i",f"trilha_{V}.mp3","-stream_loop","-1","-i","fx/passaros.mp3"]; f=[f"[0]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOT},afade=t=out:st={TOT-1.0}:d=1.0,loudnorm=I=-24:TP=-6,aresample=48000[m0]",f"[1]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOT},volume=.05,afade=t=out:st={TOT-1}:d=1[amb]"]; n=2; vz=[]; ex=[]
for l,_ in T:
    inp+=["-i",f"vz/p{l}.wav"]; f.append(f"[{n}]aresample=48000,aformat=channel_layouts=stereo,adelay={int((INI[l]+.02)*1000)}:all=1[v{n}]"); vz.append(f"[v{n}]"); n+=1
for l,_ in T:
    for nome,t,v in E.get(l,[]):
        dmax=max(.3,Q[l]/24-t+.25); inp+=["-i",f"fx/{nome}.mp3"]; f.append(f"[{n}]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dmax:.2f},afade=t=out:st={max(0,dmax-.18):.2f}:d=0.18,volume={v*.55:.3f},adelay={int((INI[l]+t)*1000)}:all=1[x{n}]"); ex.append(f"[x{n}]"); n+=1
f.append("".join(vz)+f"amix={len(vz)}:normalize=0,apad=whole_dur={TOT},atrim=0:{TOT},loudnorm=I=-16:TP=-2.5,aresample=48000,asplit[vv][k]"); f.append("[m0][k]sidechaincompress=threshold=0.04:ratio=3:attack=25:release=380[m]")
f.append("[vv][m][amb]"+"".join(ex)+f"amix={3+len(ex)}:normalize=0,atrim=0:{TOT},alimiter=limit=.84,loudnorm=I=-14.5:TP=-1.5,aresample=48000[z]")
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(f),"-map","[z]","-ar","48000",f"mix_{V}.wav"],check=True); print(V,TOT,subprocess.run(f"ffmpeg -hide_banner -i mix_{V}.wav -af ebur128=peak=true -f null - 2>&1 | grep -E 'I:|Peak:' | tail -2",shell=True,capture_output=True,text=True).stdout)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"mix_{V}.wav",f"mix_{V}.mp3"]); print(json.loads(subprocess.check_output(["curl","-s","-H","xi-api-key: dummy","-F","model_id=scribe_v1","-F","language_code=por","-F",f"file=@mix_{V}.mp3","https://api.elevenlabs.io/v1/speech-to-text"]))["text"])
