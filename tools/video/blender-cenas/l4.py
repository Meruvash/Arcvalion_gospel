import subprocess,concurrent.futures as cf
V=" CUT-OUT LAYER: the whole background is ONE flat pure green (#00FF00), no ground plane, no cast shadow; use no pure green inside the subject (foliage in sage-ochre, olive-brown)."
J=[("w_pano1","LANDSCAPE 3:2. Wide eye-level panorama of a prosperous Brazilian farm valley at sunset: horizon exactly at the middle of the image; layered lilac hills, patchwork of coffee rows, corn and pasture, winding red dirt road, a river glinting, distant farmhouses with terracotta roofs, silos, tall palms, grazing cattle as small shapes, flocks of birds, big soft clouds."),
("w_pano2","LANDSCAPE 3:2. Wide eye-level panorama of the Brazilian countryside at sunset: horizon exactly at the middle of the image; a small village with a white church tower far away, eucalyptus groves, sugar-cane fields, a lake with reflections, fences, wind pumps, haystacks, lilac mountains, big soft clouds."),
("w_paiol","A big old wooden barn (paiol) with open double doors, hay loft, ladder, hanging tools, horseshoes, wagon wheel leaning, sacks and milk cans in front, vines climbing a corner."+V),
("w_curral","A rustic corral with split-rail fence, three white-and-brown zebu cows and a water trough, a small tiled shelter behind."+V),
("w_casa","A charming detailed Brazilian farmhouse, whitewashed walls, blue doors and windows, clay tile roof, wide porch with hammock, rocking chair, flower pots, hanging ferns, chimney smoke, bougainvillea."+V),
("w_silo","Two tall metal grain silos beside a tiled shed with a red old tractor parked in front and stacked crates."+V),
("w_manga","A huge old mango tree with a rope swing, thick roots, fallen fruit, a wooden bench under it."+V),
("w_banana","A lush clump of banana plants with a bunch of bananas, mixed with papaya and big leaves."+V),
("w_milho","A long dense row of tall ripe corn plants, filling the whole width from the left edge to the right edge."+V),
("w_varal","A clothesline between two wooden posts with colourful sheets, shirts and a checkered tablecloth blowing in the wind, a basket below, three hens pecking around."+V),
("w_poco","A round stone water well with a tiled little roof, bucket and rope, beside clay jars, a wheelbarrow and flowering shrubs."+V),
("w_flor","FOREGROUND clump: wildflowers, tall dry grass, agave leaves and an old wooden post with a hat of moss, seen from ground level."+V),
("w_mesa","LANDSCAPE. Strict top-down view of a rich old wooden notary desk top filling the entire image edge to edge: polished wood grain, leather blotter in the middle left EMPTY, around the borders a coffee cup, brass lamp base, fountain pen, ink bottle, reading glasses, stamps, stack of folders, a small plant. Center area empty."),
("w_banco","PORTRAIT. Interior of an elegant old-fashioned bank office seen front-on: tall windows with golden light, wooden counters with brass grilles, chandelier, patterned floor, big vault door on the right, potted palms, framed pictures without text."),
("w_salao","PORTRAIT. Interior of a rich gloomy dining hall at night seen front-on: tall windows with moonlight, heavy curtains, huge crystal chandelier, dark portraits in gold frames, sideboard with silverware, deep plum shadows, warm candle glow. No table."),
("w_vila","LANDSCAPE. A cheerful row of small colourful Brazilian village houses with a white church in the middle, bunting flags, market stalls, seen front-on across a square."+V)]
f=lambda j:subprocess.run(["./genc2.sh",j[0],j[1],"img/z_bg.png"],capture_output=True,text=True).stdout.strip()
with cf.ThreadPoolExecutor(10) as ex:
    for r in ex.map(f,J): print(r,flush=True)
