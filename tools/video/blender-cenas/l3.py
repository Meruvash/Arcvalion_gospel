import subprocess,concurrent.futures as cf
O="the farm owner from the attached sheet"
J=[("k","do_anda",f"{O}, full body, strict SIDE PROFILE facing right, walking with a long relaxed stride, front heel touching the ground, back toe pushing off, arms swinging naturally.",["f_do"]),
("p","c_arv","One big round Brazilian mango tree with thick trunk, painted, on a FLAT PURE GREEN (#00FF00) background, no ground; foliage in dusty ochre, warm brown and lilac shadows (no green in the tree).",["z_bg"]),
("p","c_moinho","One tall farm wind pump (metal lattice tower with a multi-blade wheel) next to a round water tank, painted, on a FLAT PURE GREEN (#00FF00) background, no ground, dusty lilac and salmon colours (no green in the subject).",["z_bg"]),
("p","c_coq","Two tall slender palm trees (babassu) of different heights, painted, on a FLAT PURE GREEN (#00FF00) background, no ground, dusty ochre and lilac colours (no green in the subject).",["z_bg"])]
f=lambda j:subprocess.run(["./genk.sh" if j[0]=="k" else "./genf.sh",j[1],j[2],*[f"img/{r}.png" for r in j[3]]],capture_output=True,text=True).stdout.strip()
with cf.ThreadPoolExecutor(4) as ex: print(list(ex.map(f,J)))
