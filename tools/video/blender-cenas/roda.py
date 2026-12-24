import subprocess,concurrent.futures as cf,json,sys
T=json.load(open("tempo.json")); C=[l for l,_ in T["curta"]]; L=C+[l for l,_ in T["longa"] if l not in C]
def f(l): r=subprocess.run(["../bl/bin/python","pisa.py","--","1","4","1","fr",str(l)],capture_output=True,text=True); print(l,r.returncode,[x for x in r.stdout.split("\n") if x.startswith("ok")],r.stderr[-300:] if r.returncode else "",flush=True)
with cf.ThreadPoolExecutor(4) as ex: list(ex.map(f,L))
print("FIM")
