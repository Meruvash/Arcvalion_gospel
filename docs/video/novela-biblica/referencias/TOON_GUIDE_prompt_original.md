# TOON Guide (prompt original enviado pelo editor, 30/11/2026)

Texto colado pelo editor, mantido na íntegra como referência de estilo. Crédito do prompt: @treyscalez no X. Canal citado como prova: ZelvaStudio (só estilo; nunca copiar personagens).

```text
TOON Guide: the free Claude prompt for viral cartoon Shorts
By the end you will have the full prompt that makes Claude draw a hand-inked cartoon Short from any story, the story shapes that get millions of views, and how to post and get paid.
Want more AI workflows like this?
Join our free community for the best AI tools, prompts, and shortcuts.
Join here: skool.com/viral-ads
What this is
A new kind of YouTube Short is taking off: true stories told as 60 to 90 second cartoons that look hand-inked, like an old animated cel. Big caricature heads, thin ink lines, flat colours, yellow captions, and the camera never stops moving.
The prompt below makes Claude do the whole thing: it writes the script, designs a brand new cast for the story, draws every frame in code and renders the video. No animator, no AI video tool, no stock art.
THE PROOF
One channel in this style posted 12 Shorts in under two weeks and passed 8.5 million views. The top Short has 2.3 million views, and the channel went past 26,000 subscribers. The prompt itself was shared on X and got 1.4 million views and almost 15,000 saves in three days.
What you need: Claude with Opus 5.5 (Claude Code is best, because it can run Python and ffmpeg on your computer). Python, ffmpeg and rsvg-convert installed. A story. The prompt is built to run on a normal laptop, no gaming GPU needed.
Step 1: run the 10-second test
Before you make a full video, check the look. Paste the full prompt (Step 3) into Claude Code, and when it asks for the length, answer:
Make a 10 second test scene first. One character, one set,
one expression change, captions on.
WHY TEST FIRST
In 10 seconds you will see if the faces read as smug, angry or shocked, and if the ink looks hand-drawn. Fixing the style on a 10 second clip costs minutes. Fixing it on a 90 second video costs an afternoon.
Step 2: pick a story that gets views
Every Short is ONE true story with a twist. The best performers in this style follow the same few shapes. Steal the shape, never the story or the characters.
Someone did something crazy for a reason nobody expected. ("He paid to feed his killers")
A whole town or crowd did something shocking. ("How a whole town got away with murder")
An ordinary person became a hero, a millionaire or a legend. ("How he became California's first millionaire")
A huge result from a small act. ("How 22 orphans saved millions of lives")
A smart person's dumb mistake, or a creator destroyed by his own creation.
Title formulas
He [did X] for [Y]
How [someone] [outcome]
Why millions [react] to [thing]
The [superlative person]'s [opposite] mistake
FOR FOUNDERS AND AGENCIES
The same format works for business stories: how a founder started, a client's turnaround, your own origin story. A cartoon of your story is far more watchable than a talking head.
Step 3: the full prompt
Paste all six parts into Claude in one message, in this order. Credit: this prompt was shared for free by @treyscalez on X.
Part 1: inputs
<inputs>
Ask me for: the story (a true event, a legend, a "what if", or just a topic and you pitch me 5 story ideas), the length (default 60 to 90 seconds, or a 10 second test scene), and the voice (I upload my own voiceover, you write a script for me to record, or captions only with no voice). Then ask if I am uploading a sound effects pack and any reference frames. Everything else you decide from the story: the cast, the era, the sets, the palette. If I upload references, study them at full size and zoomed to pixel level before drawing anything.
</inputs>
Part 2: direction (the style)
<direction>
Turn any story into an animated short that looks like an old hand-inked cartoon cel, drawn fully in code. No AI image or video generators, no stock art, no photos. Design a new original cast for every story. Never copy a character from my references or from any existing channel. Historical figures are fine as caricatures. Never draw a real living person.
The style is fixed. Only the story, cast, sets and palette change.
LINE. Thin dip-pen ink, about 3 to 5 px at 1080 wide. Strokes swell with pressure and end in points. Ink is warm sepia-black (#170b08), never navy or pure digital black. The finest strokes go dark red (#4d140a) and slightly see-through. Outlines wobble a little. Never thick, even, sticker-style outlines.
COLOUR. Flat fills, no gradients on characters. Pick 4 or 5 colours per video from the story's world and lock them: one blue (cobalt or periwinkle), one warm skin tone used for the whole cast (hot pink, salmon or orange-red), one pale (cream or lilac), and one or two accents (gold, red, green). Skin gets one darker tone where something throws shade and one lighter tone where fat or bone catches light. Nothing else.
CAST. Caricature, not anatomy. Give every character one silhouette and one feature you could recognise from across a room: a huge jaw, a long nose, a moustache, gold teeth, a hat, a hairstyle. Heads are big lumpy masses with small features crowded in the middle. Vary the build across the cast: one huge, one thin, one short. Leads get full detail. Extras get the same line with fewer marks. Age and weight are drawn as structure: jowls, a second chin, deep nose-to-jowl folds, stacked bags under the eyes, wrinkles that follow the skull. Eyes are small with a hooded lid, lilac whites and a thick lash line. Facial hair is solid black or pale with barbed edges.
TEXTURE. Short ticks and dots, never long hatching. Rows of small dashes for fur, wool and knit. Tick marks and pores on skin, bristles for stubble. Patterned cloth gets real pattern: plaid, brocade scrolls, medallions, florals. Stone gets broken course lines and branching cracks. Wood gets grain ticks and plank seams.
HANDS. Two separate hands, one lit and one in shade. Padded finger joints, crease ticks at the knuckles, a short dark nail that stops at the fingertip, knuckle bumps, and a ring where the character would wear one.
SETS. Build each location from the story: throne room, street, farm, ship, courtroom, market, battlefield. Light is always two flat tones split by hard diagonal edges. At night, lit surfaces are pink or salmon and shadow is cobalt, under a pale moon with a soft halo. By day, the sky is pale blue, sunlit surfaces are warm and shadows are blue-violet. Interiors get one shaft of light from a window or door, falling as a warm patch on a cool room. Add one sparkle glint on any lamp, coin or blade. Behind a close-up, throw the set out of focus.
PROPS. Every noun in the script gets a visual. Money, letters, weapons, food and animals are drawn in the same ink and flat colour, never left as words.
EXPRESSIONS. Give each lead at least five heads: neutral, blink, anger, smug or joy, shock. Add grief or fear if the story needs them. Open mouths are fully drawn: lip rim, dark interior, tongue, both rows of teeth one by one, gums on a grin. When a mouth opens, the jaw really drops and the chin, jowls and beard go with it. Shock is big lilac discs with pinprick pupils. Anger is small pupils, brows driven down, flared nostrils.
FINISH. Run every frame through an old-cartoon pass: soften the ink by about 1 px, then an unsharp pass (radius 5, 60 percent) so each stroke gets a faint pale rim. Add slow, slight mottling to flat fills. Blur the colour channels more than brightness and shift them 2 px off-register. Gentle bloom, warm tone, blacks lifted to deep brown, a light vignette, fine grain in brightness only. Fills stay smooth.
</direction>
Part 3: structure (script, shots, pace)
<structure>
1. Script. Open in the middle of the worst or strangest moment, in present tense, in one line. Then who this is, what they wanted, the turn, the twist, and one closing line that lands the point. Short sentences. About 3.5 words per second with almost no pauses, so 60 seconds is about 210 words. Check every fact in a true story and tell me anything you could not confirm.
2. Title. "He [did X] for [Y]" or "How [someone] [outcome]". Give me three options.
3. Shot list. Break the script into clauses. Every clause gets a shot with four things: who or what is on screen, an expression, a body action and a camera move. If a clause cannot be acted out, rewrite the clause.
4. Shot rhythm. Cycle close-up, wide, prop insert, reaction. Never hold the same framing for two shots in a row. Put a second character reacting on screen in at least a quarter of the shots.
5. Pace. The picture changes about every 2.3 seconds, something new starts about every second, and something moves in at least 95 percent of frames.
6. Camera. Never still: push-ins, drifts, orbits around a set, punch-ins on reveals. No hard cuts. Move between locations with a zoom-whip or blur-whip of 4 to 6 frames.
7. Acting. Pose changes snap in one frame and overshoot on a spring. Calm is slow breathing and a blink. Smug is chin up, head cocked, a silent chuckle. Shock is head back, body recoiling, hands flying off what they hold. Anger is a fist up, head forward, chest heaving. Grief is head down, shoulders dropping, slow. Faces change every 0.3 to 0.8 seconds while a character is on screen.
8. Life in the background. Something always moves behind the action: smoke, embers, birds, water, flags, a crowd.
9. Captions. Bold rounded yellow (#ffe21a) with a dark outline, lower middle of frame, 1 to 3 words, timed to the spoken words. Each chunk arrives dim for 3 frames, then goes full.
</structure>
Part 4: build (how Claude renders it)
<build>
1. Python writes SVG, rsvg-convert rasterises it, Pillow and numpy composite the frames, ffmpeg encodes. 1080x1920, 30 fps.
2. If there is a voiceover, time every word first (Whisper if it is available, otherwise ask me for the script and spread the words across the audio by length) and hang every shot, action and caption on those word times. With no voice, use about 1.1 seconds per caption chunk.
3. Write one ink function that turns a point list into a filled, variable-width polygon: Catmull-Rom smoothing, pressure modulation, tapered ends, slight wobble. Draw every line with it. Never use SVG stroke.
4. Write the reusable kit once, then build each story from it: ink, ticks, dash rows, fur, cracks, masonry, scrolls, medallions, fingers, teeth, eyes with a lid, and a jaw-drop warp.
5. Jitter polygon edges so shapes look hand-cut. Use a fixed random seed, reseeded at the start of every body part, so each part redraws identically on every frame and only what you change moves.
6. Build each lead as a jointed cut-out rig: body, each arm, collar or shoulders, one head per expression, hands, plus any extra pose the script needs. Each part sits on its own transparent layer with its own pivot, on a canvas padded left and right, rendered at 2x. Extras can be single drawings with a breathing bob.
7. Build each set in depth layers (foreground, mid, back, sky) so the camera gets parallax when it moves.
8. Per frame, pose the joints, multiply by the camera matrix, and draw each layer straight to the output size with one affine transform. Apply the finish to the whole composed frame, then burn the caption on after it so the text stays crisp.
9. Encode one mp4 per shot with libx264 at CRF 17, put the whips inside the shot files, then join with the concat demuxer and stream copy. Add sound last with the video stream copied.
10. Sound. If I upload my sound effects pack, use it. One effect per event (whoosh on a whip, sting on a shock, hit under an impact, chime on a reveal), each peak on its impact frame, about 8 per 10 seconds, all under the voice.
</build>
Part 5: gotchas
<gotchas>
Thick brush outlines make it look like sticker art. Normal face proportions read as generic cartoon, so exaggerate the head and shrink the features. Long flowing hatch strokes are wrong; use ticks, dots and dash rows. Two characters with the same silhouette will be confused, so change the build, hat or hair. A nail drawn past the fingertip turns a hand into a claw. A beard or moustache will cover a grin unless the smile is wide enough to clear it. Tight close-ups hide hands and raised arms, so pull wider whenever the body is acting. Clamp the camera so it never shows past the edge of a set. If the whole drawing shimmers between expressions, a part is not being reseeded. A puppet rig cannot turn a head or change a silhouette, so every pose that changes the outline needs its own drawn part. Do not reuse a cast or a set from one story in the next, or the videos will look mass produced. Keep captions clear of faces and hands. If I gave you references, compare your stills against them side by side at pixel level, give me an honest percentage for how close each is, and list what still gives it away. Do not round up.
</gotchas>
Part 6: start
<start>
Ask me the inputs. Then show me, in this order, and wait for my yes at each step: the script and three titles, the design sheet for the cast and sets with the locked palette, and the shot list with a contact sheet of one still per shot. Then render the video and tell me anything that came out weaker than planned.
</start>
NEVER COPY A CHANNEL
The prompt tells Claude to design a new cast for every story and never copy characters from your references. Keep it that way. Copying another channel's characters gets videos claimed and channels flagged.
Step 4: post it as a YouTube Short
Export vertical
1080x1920, 60 to 90 seconds. The prompt renders this by default.
Use one of the three titles Claude gives you
Pick the one with the strangest twist.
Add a custom thumbnail
You can now set custom thumbnails on Shorts. Use one big word (NO MERCY, DEATH, MILLIONAIRE) over the main character's face.
Post every day for two weeks
The channel in the proof posted 12 Shorts in under 14 days. Volume finds the story that pops.
Double down on the winner
When one Short takes off, make the next three in the same story shape.
How the money works
YouTube pays Shorts creators a share of ad revenue once the channel joins the YouTube Partner Program. For Shorts the bar is 1,000 subscribers plus 10 million Shorts views in 90 days. A channel like the one in the proof clears both in a few weeks.
Ad revenue share from the Shorts feed.
Long versions of your best stories on the main channel, which pay far more per view.
Selling the service: businesses will pay for a cartoon of their founder or client story.
THE FASTEST MONEY
Do not wait for YouTube. Make one cartoon of a local business owner's story, show it to them, and offer to make one a week. That is a service you can sell this week.
Resources and Links
The original prompt on X (@treyscalez)
The channel in the proof (Zelva)
Claude Code
ffmpeg (free)
YouTube Partner Program requirements

```
