import subprocess,concurrent.futures as cf
J=[("w_chao","SQUARE. Seamless tileable top-down ground texture filling the whole image: reddish-ochre dry earth with tufts of dry straw grass, small stones, scattered leaves, subtle wheel ruts and cracks; even lighting, no big objects."),
("w_chao2","SQUARE. Seamless tileable top-down ground texture filling the whole image: lush golden-green pasture grass, dense, with small white and yellow wildflowers, clover patches and soft brush strokes; clearly GREEN-GOLD; even lighting, no big objects."),
("w_topo","LANDSCAPE. Straight top-down aerial view of a rich farm at sunset filling the whole image: reddish earth fields with plough rows, orchards of round trees with long lilac shadows, a winding dirt road, a small farmhouse roof, a corral with tiny cows, a pond, haystacks, fences.")]
f=lambda j:subprocess.run(["./genc2.sh",j[0],j[1],"img/z_bg.png"],capture_output=True,text=True).stdout.strip()
with cf.ThreadPoolExecutor(3) as ex: print(list(ex.map(f,J)))
