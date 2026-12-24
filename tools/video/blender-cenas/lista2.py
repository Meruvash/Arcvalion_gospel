import subprocess,concurrent.futures as cf,sys
O="the farm owner from the attached sheet (tall thin old man, white moustache, straw hat, checked shirt, jeans, brown boots)"
F="the farm owner's grown SON from the attached sheet (young man, blue cap, white t-shirt, jeans)"
J1=[("f_fi","Character sheet of a NEW character on flat light grey background instead of green: a young present-day Brazilian farmer, about 24, SON of the attached old man (same long nose and lean build), short dark hair, faded blue cap, plain white t-shirt, jeans, work boots, kind honest face, no beard. Full body front view on the left, big three-quarter head on the right.",["f_do"])]
J=[("n_sola","The SOLE of a big worn leather work boot seen from directly below, stepping down onto the camera, huge, slightly tilted, tread pattern with bits of red earth, a little of the jeans leg above in strong foreshortening. Only the boot and leg.",["f_do"]),
("n_pula",f"{O} vaulting over in mid-air, side view facing right, one hand pushing down, both legs swung up, hat flying slightly, determined face. Full body, no fence drawn.",["f_do"]),
("n_bez","A cute brown and white calf running, strict side profile facing right, tail up, playful. Full body.",["f_do"]),
("n_perna","Close side view, facing right, of one leg from the knee down: jeans and worn brown work boot, heel just touching the ground, toe still up. Only the leg.",["f_do"]),
("n_caixa","A brand-new pair of shiny brown leather boots inside an open cardboard shoe box with tissue paper, seen from a high three-quarter angle.",["f_do"]),
("n_vcorre","The neighbour from the attached sheet (big man, white hat, dark red shirt, black goatee) running toward the camera, front three-quarter view, one arm raised waving, alarmed, mouth closed under the moustache. Full body.",["f_vi"]),
("n_gerente","A bank manager in a tight grey suit, bald, round glasses, bowing with an exaggerated servile smile while pulling back a fancy red armchair with both hands, side view facing right. Full body, chair included.",["f_vi"]),
("n_prefeito","A small chubby town mayor in a white suit with a plain blue-and-yellow sash (no text), holding his hat against his chest with both hands, looking UP nervously, three-quarter front view facing left. Full body.",["f_vi"]),
("n_lapis","A young man's right hand and white-t-shirt-bare forearm entering from the lower right, holding a tiny worn-down GREEN-tipped pencil stub drawn in olive colour, colouring, seen from above. Only forearm, hand and pencil.",["f_do"]),
("n_envelope","One big closed cream envelope with a red wax seal, seen front-on, slightly tilted, no text.",["f_do"]),
("n_caminhao","An old Brazilian cargo truck seen from the front, overloaded with a mountain of cream envelopes spilling over the sides, envelopes flying. No text, no plate.",["f_do"]),
("n_tocos","A group of five freshly cut tree stumps of different sizes with chopped logs and dry branches, eye-level front view.",["f_do"]),
("n_lote","A floating chunk of farmland cut like a slice of cake: red soil below, golden pasture, a small white house and one tree on top, tightly wrapped by a thick iron chain with a big padlock; the chain goes off to the upper left corner. Three-quarter high view.",["f_do"]),
("n_cadeado","Huge close-up of a heavy rusty iron padlock and thick chain closing two weathered wooden gate posts, front view, planks crossing the whole width.",["f_do"]),
("n_irmao","A middle-aged man, about 50, brother of the attached old man (same long nose, dark moustache, blue plaid shirt), seen from the front through a small blue wooden window with a whitewashed frame, pulling the shutters closed with both hands, suspicious eyes. Window and man only.",["f_do"]),
("n_cavalo",f"{O} riding a brown horse at full gallop, strict side view facing right, leaning forward, hat brim bent by the wind. Horse full body.",["f_do"]),
("n_queda",f"{O} sitting on the ground just after falling, seen from a high angle, legs spread toward the camera, dizzy crossed look, straw hat lying beside him, both hands on the ground.",["f_do"]),
("n_cafe","The Compadre from the attached sheet standing, waist-up, strict front view, holding an enamel coffee mug at chest height with one hand, other arm down, mouth CLOSED, raised eyebrows, curious.",["f_co"]),
("n_jantar",f"One-point perspective: an extremely long fancy dining table with white cloth coming toward the camera, empty chairs on both sides, silver plates; at the far end, small and alone, {O} sits with one plate, sad. Table, chairs and man only.",["f_do"]),
("n_castical","Foreground element: a silver candlestick with three lit candles and an empty plate edge, close view.",["f_do"]),
("n_fplaca","PLACEHOLDER","f_fi"),
("n_familia","A happy family of five around a wooden table full of food, front view: a grandmother with grey bun, a mother in a yellow dress, a girl and a boy about 8, and the young man from the second sheet standing behind serving; all laughing, looking at each other. Table and people only, all hands natural.",["f_do","f_fi"]),
("n_fabraco",f"{F}, full body, strict front view, both arms wide open welcoming, big warm smile with mouth closed.",["f_fi"]),
("n_porta","An old wooden farm gate, OPEN, swung to the right, between two posts, front view, nobody. Whole gate visible.",["f_do"]),
("n_panela","Foreground element: a big steaming clay pot of beans with a wooden spoon on a cloth, eye-level close view, white steam curls drawn in ink.",["f_do"]),
("n_petopo","Seen from exactly overhead: the farm owner's two brown boots and the straw hat brim and shoulders above them, looking down, standing still, boots pointing UP in the image. Strict bird's-eye view.",["f_do"]),
("n_dbaixo",f"Big close-up of {O}, head and shoulders, strict front view, looking DOWN with moist eyes, sad and firm, mouth closed.",["f_do"]),
("n_dfim",f"Big close-up of {O}, head and shoulders, strict front view, looking straight at the camera with a gentle half smile, mouth closed.",["f_do"]),
("n_fmesa",f"{F}, full body, front view walking toward the camera, carrying one end of a long wooden table with food on it, arms gripping the table edge in front of him, smiling.",["f_fi"]),
("n_estrada",f"A family lunch around a long wooden table, front view: in the middle {O} eating happily with a fork, at his right his grown son (blue cap, white t-shirt), then a grandmother with grey bun, a mother in a yellow dress, a girl and a boy about 8; relaxed, laughing. Table and people only, all hands natural.",["f_do","f_fi"])]
J=[(n,p,r) if n!="n_fplaca" else ("n_fplaca",f"{F}, full body, three-quarter back view facing right, on tiptoe hanging a blank wooden sign on a post with a hammer in one hand. The sign is blank.",["f_fi"]) for n,p,r in J]
B=[("b_mapa","A flat hand-painted parchment MAP of farmland seen straight from above: dozens of irregular land plots separated by thin darker lines, a river, ALL plots painted in rich olive green, except ONE small square plot near the center left plain cream. No text.",["z_bg"]),
("b_sala","Interior of a rich but gloomy dining room at night, seen front-on: dark plum walls, tall window with moonlit lilac sky, heavy curtains, warm pool of light in the center.",["b_noite"]),
("b_estr","Straight top-down texture of a dusty reddish-ochre dirt road surface with faint wheel tracks running from top to bottom, soft grass at both side edges.",["b_topo"])]
run=lambda s,j:subprocess.run([s,j[0],j[1],*[f"img/{r}.png" for r in j[2]]],capture_output=True,text=True).stdout.strip()
print(run("./genk.sh",J1[0]),flush=True) if 0 else None
with cf.ThreadPoolExecutor(10) as ex:
    h=ex.submit(run,"./genk.sh",J1[0]); a=[ex.submit(run,"./genf.sh",b) for b in B]; dep=[j for j in J if "f_fi" in j[2]]; a+=[ex.submit(run,"./genk.sh",j) for j in J if j not in dep]; h.result(); a+=[ex.submit(run,"./genk.sh",j) for j in dep]
    for f in cf.as_completed(a): print(f.result(),flush=True)
