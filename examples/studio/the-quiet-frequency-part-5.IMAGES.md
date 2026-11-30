# The Quiet Frequency — Part 5: Eleven Hours · image prompt package (12 images)

**Save to:** `projects/the-quiet-frequency-part-5/images/`, with exactly these filenames (`.png`, `.jpg` or `.webp`). Then run one command for the final video:

```bash
python examples/studio/the-quiet-frequency-part-5.build.py --render
```

Scene s01 (the recap) reuses the Part 4 final image. Image 7 (`p5_s08`, the dish under the light) is also used behind the cold open.

## Keeping Lena (and Elena) consistent in ChatGPT

1. One chat for all images, generated **in order**.
2. First upload the Lena references from Part 4: `projects/the-quiet-frequency-part-4/images/p4_s07.webp` (close-up) and `p4_s05.webp` (full figure). Say: *"This is Lena. Keep her exactly the same in every image: same face, age, olive skin, dark curly hair in a messy bun, the same dark charcoal wool coat. Photorealistic, 16:9 landscape, 1920×1080, no text."*
3. **The archive** (image 1): upload `p4_s12.webp` (the revised snowy-window version): *"same breaker panel and archive as this one"*. **The control room** (images 2–6, 8, 10, 12): upload `p4_s02.webp`: *"this is the control room: same console, speaker grilles and big window"*.
4. **The reel-to-reel deck** (images 4, 8, 12): upload `p4_s05.webp`: *"same machine as this one"*.
5. **The photograph** (images 6, 8, 10, 12): upload `p4_s09.webp`: *"the same old photograph of the young woman"*.
6. **The dish** (images 7, 11): upload `projects/the-quiet-frequency-part-3/images/p3_s14.webp`: *"same dish and plateau"*. Image 9 (the mountain road) has no Lena and no people at all.
7. Square or portrait result → *"Make it 16:9 landscape, 1920×1080, same image."* Any text → *"Same image, no text, letters or numbers anywhere."*

**Lena:** Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look.

**The dish:** a giant white radio telescope dish on a heavy steel lattice mount with a service stairway, weathered and rust-streaked, with one small red warning light on its rim.

**The control room:** the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish.

**Style:** Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080.

**Always excluded:** Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape.

---

## Image 1 of 12 · `p5_s02.png` · scene s02 · Don't cut the power

**Scene:** Close on Lena's hand on the breaker lever, slowly letting go; her face behind it in flickering amber.

| | |
|---|---|
| **Approx. duration** | 35 s |
| **Story purpose** | The consequence of Elena's message: Lena chooses, for the first time, not to cut the power. |
| **Narration / dialogue** | *Narrator:* The tape runs out. The empty reel spins, slapping its loose end, until Lena reaches over and stops it. The lights are still flickering. And her hand is on the breaker lever. She doesn't remember walking to the panel. Cutting the power is what she does. It's what she did last night, when the countdown reached one. It's the only thing that has ever made the sky go quiet. She takes her hand away. *ORCA:* You didn't cut it. *Lena:* She asked me not to. *ORCA:* Yes. She did. *Narrator:* Upstairs, the sun is going down. Lena slips the photograph into her coat, picks up the third reel, and climbs toward the last of the daylight. |
| **Lena: appearance and position** | Standing at the panel, her right hand on the big lever, fingers just loosening; her face in soft focus behind it, eyes down, exhausted and resolved. |
| **Environment / background** | The observatory archive: a low basement room with grey metal shelving full of old paper logbooks, cardboard boxes and tape-reel boxes, rusted filing cabinets, a concrete floor, bare light bulbs in wire cages, dust in the air; the grey metal breaker panel beside the heavy door, as in Part 4. |
| **Camera angle and shot type** | Close-up from the side of the breaker panel, shallow focus, Lena's face behind her hand. |
| **Lighting and palette** | Flickering, uneven amber from the caged bulbs; a faint cold blue spill from the high window; deep navy shadows. |
| **Mood and atmosphere** | A quiet decision; letting go of an old instinct. |
| **Composition and framing** | Her hand and the lever sharp in the left-centre; her face soft in the right background. |
| **Must be visible** | The grey breaker panel and its large lever (no labels); her hand letting go. |
| **Continuity** | Same breaker panel, archive and window as Part 4 image p4_s12; same Lena and coat. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: labels or warning signs on the panel, sparks, fire |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Close-up from the side of a grey metal breaker panel with a large lever, on the concrete wall of the observatory archive: a low basement room with grey metal shelving full of old paper logbooks, cardboard boxes and tape-reel boxes, rusted filing cabinets, a concrete floor, bare light bulbs in wire cages, dust in the air. The hand of Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, rests on the lever, fingers just beginning to let go. Her face is behind her hand in soft focus, eyes lowered, exhausted but resolved. The caged bulbs above flicker unevenly, painting the scene in unstable amber; a faint cold blue light spills from a narrow high window. Deep navy shadows. Shallow depth of field. A quiet, restrained moment of decision. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: labels or warning signs on the panel, sparks, fire.
```

---

## Image 2 of 12 · `p5_s03.png` · scene s03 · Dead air

**Scene:** The control room at dusk; Lena at the old shortwave receiver; the light huge over the dish in a bruised sky.

| | |
|---|---|
| **Approx. duration** | 45 s |
| **Story purpose** | Scale: the light's silence is now reaching the whole world. |
| **Narration / dialogue** | *Narrator:* By the time Lena climbs back to the control room, the sky over the plateau has turned the colour of a bruise, and the light is the brightest thing in it. It isn't a star anymore. It has a size. The old shortwave receiver on the console is tuned to a station on the coast. A man is reading the weather. Then, in the middle of a word, he stops. *Narrator:* Eleven seconds of nothing. Then the weather again, as if nothing happened. Lena turns the dial. Music. A pilot. A preacher. Every one of them drops out at the same moment, for the same eleven seconds. *ORCA:* It started at sunset. Every station on Earth. The gaps are getting longer. |
| **Lena: appearance and position** | Seated at the console in three-quarter profile, one hand on the tuning dial of an old shortwave receiver, head tilted, listening. |
| **Environment / background** | The observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish; an old shortwave radio receiver with a big tuning dial on the console. |
| **Camera angle and shot type** | Medium-wide shot from the side of the console, toward the window. |
| **Lighting and palette** | Dusk: a violet-and-navy bruised sky through the window, the light a blazing white-blue disc above the dish; one warm amber desk lamp; red status lamps. |
| **Mood and atmosphere** | Unease spreading beyond the observatory. |
| **Composition and framing** | Lena and the receiver in the left third, the window and the light filling the right two-thirds. |
| **Must be visible** | The shortwave receiver and its dial (no numbers); the dish and the large light outside. |
| **Continuity** | Same control room and window as p4_s02; the light is noticeably larger than in Part 4. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: readable dial numbers, readable screens |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Medium-wide side shot in the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish, at dusk. Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, sits at the console in three-quarter profile with one hand on the large tuning dial of an old shortwave radio receiver (no readable numbers), head tilted, listening intently. Through the large window the sky is a deep bruised violet and navy over the barren snowy plateau and mountain ridges; a giant white radio telescope dish on a heavy steel lattice mount with a service stairway, weathered and rust-streaked, with one small red warning light on its rim stands outside, and above it hangs a blazing white-blue point of light with a soft halo, far larger than any star, much bigger and brighter than a star. One warm amber desk lamp, small red status lamps on the console, cold blue light from outside. Deep navy shadows. Uneasy stillness. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: readable dial numbers, readable screens.
```

---

## Image 3 of 12 · `p5_s04.png` · scene s04 · Eleven hours

**Scene:** Close on Lena's hand writing times on the back of a logbook page under the desk lamp: three circled marks joined by arrows.

| | |
|---|---|
| **Approx. duration** | 45 s |
| **Story purpose** | The eleven-hour rule, made visible: three moments joined in a loop. |
| **Narration / dialogue** | *Narrator:* Lena turns over a logbook page and does what her mother would have done. She writes down the times. Three seventeen this morning. A message on her phone, sent at two seventeen in the afternoon. Before anyone had sent it. Two seventeen. Her own voice, coming down through the dish. Eleven hours each time. Always backwards. She counts forward from two seventeen. Eleven hours. One seventeen in the morning. Tonight. *Lena:* Everything arrives eleven hours before it's sent. *ORCA:* The channel only runs one way. *Lena:* Then who sends the one at one seventeen? *Narrator:* ORCA doesn't answer. Not even after eleven seconds. |
| **Lena: appearance and position** | Only her hand and coat sleeve writing with a pencil; her face soft, leaning over the page at the top of frame. |
| **Environment / background** | The control room console: a sheet of old logbook paper, a pencil, a cold mug, the edge of the shortwave receiver. |
| **Camera angle and shot type** | Three-quarter top-down close-up of the page and her hand; her face out of focus above. |
| **Lighting and palette** | Warm amber desk-lamp pool on the paper; cold blue from the window at the edges; navy shadows. |
| **Mood and atmosphere** | Concentration; a pattern clicking into place. |
| **Composition and framing** | The page fills the centre; three circled marks joined by curved arrows into a loop; her hand on the right. |
| **Must be visible** | Three small circled marks connected by curved arrows into a loop (faint, illegible pencil handwriting only, no numbers). |
| **Continuity** | Same coat sleeve; same console as image 2; the paper matches the Part 4 logbook pages. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: readable numbers, readable words, clocks with numbers |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Three-quarter top-down close-up on a worn analogue console in an old observatory control room. A sheet of yellowed logbook paper lies under a warm desk lamp; a woman's hand in the sleeve of a heavy dark charcoal wool coat writes on it with a pencil. On the paper: three small circled marks connected by curved pencil arrows into a loop, with faint, completely illegible handwriting beside them (no numbers, no readable words). A cold mug and the edge of an old shortwave receiver sit nearby. Above, out of focus, the face of Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, leaning over the page in concentration. Warm amber lamplight on the paper, cold blue light at the edges, deep navy shadows. Shallow depth of field. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: readable numbers, readable words, clocks with numbers.
```

---

## Image 4 of 12 · `p5_s05.png` · scene s05 · Something under them

**Scene:** The reel-to-reel deck wired into the console; a blue waveform glowing on an old monitor; Lena with headphones.

| | |
|---|---|
| **Approx. duration** | 40 s |
| **Story purpose** | Investigation: the past and the present equipment connected. |
| **Narration / dialogue** | *Narrator:* There's one thing Lena hasn't let herself think about. Her mother's last tape. Not the pulses. Something under them. She carries the reel-to-reel deck up from the archive in her arms, like something asleep, and wires it into the console. The first reel. The first night. Forty-one years ago. *Lena:* ORCA. Take the pulses out. Show me what's underneath. *ORCA:* Are you sure? *Lena:* No. *Narrator:* On the old monitor, the recording becomes a ribbon of blue light. ORCA peels the pulses away, one by one. Three. Two. One. And under them, buried in the hiss for forty-one years, something is still there. |
| **Lena: appearance and position** | Seated at the console wearing old over-ear headphones, leaning toward the monitor, one hand on a fader; focused, afraid of what she'll find. |
| **Environment / background** | The observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish; the reel-to-reel deck from Part 4 now sitting on the console, connected by cables; an old monitor showing a glowing blue waveform. |
| **Camera angle and shot type** | Medium shot, slightly low, across the console. |
| **Lighting and palette** | Cold blue monitor glow on her face; warm amber from the deck's VU meters; the window dark navy with a white-blue glow from the light. |
| **Mood and atmosphere** | Focused investigation edged with dread. |
| **Composition and framing** | The deck in the left foreground, the monitor's blue waveform in the centre, Lena on the right. |
| **Must be visible** | The reel-to-reel deck (reels turning); a blue waveform ribbon on the monitor (no text, no numbers, no grid labels); her headphones. |
| **Continuity** | Same deck as p4_s05; same control room; same Lena. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: text or numbers on the monitor, modern laptops, modern headphones with logos |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Medium shot, slightly low, across the worn analogue console of the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish, at night. On the left, a large 1970s reel-to-reel tape deck with two big metal reels, chunky piano-key buttons and two analogue VU meters glowing warm amber (no readable markings) sits on the console, reels turning, wired in with old cables. In the centre an old monitor shows a single glowing blue waveform ribbon on black, with no text, numbers or labels. On the right, Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, sits wearing old over-ear headphones, leaning toward the monitor, one hand on a fader. Cold blue monitor light on her face, warm amber from the VU meters, the window behind dark navy with a white-blue glow from outside. Deep navy shadows. Quiet, focused dread. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: text or numbers on the monitor, modern laptops, modern headphones with logos.
```

---

## Image 5 of 12 · `p5_s06.png` · scene s06 · The first call

**Scene:** Extreme close-up of Lena in headphones, the blue waveform light on her face, eyes wide.

| | |
|---|---|
| **Approx. duration** | 40 s |
| **Story purpose** | MIDPOINT REVEAL: the first signal, 41 years ago, was Lena's own voice. |
| **Narration / dialogue** | *Narrator:* It's faint, and torn, and very far away. But it's a woman's voice. And it says one word. *Lena (the first call):* Lena. *Narrator:* Lena takes the headphones off. Puts them back on. Plays it again. *Lena (the first call):* Lena. *Lena:* That's my voice. *ORCA:* Yes. *Narrator:* Not like her voice. Not ORCA pretending, the way it did that first night in the shed. Her. Tired, careful, a little hoarse. The voice she hears inside her own head. Forty-one years ago, three years before she was born, her mother sat in this room and heard it say a name. |
| **Lena: appearance and position** | Wearing old over-ear headphones, one hand pressed to an ear cup, eyes wide and wet, lips slightly parted, frozen. |
| **Environment / background** | The dark control room, out of focus behind her. |
| **Camera angle and shot type** | Extreme close-up, eye level, of her face. |
| **Lighting and palette** | Cold blue monitor light across her face from the left; a thin warm amber rim light from the deck; deep navy darkness. |
| **Mood and atmosphere** | Shock and recognition; the floor dropping away. |
| **Composition and framing** | Her face fills the right two-thirds, eyes on the upper third line; dark negative space on the left with a soft blue glow. |
| **Must be visible** | Her eyes; the headphones; the blue light on her skin. |
| **Continuity** | Same face as p4_s07 and p4_s13 (Lena close-ups): same eyebrows, curls, tired lines. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: tears streaming, screaming, exaggerated expression |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Extreme close-up at eye level of Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, wearing old over-ear headphones in a dark observatory control room. One hand is pressed to an ear cup; her dark brown eyes are wide and wet, lips slightly parted, completely still, as if she has just heard something impossible. Cold blue light from a monitor falls across her face from the left; a thin warm amber rim light from behind; deep navy darkness around her. Realistic skin texture, natural tired lines, a few dark curls against her cheek. Very shallow depth of field. Restrained shock and recognition. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: tears streaming, screaming, exaggerated expression.
```

---

## Image 6 of 12 · `p5_s07.png` · scene s07 · Named

**Scene:** Lena at the console beside the propped photograph, her reflection in the dark window over the light outside.

| | |
|---|---|
| **Approx. duration** | 35 s |
| **Story purpose** | Emotional landing of the reveal: the loop is personal. |
| **Narration / dialogue** | *Narrator:* Lena looks at the photograph propped against the console. The young woman squinting into the wind. Her mother never told her where the name came from. Lena asked once, when she was small. Her mother just smiled, and said, someone told me. Lena laughs, and it comes out wrong. Her mother didn't choose her name. Her mother heard it. And the voice that said it was Lena's own. *Lena:* I named myself. *ORCA:* You called. She answered. |
| **Lena: appearance and position** | Seated, half-turned toward the photograph propped against the console; her faint reflection visible in the dark window glass. |
| **Environment / background** | The observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish; at night. |
| **Camera angle and shot type** | Medium close-up from slightly behind and beside Lena, toward the window. |
| **Lighting and palette** | Low warm lamplight on her and the photo; her reflection in the glass overlapping the cold white-blue light outside; navy shadows. |
| **Mood and atmosphere** | Grief, wonder and vertigo at once. |
| **Composition and framing** | The photograph sharp in the left foreground, Lena in the centre, her reflection and the light in the window on the right. |
| **Must be visible** | The photograph of young Elena propped against the console; Lena's reflection in the window; the light outside. |
| **Continuity** | The photograph is the same one as p4_s09; same Lena. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: readable text on the photo, a second real person in the room |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Medium close-up from slightly behind and beside Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, seated at the console of the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish, at night. Propped against the console in the left foreground, in sharp focus, is a small faded 1980s colour photograph of a young woman of about 29 who looks like a younger Lena, in a heavy coat in front of the white dish, squinting into the wind. Lena is half-turned toward it, her face soft and grieving, almost smiling. In the large dark window her faint reflection overlaps the night outside, where a blazing white-blue point of light with a soft halo, far larger than any star hangs above the dish. Low warm lamplight on her and the photograph, cold white-blue light in the glass, deep navy shadows. Quiet, intimate, vertiginous. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: readable text on the photo, a second real person in the room.
```

---

## Image 7 of 12 · `p5_s08.png` · scene s08 · The loop

**Scene:** Exterior night: the dish under the swollen light, the snow glowing blue, the control room window lit, a tiny figure inside.

| | |
|---|---|
| **Approx. duration** | 45 s |
| **Story purpose** | The rules of the loop, stated once, simply; the scale of the light. |
| **Narration / dialogue** | *Narrator:* Outside, the light has grown again. The snow on the plateau glows faintly blue, as if the moon has come down to sit on the dish. On the shortwave, the gaps aren't eleven seconds anymore. They're a minute. Then two. *ORCA:* Whatever goes into the channel comes out before it was sent. Eleven hours at a time. Sent with enough power, with the light above the dish, it falls all the way back. To the night the channel opened. *Lena:* Forty-one years. *ORCA:* The channel stays open until the call is made. It has been waiting for you to make it. *Narrator:* A loop. A message that has always been travelling, because she was always going to send it. |
| **Lena: appearance and position** | Only a tiny silhouette in the lit control room window of the low observatory building. |
| **Environment / background** | The barren snow-covered high-desert plateau at night, snowy mountain ridges behind, the dish and the small observatory building. |
| **Camera angle and shot type** | Extreme wide exterior shot, low angle across the snow. |
| **Lighting and palette** | The light, huge and white-blue, overhead; the snow glowing faintly blue; one warm lit window; the red warning light on the dish rim. |
| **Mood and atmosphere** | Awe and dread; something enormous and patient. |
| **Composition and framing** | The dish on the right third, the observatory building small on the left, the light high in the upper left; lots of sky. |
| **Must be visible** | The dish with its red rim light; the huge light; the lit window with a tiny figure. |
| **Continuity** | Same dish, plateau and building as Parts 1–4 (p3_s14); the light much larger than before; no vegetation. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: trees, vegetation, city lights, aurora, extra people outside |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Extreme wide low-angle exterior night shot across a barren, snow-covered high-desert plateau with snowy mountain ridges behind. a giant white radio telescope dish on a heavy steel lattice mount with a service stairway, weathered and rust-streaked, with one small red warning light on its rim stands on the right third; on the left, the small low observatory building, one window warmly lit, with a tiny silhouette of a woman inside. High in the sky hangs a blazing white-blue point of light with a soft halo, far larger than any star, now enormous, casting a faint cold blue glow across the snow so the whole plateau seems to shine. Deep navy sky, a few stars, the red warning light on the dish rim. No trees or vegetation. Awe, dread, stillness. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: trees, vegetation, city lights, aurora, extra people outside.
```

---

## Image 8 of 12 · `p5_s09.png` · scene s09 · One more file

**Scene:** Wide shot of the dark control room after midnight: Lena small at the console, a single speaker grille, red lamps, the deck.

| | |
|---|---|
| **Approx. duration** | 30 s |
| **Story purpose** | Escalation: the last secret ORCA has kept. |
| **Narration / dialogue** | *Narrator:* It's past midnight when ORCA speaks again, quieter than Lena has ever heard it. *ORCA:* There is one more recording. Your mother asked me never to play it for you. *Lena:* Why? *ORCA:* She thought it would hurt you. I think you need to hear it. *Narrator:* Lena knows the night before ORCA says it. Nineteen years ago. The night of the mountain road. When the police came to the house at dawn, the old radio in the kitchen was still on, hissing, tuned to nothing at all. Lena switched it off. She has never known why her mother left it on. *Lena:* Play it. |
| **Lena: appearance and position** | Seated small at the console, shoulders hunched, facing a speaker grille, the photograph beside her. |
| **Environment / background** | The observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish; after midnight, almost dark. |
| **Camera angle and shot type** | Wide shot from the back corner of the room. |
| **Lighting and palette** | Nearly dark: red status lamps, the amber glow of the deck's meters, the cold white-blue glow of the light through the window. |
| **Mood and atmosphere** | Dread; the quiet before the worst thing. |
| **Composition and framing** | Lena small in the centre-right; lots of dark room around her; the window glowing at the top. |
| **Must be visible** | The speaker grille; the reel-to-reel deck on the console; red lamps. |
| **Continuity** | Same control room, deck and photo as images 4–7. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: readable screens, extra people |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Wide shot from the back corner of the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish, after midnight, almost completely dark. Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, sits small at the long console, shoulders hunched, facing a metal speaker grille, with a large 1970s reel-to-reel tape deck with two big metal reels, chunky piano-key buttons and two analogue VU meters glowing warm amber (no readable markings) beside her and a small photograph propped against the console. Only tiny red status lamps, the warm amber glow of the VU meters, and the cold white-blue glow of the light through the big window light the room. Deep navy darkness fills most of the frame. Heavy, quiet dread. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: readable screens, extra people.
```

---

## Image 9 of 12 · `p5_s10.png` · scene s10 · The mountain road

**Scene:** Night, nineteen years ago: a lone car's headlights climbing a snowy switchback road below the observatory; a faint light in the sky.

| | |
|---|---|
| **Approx. duration** | 45 s |
| **Story purpose** | The emotional core: the truth about Elena's death. |
| **Narration / dialogue** | *Narrator:* Three seventeen in the morning, nineteen years ago. The signature came back for one night only. Three. Two. One. And somewhere on the mountain road below the observatory, a car radio answered. *Elena (recording):* ORCA, it's Elena. I heard it on the radio at home. I'm coming up. I'm almost there. *Narrator:* Static. A long, rising tone. Then nothing. Her mother never reached the top of the road. For nineteen years, Lena wondered why she was driving up the mountain at three in the morning. Now she knows. She was coming here. She was coming to listen. Her mother's last words weren't for her daughter. They were for a machine. And the machine kept them for nineteen years. |
| **Lena: appearance and position** | No Lena. No visible people at all. |
| **Environment / background** | A narrow switchback road climbing a barren, snow-covered mountainside at night; far above, the faint shape of the observatory and the dish on the summit ridge. |
| **Camera angle and shot type** | High wide shot looking down the mountainside at the switchbacks. |
| **Lighting and palette** | The car's two warm headlight beams cutting through light snowfall; a faint white-blue point of light in the sky above the summit; navy night. |
| **Mood and atmosphere** | Loneliness and inevitability; a memory nobody saw. |
| **Composition and framing** | The road snaking from the lower left to the upper right; the car on the middle bend; the summit and the faint light at the top. |
| **Must be visible** | One older 1990s-style car (no logos, no number plate) with headlights on; the switchbacks; the observatory far above. |
| **Continuity** | The same plateau and dish seen from far below; slightly faded, cooler tones (nineteen years ago). |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: trees, vegetation, people, readable number plates, logos, road signs |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. High wide shot looking down a barren, snow-covered mountainside at night. A narrow switchback road climbs from the lower left to the upper right; on its middle bend, a single older 1990s-style car with no logos or number plate climbs alone, its two warm headlight beams cutting through light falling snow. Far above, on the summit ridge, the faint silhouette of a small observatory and a white radio telescope dish, and in the sky above it a faint white-blue point of light. No trees or vegetation, only rock and snow. Cool, slightly faded tones like a memory; deep navy night. Lonely and inevitable. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: trees, vegetation, people, readable number plates, logos, road signs.
```

---

## Image 10 of 12 · `p5_s11.png` · scene s11 · Warn her

**Scene:** Lena gripping the edge of the console, head bowed, the white-blue light falling across her from the window.

| | |
|---|---|
| **Approx. duration** | 40 s |
| **Story purpose** | The impossible choice is set up (resolved in Part 6). |
| **Narration / dialogue** | *Narrator:* Lena sits very still. And the thought arrives quietly, the way the worst ideas do. The channel runs backwards. Whatever she sends tonight will be heard in the past. She could warn her. One sentence. Don't drive up the mountain. Stay home. Stay with her. *Lena:* If I tell her not to come… *ORCA:* Then she never hears the call the way it was sent. And the loop doesn't close. *Lena:* And if it doesn't close? *ORCA:* Then the channel stays open. And the light stops waiting. |
| **Lena: appearance and position** | Standing, both hands gripping the edge of the console, head bowed, curls fallen forward, eyes closed or downcast; the photograph under one hand. |
| **Environment / background** | The observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish; at night. |
| **Camera angle and shot type** | Medium shot from the front-side, slightly high angle. |
| **Lighting and palette** | A hard cold white-blue beam from the window falling across her shoulders and the console; red lamps; deep navy shadows. |
| **Mood and atmosphere** | Temptation and grief; an impossible choice. |
| **Composition and framing** | Lena centred, the beam slicing diagonally across the frame from the upper right. |
| **Must be visible** | Her hands gripping the console; the photograph under one hand; the cold beam. |
| **Continuity** | Same control room; same Lena. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: crying openly, dramatic gestures |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Medium shot from the front-side, slightly high angle, in the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish, at night. Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, stands with both hands gripping the edge of the console, head bowed, a few curls fallen forward, eyes downcast; one hand rests on a small faded photograph. A hard, cold white-blue beam of light from the big window slices diagonally across her shoulders and the console; small red status lamps glow; everything else falls into deep navy shadow. Restrained, heavy, torn. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: crying openly, dramatic gestures.
```

---

## Image 11 of 12 · `p5_s12.png` · scene s12 · One sixteen

**Scene:** Exterior: the dish tilting straight up toward the light directly overhead; snow; the red rim lamp.

| | |
|---|---|
| **Approx. duration** | 40 s |
| **Story purpose** | The final window opens: everything aligns for 1:17. |
| **Narration / dialogue** | *Narrator:* One sixteen. Every radio on Earth is silent now. Outside, the dish begins to move on its own. The great white bowl tilts slowly, patiently, until it points straight up at the light. The red lamp on its rim blinks once. And on the console, the old microphone nobody has used in years switches itself on. Lena already knows what she is supposed to say. She heard it this afternoon, coming down through the dish, in her own voice. *Lena (the first call):* Lena. You were not the first one to hear me. *Narrator:* Not the first. Her mother was. And Lena was always going to be the one who called. |
| **Lena: appearance and position** | No Lena (or a tiny silhouette in the distant lit window). |
| **Environment / background** | The foot of the dish on the snowy plateau at night; the steel lattice mount and service stairway; snowy ridges. |
| **Camera angle and shot type** | Low-angle wide shot from the foot of the dish, looking up. |
| **Lighting and palette** | The light directly overhead, enormous, flooding the dish bowl with white-blue light; the red rim lamp; navy sky. |
| **Mood and atmosphere** | Inevitability; the machine answering on its own. |
| **Composition and framing** | The dish bowl tilted straight up filling the upper frame, the light above it at the top centre, the lattice mount below. |
| **Must be visible** | The dish pointing straight up; the light overhead; the red rim lamp. |
| **Continuity** | Same dish as all previous parts; the light at its largest so far. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: trees, vegetation, people, sparks |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Low-angle wide shot from the foot of a giant white radio telescope dish on a heavy steel lattice mount with a service stairway, weathered and rust-streaked, with one small red warning light on its rim, on the barren snow-covered plateau at night, looking up. The great white bowl is tilted to point straight up into the sky, where a blazing white-blue point of light with a soft halo, far larger than any star, now enormous, hangs directly overhead and floods the inside of the dish with cold white-blue light. The steel lattice mount and service stairway rise in the foreground, rimed with frost; the small red warning light glows on the rim. Snowy ridges at the edges, deep navy sky. No trees, no people. Vast, inevitable, silent. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: trees, vegetation, people, sparks.
```

---

## Image 12 of 12 · `p5_s13.png` · scene s13 · This time

**Scene:** Lena standing before the old console microphone, photograph in hand, the light flooding the room white-blue through the window.

| | |
|---|---|
| **Approx. duration** | 50 s |
| **Story purpose** | Cliffhanger: the countdown begins; she must send the call. |
| **Narration / dialogue** | *Narrator:* Then the speakers come alive. Three pulses. Two. One. Eleven seconds of silence. *Narrator:* And on every screen in the room, the countdown begins again, for the last time. Ten. Nine. Eight. Lena stands in front of the microphone with the photograph in her hand. Her mother's voice. Her own voice. The same night, forty-one years apart. *ORCA:* Lena. *Lena:* I know. *ORCA:* This time, you have to send it. |
| **Lena: appearance and position** | Standing before the old desk microphone, the photograph held at her side, face lit white-blue, eyes steady and wet, resolved and terrified. |
| **Environment / background** | The observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish; at 1:17 a.m., the window blazing with the light. |
| **Camera angle and shot type** | Medium close-up, slightly low angle, from beside the microphone. |
| **Lighting and palette** | Overwhelming cold white-blue light pouring through the window behind her; small red status lamps; a warm amber edge from the deck; deep navy shadows. |
| **Mood and atmosphere** | The point of no return. |
| **Composition and framing** | The vintage microphone sharp in the left foreground, Lena in the centre-right, the blazing window behind her. |
| **Must be visible** | The old desk microphone (no logos); the photograph in her hand; the blazing light in the window; red lamps. |
| **Continuity** | Same Lena, control room, photograph and deck; the closing image of Part 5 and the bridge to Part 6. |
| **Colour palette** | Deep navy shadows · cold blue/teal · white-blue signal light · warm amber practicals · small red lamps · natural skin tones |
| **Do NOT include** | text, subtitles, captions, logos, watermarks, UI, borders, cartoon/anime/illustration/3D look, extra people, distorted faces, extra fingers, vegetation; also: readable screens or numbers, a countdown shown as text, logos on the microphone |

**Prompt (copy and paste):**

```
Photorealistic cinematic film still from a high-budget psychological sci-fi mystery film, shot on an ARRI Alexa with 35mm anamorphic lenses, natural depth of field, subtle film grain, realistic skin texture, rich detail, atmospheric haze. 16:9 widescreen landscape, 1920x1080. Medium close-up from a slightly low angle beside an old vintage desk microphone (no logos) on the console of the observatory control room: a long worn analogue console with metal speaker grilles, toggle switches, dark old monitors and small red status lamps, and a large window looking out over a barren, snow-covered high-desert plateau with snowy mountain ridges and the dish, at night. Lena, a woman in her late thirties (about 38) with a realistic, natural face, olive-toned skin, dark brown eyes, thick dark eyebrows and tired lines under her eyes, dark curly shoulder-length hair tied in a loose, messy bun with a few curls falling around her face, wearing a heavy dark charcoal wool coat over a dark sweater, no jewellery, no make-up look, stands before the microphone in the centre-right, holding a small faded photograph at her side, her face lit by overwhelming cold white-blue light pouring through the big window behind her, where the light now fills the sky. Her eyes are steady and wet, resolved and terrified. Small red status lamps glow on the console; a warm amber edge from an old tape deck. The microphone is sharp in the left foreground. Deep navy shadows. The point of no return. Do not include any text, letters, numbers, subtitles, captions, logos, brand names, watermarks, signatures, user-interface overlays, borders or frames. No extra people. No cartoon, anime, illustration or 3D-render look. No glamour lighting or make-up. No oversaturated colours or excessive glow. No distorted hands, extra fingers or warped faces. Any handwriting must be faint and illegible. Lena's hair is never straight, short or worn down loose. No trees, forest or vegetation anywhere in the landscape. Also avoid: readable screens or numbers, a countdown shown as text, logos on the microphone.
```

---

## Checklist

| # | Filename | Scene | Shot |
|---|---|---|---|
| 1 | `p5_s02.png` | s02 Don't cut the power | Close-up from the side of the breaker panel, shallow focus, Lena's face behind her hand. |
| 2 | `p5_s03.png` | s03 Dead air | Medium-wide shot from the side of the console, toward the window. |
| 3 | `p5_s04.png` | s04 Eleven hours | Three-quarter top-down close-up of the page and her hand; her face out of focus above. |
| 4 | `p5_s05.png` | s05 Something under them | Medium shot, slightly low, across the console. |
| 5 | `p5_s06.png` | s06 The first call | Extreme close-up, eye level, of her face. |
| 6 | `p5_s07.png` | s07 Named | Medium close-up from slightly behind and beside Lena, toward the window. |
| 7 | `p5_s08.png` | s08 The loop | Extreme wide exterior shot, low angle across the snow. |
| 8 | `p5_s09.png` | s09 One more file | Wide shot from the back corner of the room. |
| 9 | `p5_s10.png` | s10 The mountain road | High wide shot looking down the mountainside at the switchbacks. |
| 10 | `p5_s11.png` | s11 Warn her | Medium shot from the front-side, slightly high angle. |
| 11 | `p5_s12.png` | s12 One sixteen | Low-angle wide shot from the foot of the dish, looking up. |
| 12 | `p5_s13.png` | s13 This time | Medium close-up, slightly low angle, from beside the microphone. |
