# THE EIGHTH NAME — Gemini image-generation package (v2)

Claude prepared these prompts only. **No images have been generated.** Generate them in Gemini and upload the results; the final edit waits for your approval of every image.

## How to use

1. Generate the **10 reference images first**, in the order listed. Keep the best of several tries and name each file exactly as its ID (for example `REF_KABIR.png`).
2. For every scene prompt, start a Gemini chat, **attach the reference images listed under 'References'**, then paste the prompt. If Gemini drifts, say: *'Same image, but match the attached reference exactly for his face, hair and clothes.'*
3. Choose **16:9** and the highest resolution option available (2K/4K). Anything under 1920×1080 will look soft after camera moves.
4. Never ask Gemini for readable writing. Names, notes, dates, logs and titles are all added in the edit so they stay accurate and sharp.
5. Name scene files by shot ID (`P07.png`). Shots marked **PLATE** need no new image: they reuse a reference with an edit overlay.
6. Every prompt ends with the same STYLE and AVOID blocks so the whole film shares one look. The complete copy-paste text is in `02b_gemini_prompts_plain.txt`.

**Totals:** 10 references + 83 scene prompts (P10 is 3 images, so 85 scene images) · 13 plate shots reuse references · 96 shots in a 10:01 story = one new picture every 6.3 s on average.

## Shared blocks

**STYLE:** Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).

**AVOID:** No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.

## Part A — Character and prop references (generate first)

### REF_KABIR — Character reference sheet — Detective Kabir Sen

- **Fixed look (KABIR):** Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: A clean character reference sheet on a plain mid-grey studio backdrop, soft even key light: three views of the same man side by side — a front head-and-shoulders portrait, a three-quarter medium shot, and a full-length standing view. Identical face, hair, beard and clothes in every view.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_LEENA_NOW — Character reference sheet — Leena Varma (present day)

- **Fixed look (LEENA_NOW):** Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: A clean character reference sheet on a plain mid-grey studio backdrop, soft even key light: front head-and-shoulders portrait, left profile, three-quarter medium shot and full-length view of the same woman. Identical face, mole, hair and clothes in every view.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_LEENA_2014 — Character reference sheet — Leena Varma (eleven years earlier)

- **Fixed look (LEENA_2014):** Leena Varma eleven years earlier: the SAME woman as REF_LEENA_NOW at 27 — same face shape, eyes, cheekbones and the small dark mole just above the LEFT corner of her lip (viewer's right in a front view) — with long black hair in a low braid, no grey. Wardrobe: crisp white office shirt, dark trousers, plain blue lanyard with a blank ID card, thin black-thread bracelet on the right wrist.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: Attach REF_LEENA_NOW. A clean character reference sheet on a plain mid-grey studio backdrop: front head-and-shoulders portrait, three-quarter medium shot and full-length view. She must be clearly the same person as the attached reference, eleven years younger.
CHARACTER (LEENA_2014): Leena Varma eleven years earlier: the SAME woman as REF_LEENA_NOW at 27 — same face shape, eyes, cheekbones and the small dark mole just above the LEFT corner of her lip (viewer's right in a front view) — with long black hair in a low braid, no grey. Wardrobe: crisp white office shirt, dark trousers, plain blue lanyard with a blank ID card, thin black-thread bracelet on the right wrist.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_MALIK_NOW — Character reference sheet — Dev Malik (present day)

- **Fixed look (MALIK_NOW):** Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: A clean character reference sheet on a plain mid-grey studio backdrop, soft even key light: front head-and-shoulders portrait, three-quarter medium shot and full-length view of the same man. Identical face, moustache, glasses, ring and clothes in every view.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_MALIK_2014 — Character reference sheet — Dev Malik (eleven years earlier)

- **Fixed look (MALIK_2014):** Dev Malik eleven years earlier: the SAME man as REF_MALIK_NOW at 52 — same face, moustache shape and gold ring — hair and moustache near-black rather than silver, same gold-rimmed glasses. Wardrobe: plain khaki police-style shirt with NO badges, insignia or name tag, or (off duty) a dark-brown leather jacket.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: Attach REF_MALIK_NOW. Exactly the same face as the attached man — same round face shape, broad nose, heavy-lidded eyes and moustache shape — only younger, with darker hair and moustache. Front head-and-shoulders portrait and three-quarter medium shot in the plain khaki shirt, plus a medium shot in the brown leather jacket. Clearly the same man, eleven years younger.
CHARACTER (MALIK_2014): Dev Malik eleven years earlier: the SAME man as REF_MALIK_NOW at 52 — same face, moustache shape and gold ring — hair and moustache near-black rather than silver, same gold-rimmed glasses. Wardrobe: plain khaki police-style shirt with NO badges, insignia or name tag, or (off duty) a dark-brown leather jacket.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_JOSEPH — Character reference sheet — Joseph D'Costa

- **Fixed look (JOSEPH):** Joseph D'Costa: an original fictional Anglo-Indian man, 70, thin and slightly stooped, fair-olive skin with age spots, receding white hair, clean-shaven, round wire-framed glasses, large knuckled hands. Wardrobe (always): faded blue checked shirt, grey wool cardigan, a thin gold chain with a small cross. Guarded, kind, haunted.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: A clean character reference sheet on a plain mid-grey studio backdrop, soft even key light: front head-and-shoulders portrait, three-quarter medium shot and full-length view of the same man.
CHARACTER (JOSEPH): Joseph D'Costa: an original fictional Anglo-Indian man, 70, thin and slightly stooped, fair-olive skin with age spots, receding white hair, clean-shaven, round wire-framed glasses, large knuckled hands. Wardrobe (always): faded blue checked shirt, grey wool cardigan, a thin gold chain with a small cross. Guarded, kind, haunted.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_SETHI — Character reference sheet — Vikram Sethi (eleven years earlier)

- **Fixed look (SETHI):** Vikram Sethi (seen only in an eleven-year-old photograph): an original fictional Indian man, 50, tall, slicked-back black hair, clean-shaven square jaw, confident smile. Wardrobe: tailored navy suit with no tie, open white collar, gold wristwatch.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: A clean character reference sheet on a plain mid-grey studio backdrop: front head-and-shoulders portrait and three-quarter medium shot of the same man.
CHARACTER (SETHI): Vikram Sethi (seen only in an eleven-year-old photograph): an original fictional Indian man, 50, tall, slicked-back black hair, clean-shaven square jaw, confident smile. Wardrobe: tailored navy suit with no tie, open white collar, gold wristwatch.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_REGISTER — Prop reference — the leather hotel register (closed and open)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: Product-style photograph on a dark walnut desk under a single warm desk lamp, two views side by side: (1) a thick old hotel guest register, closed: oxblood-brown leather cover, scuffed corners, gilt border lines with no lettering, a faded ribbon bookmark; (2) the same register lying open flat, showing two aged cream pages with faint printed column rules and horizontal ruled lines — every line EMPTY, no handwriting, no printed words. Top-down camera for view 2.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_STATION_PHOTO — Prop reference — the railway-station photograph (2014)

- **Fixed look (LEENA_2014):** Leena Varma eleven years earlier: the SAME woman as REF_LEENA_NOW at 27 — same face shape, eyes, cheekbones and the small dark mole just above the LEFT corner of her lip (viewer's right in a front view) — with long black hair in a low braid, no grey. Wardrobe: crisp white office shirt, dark trousers, plain blue lanyard with a blank ID card, thin black-thread bracelet on the right wrist.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: Attach REF_LEENA_2014. A slightly faded colour photograph from about 2014, as the whole frame (not a photo of a photo): seven Indian women of different ages (about 24 to 55), builds, skin tones and clothing — saree, salwar kameez, jeans and kurta, a cardigan, a formal blouse — standing in a loose line outside the arched red-brick facade of a Victorian-era Indian railway station on an overcast afternoon, nobody smiling. None of the six wears a white shirt. Six stand close together; the seventh woman (Leena, from the reference) stands a step apart on the right, half-turned, a dark navy dupatta drawn over her head and across the lower half of her face, only her eyes and brow clearly visible, looking at the camera; holding a thick oxblood leather register against her chest. Natural 2010s consumer-camera look: slightly soft focus, muted faded colours, mild grain, no studio polish, no station signs or text.
CHARACTER (LEENA_2014): Leena Varma eleven years earlier: the SAME woman as REF_LEENA_NOW at 27 — same face shape, eyes, cheekbones and the small dark mole just above the LEFT corner of her lip (viewer's right in a front view) — with long black hair in a low braid, no grey. Wardrobe: crisp white office shirt, dark trousers, plain blue lanyard with a blank ID card, thin black-thread bracelet on the right wrist.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### REF_APARTMENT — Location reference — Leena's safe-house apartment

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SUBJECT: A bare one-room apartment on the edge of Bengaluru at night: grey-washed walls with paler rectangles where frames once hung, a plain wooden table, one wooden chair, a black metal desk lamp with a warm bulb, a single tall window with thin curtains looking out on sparse sodium streetlights and an unfinished concrete building. Wide shot, empty room, no people.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

## Part B — Scene images

Columns: video time · on-screen duration · narration covered. Camera moves (push-ins, drifts) and crossfades are done in the edit.

### Chapter I — THE PACKAGE

#### P01 · 0:20.0 · 7.2 s

- **Narration:** At 2:17 in the morning, a detective received a package containing a hotel register.
- **Replaces (v1):** drawn parcel + red clock graphic
- **Shot type:** Extreme close-up · **Camera:** Locked-off, low angle across the desk surface; slow push-in in edit
- **Lighting / palette:** Single cold streetlight through blinds striping the parcel; red clock glow; deep shadow.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Overlay a small '2:17 AM' timestamp lower-left in the CS VAULT caption style.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Extreme close-up.
CAMERA: Locked-off, low angle across the desk surface; slow push-in in edit.
SUBJECT: A brown-paper parcel tied with coarse jute twine on a dark wooden desk in a small apartment at night. Behind it, out of focus, a bedside digital clock glowing red (digits unreadable).
LIGHTING & ATMOSPHERE: Single cold streetlight through blinds striping the parcel; red clock glow; deep shadow.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P02 · 0:27.2 · 5.9 s

- **Narration:** There was no return address. No letter. No explanation.
- **Replaces (v1):** drawn parcel + red clock graphic
- **Shot type:** Medium shot · **Camera:** Side-on at chest height; Kabir in the left third, doorway behind
- **Lighting / palette:** Stairwell tungsten spill behind him, cold blue room light on his face, rain on the window.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium shot.
CAMERA: Side-on at chest height; Kabir in the left third, doorway behind.
SUBJECT: Kabir stands in his dim apartment doorway in his field jacket, rain-damp, holding the parcel and turning it over, looking for a sender's address that is not there.
LIGHTING & ATMOSPHERE: Stairwell tungsten spill behind him, cold blue room light on his face, rain on the window.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P03 · 0:33.0 · 6.1 s

- **Narration:** Just an old leather-bound register from a hotel closed for nearly twenty years.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Close-up, top-down · **Camera:** Overhead, his hands entering frame
- **Lighting / palette:** Warm desk-lamp pool, everything outside it black; dust in the beam.
- **References to attach:** REF_KABIR, REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Register reveal: cinematic impact lands here.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_REGISTER. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up, top-down.
CAMERA: Overhead, his hands entering frame.
SUBJECT: Kabir's hands peel back the brown paper to reveal the closed oxblood leather hotel register.
LIGHTING & ATMOSPHERE: Warm desk-lamp pool, everything outside it black; dust in the beam.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P04 · 0:39.2 · 9.0 s  · PLATE

- **Narration:** On one page, seven names in neat handwriting. Seven different women. Seven different dates. Three different cities.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Insert, top-down · **Camera:** Reuse REF_REGISTER open view; slow drift down the page
- **Lighting / palette:** As REF_REGISTER.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Seven handwritten entries (date · name · room · city) written on in the edit, perspective-matched.
- **No new image:** reuse `REF_REGISTER (open view)`.

#### P05 · 0:48.2 · 6.9 s

- **Narration:** Every name had been written with the same pen pressure, the same slant, the same unusual crossed T.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Macro · **Camera:** Extreme macro, raking light, very shallow focus
- **Lighting / palette:** Low raking tungsten light from the left so every groove casts a shadow.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Edit graphic: the three identical crossed T's lifted from the page, side by side.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Macro.
CAMERA: Extreme macro, raking light, very shallow focus.
SUBJECT: Macro of dark-blue fountain-pen ink strokes pressed deep into aged cream paper, showing the groove and pressure of the nib; the writing itself is unreadable, abstract curves.
LIGHTING & ATMOSPHERE: Low raking tungsten light from the left so every groove casts a shadow.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P06 · 0:55.1 · 8.2 s  · PLATE

- **Narration:** And beside the seventh name, someone had written a sentence: "If you find the eighth, do not let her leave."
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Close-up · **Camera:** Low angle along the open page toward the right margin
- **Lighting / palette:** As REF_REGISTER, lamp lower.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** The margin note is written on in red-brown ink in the edit: 'If you find the eighth, do not let her leave.'
- **No new image:** reuse `REF_REGISTER (open view, low angle crop)`.

#### P07 · 1:03.3 · 9.9 s

- **Narration:** Detective Kabir Sen had spent fourteen years on murders and disappearances. He had never investigated a woman with seven identities.
- **Replaces (v1):** typed dossier card
- **Shot type:** Medium close-up · **Camera:** Eye level across the desk, lamp in the foreground out of focus
- **Lighting / palette:** Warm lamp from below-left, cold window light rim from behind.
- **References to attach:** REF_KABIR, REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_REGISTER. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium close-up.
CAMERA: Eye level across the desk, lamp in the foreground out of focus.
SUBJECT: Kabir sits at his desk at night, the open register before him, reading glasses pushed up into his hair, very still, studying the page.
LIGHTING & ATMOSPHERE: Warm lamp from below-left, cold window light rim from behind.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P08 · 1:13.2 · 7.4 s

- **Narration:** And according to every official record… She had never existed at all.
- **Replaces (v1):** typed dossier card
- **Shot type:** Close-up · **Camera:** Three-quarter on his face, monitor in the foreground out of focus
- **Lighting / palette:** Blue monitor light only; the room behind falls to black.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Edit graphic: 'NO RECORD' search result card, clean and minimal.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Three-quarter on his face, monitor in the foreground out of focus.
SUBJECT: Kabir in a dark police records room, his face lit by a computer monitor (screen not visible), expression hardening.
LIGHTING & ATMOSPHERE: Blue monitor light only; the room behind falls to black.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### Chapter II — SEVEN NAMES

#### P09 · 1:20.6 · 2.2 s

- **Narration:** Kabir began with the register.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Wide establishing · **Camera:** High corner angle, slow push in edit
- **Lighting / palette:** Mostly dark; one warm desk lamp; city glow through barred windows.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Wide establishing.
CAMERA: High corner angle, slow push in edit.
SUBJECT: A Bengaluru police crime-branch office at night: rows of steel desks, ceiling fans, stacked case files tied with string; Kabir alone at the far desk under one lamp.
LIGHTING & ATMOSPHERE: Mostly dark; one warm desk lamp; city glow through barred windows.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P10 · 1:22.8 · 7.8 s

- **Narration:** Three entries came from a Bengaluru hotel, two from a Kolkata guesthouse, two from a small hotel in Prague.
- **Replaces (v1):** abstract three-city map
- **Shot type:** Establishing (3 images, ~2.5 s each) · **Camera:** Eye-level street views, slight dusk
- **Lighting / palette:** Blue-hour skies, warm practical lights, wet reflections.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Small city lower-thirds in the edit: BENGALURU · KOLKATA · PRAGUE.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Establishing (3 images, ~2.5 s each).
CAMERA: Eye-level street views, slight dusk.
SUBJECT: Three separate images: (a) the facade of an ageing three-storey hotel on a Bengaluru street, tree-lined, at dusk with traffic light trails; (b) a narrow North Kolkata lane with a faded colonial guesthouse with green wooden shutters and wrought-iron balconies, wet street, a yellow taxi; (c) a small hotel entrance on a cobbled Prague street with old stone facades and a gas-style lamp, evening drizzle.
LIGHTING & ATMOSPHERE: Blue-hour skies, warm practical lights, wet reflections.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P11 · 1:30.6 · 10.1 s  · PLATE

- **Narration:** Anika Roy. Maya Fernandes. Sara Thomas. Nisha Kapoor. Elena Varga. Rhea Dutta. And finally, Isabel Novak.
- **Replaces (v1):** names on black
- **Shot type:** Insert, top-down, then low angle · **Camera:** Two crops of the register plate
- **Lighting / palette:** As REF_REGISTER.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Each name highlights as it is spoken (soft lamp-glow underline).
- **No new image:** reuse `REF_REGISTER + entries`.

#### P12 · 1:40.6 · 6.3 s

- **Narration:** Different nationalities. Different professions. Different passport numbers.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Close-up, top-down · **Camera:** Overhead, shallow focus across the spread
- **Lighting / palette:** Warm lamp from the top-left, heavy vignette.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** No readable text on any document.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Close-up, top-down.
CAMERA: Overhead, shallow focus across the spread.
SUBJECT: Seven passport-style identity photographs of seven different women (various ages and ethnicities) spread in a loose fan on a dark desk beside a closed passport cover; focus falls on two photos, the rest soft.
LIGHTING & ATMOSPHERE: Warm lamp from the top-left, heavy vignette.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P13 · 1:47.0 · 3.9 s  · PLATE

- **Narration:** Yet all seven entries carried the same signature.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Macro · **Camera:** (Plate) right-hand page, signature column
- **Lighting / palette:** As REF_REGISTER.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Seven identical signatures written on; a thin red outline gathers them.
- **No new image:** reuse `REF_REGISTER`.

#### P14 · 1:50.9 · 5.9 s

- **Narration:** Some names belonged to real people. Others had no traceable identity.
- **Replaces (v1):** typed dossier card
- **Shot type:** Medium shot · **Camera:** Over-the-shoulder from behind Kabir, screens soft
- **Lighting / palette:** Cold monitor glow, green-grey fluorescent spill far behind.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium shot.
CAMERA: Over-the-shoulder from behind Kabir, screens soft.
SUBJECT: Kabir at a records terminal with three monitors in a dim police data room, scrolling, one hand on his beard.
LIGHTING & ATMOSPHERE: Cold monitor glow, green-grey fluorescent spill far behind.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P15 · 1:56.8 · 4.3 s

- **Narration:** But the strangest discovery came when he compared the dates.
- **Replaces (v1):** timeline graphic
- **Shot type:** Close-up, top-down · **Camera:** Overhead, slow rotate in edit
- **Lighting / palette:** Hard warm lamp, deep shadow.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Edit graphic: minimal timeline — seven check-ins, three disappearances, '≤ 48 h' brackets.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up, top-down.
CAMERA: Overhead, slow rotate in edit.
SUBJECT: Kabir's hands laying out hotel receipts, check-in cards and thin missing-persons folders in two neat rows on a desk, pairing them by date; all paper blank or unreadable.
LIGHTING & ATMOSPHERE: Hard warm lamp, deep shadow.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P15b · 2:01.1 · 9.1 s  · PLATE

- **Narration:** Every time one of these women checked into a hotel, someone connected to a financial fraud investigation vanished within forty-eight hours.
- **Replaces (v1):** timeline graphic
- **Shot type:** Graphic over plate · **Camera:** (Plate) P15 dimmed
- **Lighting / palette:** As P15.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** The timeline graphic draws on: seven check-ins, three '≤ 48 h' brackets.
- **No new image:** reuse `P15`.

#### P16 · 2:10.3 · 5.1 s

- **Narration:** Not murdered. Not officially reported missing. Simply gone.
- **Replaces (v1):** timeline graphic
- **Shot type:** Medium wide · **Camera:** Static, symmetrical
- **Lighting / palette:** Single overhead fluorescent flickering, rest dark.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Medium wide.
CAMERA: Static, symmetrical.
SUBJECT: An empty office chair at a bank manager's desk at night, a jacket still on the chair back, a cold cup of tea, the computer screen dark.
LIGHTING & ATMOSPHERE: Single overhead fluorescent flickering, rest dark.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P17 · 2:15.4 · 1.8 s

- **Narration:** A banker in Bengaluru.
- **Replaces (v1):** drawn evidence board
- **Shot type:** Wide · **Camera:** Through glass, static
- **Lighting / palette:** Cool city glow, one desk lamp left on.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide.
CAMERA: Through glass, static.
SUBJECT: An empty glass-walled private-banking cabin high in a Bengaluru office tower at night, city lights beyond.
LIGHTING & ATMOSPHERE: Cool city glow, one desk lamp left on.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P18 · 2:17.2 · 2.0 s

- **Narration:** An accountant in Kolkata.
- **Replaces (v1):** drawn evidence board
- **Shot type:** Medium · **Camera:** Eye level, shallow focus on the spectacles
- **Lighting / palette:** Late-afternoon light through dusty shutters.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Medium.
CAMERA: Eye level, shallow focus on the spectacles.
SUBJECT: An old Kolkata accounts office: a wooden desk with a pair of spectacles left folded on a closed ledger, a ceiling fan still turning, peeling green walls.
LIGHTING & ATMOSPHERE: Late-afternoon light through dusty shutters.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P19 · 2:19.3 · 2.6 s

- **Narration:** A financial consultant in Prague.
- **Replaces (v1):** drawn evidence board
- **Shot type:** Wide · **Camera:** Toward the window
- **Lighting / palette:** Blue-grey night, one desk lamp.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide.
CAMERA: Toward the window.
SUBJECT: An empty modern consultancy office in Prague at night, rain on a tall window, Prague rooftops and spires blurred beyond.
LIGHTING & ATMOSPHERE: Blue-grey night, one desk lamp.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P20 · 2:21.9 · 5.6 s

- **Narration:** Three people connected to a company that had collapsed after billions disappeared.
- **Replaces (v1):** drawn evidence board
- **Shot type:** Wide · **Camera:** Low angle through locked glass doors
- **Lighting / palette:** Dim emergency lighting, cold.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide.
CAMERA: Low angle through locked glass doors.
SUBJECT: The shuttered lobby of a collapsed corporation: chained glass doors, dust sheets over reception furniture, a dead potted plant, a blank wall where a logo has been removed.
LIGHTING & ATMOSPHERE: Dim emergency lighting, cold.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P21 · 2:27.5 · 11.7 s

- **Narration:** Kabir realised this was not a missing-person case. Someone had been moving people. And the seven names were the only trail left behind.
- **Replaces (v1):** text-only quote card
- **Shot type:** Close-up · **Camera:** Profile, window reflection doubling his face
- **Lighting / palette:** Cold window light, warm desk lamp edge on the far cheek.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Profile, window reflection doubling his face.
SUBJECT: Kabir standing at the office window at night, the city's lights reflected over his face, realisation settling in.
LIGHTING & ATMOSPHERE: Cold window light, warm desk lamp edge on the far cheek.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### Chapter III — THE HOTEL ROOM

#### P22 · 2:39.1 · 2.3 s

- **Narration:** Kabir travelled to Kolkata.
- **Replaces (v1):** city-name title over drawn skyline
- **Shot type:** Wide establishing · **Camera:** Street level, long lens compression
- **Lighting / palette:** Sodium streetlights, wet reflections, light mist.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Lower-third: KOLKATA.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide establishing.
CAMERA: Street level, long lens compression.
SUBJECT: A rainy North Kolkata street at night: yellow Ambassador taxis, tram lines shining, hand-pulled rickshaw, old balconied buildings, steam from a tea stall.
LIGHTING & ATMOSPHERE: Sodium streetlights, wet reflections, light mist.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P23 · 2:41.4 · 7.8 s

- **Narration:** The guesthouse was now a storage building. Its owner, Joseph D'Costa, refused to speak at first.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Medium wide · **Camera:** From the doorway into a dim hall
- **Lighting / palette:** One bare tungsten bulb, grey daylight through high shutters.
- **References to attach:** REF_JOSEPH
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_JOSEPH. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium wide.
CAMERA: From the doorway into a dim hall.
SUBJECT: The interior of the old guesthouse, now a storage godown: a colonial hall with a chequered tile floor, cardboard boxes and covered furniture stacked to the cornices, a wooden reception counter half buried. Joseph stands among the boxes, arms folded, unwelcoming.
LIGHTING & ATMOSPHERE: One bare tungsten bulb, grey daylight through high shutters.
CHARACTER (JOSEPH): Joseph D'Costa: an original fictional Anglo-Indian man, 70, thin and slightly stooped, fair-olive skin with age spots, receding white hair, clean-shaven, round wire-framed glasses, large knuckled hands. Wardrobe (always): faded blue checked shirt, grey wool cardigan, a thin gold chain with a small cross. Guarded, kind, haunted.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P24 · 2:49.2 · 6.9 s

- **Narration:** But when Kabir showed him the register, Joseph went silent. He recognised the handwriting.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Over-the-shoulder · **Camera:** Over Kabir's shoulder (back of head only) onto Joseph
- **Lighting / palette:** Tungsten bulb above, soft falloff.
- **References to attach:** REF_JOSEPH, REF_KABIR, REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_JOSEPH, REF_KABIR, REF_REGISTER. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Over-the-shoulder.
CAMERA: Over Kabir's shoulder (back of head only) onto Joseph.
SUBJECT: Joseph holds the open register in both hands, staring at the page, all resistance gone from his face.
LIGHTING & ATMOSPHERE: Tungsten bulb above, soft falloff.
CHARACTER (JOSEPH): Joseph D'Costa: an original fictional Anglo-Indian man, 70, thin and slightly stooped, fair-olive skin with age spots, receding white hair, clean-shaven, round wire-framed glasses, large knuckled hands. Wardrobe (always): faded blue checked shirt, grey wool cardigan, a thin gold chain with a small cross. Guarded, kind, haunted.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P25 · 2:56.1 · 9.0 s

- **Narration:** "She always came alone," he said. "Never used the same name twice. Never stayed more than one night."
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up · **Camera:** Eye level, 85 mm feel
- **Lighting / palette:** Warm bulb from above-right, cool shutter light from the left.
- **References to attach:** REF_JOSEPH
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_JOSEPH. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Eye level, 85 mm feel.
SUBJECT: Joseph speaking quietly, looking past camera into memory.
LIGHTING & ATMOSPHERE: Warm bulb from above-right, cool shutter light from the left.
CHARACTER (JOSEPH): Joseph D'Costa: an original fictional Anglo-Indian man, 70, thin and slightly stooped, fair-olive skin with age spots, receding white hair, clean-shaven, round wire-framed glasses, large knuckled hands. Wardrobe (always): faded blue checked shirt, grey wool cardigan, a thin gold chain with a small cross. Guarded, kind, haunted.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P26 · 3:05.1 · 3.8 s

- **Narration:** "Did you ever see her face?" Kabir asked.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up · **Camera:** Reverse angle
- **Lighting / palette:** Same light setup, reversed.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Reverse angle.
SUBJECT: Kabir listening, asking a careful question.
LIGHTING & ATMOSPHERE: Same light setup, reversed.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P27 · 3:08.9 · 7.3 s

- **Narration:** Joseph hesitated. "Yes. But I don't think I saw the same face every time."
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Extreme close-up · **Camera:** Tight on eyes and glasses
- **Lighting / palette:** Bulb reflection in the lenses.
- **References to attach:** REF_JOSEPH
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_JOSEPH. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Extreme close-up.
CAMERA: Tight on eyes and glasses.
SUBJECT: Joseph hesitates, eyes lowering behind his round glasses, unsettled.
LIGHTING & ATMOSPHERE: Bulb reflection in the lenses.
CHARACTER (JOSEPH): Joseph D'Costa: an original fictional Anglo-Indian man, 70, thin and slightly stooped, fair-olive skin with age spots, receding white hair, clean-shaven, round wire-framed glasses, large knuckled hands. Wardrobe (always): faded blue checked shirt, grey wool cardigan, a thin gold chain with a small cross. Guarded, kind, haunted.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P28 · 3:16.2 · 8.1 s

- **Narration:** She always asked for a room facing the street. She never ordered food, never made calls from the lobby.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Medium (flashback) · **Camera:** From inside a guesthouse room toward the window
- **Lighting / palette:** Desaturated, softer grade; streetlight through rain.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Flashback treatment: slight bloom, cooler.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Medium (flashback).
CAMERA: From inside a guesthouse room toward the window.
SUBJECT: Flashback: a woman seen from behind (face never visible) standing at a street-facing window of an old guesthouse room, one hand on the curtain, watching the rainy lane below.
LIGHTING & ATMOSPHERE: Desaturated, softer grade; streetlight through rain.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P29 · 3:24.4 · 6.5 s

- **Narration:** Before leaving, she always asked the same question: "Has anyone come looking for me?"
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up (flashback) · **Camera:** At counter height
- **Lighting / palette:** Warm reception lamp, darkness beyond.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Her question appears only as narration/subtitle.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Close-up (flashback).
CAMERA: At counter height.
SUBJECT: Flashback: a woman's hand (no face) on the worn wooden reception counter beside a brass bell and an old wall rack of room keys; her shoulder and dark shawl at the frame edge.
LIGHTING & ATMOSPHERE: Warm reception lamp, darkness beyond.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P30 · 3:30.9 · 4.6 s

- **Narration:** On her final visit, she left an envelope behind the mirror.
- **Replaces (v1):** drawn envelope
- **Shot type:** Extreme close-up (flashback) · **Camera:** Side angle at the mirror edge
- **Lighting / palette:** Single lamp, soft.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Extreme close-up (flashback).
CAMERA: Side angle at the mirror edge.
SUBJECT: A woman's fingers sliding a yellowed envelope behind the frame of an old wall mirror; the mirror reflects only the dim room.
LIGHTING & ATMOSPHERE: Single lamp, soft.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P31 · 3:35.5 · 3.6 s

- **Narration:** Joseph had kept it ever since.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up · **Camera:** Hands only
- **Lighting / palette:** Tungsten bulb, dust in the air.
- **References to attach:** REF_JOSEPH, REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_JOSEPH, REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Hands only.
SUBJECT: Joseph's knuckled hands passing the same yellowed envelope to Kabir's hands.
LIGHTING & ATMOSPHERE: Tungsten bulb, dust in the air.
CHARACTER (JOSEPH): Joseph D'Costa: an original fictional Anglo-Indian man, 70, thin and slightly stooped, fair-olive skin with age spots, receding white hair, clean-shaven, round wire-framed glasses, large knuckled hands. Wardrobe (always): faded blue checked shirt, grey wool cardigan, a thin gold chain with a small cross. Guarded, kind, haunted.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P32 · 3:39.1 · 6.5 s  · PLATE

- **Narration:** Inside was a photograph. It showed seven women standing outside a railway station.
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Insert · **Camera:** Top-down, the photograph on the counter
- **Lighting / palette:** Tungsten bulb.
- **References to attach:** REF_STATION_PHOTO
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Composite REF_STATION_PHOTO onto the counter plate (or reuse the photo full-frame with a slow push).
- **No new image:** reuse `REF_STATION_PHOTO`.

#### P33 · 3:45.6 · 9.3 s

- **Narration:** On the back, someone had written: "Seven names. Seven lives. Nobody gets to choose who remembers them."
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Insert · **Camera:** Top-down
- **Lighting / palette:** Tungsten bulb.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Handwriting added in the edit: 'Seven names. Seven lives. Nobody gets to choose who remembers them.'

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Insert.
CAMERA: Top-down.
SUBJECT: The back of an old photographic print, aged cream paper with faint brown foxing, completely blank.
LIGHTING & ATMOSPHERE: Tungsten bulb.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P34 · 3:54.9 · 10.6 s  · PLATE

- **Narration:** One woman stood slightly apart from the others. Her face was partially hidden. But she was holding the same leather register.
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Close-up crop · **Camera:** (Plate) push into the seventh woman
- **Lighting / palette:** As the photo.
- **References to attach:** REF_STATION_PHOTO
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **No new image:** reuse `REF_STATION_PHOTO (crop)`.

### Chapter IV — THE CONNECTION

#### P35 · 4:05.4 · 4.5 s

- **Narration:** Back in Bengaluru, a forensic analyst examined the photograph.
- **Replaces (v1):** city-name title over drawn skyline
- **Shot type:** Medium · **Camera:** Across the bench
- **Lighting / palette:** Clinical cool-white bench light, dark lab beyond.
- **References to attach:** REF_KABIR, REF_STATION_PHOTO
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Lower-third: BENGALURU · FORENSIC DOCUMENT LAB (no chapter-title collision — see edit list).

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_STATION_PHOTO. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium.
CAMERA: Across the bench.
SUBJECT: A forensic document laboratory in Bengaluru: a woman analyst in a lab coat studies the railway photograph under an illuminated magnifier while Kabir stands behind her, arms folded.
LIGHTING & ATMOSPHERE: Clinical cool-white bench light, dark lab beyond.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P36 · 4:10.0 · 5.1 s

- **Narration:** The seven women were not the same person. They were seven different people.
- **Replaces (v1):** typed dossier card
- **Shot type:** Macro · **Camera:** Through a loupe
- **Lighting / palette:** Ring light of the loupe.
- **References to attach:** REF_STATION_PHOTO
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_STATION_PHOTO. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Macro.
CAMERA: Through a loupe.
SUBJECT: Macro through a jeweller's loupe over the photograph, two of the women's faces sharp, clearly different people.
LIGHTING & ATMOSPHERE: Ring light of the loupe.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P37 · 4:15.0 · 7.7 s

- **Narration:** But one person had written every entry. Someone had made seven women look like one. Why?
- **Replaces (v1):** text-only quote card
- **Shot type:** Close-up · **Camera:** Over the analyst's shoulder at a comparison monitor
- **Lighting / palette:** Monitor glow, cool.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_REGISTER. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Over the analyst's shoulder at a comparison monitor.
SUBJECT: A video comparison microscope over the open register; on the monitor, magnified ink strokes side by side (abstract, unreadable).
LIGHTING & ATMOSPHERE: Monitor glow, cool.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P38 · 4:22.7 · 8.0 s

- **Narration:** The three missing staff had all worked for Meridian Global, a company accused of moving money through shell companies abroad.
- **Replaces (v1):** typed dossier card
- **Shot type:** Wide establishing · **Camera:** Low angle, slow tilt in edit
- **Lighting / palette:** Blue-hour sky, cold tower lights, amber street below.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide establishing.
CAMERA: Low angle, slow tilt in edit.
SUBJECT: A sleek glass corporate tower in Bengaluru's business district at night, half its floors dark, no logo or name on the building.
LIGHTING & ATMOSPHERE: Blue-hour sky, cold tower lights, amber street below.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P39 · 4:30.7 · 6.2 s

- **Narration:** Its director, Vikram Sethi, had disappeared before the investigation reached court.
- **Replaces (v1):** typed dossier card
- **Shot type:** Wide · **Camera:** From the doorway
- **Lighting / palette:** Night city glow only.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide.
CAMERA: From the doorway.
SUBJECT: An abandoned director's corner office: a high-backed leather chair turned toward the window, an empty desk, a lighter rectangle on the wall where a portrait hung.
LIGHTING & ATMOSPHERE: Night city glow only.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P40 · 4:36.9 · 3.4 s

- **Narration:** But the files contained one overlooked detail.
- **Replaces (v1):** typed dossier card
- **Shot type:** Medium · **Camera:** Down a narrow aisle
- **Lighting / palette:** Overhead tube light pooling on him, aisle falling to black.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium.
CAMERA: Down a narrow aisle.
SUBJECT: Kabir in a police records archive lifting the lid of a dusty case-file box, steel racks receding.
LIGHTING & ATMOSPHERE: Overhead tube light pooling on him, aisle falling to black.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P41 · 4:40.3 · 6.9 s

- **Narration:** A junior records officer, Leena Varma, had reported irregularities months before the collapse.
- **Replaces (v1):** typed dossier card
- **Shot type:** Medium (2014) · **Camera:** Across a cluttered desk
- **Lighting / palette:** Fluorescent office light, monitor glow; slightly warmer 2014 grade.
- **References to attach:** REF_LEENA_2014
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_2014. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium (2014).
CAMERA: Across a cluttered desk.
SUBJECT: Eleven years ago: Leena at a corporate records desk late at night, files stacked high, comparing two printouts, worried.
LIGHTING & ATMOSPHERE: Fluorescent office light, monitor glow; slightly warmer 2014 grade.
CHARACTER (LEENA_2014): Leena Varma eleven years earlier: the SAME woman as REF_LEENA_NOW at 27 — same face shape, eyes, cheekbones and the small dark mole just above the LEFT corner of her lip (viewer's right in a front view) — with long black hair in a low braid, no grey. Wardrobe: crisp white office shirt, dark trousers, plain blue lanyard with a blank ID card, thin black-thread bracelet on the right wrist.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P42 · 4:47.2 · 7.3 s

- **Narration:** Her complaint had vanished. Her employment record had been deleted. Her apartment had been cleared.
- **Replaces (v1):** typed dossier card
- **Shot type:** Wide · **Camera:** Static
- **Lighting / palette:** Grey morning light.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Edit graphic over a dimmed P42: COMPLAINT — missing · RECORD — deleted · APARTMENT — cleared.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide.
CAMERA: Static.
SUBJECT: An emptied rented apartment: bare mattress on the floor, open empty cupboards, pale rectangles on the walls where photos hung, a single cardboard box by the door.
LIGHTING & ATMOSPHERE: Grey morning light.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P43 · 4:54.6 · 4.2 s

- **Narration:** And her family had been told she had moved abroad.
- **Replaces (v1):** typed dossier card
- **Shot type:** Medium · **Camera:** Through a half-open door
- **Lighting / palette:** Soft window light, muted.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Medium.
CAMERA: Through a half-open door.
SUBJECT: An elderly Indian mother in a cotton saree sitting on a bed in a modest Bengaluru home, holding a framed photograph turned away from camera.
LIGHTING & ATMOSPHERE: Soft window light, muted.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P44 · 4:58.7 · 8.7 s

- **Narration:** Kabir searched for her. No passport record, no bank activity, no confirmed sighting in eleven years.
- **Replaces (v1):** typed dossier card
- **Shot type:** Medium close-up · **Camera:** Eye level
- **Lighting / palette:** Lamp and monitor light.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium close-up.
CAMERA: Eye level.
SUBJECT: Kabir at his desk late at night, files spread around him, rubbing his eyes.
LIGHTING & ATMOSPHERE: Lamp and monitor light.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P45 · 5:07.5 · 9.0 s

- **Narration:** But one old photograph from her employment file looked familiar. It was the woman standing apart in the railway-station photograph.
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Close-up · **Camera:** Top-down on a file
- **Lighting / palette:** Desk lamp.
- **References to attach:** REF_LEENA_2014
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_2014. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Top-down on a file.
SUBJECT: A small ID photograph of young Leena paper-clipped to the corner of a plain buff personnel file (no writing), neutral expression.
LIGHTING & ATMOSPHERE: Desk lamp.
CHARACTER (LEENA_2014): Leena Varma eleven years earlier: the SAME woman as REF_LEENA_NOW at 27 — same face shape, eyes, cheekbones and the small dark mole just above the LEFT corner of her lip (viewer's right in a front view) — with long black hair in a low braid, no grey. Wardrobe: crisp white office shirt, dark trousers, plain blue lanyard with a blank ID card, thin black-thread bracelet on the right wrist.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P46 · 5:16.5 · 7.4 s  · PLATE

- **Narration:** Leena Varma. The woman who had never existed was beginning to take shape.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Composite · **Camera:** Edit split-screen
- **Lighting / palette:** —
- **References to attach:** REF_LEENA_2014, REF_STATION_PHOTO
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Match-cut: the two faces align; title 'LEENA VARMA' in caption style.
- **No new image:** reuse `P45 + P34`.

### Chapter V — THE EIGHTH NAME

#### P47 · 5:23.9 · 2.2 s

- **Narration:** Kabir returned to the register.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Medium wide · **Camera:** Eye level, lamp in the foreground
- **Lighting / palette:** One lamp, deep blacks.
- **References to attach:** REF_KABIR, REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_REGISTER. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium wide.
CAMERA: Eye level, lamp in the foreground.
SUBJECT: Kabir alone in his apartment at night, the register open on the desk, rain on the window.
LIGHTING & ATMOSPHERE: One lamp, deep blacks.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P48 · 5:26.1 · 10.9 s

- **Narration:** He examined the page under angled light. Beneath the seventh entry was a faint indentation, left by writing on a page that had since been removed.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Macro, raking light · **Camera:** Lens nearly flat to the page
- **Lighting / palette:** Hard low torchlight from one side, everything else black.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_REGISTER. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Macro, raking light.
CAMERA: Lens nearly flat to the page.
SUBJECT: The register page under a torch held almost flat to the paper: faint embossed grooves of earlier handwriting catch the light as tiny shadows (unreadable).
LIGHTING & ATMOSPHERE: Hard low torchlight from one side, everything else black.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P49 · 5:37.0 · 2.9 s

- **Narration:** A forensic technician recovered the marks.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Close-up · **Camera:** Over gloved hands
- **Lighting / palette:** Cool lab light.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Close-up.
CAMERA: Over gloved hands.
SUBJECT: A forensic technician's gloved hands passing a pale grey electrostatic film and fine dark toner over the page in a lab.
LIGHTING & ATMOSPHERE: Cool lab light.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P50 · 5:39.9 · 9.6 s  · PLATE

- **Narration:** An eighth name appeared. Leena Varma. But beside it was a date. A date from three days in the future.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Macro · **Camera:** (Plate) the eighth line under raking light
- **Lighting / palette:** As P48.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** The eighth name 'Leena Varma' and the date develop out of the grooves, then a red circle on the date.
- **No new image:** reuse `P48`.

#### P51 · 5:49.5 · 8.2 s

- **Narration:** The package had come from an abandoned storage unit, rented under the name of a man who had died six years earlier.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Wide establishing · **Camera:** Long lens down a corridor of units
- **Lighting / palette:** Sodium floodlights, mist, long shadows.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide establishing.
CAMERA: Long lens down a corridor of units.
SUBJECT: A run-down self-storage yard on the outskirts of Bengaluru at night: rows of rusted roll-up shutter units, one shutter half open, weeds through cracked concrete.
LIGHTING & ATMOSPHERE: Sodium floodlights, mist, long shadows.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P52 · 5:57.7 · 7.9 s

- **Narration:** He traced the storage unit's access records. One person had entered it repeatedly over the previous month.
- **Replaces (v1):** typed access-log card
- **Shot type:** Close-up · **Camera:** Static, CCTV-high angle
- **Lighting / palette:** Harsh single floodlight, slight green CCTV tint.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Edit graphic: access-log card, entries reveal 'MALIK, D. (RETD.)' on 'Inspector Dev Malik'.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Close-up.
CAMERA: Static, CCTV-high angle.
SUBJECT: A gloved hand at a scratched keypad beside a storage-unit shutter, seen from a high security-camera angle.
LIGHTING & ATMOSPHERE: Harsh single floodlight, slight green CCTV tint.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P53 · 6:05.5 · 4.3 s

- **Narration:** A retired police officer. Inspector Dev Malik.
- **Replaces (v1):** typed access-log card
- **Shot type:** Wide · **Camera:** High CCTV angle
- **Lighting / palette:** Sodium light, grainy.
- **References to attach:** REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Wide.
CAMERA: High CCTV angle.
SUBJECT: A heavyset older man in a brown sweater vest walking away from an open storage unit at night, carrying a wrapped parcel, his face turned away.
LIGHTING & ATMOSPHERE: Sodium light, grainy.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P54 · 6:09.8 · 1.6 s

- **Narration:** Kabir knew the name.
- **Replaces (v1):** typed dossier card
- **Shot type:** Close-up · **Camera:** Through a rain-streaked windscreen
- **Lighting / palette:** Streetlight through rain, dashboard glow.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Through a rain-streaked windscreen.
SUBJECT: Kabir in his parked car at night, recognising the name, jaw tight.
LIGHTING & ATMOSPHERE: Streetlight through rain, dashboard glow.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P55 · 6:11.4 · 9.0 s

- **Narration:** Malik had led the original Meridian investigation eleven years earlier, and retired soon after it collapsed.
- **Replaces (v1):** typed dossier card
- **Shot type:** Medium (2014) · **Camera:** Press-photo style
- **Lighting / palette:** Flash-lit, slightly overexposed 2014 look.
- **References to attach:** REF_MALIK_2014
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_2014. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium (2014).
CAMERA: Press-photo style.
SUBJECT: Eleven years ago: Malik in a plain khaki shirt standing at a wooden table of microphones at an indoor press briefing, camera flashes, papers in hand.
LIGHTING & ATMOSPHERE: Flash-lit, slightly overexposed 2014 look.
CHARACTER (MALIK_2014): Dev Malik eleven years earlier: the SAME man as REF_MALIK_NOW at 52 — same face, moustache shape and gold ring — hair and moustache near-black rather than silver, same gold-rimmed glasses. Wardrobe: plain khaki police-style shirt with NO badges, insignia or name tag, or (off duty) a dark-brown leather jacket.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P56 · 6:20.4 · 3.6 s

- **Narration:** That evening, Malik did not deny knowing Leena.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Wide establishing · **Camera:** From the doorway
- **Lighting / palette:** Warm table lamps, dusk blue through the windows.
- **References to attach:** REF_MALIK_NOW, REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW, REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Wide establishing.
CAMERA: From the doorway.
SUBJECT: An old Bengaluru bungalow sitting room in the evening: carved wooden furniture, framed photographs (contents unreadable), Malik settled in an armchair, Kabir on the sofa opposite.
LIGHTING & ATMOSPHERE: Warm table lamps, dusk blue through the windows.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P57 · 6:24.0 · 2.7 s

- **Narration:** He poured two cups of tea and said:
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Extreme close-up · **Camera:** Side angle
- **Lighting / palette:** Warm lamp, steam backlit.
- **References to attach:** REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Extreme close-up.
CAMERA: Side angle.
SUBJECT: Malik's hand with the gold ring pouring tea from a steel kettle into two small glasses on a brass tray, steam rising.
LIGHTING & ATMOSPHERE: Warm lamp, steam backlit.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P58 · 6:26.6 · 6.4 s

- **Narration:** "She wasn't a criminal, Kabir. She was a witness. She discovered that Meridian was using stolen identities to move money and hide the people who controlled it."
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up · **Camera:** Eye level
- **Lighting / palette:** Warm key, dark background.
- **References to attach:** REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Eye level.
SUBJECT: Malik speaking, measured, glasses low on his nose.
LIGHTING & ATMOSPHERE: Warm key, dark background.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P58b · 6:33.0 · 6.3 s

- **Narration:** (continues) "She wasn't a criminal, Kabir. She was a witness. She discovered that Meridian was using stolen identities to move money and hide the people who controlled it."
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up (reaction) · **Camera:** Over Malik's shoulder onto Kabir
- **Lighting / palette:** Warm lamp key from the left.
- **References to attach:** REF_KABIR, REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up (reaction).
CAMERA: Over Malik's shoulder onto Kabir.
SUBJECT: Kabir listening to Malik, unreadable expression, tea glass untouched in his hand.
LIGHTING & ATMOSPHERE: Warm lamp key from the left.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P59 · 6:39.3 · 1.6 s

- **Narration:** "Why seven names?"
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Close-up · **Camera:** Reverse
- **Lighting / palette:** Warm key from the lamp side.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Reverse.
SUBJECT: Kabir, sceptical, asking.
LIGHTING & ATMOSPHERE: Warm key from the lamp side.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P60 · 6:40.9 · 10.9 s

- **Narration:** "Because seven people agreed to testify. Their real identities were compromised. Leena helped them disappear before they could be silenced."
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Medium close-up · **Camera:** Slightly low
- **Lighting / palette:** Lamp light.
- **References to attach:** REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium close-up.
CAMERA: Slightly low.
SUBJECT: Malik leaning forward, elbows on knees, tea glass in hand, persuasive.
LIGHTING & ATMOSPHERE: Lamp light.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P61 · 6:51.9 · 6.8 s

- **Narration:** Kabir looked at the photograph. "So the woman in the register wasn't one woman." Malik nodded.
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Close-up · **Camera:** Over Kabir's hands
- **Lighting / palette:** Lamp light.
- **References to attach:** REF_KABIR, REF_STATION_PHOTO, REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_STATION_PHOTO, REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Over Kabir's hands.
SUBJECT: Kabir's hands holding the railway-station photograph; Malik soft in the background.
LIGHTING & ATMOSPHERE: Lamp light.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P62 · 6:58.6 · 6.4 s

- **Narration:** "She was a name they all used when they needed to communicate without exposing themselves. The face changed. The name changed. The handwriting didn't."
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Close-up · **Camera:** Tighter than P58
- **Lighting / palette:** Lamp light, more shadow.
- **References to attach:** REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Tighter than P58.
SUBJECT: Malik looking down into his tea, choosing his words.
LIGHTING & ATMOSPHERE: Lamp light, more shadow.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P62b · 7:05.0 · 5.7 s  · PLATE

- **Narration:** (continues) "She was a name they all used when they needed to communicate without exposing themselves. The face changed. The name changed. The handwriting didn't."
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Insert · **Camera:** (Plate) the register handwriting under the lamp
- **Lighting / palette:** Lamp light.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **No new image:** reuse `REF_REGISTER + entries`.

#### P63 · 7:10.7 · 2.2 s

- **Narration:** "Who wrote it?" "Leena."
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Two-shot · **Camera:** Profile across the low table
- **Lighting / palette:** Lamp between them, faces half lit.
- **References to attach:** REF_KABIR, REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Two-shot.
CAMERA: Profile across the low table.
SUBJECT: Kabir and Malik facing each other in profile across the brass tray, silence between them.
LIGHTING & ATMOSPHERE: Lamp between them, faces half lit.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P64 · 7:12.9 · 9.3 s

- **Narration:** Kabir asked why the register had been sent now. Malik looked away. "Because someone has found her."
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Medium · **Camera:** Kabir soft in the foreground
- **Lighting / palette:** Cold window light on Malik, warm lamp on Kabir's blurred shoulder.
- **References to attach:** REF_MALIK_NOW, REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW, REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium.
CAMERA: Kabir soft in the foreground.
SUBJECT: Malik turning his face to the dark window, avoiding Kabir's eyes.
LIGHTING & ATMOSPHERE: Cold window light on Malik, warm lamp on Kabir's blurred shoulder.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

### Chapter VI — THE FINAL ADDRESS

#### P65 · 7:22.2 · 6.5 s

- **Narration:** Malik gave him an address on the edge of Bengaluru. Kabir arrived just before midnight.
- **Replaces (v1):** city-name title over drawn skyline
- **Shot type:** Wide · **Camera:** Long lens, car approaching
- **Lighting / palette:** Fog glow, headlights.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Lower-third: BENGALURU · OUTSKIRTS · 11:52 PM (top-left safe area).

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide.
CAMERA: Long lens, car approaching.
SUBJECT: Kabir's car on an empty outskirts road at night, fog, sparse sodium streetlights, unfinished concrete buildings.
LIGHTING & ATMOSPHERE: Fog glow, headlights.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P66 · 7:28.7 · 2.0 s

- **Narration:** The door was unlocked.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up · **Camera:** Low, at the door edge
- **Lighting / palette:** Stairwell tube light behind, lamp spill ahead.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Low, at the door edge.
SUBJECT: Kabir's hand pushing open an unlocked apartment door; darkness beyond, a thin bar of lamp light.
LIGHTING & ATMOSPHERE: Stairwell tube light behind, lamp spill ahead.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P67 · 7:30.8 · 10.2 s

- **Narration:** Inside, the apartment was almost empty. A table. A chair. A desk lamp. And a woman standing beside the window.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Wide · **Camera:** From the doorway
- **Lighting / palette:** Lamp and streetlight.
- **References to attach:** REF_APARTMENT, REF_LEENA_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_APARTMENT, REF_LEENA_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Wide.
CAMERA: From the doorway.
SUBJECT: (Use REF_APARTMENT) the bare room — table, chair, desk lamp — and a woman standing beside the window with her back to camera.
LIGHTING & ATMOSPHERE: Lamp and streetlight.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P68 · 7:41.0 · 8.1 s

- **Narration:** She was older than the photograph, her hair shorter, her face worn by years of watching every passing car.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Medium close-up · **Camera:** Profile at the window
- **Lighting / palette:** Cold streetlight on her face, warm lamp rim behind.
- **References to attach:** REF_LEENA_NOW, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_NOW, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium close-up.
CAMERA: Profile at the window.
SUBJECT: Leena in profile at the window, the city's lights reflected on the glass, watching the street.
LIGHTING & ATMOSPHERE: Cold streetlight on her face, warm lamp rim behind.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P69 · 7:49.1 · 3.0 s

- **Narration:** "Leena Varma?" Kabir asked.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Medium · **Camera:** From inside the room toward the door
- **Lighting / palette:** Lamp light.
- **References to attach:** REF_KABIR, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium.
CAMERA: From inside the room toward the door.
SUBJECT: Kabir standing just inside the doorway, careful, hands visible.
LIGHTING & ATMOSPHERE: Lamp light.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P70 · 7:52.1 · 4.8 s

- **Narration:** She turned. "I haven't used that name in eleven years."
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up · **Camera:** Eye level
- **Lighting / palette:** Warm lamp key, cool window fill.
- **References to attach:** REF_LEENA_NOW, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_NOW, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Eye level.
SUBJECT: Leena turning from the window to face camera, steady, unafraid.
LIGHTING & ATMOSPHERE: Warm lamp key, cool window fill.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P71 · 7:56.9 · 8.6 s

- **Narration:** Kabir placed the photograph on the table. "Seven identities. Seven people. Why send me the register?"
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Insert · **Camera:** Top-down
- **Lighting / palette:** Lamp pool.
- **References to attach:** REF_KABIR, REF_STATION_PHOTO, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_STATION_PHOTO, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Insert.
CAMERA: Top-down.
SUBJECT: Kabir's hand placing the railway-station photograph on the bare wooden table under the lamp.
LIGHTING & ATMOSPHERE: Lamp pool.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P72 · 8:05.5 · 5.8 s

- **Narration:** Leena looked at him. "Because the eighth name wasn't mine."
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Close-up · **Camera:** Slightly low
- **Lighting / palette:** Lamp key.
- **References to attach:** REF_LEENA_NOW, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_NOW, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Slightly low.
SUBJECT: Leena looking at Kabir, about to tell the truth.
LIGHTING & ATMOSPHERE: Lamp key.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P73 · 8:11.3 · 3.9 s

- **Narration:** She opened a drawer and removed a second photograph.
- **Replaces (v1):** silhouette photo
- **Shot type:** Extreme close-up · **Camera:** Side angle
- **Lighting / palette:** Lamp light.
- **References to attach:** REF_LEENA_NOW, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_NOW, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Extreme close-up.
CAMERA: Side angle.
SUBJECT: Leena's hand (black-thread bracelet) pulling a photograph from a wooden table drawer.
LIGHTING & ATMOSPHERE: Lamp light.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P74 · 8:15.2 · 5.1 s

- **Narration:** It showed Dev Malik beside Vikram Sethi, Meridian's missing director.
- **Replaces (v1):** silhouette photo
- **Shot type:** Full frame (2014) · **Camera:** Candid long-lens photograph
- **Lighting / palette:** Hotel entrance light, night.
- **References to attach:** REF_MALIK_2014, REF_SETHI
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_2014, REF_SETHI. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Full frame (2014).
CAMERA: Candid long-lens photograph.
SUBJECT: Eleven years ago, at night outside a hotel entrance: Malik in the brown leather jacket shaking hands with Vikram Sethi in a navy suit, both glancing sideways, a dark car waiting. Candid surveillance-style photo, slightly grainy.
LIGHTING & ATMOSPHERE: Hotel entrance light, night.
CHARACTER (MALIK_2014): Dev Malik eleven years earlier: the SAME man as REF_MALIK_NOW at 52 — same face, moustache shape and gold ring — hair and moustache near-black rather than silver, same gold-rimmed glasses. Wardrobe: plain khaki police-style shirt with NO badges, insignia or name tag, or (off duty) a dark-brown leather jacket.
CHARACTER (SETHI): Vikram Sethi (seen only in an eleven-year-old photograph): an original fictional Indian man, 50, tall, slicked-back black hair, clean-shaven square jaw, confident smile. Wardrobe: tailored navy suit with no tie, open white collar, gold wristwatch.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P75 · 8:20.4 · 5.7 s

- **Narration:** On the back was a date. The day the original investigation had been closed.
- **Replaces (v1):** silhouette photo
- **Shot type:** Insert · **Camera:** Top-down
- **Lighting / palette:** Lamp.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** A handwritten date is added in the edit; caption: 'the day the case was closed'.

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Insert.
CAMERA: Top-down.
SUBJECT: The back of a photographic print, blank aged paper.
LIGHTING & ATMOSPHERE: Lamp.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P76 · 8:26.1 · 8.9 s

- **Narration:** Kabir understood. Malik had not merely protected the witnesses. He had helped the people behind the fraud identify them.
- **Replaces (v1):** drawn evidence board
- **Shot type:** Close-up · **Camera:** Slow push
- **Lighting / palette:** Lamp key, darkness behind.
- **References to attach:** REF_KABIR, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Slow push.
SUBJECT: Kabir's face as he understands, eyes moving from the photograph to Leena.
LIGHTING & ATMOSPHERE: Lamp key, darkness behind.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P77 · 8:35.0 · 8.1 s

- **Narration:** Leena had created the register to keep the seven witnesses' new identities safe. Malik had stolen a copy.
- **Replaces (v1):** drawn evidence board
- **Shot type:** Close-up (2014 flashback) · **Camera:** Over her shoulder
- **Lighting / palette:** Single lamp, warm.
- **References to attach:** REF_LEENA_2014, REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_2014, REF_REGISTER. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up (2014 flashback).
CAMERA: Over her shoulder.
SUBJECT: Eleven years ago: young Leena writing carefully in the oxblood register by lamp light in a small room, her hand and the page sharp (writing unreadable).
LIGHTING & ATMOSPHERE: Single lamp, warm.
CHARACTER (LEENA_2014): Leena Varma eleven years earlier: the SAME woman as REF_LEENA_NOW at 27 — same face shape, eyes, cheekbones and the small dark mole just above the LEFT corner of her lip (viewer's right in a front view) — with long black hair in a low braid, no grey. Wardrobe: crisp white office shirt, dark trousers, plain blue lanyard with a blank ID card, thin black-thread bracelet on the right wrist.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P78 · 8:43.1 · 5.3 s

- **Narration:** Now he had sent it to Kabir, knowing Leena was about to expose him.
- **Replaces (v1):** drawn evidence board
- **Shot type:** Wide · **Camera:** From behind
- **Lighting / palette:** Sodium floodlight.
- **References to attach:** REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Wide.
CAMERA: From behind.
SUBJECT: Malik at night carrying a parcel wrapped in brown paper toward the open storage unit, his back to camera.
LIGHTING & ATMOSPHERE: Sodium floodlight.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P79 · 8:48.3 · 10.6 s  · PLATE

- **Narration:** The eighth name was not a new identity. It was the name of the person who had betrayed all seven. Dev Malik.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Macro · **Camera:** (Plate) the eighth line
- **Lighting / palette:** As P48.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Music drops out; 'Dev Malik' writes on in red ink and is circled.
- **No new image:** reuse `P48`.

### Chapter VII — THE LAST ENTRY

#### P80 · 8:58.9 · 1.8 s

- **Narration:** Kabir called for backup.
- **Replaces (v1):** drawn SD-card graphic
- **Shot type:** Medium · **Camera:** At the window
- **Lighting / palette:** Cold window light.
- **References to attach:** REF_KABIR, REF_LEENA_NOW, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_LEENA_NOW, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium.
CAMERA: At the window.
SUBJECT: Kabir on his phone by the apartment window, Leena blurred at the table behind him.
LIGHTING & ATMOSPHERE: Cold window light.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P81 · 9:00.7 · 5.2 s

- **Narration:** But before the officers arrived, Leena handed him a small memory card.
- **Replaces (v1):** drawn SD-card graphic
- **Shot type:** Extreme close-up · **Camera:** Hands only
- **Lighting / palette:** Lamp light glinting on the card's gold contacts.
- **References to attach:** REF_LEENA_NOW, REF_KABIR, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_NOW, REF_KABIR, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Extreme close-up.
CAMERA: Hands only.
SUBJECT: Leena's hand placing a small black microSD card into Kabir's open palm.
LIGHTING & ATMOSPHERE: Lamp light glinting on the card's gold contacts.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P81b · 9:05.9 · 10.2 s

- **Narration:** It held the Meridian records, payment trails and recordings linking Malik to the cover-up. The evidence was enough to reopen the investigation.
- **Replaces (v1):** drawn SD-card graphic
- **Shot type:** Close-up · **Camera:** Laptop screen soft, Kabir's reflection in it
- **Lighting / palette:** Screen glow only.
- **References to attach:** REF_KABIR
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Laptop screen soft, Kabir's reflection in it.
SUBJECT: A laptop in a dark room showing soft, unreadable rows of spreadsheet data and an audio waveform; Kabir's face faintly reflected in the screen.
LIGHTING & ATMOSPHERE: Screen glow only.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P82 · 9:16.1 · 4.4 s

- **Narration:** "Why didn't you come forward earlier?" Kabir asked.
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Two-shot · **Camera:** Across the table, lamp between them
- **Lighting / palette:** Lamp light only.
- **References to attach:** REF_LEENA_NOW, REF_KABIR, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_NOW, REF_KABIR, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Two-shot.
CAMERA: Across the table, lamp between them.
SUBJECT: Leena and Kabir seated opposite each other at the bare table, the railway photograph between them.
LIGHTING & ATMOSPHERE: Lamp light only.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P82b · 9:20.4 · 9.8 s

- **Narration:** Leena looked at the photograph of the seven women. "Because every time I gave them a name, someone used it to find another person."
- **Replaces (v1):** silhouette 'photo' plate
- **Shot type:** Close-up · **Camera:** Over the table onto the photograph
- **Lighting / palette:** Lamp light.
- **References to attach:** REF_LEENA_NOW, REF_STATION_PHOTO, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_NOW, REF_STATION_PHOTO, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Over the table onto the photograph.
SUBJECT: Leena's fingertips resting on the railway-station photograph on the table, her face soft and downcast at the top of frame.
LIGHTING & ATMOSPHERE: Lamp light.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P83 · 9:30.2 · 3.0 s

- **Narration:** Outside, police sirens approached.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Wide, high angle · **Camera:** From the apartment window looking down
- **Lighting / palette:** Red-blue strobes on wet tarmac, fog.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide, high angle.
CAMERA: From the apartment window looking down.
SUBJECT: Police SUVs with red-and-blue lights pulling up on the wet street below, officers getting out (no markings legible).
LIGHTING & ATMOSPHERE: Red-blue strobes on wet tarmac, fog.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P84 · 9:33.2 · 3.7 s

- **Narration:** Kabir looked down at the register one final time.
- **Replaces (v1):** flat drawn interior / silhouette
- **Shot type:** Close-up · **Camera:** Over Kabir's shoulder onto the register
- **Lighting / palette:** Lamp plus police light through the window.
- **References to attach:** REF_KABIR, REF_REGISTER, REF_APARTMENT
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_KABIR, REF_REGISTER, REF_APARTMENT. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Over Kabir's shoulder onto the register.
SUBJECT: Kabir looking down at the open register on the table, red-blue light washing across the page.
LIGHTING & ATMOSPHERE: Lamp plus police light through the window.
CHARACTER (KABIR): Detective Kabir Sen: an original fictional Indian man, 42, lean build, 5'10", medium-brown skin, short black hair greying at the temples, neatly trimmed salt-and-pepper beard, deep-set dark-brown eyes with a permanent faint crease between the brows. Wardrobe (always): dark navy cotton field jacket over a plain charcoal-grey crew-neck T-shirt, dark trousers, steel-strapped wristwatch on the left wrist, worn brown leather shoulder bag. Calm, observant, tired.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P84b · 9:36.9 · 8.9 s  · PLATE

- **Narration:** Seven names had been used to protect seven lives. The eighth had been used to expose the man who tried to erase them.
- **Replaces (v1):** drawn ledger plate
- **Shot type:** Insert · **Camera:** (Plate) the page, police light sweeping
- **Lighting / palette:** Red-blue wash.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **No new image:** reuse `REF_REGISTER + entries`.

#### P85 · 9:45.8 · 8.9 s

- **Narration:** By morning, Malik was in custody, the Meridian case was reopened, and Leena Varma gave a statement under her real name.
- **Replaces (v1):** drawn newspaper
- **Shot type:** Wide · **Camera:** Long lens across a compound
- **Lighting / palette:** Cold dawn light.
- **References to attach:** REF_MALIK_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_MALIK_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Wide.
CAMERA: Long lens across a compound.
SUBJECT: Dawn: Malik led out of his bungalow gate by two plain-clothes officers, morning mist, neighbours watching from balconies.
LIGHTING & ATMOSPHERE: Cold dawn light.
CHARACTER (MALIK_NOW): Inspector Dev Malik (retired): an original fictional Indian man, 63, heavyset with broad shoulders, light-brown skin, thick silver hair combed straight back, thick grey moustache and no beard, heavy-lidded eyes, deep nasolabial lines, thin gold-rimmed reading glasses. Wardrobe (always): cream half-sleeve cotton shirt under a brown knitted sleeveless sweater vest, dark trousers, a heavy gold ring on the right hand. Warm manner that does not reach the eyes.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P86 · 9:54.6 · 5.8 s

- **Narration:** For eleven years, investigators had searched for a woman who never existed.
- **Replaces (v1):** abstract three-city map
- **Shot type:** Wide · **Camera:** Static
- **Lighting / palette:** Pale dawn.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide.
CAMERA: Static.
SUBJECT: The empty Kolkata guesthouse window from P28, at dawn, curtain still.
LIGHTING & ATMOSPHERE: Pale dawn.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P87 · 10:00.4 · 4.3 s

- **Narration:** They had followed seven identities across three cities.
- **Replaces (v1):** abstract three-city map
- **Shot type:** Wide · **Camera:** Static
- **Lighting / palette:** Pale dawn.
- **References to attach:** none
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
SHOT TYPE: Wide.
CAMERA: Static.
SUBJECT: A quiet Prague street at dawn, the small hotel from P10c, cobbles wet.
LIGHTING & ATMOSPHERE: Pale dawn.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P88 · 10:04.7 · 4.9 s

- **Narration:** But the truth was simpler. The woman was never the mystery.
- **Replaces (v1):** text-only quote card
- **Shot type:** Medium wide · **Camera:** From behind
- **Lighting / palette:** Warm sunrise, first warm grade of the film.
- **References to attach:** REF_LEENA_NOW
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_LEENA_NOW. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Medium wide.
CAMERA: From behind.
SUBJECT: Leena walking out of a police station gate into bright morning sun, shawl around her shoulders, unhurried.
LIGHTING & ATMOSPHERE: Warm sunrise, first warm grade of the film.
CHARACTER (LEENA_NOW): Leena Varma today: an original fictional Indian woman, 38, slim, medium height, wheatish-brown skin, sharp cheekbones, dark-brown watchful eyes with faint shadows under them, a small dark mole just above the LEFT corner of her lip (viewer's right in a front view), chin-length black bob. Wardrobe (always): faded olive-green cotton kurta, dark-grey wool shawl, thin black-thread bracelet on the right wrist. Composed, exhausted, alert.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P89 · 10:09.6 · 3.8 s

- **Narration:** The mystery was who had been writing her name.
- **Replaces (v1):** text-only quote card
- **Shot type:** Close-up · **Camera:** Slow push
- **Lighting / palette:** Soft window daylight.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)

```
FORMAT: 16:9 landscape. Generate at the highest resolution Gemini offers (2K or 4K if available); the final frame must be at least 1920x1080.
VISUAL STYLE: Photorealistic cinematic film still from a modern Indian crime thriller. Shot on an ARRI Alexa 35 with anamorphic prime lenses, natural 35mm film grain, shallow depth of field, realistic skin texture with pores and fine imperfections, natural facial asymmetry, no beauty retouching. Colour grade: deep teal-blue shadows, warm sodium-amber and tungsten practical lights, desaturated mid-tones, rich blacks, gentle halation on highlights. Grounded, lived-in real Indian locations (unless stated otherwise).
REFERENCES: Use the attached approved reference images REF_REGISTER. Keep every face, hairstyle, age, build, costume, prop and location exactly as in the references.
SHOT TYPE: Close-up.
CAMERA: Slow push.
SUBJECT: The register closed on a desk in morning light, dust floating.
LIGHTING & ATMOSPHERE: Soft window daylight.
AVOID: No text, letters, numbers, signage, labels, logos or watermarks anywhere — all writing is added later in the edit; any paper, screen or sign must be blank or unreadably out of focus. No cartoon, illustration, comic, anime, painting or 3D-render look. No plastic, waxy or airbrushed skin, no generic 'AI face'. No distorted hands or extra fingers. Must not resemble any real or famous person. No police badges, insignia, name tags or flags. No extra people unless described.
```

#### P90 · 10:13.4 · 7.5 s  · PLATE

- **Narration:** And the eighth name was the one they should have investigated first.
- **Replaces (v1):** text-only quote card
- **Shot type:** Insert · **Camera:** (Plate) final page
- **Lighting / palette:** Morning light grade.
- **References to attach:** REF_REGISTER
- **Aspect / resolution:** 16:9, highest available (≥ 1920×1080)
- **Added in the edit:** Final line; slow push onto the eighth name; fade to black.
- **No new image:** reuse `REF_REGISTER + entries`.

