import json,urllib.request,urllib.error,sys
N=["vocals","singing","choir","humming","voice","spoken words","shouts","heavy drums","electronic synth","sad","violin","fiddle","bowed strings","harmonica","accordion","long sustained notes"]
G=["instrumental only","Brazilian catira","viola caipira ten-string steel guitar strummed rasqueado","light hand claps","light foot stomps on wooden floor","acoustic guitar offbeats","upright bass","112 bpm","D major","dry close recording","underscore for a cartoon with narrator","leaves room for speech"]
def s(n,d,p,m=[]): return dict(section_name=n,positive_local_styles=p,negative_local_styles=N[:7]+m,duration_ms=d,lines=[])
S=[s("Clever hook",9000,["full band from the very first beat: bright viola caipira riff, claps and foot stomps, loud and lively","sly, playful, hopping rhythm","claps on the beat"]),
s("Light tension",13000,["sudden drop to only two instruments, B minor","muted palm-damped viola pulse","low plucked bass","sneaky ticking feeling","quiet, sparse, staccato"],["triumphant","claps","strumming"]),
s("Turn",3000,["short rising viola run","cunning idea"]),
s("Playful trick",15000,["mischievous comic viola melody in thirds","light claps and stomps","bouncy"]),
s("Suspense",6900,["B minor, almost empty, slow creeping plucked bass","single tremolo viola notes building up","rising expectation"],["claps","strumming"]),
s("Victory",7100,["starts with a big full viola strum on the downbeat","triumphant catira, claps and foot stomps, main riff returns"]),
s("Happy ending",5900,["joyful main riff","final flourish and one last clean resolved strum"])]
b=dict(composition_plan=dict(positive_global_styles=G,negative_global_styles=N,sections=S),model_id="music_v1",respect_sections_durations=True)
r=urllib.request.Request("https://api.elevenlabs.io/v1/music?output_format=mp3_44100_192",json.dumps(b).encode(),{"xi-api-key":"dummy","Content-Type":"application/json"})
try: open(sys.argv[1],"wb").write(urllib.request.urlopen(r,timeout=300).read()); print("ok")
except urllib.error.HTTPError as e: print(e.code,e.read()[:1500])
