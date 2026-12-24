import re,unicodedata,difflib
from hein_ag9 import *
subprocess.run("ffmpeg -v error -y -i mix.wav -b:a 192k tmp/mix.mp3",shell=True); d=scribe("tmp/mix.mp3"); print(d["text"])
nz=lambda s:re.sub(r"[^a-z0-9 ]","",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode()).replace("dr ","doutor ").split()
A=nz(" ".join(v["texto"] for v in json.load(open("tempo.json")).values())); B=nz(re.sub(r"[\[(].*?[\])]","",d["text"])); s=difflib.SequenceMatcher(None,A,B,False); print(len(A),"palavras; iguais",sum(m.size for m in s.get_matching_blocks()))
for o in s.get_opcodes():
    if o[0]!="equal": print(o[0],A[o[1]:o[2]],"->",B[o[3]:o[4]])
