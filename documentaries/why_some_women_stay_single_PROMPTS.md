# Image prompt pack: Why Some Women Choose to Stay Single for Life

**60 images**, `shot_00.jpg` to `shot_59.jpg`, sequential with no gaps. Each one is tied to the narration it plays under. The **Starts at** times include the 8-second channel intro.

**Division of work:** ChatGPT generates the images. You save them with the exact file names in `documentaries/why_some_women_stay_single_images/`. The render pipeline grades them, animates them (slow zoom, gentle horizontal drift, 1-second crossfades) and syncs them to the narration.

## 1. Visual direction guide

- **Look:** photorealistic, natural-light documentary photography, as if a small film crew shot it on location in a modern Indian city. Real skin texture, real rooms, nothing glossy or staged.
- **Palette (CS Vault):** deep blue-black shadows, warm gold highlights, natural skin tones. Warm amber for home, family and intimacy. Cool steel blue for work, distance and conflict. Golden hour for freedom and resolution. The edit applies one shared grade on top, so don't push colours to extremes.
- **Story arc in light:** evening interiors (intro) → festive warmth turning to quiet blue (expectations) → bright daylight and travel (independence) → soft mornings versus cold, tense rooms (emotional peace) → autumn (past and boundaries) → clean office light and sunrise travel (career) → evening study and string-light dinners (research and happiness) → beach and hilltop golden hour (choice and conclusion) → blue hour over the city (ending, matching the opening).
- **Shot grammar:** wide establishing shots open sequences. Medium shots carry the narration. Close-ups mark emotional beats (shots 03, 04, 34, 56, 58). Detail shots provide pauses (25, 31). Two metaphor shots (17: still in a moving crowd; 40: still between rushing trains) visualise autonomy and personal timelines. Consecutive shots alternate framing so the edit never repeats a composition.
- **People other than Maya** are fictional, ordinary and varied in age. The researcher in shot 44 must not resemble the real study authors or any real person.
- **Split screens** (shots 12+13 and 42+43) are built in the edit from two separate, normal photos. Never ask ChatGPT for a collage.

## 2. Lead character reference: `shot_00.jpg`

Your existing sample image (Maya by the apartment window at dusk) **is** `shot_00.jpg`. Save it in the images folder under that name. Use this prompt only if you ever need to recreate it:

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings, wearing an oversized dark charcoal knit sweater (exactly as in the reference image). Maya sits beside a large floor-to-ceiling apartment window at dusk, chin resting lightly on her hand, gazing out at a busy Indian city skyline of lit high-rise towers and an elevated road full of traffic lights. A speckled ceramic mug and two hardcover books rest on the window ledge, a trailing green pothos plant hangs at the top of the frame, a warm table lamp glows behind her. Expression and body language: calm, reflective, a faint contented smile; relaxed shoulders. Camera: medium shot from inside the room, Maya on the right third, city filling the left two-thirds; 50mm, eye level, shallow depth of field with the city softly out of focus. Lighting: warm tungsten lamp key light on her face from the right, cool blue-hour window light as rim light. Colour and atmosphere: pink-orange sunset sky, teal-blue shadows, warm amber interior. Storytelling detail: the window frame divides the image: her quiet inner world and the busy city outside. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**Session setup (send once at the start of the ChatGPT chat, with `shot_00.jpg` attached):**

```text
This is Maya, the lead character of my documentary: a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. For every image I request that includes Maya, use this photo as the identity reference and keep her face, hairstyle, skin tone, age and body proportions exactly the same. Every image is a photorealistic 16:9 widescreen cinematic documentary still. Never add text, logos or watermarks, and never make a collage or split image. Please generate in landscape orientation.
```

## 3. Shot-by-shot prompt pack

Each prompt below stands on its own and can be pasted straight into ChatGPT. For shots with Maya, keep `shot_00.jpg` attached in the same chat, or re-attach it if you start a new chat. Generate every shot without Maya (couples, families, the researcher) in a **separate new chat with no reference image**, otherwise ChatGPT tends to reuse Maya's face and the viewer will think she is in a relationship.

### Introduction

#### SHOT NUMBER: 00

**FILENAME:** `shot_00.jpg` · starts at **0:09**

> Lead character reference. Use the image you already have and save it as shot_00.jpg. Only generate this prompt if you need to recreate it.

**NARRATION:**  
_Imagine a woman in her thirties._

**VISUAL PURPOSE:** Introduce Maya: a self-assured woman in her thirties, alone but at ease, looking out at a busy city. Establishes the film's look.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits beside a large floor-to-ceiling apartment window at dusk, chin resting lightly on her hand, gazing out at a busy Indian city skyline of lit high-rise towers and an elevated road full of traffic lights. A speckled ceramic mug and two hardcover books rest on the window ledge, a trailing green pothos plant hangs at the top of the frame, a warm table lamp glows behind her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an oversized dark charcoal knit sweater (exactly as in the reference image). Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: calm, reflective, a faint contented smile; relaxed shoulders. Camera: medium shot from inside the room, Maya on the right third, city filling the left two-thirds; 50mm, eye level, shallow depth of field with the city softly out of focus. Lighting: warm tungsten lamp key light on her face from the right, cool blue-hour window light as rim light. Colour and atmosphere: pink-orange sunset sky, teal-blue shadows, warm amber interior. Storytelling detail: the window frame divides the image: her quiet inner world and the busy city outside. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W1**: an oversized dark charcoal knit sweater (exactly as in the reference image). Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot from inside the room, Maya on the right third, city filling the left two-thirds; 50mm, eye level, shallow depth of field with the city softly out of focus.

**LIGHTING AND COLOUR:** Warm tungsten lamp key light on her face from the right, cool blue-hour window light as rim light. Pink-orange sunset sky, teal-blue shadows, warm amber interior.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W1; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 01

**FILENAME:** `shot_01.jpg` · starts at **0:13**

**NARRATION:**  
_She has a career, her own income, friends, interests and dreams. She enjoys travelling, spending time alone and making decisions without having to explain every choice._

**VISUAL PURPOSE:** Show her full independent life: career, income, interests, travel, time alone.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits cross-legged on a sofa in her stylish apartment in the evening with a laptop on her knees. Behind her, a cork board of travel photographs from mountains and coastlines and a world map with pins. Shelves of books, a guitar against the wall and healthy plants. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an oversized dark charcoal knit sweater (exactly as in the reference image). Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: focused yet relaxed, a slight smile while typing. Camera: medium-wide shot, slightly off-centre, the room's details visible around her; 35mm, eye level, moderate depth of field so the travel photos read as soft shapes. Lighting: warm practical lamps and a string of small warm fairy lights, gentle fill from the laptop screen. Colour and atmosphere: warm amber and deep teal, cosy evening tones. Storytelling detail: every object hints at a self-made life: travel, music, reading, work. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W1**: an oversized dark charcoal knit sweater (exactly as in the reference image). Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium-wide shot, slightly off-centre, the room's details visible around her; 35mm, eye level, moderate depth of field so the travel photos read as soft shapes.

**LIGHTING AND COLOUR:** Warm practical lamps and a string of small warm fairy lights, gentle fill from the laptop screen. Warm amber and deep teal, cosy evening tones.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W1; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 02

**FILENAME:** `shot_02.jpg` · starts at **0:22**

**NARRATION:**  
_But whenever she attends a family gathering, someone asks her the same question._

**VISUAL PURPOSE:** The family gathering where the question always comes.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. A lively Indian family dinner in a warm, crowded home dining room: relatives of three generations around a long table full of dishes, a grandmother at the head, cousins laughing. Maya sits halfway down the table, mid-ground, among them. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a deep emerald-green silk kurta with fine gold embroidery at the neckline. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: Maya smiles warmly while listening; the relatives are animated and talkative. Camera: wide establishing shot along the length of the table from a slightly high angle; 28mm, deep enough focus to read the room, Maya slightly sharper. Lighting: warm overhead pendant light and tungsten practicals, soft shadows. Colour and atmosphere: rich warm golds and reds, festive but natural. Storytelling detail: steaming food, a small plate of sweets, marigold garland on a doorway in the background. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W2**: a deep emerald-green silk kurta with fine gold embroidery at the neckline. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide establishing shot along the length of the table from a slightly high angle; 28mm, deep enough focus to read the room, Maya slightly sharper.

**LIGHTING AND COLOUR:** Warm overhead pendant light and tungsten practicals, soft shadows. Rich warm golds and reds, festive but natural.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W2; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 03

**FILENAME:** `shot_03.jpg` · starts at **0:27**

**NARRATION:**  
_“When are you getting married?”_

**VISUAL PURPOSE:** The question: "When are you getting married?"

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Over-the-shoulder shot from behind an older aunt in a maroon sari who leans towards Maya across the dinner table, one hand raised mid-gesture as if asking a pointed question. Maya, in focus, faces the camera. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a deep emerald-green silk kurta with fine gold embroidery at the neckline. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: Maya's polite, patient smile hides a flicker of weariness; eyebrows slightly raised. Camera: over-the-shoulder medium close-up, the aunt's shoulder and hair blurred in the foreground left; 85mm, shallow depth of field, focus on Maya's eyes. Lighting: warm tungsten key from above, soft fill, gentle shadows. Colour and atmosphere: warm golds and maroon, background guests as soft bokeh. Storytelling detail: the aunt's face is not visible, keeping attention on Maya's reaction. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No deformed raised hand; keep the aunt's hand natural with five fingers or partly out of frame. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W2**: a deep emerald-green silk kurta with fine gold embroidery at the neckline. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Over-the-shoulder medium close-up, the aunt's shoulder and hair blurred in the foreground left; 85mm, shallow depth of field, focus on Maya's eyes.

**LIGHTING AND COLOUR:** Warm tungsten key from above, soft fill, gentle shadows. Warm golds and maroon, background guests as soft bokeh.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W2; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; deformed raised hand; keep the aunt's hand natural with five fingers or partly out of frame.

#### SHOT NUMBER: 04

**FILENAME:** `shot_04.jpg` · starts at **0:31**

**NARRATION:**  
_She smiles, perhaps changes the subject, and continues with her day._

**VISUAL PURPOSE:** She smiles, changes the subject and carries on.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Close-up of Maya turning away from the conversation at the family dinner, smiling softly as she reaches for a serving bowl to pass along the table, relatives blurred around her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a deep emerald-green silk kurta with fine gold embroidery at the neckline. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: gentle, gracious smile, eyes glancing down and to the side, composed. Camera: close-up, Maya on the left third, looking out of frame right; 85mm, very shallow depth of field, warm bokeh behind. Lighting: warm side light from a pendant lamp, soft shadow on one cheek. Colour and atmosphere: warm amber with deep shadows. Storytelling detail: the moment passes; she does not argue, she moves on. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W2**: a deep emerald-green silk kurta with fine gold embroidery at the neckline. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Close-up, Maya on the left third, looking out of frame right; 85mm, very shallow depth of field, warm bokeh behind.

**LIGHTING AND COLOUR:** Warm side light from a pendant lamp, soft shadow on one cheek. Warm amber with deep shadows.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W2; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 05

**FILENAME:** `shot_05.jpg` · starts at **0:35**

**NARRATION:**  
_But what if she genuinely doesn’t want to get married? What if being single isn’t something she is waiting to escape from, but a life she has consciously chosen?_

**VISUAL PURPOSE:** The real question: what if she genuinely doesn't want to marry, and has chosen this life?

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Later that night Maya stands alone on the family home's rooftop terrace, leaning on the parapet, looking out over a sea of city lights. Behind her, a doorway glows with the warm light of the party still going on inside. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a deep emerald-green silk kurta with fine gold embroidery at the neckline. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: peaceful, self-assured, a quiet private smile. Camera: medium shot from behind and to the side, three-quarter rear profile, Maya on the right third; 50mm, eye level, city lights as soft bokeh. Lighting: cool moonlit blue night ambience with a warm doorway glow rim-lighting her hair. Colour and atmosphere: deep navy and teal night tones with gold accents. Storytelling detail: the noise of expectations behind her, open space in front of her. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W2**: a deep emerald-green silk kurta with fine gold embroidery at the neckline. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot from behind and to the side, three-quarter rear profile, Maya on the right third; 50mm, eye level, city lights as soft bokeh.

**LIGHTING AND COLOUR:** Cool moonlit blue night ambience with a warm doorway glow rim-lighting her hair. Deep navy and teal night tones with gold accents.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W2; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 06

**FILENAME:** `shot_06.jpg` · starts at **0:44**

**NARRATION:**  
_Today, we’re exploring the psychology behind women who choose to remain single, the reasons behind this decision, and what research tells us about happiness, independence and relationships._

**VISUAL PURPOSE:** Set up the film's question: the psychology behind choosing to remain single.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. A sweeping view from a high rooftop over a modern Indian city at blue hour, thousands of lit windows, a winding river of traffic lights. Maya, still in her festive kurta from the family gathering, stands small at the rooftop edge on the left side of the frame, looking out over the city. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a deep emerald-green silk kurta with fine gold embroidery at the neckline. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: seen from behind; upright, confident stance. Camera: extreme wide establishing shot, Maya very small in the lower-left third; 24mm, deep focus, slight high angle. Lighting: blue-hour ambience with warm city lights. Colour and atmosphere: deep blue sky fading to a band of warm orange at the horizon. Storytelling detail: one person among millions: each with their own reasons. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W2**: a deep emerald-green silk kurta with fine gold embroidery at the neckline. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Extreme wide establishing shot, Maya very small in the lower-left third; 24mm, deep focus, slight high angle.

**LIGHTING AND COLOUR:** Blue-hour ambience with warm city lights. Deep blue sky fading to a band of warm orange at the horizon.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W2; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

### Chapter 1: Society’s Expectations

#### SHOT NUMBER: 07

**FILENAME:** `shot_07.jpg` · starts at **1:02**

**NARRATION:**  
_For generations, many societies have presented marriage as a natural milestone in a woman’s life._

**VISUAL PURPOSE:** Marriage presented for generations as the natural milestone.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A grand Indian wedding ceremony under a canopy of marigolds and white jasmine: the bride in a red and gold lehenga and the groom in an ivory sherwani sit before a small ceremonial fire, surrounded by smiling guests throwing flower petals. Expression and body language: joyful guests, the couple in a moment of ritual. Camera: wide shot from the back of the gathering, the couple centred under the canopy; 35mm, moderate depth of field, petals frozen mid-air. Lighting: warm golden late-afternoon light filtering through the canopy, glowing flames. Colour and atmosphere: saturated but natural reds, marigold orange and gold. Storytelling detail: tradition, ritual and community. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Wide shot from the back of the gathering, the couple centred under the canopy; 35mm, moderate depth of field, petals frozen mid-air.

**LIGHTING AND COLOUR:** Warm golden late-afternoon light filtering through the canopy, glowing flames. Saturated but natural reds, marigold orange and gold.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 08

**FILENAME:** `shot_08.jpg` · starts at **1:12**

**NARRATION:**  
_Growing up, girls may hear that one day they will get married, build a family and settle down._

**VISUAL PURPOSE:** Growing up, girls hear that one day they will marry and settle down.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A girl of about seven in a festive pink lehenga stands at the edge of a wedding crowd, watching the bride with wide-eyed admiration, holding her grandmother's hand. The bride is a soft, glittering blur in the background. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: the girl is wonder-struck and dreamy. Camera: medium shot at child's eye level, the girl on the left third; 85mm, shallow depth of field, focus on the girl's face. Lighting: warm golden ambient light with sparkling fairy-light bokeh. Colour and atmosphere: warm pinks, golds and soft reds. Storytelling detail: the expectation begins early, gently and lovingly. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. The child must look natural and age-appropriate; no distorted hands.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot at child's eye level, the girl on the left third; 85mm, shallow depth of field, focus on the girl's face.

**LIGHTING AND COLOUR:** Warm golden ambient light with sparkling fairy-light bokeh. Warm pinks, golds and soft reds.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; the child must look natural and age-appropriate; no distorted hands.

#### SHOT NUMBER: 09

**FILENAME:** `shot_09.jpg` · starts at **1:18**

**NARRATION:**  
_These expectations can become so familiar that people rarely question them._

**VISUAL PURPOSE:** Expectations so familiar that people rarely question them.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Three generations of women sit together on a sofa in a warm living room looking through a thick family wedding album: a grandmother in a white cotton sari, a mother in her fifties and a teenage girl, leaning in together. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: nostalgic affection, soft smiles. Camera: medium shot, the three women framed together, album at the centre (its photos blurred); 50mm, shallow depth of field. Lighting: soft window daylight from the left, warm and gentle. Colour and atmosphere: warm creams and browns, gentle and nostalgic. Storytelling detail: tradition handed down, unspoken and comfortable. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable text or recognisable faces in the album photos.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot, the three women framed together, album at the centre (its photos blurred); 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Soft window daylight from the left, warm and gentle. Warm creams and browns, gentle and nostalgic.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable text or recognisable faces in the album photos.

#### SHOT NUMBER: 10

**FILENAME:** `shot_10.jpg` · starts at **1:23**

**NARRATION:**  
_When a woman reaches a certain age without a partner, others may assume something is missing. They might ask whether she has been disappointed in love, whether she is too selective, or whether she simply hasn’t found the right person._

**VISUAL PURPOSE:** When a woman reaches a certain age without a partner, others assume something is missing.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits quietly on a sofa at a family gathering while relatives talk animatedly around her, some glancing at her. She holds a small cup of chai in both hands, slightly apart from the conversation. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a deep emerald-green silk kurta with fine gold embroidery at the neckline. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: composed, observant, slightly withdrawn; a polite neutral face. Camera: medium shot, Maya centred and in sharp focus, relatives at the frame edges softly blurred; 85mm, shallow depth of field isolating her among the group. Lighting: warm tungsten interior light, a soft pool of light on Maya. Colour and atmosphere: warm golds with darker edges, subtle vignette. Storytelling detail: among family yet alone with her thoughts: the scene from the original script. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W2**: a deep emerald-green silk kurta with fine gold embroidery at the neckline. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, Maya centred and in sharp focus, relatives at the frame edges softly blurred; 85mm, shallow depth of field isolating her among the group.

**LIGHTING AND COLOUR:** Warm tungsten interior light, a soft pool of light on Maya. Warm golds with darker edges, subtle vignette.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W2; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 11

**FILENAME:** `shot_11.jpg` · starts at **1:37**

**NARRATION:**  
_But these assumptions overlook something important. People have different definitions of a fulfilling life._

**VISUAL PURPOSE:** These assumptions overlook something important.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya steps out of the busy gathering into a quiet, dim corridor of the family home. She pauses by a window with carved wooden shutters while warm light and blurred figures from the party glow behind her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a deep emerald-green silk kurta with fine gold embroidery at the neckline. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: thoughtful and calm, eyes lowered, a slow breath. Camera: medium shot, Maya in the foreground right, the bright doorway deep in the background left; 35mm, moderate depth of field, strong foreground/background separation. Lighting: cool moonlight through the shutters on her face, warm spill from the party behind. Colour and atmosphere: contrast of cool blue foreground and warm amber background. Storytelling detail: a visual pause: stepping back from other people's assumptions. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W2**: a deep emerald-green silk kurta with fine gold embroidery at the neckline. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, Maya in the foreground right, the bright doorway deep in the background left; 35mm, moderate depth of field, strong foreground/background separation.

**LIGHTING AND COLOUR:** Cool moonlight through the shutters on her face, warm spill from the party behind. Contrast of cool blue foreground and warm amber background.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W2; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 12

**FILENAME:** `shot_12.jpg` · starts at **1:44**

> Shown as the LEFT half of a split screen next to shot_13. Generate it as one normal photo with the subjects in the centre of the frame.

**NARRATION:**  
_For some women, marriage and motherhood are deeply meaningful goals. For others, professional achievement, personal freedom, friendships, creativity or individual experiences may take priority. Neither path automatically makes someone happier or more successful._

**VISUAL PURPOSE:** Some women find deep meaning in marriage and motherhood (left half of a split screen).

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A young Indian mother in her early thirties sits by a sunny window holding her smiling baby, her husband's arm around her shoulders, all three in a bright, cosy home. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: tender, genuinely happy. Camera: medium shot, subjects centred so the image can be cropped to a vertical half for a split screen; 50mm, shallow depth of field. Lighting: soft natural morning light from the window. Colour and atmosphere: warm, soft, bright. Storytelling detail: a fulfilling path, shown with respect. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot, subjects centred so the image can be cropped to a vertical half for a split screen; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Soft natural morning light from the window. Warm, soft, bright.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 13

**FILENAME:** `shot_13.jpg` · starts at **1:44**

> Shown as the RIGHT half of a split screen next to shot_12. Generate it as one normal photo with Maya in the centre of the frame.

**NARRATION:**  
_For some women, marriage and motherhood are deeply meaningful goals. For others, professional achievement, personal freedom, friendships, creativity or individual experiences may take priority. Neither path automatically makes someone happier or more successful._

**VISUAL PURPOSE:** Other women find meaning in professional achievement and personal freedom (right half of a split screen).

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya stands at a large architecture-studio table reviewing a scale model of a modern building with two colleagues blurred in the background, looking proud and engaged. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: confident, absorbed, quietly proud. Camera: medium shot, Maya centred so the image can be cropped to a vertical half for a split screen; 50mm, shallow depth of field. Lighting: bright soft daylight from tall studio windows. Colour and atmosphere: clean neutral whites and warm wood, navy accents. Storytelling detail: the other fulfilling path, equally respected. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W3**: a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, Maya centred so the image can be cropped to a vertical half for a split screen; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Bright soft daylight from tall studio windows. Clean neutral whites and warm wood, navy accents.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W3; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 14

**FILENAME:** `shot_14.jpg` · starts at **2:01**

**NARRATION:**  
_The important distinction is whether a person is living according to her own values or simply following expectations created by others._

**VISUAL PURPOSE:** Living by her own values rather than other people's expectations.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Back in her own apartment that night, Maya removes a gold hoop earring in front of a round mirror on her dresser. Her calm reflection is in sharp focus and the warm lamp-lit room is behind her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a deep emerald-green silk kurta with fine gold embroidery at the neckline. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: self-possessed, a small knowing smile at her reflection. Camera: over-the-shoulder shot into the mirror; her reflection is the subject; 50mm, focus on the reflection, her shoulder soft in the foreground. Lighting: warm bedside lamp key light, deep soft shadows. Colour and atmosphere: warm amber and deep teal-black. Storytelling detail: a mirror motif: who she is, by her own definition. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Reflection must match her pose; natural hands. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W2**: a deep emerald-green silk kurta with fine gold embroidery at the neckline. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Over-the-shoulder shot into the mirror; her reflection is the subject; 50mm, focus on the reflection, her shoulder soft in the foreground.

**LIGHTING AND COLOUR:** Warm bedside lamp key light, deep soft shadows. Warm amber and deep teal-black.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W2; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; reflection must match her pose; natural hands.

### Chapter 2: The Value of Independence

#### SHOT NUMBER: 15

**FILENAME:** `shot_15.jpg` · starts at **2:11**

**NARRATION:**  
_One reason some women prefer singlehood is the value they place on independence. Independence is not simply about living alone or earning money._

**VISUAL PURPOSE:** Independence as a value: Maya at work.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya works at a desk in a modern glass-walled office high above the city, laptop open and notes beside her, colleagues moving as soft shapes behind the glass. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: focused and self-assured. Camera: medium shot, Maya on the left third, city view through the glass on the right; 50mm, shallow depth of field. Lighting: bright, soft, cool daylight with a warm desk-lamp accent. Colour and atmosphere: cool steel blues and whites, warm skin tones. Storytelling detail: the original script visual: a woman working in a modern office. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W3**: a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, Maya on the left third, city view through the glass on the right; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Bright, soft, cool daylight with a warm desk-lamp accent. Cool steel blues and whites, warm skin tones.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W3; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 16

**FILENAME:** `shot_16.jpg` · starts at **2:24**

**NARRATION:**  
_It also involves having control over everyday decisions. Choosing where to live, how to spend money, which career opportunities to pursue and how to organise personal time can create a strong sense of autonomy._

**VISUAL PURPOSE:** Control over everyday decisions: choosing where to live.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya stands in the doorway of her newly rented, sunlit apartment holding a set of keys up, half-unpacked cardboard boxes and a potted plant on the floor behind her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: delighted, proud, a bright natural smile. Camera: medium shot from inside the apartment looking towards her in the doorway; 35mm, moderate depth of field. Lighting: warm afternoon sun streaming through the windows, soft bounce. Colour and atmosphere: warm honey tones, fresh greens. Storytelling detail: a home chosen entirely by her. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Hand holding keys must have five natural fingers. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W4**: an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot from inside the apartment looking towards her in the doorway; 35mm, moderate depth of field.

**LIGHTING AND COLOUR:** Warm afternoon sun streaming through the windows, soft bounce. Warm honey tones, fresh greens.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W4; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; hand holding keys must have five natural fingers.

#### SHOT NUMBER: 17

**FILENAME:** `shot_17.jpg` · starts at **2:39**

**NARRATION:**  
_In psychology, autonomy refers to experiencing a sense of choice and ownership over one’s actions._

**VISUAL PURPOSE:** Autonomy: a sense of choice and ownership over one's actions (visual metaphor).

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya stands still at the centre of a busy pedestrian crossing in an Indian city at dusk while crowds stream past her in motion blur. She looks ahead, deciding her direction. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: calm, decisive, grounded. Camera: medium-wide shot from slightly low angle, Maya sharp at the centre; 35mm, long-exposure look: moving crowd blurred, Maya perfectly still and sharp. Lighting: dusk ambience with warm shop lights and cool sky. Colour and atmosphere: teal and orange city tones. Storytelling detail: stillness amid movement: her choice, her direction. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W4**: an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium-wide shot from slightly low angle, Maya sharp at the centre; 35mm, long-exposure look: moving crowd blurred, Maya perfectly still and sharp.

**LIGHTING AND COLOUR:** Dusk ambience with warm shop lights and cool sky. Teal and orange city tones.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W4; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 18

**FILENAME:** `shot_18.jpg` · starts at **2:46**

**NARRATION:**  
_For some women, remaining single provides more room to organise life around their own priorities._

**VISUAL PURPOSE:** Organising life around her own priorities: travelling alone.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya stands alone on a rocky mountain viewpoint in the Himalayan foothills, backpack on, looking out over a vast misty valley with layered ridges in the late afternoon. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: seen in three-quarter rear profile; serene and free. Camera: wide shot, Maya small on the left third, landscape filling the frame; 35mm, deep focus. Lighting: golden late-afternoon sun, atmospheric haze. Colour and atmosphere: warm golds and cool blue-green mountain layers. Storytelling detail: the original script visual: travelling alone. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W4**: an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot, Maya small on the left third, landscape filling the frame; 35mm, deep focus.

**LIGHTING AND COLOUR:** Golden late-afternoon sun, atmospheric haze. Warm golds and cool blue-green mountain layers.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W4; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 19

**FILENAME:** `shot_19.jpg` · starts at **2:52**

**NARRATION:**  
_They may enjoy making spontaneous travel plans, pursuing further education, building businesses or investing time in personal interests._

**VISUAL PURPOSE:** Pursuing education, building businesses, investing in personal interests.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya in her small, bright ceramics studio arranging handmade bowls on wooden shelves, a pottery wheel and clay-dusted tools on a workbench nearby. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a loose oatmeal-coloured linen shirt with sleeves rolled up. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: absorbed and content, a satisfied small smile. Camera: medium shot, Maya on the right third, shelves of ceramics on the left; 50mm, shallow depth of field. Lighting: soft daylight from a large window, gentle shadows. Colour and atmosphere: earthy terracotta, cream and soft greens. Storytelling detail: something she built herself. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable signage; natural hands. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W5**: a loose oatmeal-coloured linen shirt with sleeves rolled up. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, Maya on the right third, shelves of ceramics on the left; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Soft daylight from a large window, gentle shadows. Earthy terracotta, cream and soft greens.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W5; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable signage; natural hands.

#### SHOT NUMBER: 20

**FILENAME:** `shot_20.jpg` · starts at **3:02**

**NARRATION:**  
_This doesn’t mean that relationships necessarily take away independence. Healthy relationships can support individual growth._

**VISUAL PURPOSE:** Relationships do not necessarily take away independence; healthy ones support growth.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A couple in their thirties cook together in a bright modern kitchen, laughing as the woman tastes from a wooden spoon the man offers, both relaxed and equal. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: genuine shared laughter, warmth and respect. Camera: medium shot, the couple framed together at the counter; 50mm, shallow depth of field. Lighting: warm natural evening light and kitchen pendant lights. Colour and atmosphere: warm and inviting. Storytelling detail: balance: the film is not against relationships. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot, the couple framed together at the counter; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Warm natural evening light and kitchen pendant lights. Warm and inviting.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 21

**FILENAME:** `shot_21.jpg` · starts at **3:11**

**NARRATION:**  
_But when someone values a particular lifestyle and finds that singlehood supports it, there may be little motivation to change that arrangement. For such women, independence is not a temporary phase before marriage. It can be an important part of their identity._

**VISUAL PURPOSE:** Independence as part of her identity, not a temporary phase.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits alone at a corner table of a quiet, sunlit café, holding a cup of coffee and gazing out of the window, an open notebook beside her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: relaxed, content, quietly happy. Camera: medium shot through the café window from outside, with soft reflections on the glass; 85mm, shallow depth of field. Lighting: soft morning sunlight, warm interior. Colour and atmosphere: warm browns, creams and soft greens. Storytelling detail: the original script visual: enjoying coffee at a quiet café. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W4**: an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot through the café window from outside, with soft reflections on the glass; 85mm, shallow depth of field.

**LIGHTING AND COLOUR:** Soft morning sunlight, warm interior. Warm browns, creams and soft greens.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W4; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

### Chapter 3: Emotional Peace and Relationship Quality

#### SHOT NUMBER: 22

**FILENAME:** `shot_22.jpg` · starts at **3:29**

**NARRATION:**  
_Another reason can be emotional well-being._

**VISUAL PURPOSE:** Emotional well-being: a peaceful morning.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya reads a paperback on a small balcony filled with potted plants, curled up in a wicker chair with a cup of tea, morning sun on her face, the city soft in the distance. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a loose oatmeal-coloured linen shirt with sleeves rolled up. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: deeply relaxed, absorbed in the book. Camera: medium shot, Maya on the right third, plants framing the foreground; 50mm, shallow depth of field with foreground leaves blurred. Lighting: soft early-morning sun from the side, warm glow. Colour and atmosphere: fresh greens, warm creams and gold. Storytelling detail: the original script visual: a woman reading on a balcony. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W5**: a loose oatmeal-coloured linen shirt with sleeves rolled up. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, Maya on the right third, plants framing the foreground; 50mm, shallow depth of field with foreground leaves blurred.

**LIGHTING AND COLOUR:** Soft early-morning sun from the side, warm glow. Fresh greens, warm creams and gold.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W5; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 23

**FILENAME:** `shot_23.jpg` · starts at **3:36**

**NARRATION:**  
_A romantic relationship can offer companionship, affection, emotional support and a sense of belonging._

**VISUAL PURPOSE:** What a relationship can offer: companionship, affection, belonging.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. An older Indian couple in their sixties share tea on a sunlit veranda, the husband laughing gently as the wife rests her head briefly on his shoulder. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: deep, easy affection. Camera: medium shot, the couple side by side; 85mm, shallow depth of field. Lighting: warm late-afternoon sun. Colour and atmosphere: warm golds and soft greens. Storytelling detail: love at its best, shown sincerely. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot, the couple side by side; 85mm, shallow depth of field.

**LIGHTING AND COLOUR:** Warm late-afternoon sun. Warm golds and soft greens.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 24

**FILENAME:** `shot_24.jpg` · starts at **3:42**

**NARRATION:**  
_But the quality of a relationship matters. A relationship involving constant conflict, disrespect, manipulation or a lack of trust can become emotionally exhausting. Some women may decide that being single is preferable to entering or remaining in a relationship that does not meet their emotional needs._

**VISUAL PURPOSE:** But the quality of a relationship matters: conflict and distance.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A couple in their thirties sit at opposite ends of a sofa in a dim living room at night, turned away from each other; she looks at the floor and he stares at the dark window. A wide empty space separates them. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: tense, tired, emotionally distant. Camera: wide, symmetrical shot from the front with the empty middle of the sofa as the focal point; 35mm, moderate depth of field. Lighting: single cold lamp, heavy shadows. Colour and atmosphere: desaturated cold blue-grey. Storytelling detail: the space between them tells the story. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Wide, symmetrical shot from the front with the empty middle of the sofa as the focal point; 35mm, moderate depth of field.

**LIGHTING AND COLOUR:** Single cold lamp, heavy shadows. Desaturated cold blue-grey.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 25

**FILENAME:** `shot_25.jpg` · starts at **4:03**

**NARRATION:**  
_This is not necessarily a rejection of love. It may simply reflect a preference for healthy connections over relationships maintained out of pressure or fear of loneliness._

**VISUAL PURPOSE:** Not a rejection of love: a preference for peace (still life).

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Still life: a cup of chai steaming on a wooden windowsill beside a small brass bowl of jasmine, sheer white curtains moving slightly, soft sunrise light outside. No people. Camera: close detail shot, cup on the left third; 100mm macro feel, very shallow depth of field. Lighting: soft golden sunrise backlight, visible steam. Colour and atmosphere: warm whites, soft gold. Storytelling detail: the original script visual: a peaceful morning. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Close detail shot, cup on the left third; 100mm macro feel, very shallow depth of field.

**LIGHTING AND COLOUR:** Soft golden sunrise backlight, visible steam. Warm whites, soft gold.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 26

**FILENAME:** `shot_26.jpg` · starts at **4:14**

**NARRATION:**  
_There is also an important distinction between being alone and feeling lonely. A person can live alone and still have a rich social life._

**VISUAL PURPOSE:** Being alone is not the same as feeling lonely.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Sunlight streams into a quiet, minimalist apartment with wooden floors and dust motes floating in the beams. Maya sits on the floor in the sunlit patch with her back against the sofa, sipping tea, completely at ease. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a loose oatmeal-coloured linen shirt with sleeves rolled up. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: peaceful, unhurried, content. Camera: wide shot, the room's empty space emphasised, Maya small on the right; 28mm, deep focus. Lighting: strong directional sunbeams through a large window. Colour and atmosphere: warm golden light with soft cool shadows. Storytelling detail: the original script visual: sunlight entering a quiet apartment. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W5**: a loose oatmeal-coloured linen shirt with sleeves rolled up. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot, the room's empty space emphasised, Maya small on the right; 28mm, deep focus.

**LIGHTING AND COLOUR:** Strong directional sunbeams through a large window. Warm golden light with soft cool shadows.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W5; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 27

**FILENAME:** `shot_27.jpg` · starts at **4:23**

**NARRATION:**  
_She may have close friends, supportive family members, professional connections and meaningful communities._

**VISUAL PURPOSE:** Close friends and community: a rich social life.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya laughs with two close female friends on a cosy sofa, cups of tea in hand, one friend mid-story with an animated expression. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a loose oatmeal-coloured linen shirt with sleeves rolled up. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: open, genuine laughter. Camera: medium shot, the three women framed together, Maya in the centre; 50mm, shallow depth of field. Lighting: warm evening lamps and soft fairy lights. Colour and atmosphere: warm amber and soft reds. Storytelling detail: connection without a romantic partner. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W5**: a loose oatmeal-coloured linen shirt with sleeves rolled up. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, the three women framed together, Maya in the centre; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Warm evening lamps and soft fairy lights. Warm amber and soft reds.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W5; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 28

**FILENAME:** `shot_28.jpg` · starts at **4:30**

**NARRATION:**  
_On the other hand, someone can be in a relationship and still experience loneliness. Relationship status alone does not tell us the full story of a person’s emotional life._

**VISUAL PURPOSE:** Someone can be in a relationship and still feel lonely.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A woman in her thirties sits at a restaurant table beside her partner, who is absorbed in his phone; she looks away through the window, isolated in her own thoughts. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: the woman looks wistful and lonely; the man is distracted. Camera: medium shot, the woman in focus in the foreground, the partner slightly soft; 85mm, shallow depth of field. Lighting: cool window light on her face, warm restaurant ambience behind. Colour and atmosphere: cool blue on her against warm surroundings. Storytelling detail: together, yet alone. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable phone screen.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot, the woman in focus in the foreground, the partner slightly soft; 85mm, shallow depth of field.

**LIGHTING AND COLOUR:** Cool window light on her face, warm restaurant ambience behind. Cool blue on her against warm surroundings.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable phone screen.

### Chapter 4: Past Experiences and Personal Boundaries

#### SHOT NUMBER: 29

**FILENAME:** `shot_29.jpg` · starts at **4:43**

**NARRATION:**  
_Personal experiences can also influence someone’s approach to relationships. Some women have experienced difficult breakups, unhealthy partnerships or situations in which their boundaries were not respected._

**VISUAL PURPOSE:** Past experiences shape how people approach relationships.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits on the floor of her living room in the evening, leaning against the sofa, looking through a wooden box of old printed photographs spread around her on the rug. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an oversized dark charcoal knit sweater (exactly as in the reference image). Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: nostalgic and reflective, a bittersweet look. Camera: medium-wide shot from slightly above; 35mm, moderate depth of field. Lighting: warm single lamp light, soft shadows. Colour and atmosphere: warm amber, muted. Storytelling detail: the original script visual: looking through old photographs. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No recognisable faces or text in the photos. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W1**: an oversized dark charcoal knit sweater (exactly as in the reference image). Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium-wide shot from slightly above; 35mm, moderate depth of field.

**LIGHTING AND COLOUR:** Warm single lamp light, soft shadows. Warm amber, muted.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W1; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; recognisable faces or text in the photos.

#### SHOT NUMBER: 30

**FILENAME:** `shot_30.jpg` · starts at **5:00**

**NARRATION:**  
_Others may have watched people close to them struggle in unhappy marriages._

**VISUAL PURPOSE:** Watching people close to them struggle in unhappy marriages.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Seen through a half-open kitchen doorway: an older couple in their fifties sit at a small kitchen table in tense silence, the woman staring into her cup and the man turned away reading a newspaper. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: weary, resigned, emotionally distant. Camera: medium-wide shot framed by the dark doorway (frame within a frame); 50mm, the doorway edges soft. Lighting: flat, cool fluorescent light in the kitchen, darker hallway. Colour and atmosphere: desaturated, cool greens and greys. Storytelling detail: an observer's view, like a child watching from the hallway. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable newspaper text.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium-wide shot framed by the dark doorway (frame within a frame); 50mm, the doorway edges soft.

**LIGHTING AND COLOUR:** Flat, cool fluorescent light in the kitchen, darker hallway. Desaturated, cool greens and greys.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable newspaper text.

#### SHOT NUMBER: 31

**FILENAME:** `shot_31.jpg` · starts at **5:04**

**NARRATION:**  
_These experiences can influence what they expect from future relationships. They may become more careful about choosing a partner. They may recognise certain behaviours they are no longer willing to accept._

**VISUAL PURPOSE:** Experience makes her more careful and clear about her boundaries.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Close-up of Maya gently placing an old photograph face-down back into the wooden box and slowly closing the lid. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an oversized dark charcoal knit sweater (exactly as in the reference image). Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: her face, partly visible, is calm and resolved. Camera: close-up detail shot of the box and her hands, her face soft in the upper frame; 85mm, very shallow depth of field. Lighting: warm lamp light raking across the wood. Colour and atmosphere: warm browns and amber. Storytelling detail: closing a chapter, on her own terms. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Hands must be anatomically correct, five fingers each, natural nails. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W1**: an oversized dark charcoal knit sweater (exactly as in the reference image). Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Close-up detail shot of the box and her hands, her face soft in the upper frame; 85mm, very shallow depth of field.

**LIGHTING AND COLOUR:** Warm lamp light raking across the wood. Warm browns and amber.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W1; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; hands must be anatomically correct, five fingers each, natural nails.

#### SHOT NUMBER: 32

**FILENAME:** `shot_32.jpg` · starts at **5:18**

**NARRATION:**  
_And some may decide not to pursue romantic relationships at all._

**VISUAL PURPOSE:** Some decide not to pursue romantic relationships at all, and step forward.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya closes a book on a wooden table, picks up her coat and steps out through a glass door into a bright autumn garden, morning light flooding in. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a camel wool coat over a cream knit top, with a soft cream scarf. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: light, free, a hint of a smile. Camera: medium shot from inside, Maya in the doorway, the bright garden beyond; 35mm, exposure balanced for both the interior and the bright exterior. Lighting: bright natural daylight outside, softer interior. Colour and atmosphere: fresh autumn golds and greens. Storytelling detail: the original script visual: closing a book and walking outdoors. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W6**: a camel wool coat over a cream knit top, with a soft cream scarf. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot from inside, Maya in the doorway, the bright garden beyond; 35mm, exposure balanced for both the interior and the bright exterior.

**LIGHTING AND COLOUR:** Bright natural daylight outside, softer interior. Fresh autumn golds and greens.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W6; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 33

**FILENAME:** `shot_33.jpg` · starts at **5:23**

**NARRATION:**  
_However, it is important not to assume that every single woman has experienced heartbreak or emotional trauma. Some women have never been interested in marriage. Others have had positive relationships but simply prefer their current lifestyle._

**VISUAL PURPOSE:** Not every single woman has experienced heartbreak or trauma.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya walks along a forest trail covered in golden autumn leaves, sunlight filtering through the trees, seen from behind and slightly to the side. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a camel wool coat over a cream knit top, with a soft cream scarf. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: unhurried, relaxed posture. Camera: wide shot, the trail leading into the distance, Maya on the right third; 35mm, deep focus. Lighting: soft morning sunbeams through the canopy. Colour and atmosphere: golden ambers and deep greens. Storytelling detail: no drama, just her path. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W6**: a camel wool coat over a cream knit top, with a soft cream scarf. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot, the trail leading into the distance, Maya on the right third; 35mm, deep focus.

**LIGHTING AND COLOUR:** Soft morning sunbeams through the canopy. Golden ambers and deep greens.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W6; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 34

**FILENAME:** `shot_34.jpg` · starts at **5:39**

**NARRATION:**  
_Being single does not automatically indicate emotional damage, fear of commitment or an inability to love. Sometimes, it is simply a personal preference._

**VISUAL PURPOSE:** Being single is not a sign of damage; sometimes it is simply a preference.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits on a park bench in autumn, turning towards the camera with a calm, warm, self-assured expression, golden leaves drifting behind her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a camel wool coat over a cream knit top, with a soft cream scarf. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: calm, confident, gently smiling, direct eye contact. Camera: medium close-up, Maya on the left third; 85mm, very shallow depth of field, creamy golden bokeh. Lighting: soft late-afternoon backlight with gentle fill on her face. Colour and atmosphere: warm golds and ambers. Storytelling detail: the visual answer: she is fine. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W6**: a camel wool coat over a cream knit top, with a soft cream scarf. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium close-up, Maya on the left third; 85mm, very shallow depth of field, creamy golden bokeh.

**LIGHTING AND COLOUR:** Soft late-afternoon backlight with gentle fill on her face. Warm golds and ambers.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W6; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

### Chapter 5: Career, Identity and Personal Goals

#### SHOT NUMBER: 35

**FILENAME:** `shot_35.jpg` · starts at **5:51**

**NARRATION:**  
_For some women, career and personal ambitions are important parts of their lives. They may spend years developing professional skills, starting businesses, pursuing higher education or building financial security._

**VISUAL PURPOSE:** Career and personal ambition as important parts of life.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya confidently presents to five colleagues around a glass boardroom table, standing beside a large wall screen showing an abstract chart, gesturing with an open hand. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: assured and engaging; colleagues attentive. Camera: medium-wide shot from the end of the table, Maya standing on the right third; 35mm, moderate depth of field. Lighting: clean, soft office daylight from floor-to-ceiling windows. Colour and atmosphere: cool blues and neutral whites, warm skin tones. Storytelling detail: the original script visual: presenting in a boardroom. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable text or numbers on the screen; natural gesturing hand. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W3**: a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium-wide shot from the end of the table, Maya standing on the right third; 35mm, moderate depth of field.

**LIGHTING AND COLOUR:** Clean, soft office daylight from floor-to-ceiling windows. Cool blues and neutral whites, warm skin tones.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W3; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable text or numbers on the screen; natural gesturing hand.

#### SHOT NUMBER: 36

**FILENAME:** `shot_36.jpg` · starts at **6:09**

**NARRATION:**  
_These goals can require time, energy and difficult decisions._

**VISUAL PURPOSE:** Goals require time, energy and difficult decisions.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Late at night Maya works alone in an empty open-plan office, desk lamp on, city lights glittering through the windows, rubbing her temple thoughtfully while reviewing documents. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: tired but determined, deep in thought. Camera: wide shot, Maya small in a pool of light amid the dark empty office; 35mm, moderate depth of field. Lighting: single warm desk lamp against a cool, dark office and city glow. Colour and atmosphere: deep blue-black with a warm amber island. Storytelling detail: the cost of ambition, honestly shown. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W3**: a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot, Maya small in a pool of light amid the dark empty office; 35mm, moderate depth of field.

**LIGHTING AND COLOUR:** Single warm desk lamp against a cool, dark office and city glow. Deep blue-black with a warm amber island.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W3; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 37

**FILENAME:** `shot_37.jpg` · starts at **6:13**

**NARRATION:**  
_A woman may choose to prioritise a career opportunity in another city or country._

**VISUAL PURPOSE:** Prioritising a career opportunity in another city or country.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya walks through a bright, modern airport terminal pulling a carry-on suitcase, large windows behind her showing an aircraft on the tarmac at sunrise. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: purposeful, a quiet excitement. Camera: medium-wide tracking-style shot from the front-side, Maya on the left third; 50mm, shallow depth of field, terminal crowds blurred. Lighting: golden sunrise light flooding through the glass, long shadows. Colour and atmosphere: warm gold against cool steel. Storytelling detail: the original script visual: travelling through an airport. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable signs or airline logos. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W3**: a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium-wide tracking-style shot from the front-side, Maya on the left third; 50mm, shallow depth of field, terminal crowds blurred.

**LIGHTING AND COLOUR:** Golden sunrise light flooding through the glass, long shadows. Warm gold against cool steel.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W3; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable signs or airline logos.

#### SHOT NUMBER: 38

**FILENAME:** `shot_38.jpg` · starts at **6:19**

**NARRATION:**  
_She may prefer to invest her resources in education, travel or personal development._

**VISUAL PURPOSE:** Investing in education and personal development.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya studies at a long wooden table in a grand old university library, tall bookshelves and arched windows behind her, a stack of books and an open notebook in front of her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: engaged, curious, focused. Camera: medium shot, symmetrical library architecture framing her; 50mm, shallow depth of field. Lighting: warm green-shaded reading lamps and soft window light. Colour and atmosphere: rich wood browns, deep greens and warm gold. Storytelling detail: growth for its own sake. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable book titles. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W4**: an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, symmetrical library architecture framing her; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Warm green-shaded reading lamps and soft window light. Rich wood browns, deep greens and warm gold.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W4; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable book titles.

#### SHOT NUMBER: 39

**FILENAME:** `shot_39.jpg` · starts at **6:25**

**NARRATION:**  
_This does not mean she believes relationships and ambition cannot coexist. Many people successfully balance both. But priorities differ from person to person._

**VISUAL PURPOSE:** Relationships and ambition can coexist: many people balance both.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A married couple in their thirties work side by side at a kitchen table with laptops in the morning, the husband handing his wife a fresh cup of coffee while she smiles without looking up from her work. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: easy teamwork, mutual support. Camera: medium shot from across the table; 50mm, shallow depth of field. Lighting: fresh morning daylight from a side window. Colour and atmosphere: bright, warm neutrals. Storytelling detail: balance is possible; priorities differ. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable screens.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot from across the table; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Fresh morning daylight from a side window. Bright, warm neutrals.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable screens.

#### SHOT NUMBER: 40

**FILENAME:** `shot_40.jpg` · starts at **6:36**

**NARRATION:**  
_There is no universal timeline that everyone must follow. A woman does not have to achieve certain milestones by a particular age simply because society expects her to._

**VISUAL PURPOSE:** There is no universal timeline (visual metaphor).

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya stands calmly on a busy railway platform as two trains rush past in opposite directions in motion blur, people hurrying around her. She is perfectly still, holding the strap of her bag, looking ahead. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: calm, unhurried, certain. Camera: medium-wide shot, Maya sharp at the centre between the blurred trains; 35mm, long-exposure look: trains and crowd blurred, Maya sharp. Lighting: overcast daylight with warm platform lights. Colour and atmosphere: cool steel greys and teal with warm accents. Storytelling detail: everyone else's schedule moves around her; she keeps her own time. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable signs. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W4**: an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium-wide shot, Maya sharp at the centre between the blurred trains; 35mm, long-exposure look: trains and crowd blurred, Maya sharp.

**LIGHTING AND COLOUR:** Overcast daylight with warm platform lights. Cool steel greys and teal with warm accents.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W4; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable signs.

#### SHOT NUMBER: 41

**FILENAME:** `shot_41.jpg` · starts at **6:48**

**NARRATION:**  
_Her identity can be built around many things beyond romantic relationships. She can be a professional, a daughter, a friend, an entrepreneur, an artist or an explorer. And she does not need a relationship status to make those identities meaningful._

**VISUAL PURPOSE:** Her identity is built on many things beyond relationships: artist, entrepreneur, explorer.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya works on a creative design project at a large drawing table in her sunlit studio, surrounded by sketches, fabric swatches and a mood board. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a loose oatmeal-coloured linen shirt with sleeves rolled up. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: absorbed, inspired, quietly confident. Camera: medium shot over the drawing table, Maya on the right third; 50mm, shallow depth of field. Lighting: soft north-facing daylight. Colour and atmosphere: creams, terracotta and soft blues. Storytelling detail: the original script visual: working on a creative project. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable text on sketches; natural hands holding a pencil. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W5**: a loose oatmeal-coloured linen shirt with sleeves rolled up. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot over the drawing table, Maya on the right third; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Soft north-facing daylight. Creams, terracotta and soft blues.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W5; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable text on sketches; natural hands holding a pencil.

### Chapter 6: What Does Psychology Say about Happiness?

#### SHOT NUMBER: 42

**FILENAME:** `shot_42.jpg` · starts at **7:06**

> Shown as the LEFT half of a split screen next to shot_43. Generate it as one normal photo with the couple centred.

**NARRATION:**  
_So, are single women happier than married women? The honest answer is that psychology does not support one universal conclusion. People experience relationships and singlehood differently._

**VISUAL PURPOSE:** Are single women happier than married women? (left half of a split screen: a happy couple)

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A happy couple in their thirties walk hand in hand along a tree-lined park path in autumn, laughing together, golden leaves around them. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: relaxed, genuinely happy. Camera: medium-wide shot, the couple in the centre of the frame (it will be cropped to a vertical half); 85mm, shallow depth of field. Lighting: warm late-afternoon backlight. Colour and atmosphere: golden ambers and soft greens. Storytelling detail: the original split-screen visual, left side. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium-wide shot, the couple in the centre of the frame (it will be cropped to a vertical half); 85mm, shallow depth of field.

**LIGHTING AND COLOUR:** Warm late-afternoon backlight. Golden ambers and soft greens.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 43

**FILENAME:** `shot_43.jpg` · starts at **7:06**

> Shown as the RIGHT half of a split screen next to shot_42. Generate it as one normal photo with Maya centred.

**NARRATION:**  
_So, are single women happier than married women? The honest answer is that psychology does not support one universal conclusion. People experience relationships and singlehood differently._

**VISUAL PURPOSE:** Right half of the split screen: a single woman enjoying time with friends.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya laughs with three friends around a sunny outdoor café table with coffee cups and pastries, one friend telling a story. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: joyful, open laughter. Camera: medium shot, Maya in the centre of the frame (it will be cropped to a vertical half); 50mm, shallow depth of field. Lighting: bright, warm afternoon sunlight. Colour and atmosphere: warm, bright, natural. Storytelling detail: the original split-screen visual, right side. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W4**: an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, Maya in the centre of the frame (it will be cropped to a vertical half); 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Bright, warm afternoon sunlight. Warm, bright, natural.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W4; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 44

**FILENAME:** `shot_44.jpg` · starts at **7:22**

**NARRATION:**  
_Research published in 2025 by Elaine Hoan and Geoff MacDonald examined 5,941 single adults. The researchers found that, on average, single women reported greater satisfaction with their relationship status and life satisfaction than single men in the study._

**VISUAL PURPOSE:** Research: a study of 5,941 single adults (Hoan & MacDonald).

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A university psychology research office in the evening: a researcher in her forties (not a real person) reviews printed survey results and abstract bar charts spread across a desk, a laptop and a mug beside them, a bookshelf of journals behind. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: focused, analytical. Camera: medium shot over the desk, the researcher on the left third; 50mm, shallow depth of field, papers in the foreground soft. Lighting: warm desk lamp with cool window dusk light. Colour and atmosphere: warm amber and cool blue. Storytelling detail: evidence-based: we are looking at data, not opinions. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Must NOT resemble any real, identifiable person; no readable text or numbers on papers or screen.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot over the desk, the researcher on the left third; 50mm, shallow depth of field, papers in the foreground soft.

**LIGHTING AND COLOUR:** Warm desk lamp with cool window dusk light. Warm amber and cool blue.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; must NOT resemble any real, identifiable person; no readable text or numbers on papers or screen.

#### SHOT NUMBER: 45

**FILENAME:** `shot_45.jpg` · starts at **7:43**

**NARRATION:**  
_But this does not establish that all women are happier single, or that being single is better than being partnered. Other research has found that single adults can experience lower average life satisfaction, partly associated with differences in social support and negative treatment from others. This tells us something important._

**VISUAL PURPOSE:** Findings are averages, not universal rules; other research shows the opposite pattern.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits on her sofa at night reading a research article on a tablet, legs tucked under her, brow slightly furrowed in thought, a cup of tea on the side table. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an oversized dark charcoal knit sweater (exactly as in the reference image). Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: thoughtful, weighing ideas. Camera: medium shot, Maya on the left third; 50mm, shallow depth of field. Lighting: tablet glow on her face plus a warm floor lamp. Colour and atmosphere: cool blue screen light against warm amber. Storytelling detail: nuance: the answer is not simple. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable screen text. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W1**: an oversized dark charcoal knit sweater (exactly as in the reference image). Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium shot, Maya on the left third; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Tablet glow on her face plus a warm floor lamp. Cool blue screen light against warm amber.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W1; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable screen text.

#### SHOT NUMBER: 46

**FILENAME:** `shot_46.jpg` · starts at **8:06**

**NARRATION:**  
_Happiness is influenced by more than whether someone has a romantic partner. Friendships, emotional support, financial security, meaningful activities, personal values and the quality of relationships all matter._

**VISUAL PURPOSE:** Happiness depends on friendships, support, security and meaning.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. A group of six friends of mixed genders in their thirties share a long dinner outdoors in a garden under warm string lights, passing dishes, laughing. Maya is among them, mid-laugh. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a loose oatmeal-coloured linen shirt with sleeves rolled up. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: warm, joyful connection. Camera: wide shot along the table at eye level; 35mm, moderate depth of field. Lighting: warm string lights at dusk, candles on the table. Colour and atmosphere: warm golds against a deep blue dusk sky. Storytelling detail: connection is what matters. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W5**: a loose oatmeal-coloured linen shirt with sleeves rolled up. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot along the table at eye level; 35mm, moderate depth of field.

**LIGHTING AND COLOUR:** Warm string lights at dusk, candles on the table. Warm golds against a deep blue dusk sky.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W5; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 47

**FILENAME:** `shot_47.jpg` · starts at **8:19**

**NARRATION:**  
_The real question may not be whether someone is single or married. It may be whether the life they are living meets their emotional and psychological needs._

**VISUAL PURPOSE:** The real question: whether the life someone lives meets their emotional and psychological needs.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits cross-legged on a yoga mat by a large window at sunrise, eyes closed, hands resting on her knees, plants around her, the city soft in the distance. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a loose oatmeal-coloured linen shirt with sleeves rolled up. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: deeply peaceful, eyes closed, slight smile. Camera: medium-wide shot in profile, window light filling the frame; 50mm, shallow depth of field. Lighting: soft golden sunrise backlight with gentle fill. Colour and atmosphere: soft golds and pale blues. Storytelling detail: inner well-being, whatever the relationship status. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Natural hands and fingers resting on knees. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W5**: a loose oatmeal-coloured linen shirt with sleeves rolled up. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium-wide shot in profile, window light filling the frame; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Soft golden sunrise backlight with gentle fill. Soft golds and pale blues.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W5; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; natural hands and fingers resting on knees.

### Chapter 7: Is Singlehood a Choice?

#### SHOT NUMBER: 48

**FILENAME:** `shot_48.jpg` · starts at **8:31**

**NARRATION:**  
_Not every person who is single has made the same decision. Some actively prefer being single._

**VISUAL PURPOSE:** Not every single person made the same decision; some actively prefer it.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya walks confidently barefoot along the edge of the waves on a wide sandy beach at sunset, the wind lifting loose curls, the sun low on the horizon behind her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: confident, free, a relaxed smile. Camera: wide shot, Maya on the left third walking towards frame right, long reflections on the wet sand; 35mm, deep focus. Lighting: golden-hour backlight with a warm rim on her hair. Colour and atmosphere: warm orange, pink and gold with deep blue sea. Storytelling detail: the original script visual: walking confidently along a beach at sunset. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W7**: a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot, Maya on the left third walking towards frame right, long reflections on the wet sand; 35mm, deep focus.

**LIGHTING AND COLOUR:** Golden-hour backlight with a warm rim on her hair. Warm orange, pink and gold with deep blue sea.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W7; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 49

**FILENAME:** `shot_49.jpg` · starts at **8:41**

**NARRATION:**  
_Some are open to relationships but haven’t met someone compatible._

**VISUAL PURPOSE:** Some are open to relationships but haven't met someone compatible.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits alone at a café window on a rainy afternoon, watching raindrops on the glass and people with umbrellas outside, a cup of coffee between her hands. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: open, hopeful, gently wistful. Camera: medium close-up through the rain-speckled glass from outside; 85mm, shallow depth of field, raindrops sharp in the foreground. Lighting: soft overcast daylight, warm café light inside. Colour and atmosphere: cool rainy blues with a warm interior glow. Storytelling detail: open to love, without needing it. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W4**: an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium close-up through the rain-speckled glass from outside; 85mm, shallow depth of field, raindrops sharp in the foreground.

**LIGHTING AND COLOUR:** Soft overcast daylight, warm café light inside. Cool rainy blues with a warm interior glow.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W4; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 50

**FILENAME:** `shot_50.jpg` · starts at **8:46**

**NARRATION:**  
_Others may want companionship but face personal, social or practical circumstances that make relationships difficult. These experiences should not be treated as identical._

**VISUAL PURPOSE:** Others want companionship but face circumstances that make it difficult (for example, caregiving).

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A woman in her early forties helps her elderly father, seated in an armchair, with a cup of tea in a modest, warmly lit home; she kneels beside him with a tired but loving smile. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: tender, tired, devoted. Camera: medium shot, the two of them together; 50mm, shallow depth of field. Lighting: warm late-afternoon window light. Colour and atmosphere: soft, warm, muted. Storytelling detail: practical circumstances, shown with dignity. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium shot, the two of them together; 50mm, shallow depth of field.

**LIGHTING AND COLOUR:** Warm late-afternoon window light. Soft, warm, muted.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 51

**FILENAME:** `shot_51.jpg` · starts at **8:58**

**NARRATION:**  
_Choosing singlehood is different from being unable to find a relationship. And being open to love is different from believing that life cannot be meaningful without it._

**VISUAL PURPOSE:** Choosing singlehood is different from being unable to find a relationship.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya sits on the sand watching the waves at golden hour, seen from behind, arms loosely around her knees, the sun low over the sea. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: serene; seen from behind. Camera: wide shot from behind, Maya on the right third, horizon on the upper third; 35mm, deep focus. Lighting: warm golden-hour backlight, glittering sea. Colour and atmosphere: warm golds and soft blues. Storytelling detail: a choice, made calmly. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W7**: a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot from behind, Maya on the right third, horizon on the upper third; 35mm, deep focus.

**LIGHTING AND COLOUR:** Warm golden-hour backlight, glittering sea. Warm golds and soft blues.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W7; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 52

**FILENAME:** `shot_52.jpg` · starts at **9:08**

**NARRATION:**  
_A healthy perspective allows people to change their minds. Someone who enjoys being single today may want a relationship in the future._

**VISUAL PURPOSE:** People can change their minds: someone single today may want a relationship in the future.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Silhouette of a couple holding hands at the water's edge on a distant beach at dusk, small in the frame, a soft purple-orange sky above. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: silhouettes only. Camera: extreme wide shot, the couple small at the centre-right; 50mm, deep focus. Lighting: dusk afterglow backlight. Colour and atmosphere: purple, rose and orange gradients. Storytelling detail: possibility, not pressure. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Extreme wide shot, the couple small at the centre-right; 50mm, deep focus.

**LIGHTING AND COLOUR:** Dusk afterglow backlight. Purple, rose and orange gradients.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 53

**FILENAME:** `shot_53.jpg` · starts at **9:17**

**NARRATION:**  
_Someone who is happily married may also value substantial independence and personal space. There is no need to turn either choice into a permanent rule for everyone._

**VISUAL PURPOSE:** Happily married people may also value independence and personal space.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. A happily married couple in their forties in the same sunny living room, each absorbed in their own activity: the wife painting at an easel by the window, the husband reading in an armchair, sharing a brief smile across the room. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: content, comfortable, affectionate glance. Camera: wide shot showing both in the room with space between them; 35mm, moderate depth of field. Lighting: soft natural daylight. Colour and atmosphere: warm, airy neutrals. Storytelling detail: togetherness and independence can coexist. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. No readable book text.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Wide shot showing both in the room with space between them; 35mm, moderate depth of field.

**LIGHTING AND COLOUR:** Soft natural daylight. Warm, airy neutrals.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; readable book text.

### Conclusion

#### SHOT NUMBER: 54

**FILENAME:** `shot_54.jpg` · starts at **9:29**

**NARRATION:**  
_Perhaps the most important lesson is this: A woman’s life should not be measured by whether she has a husband._

**VISUAL PURPOSE:** The most important lesson.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya stands on a grassy hilltop watching the sunset, seen from behind, the wind moving the grass and her loose curls, a vast glowing sky and distant hills ahead of her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: seen from behind; still and peaceful. Camera: wide shot, Maya on the left third, horizon on the lower third; 35mm, deep focus. Lighting: warm sunset backlight with a golden rim around her silhouette. Colour and atmosphere: deep orange, rose and gold sky. Storytelling detail: the original script visual: watching the sunset from a hilltop. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W7**: a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot, Maya on the left third, horizon on the lower third; 35mm, deep focus.

**LIGHTING AND COLOUR:** Warm sunset backlight with a golden rim around her silhouette. Deep orange, rose and gold sky.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W7; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 55

**FILENAME:** `shot_55.jpg` · starts at **9:40**

**NARRATION:**  
_Marriage can be beautiful. Love can be meaningful._

**VISUAL PURPOSE:** Marriage can be beautiful. Love can be meaningful.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. An elderly couple in their seventies sit close together on a wooden bench on a hillside at sunset, laughing softly, her hand resting on his arm. Important: this shot does not show Maya. Ignore any reference image earlier in this chat. Every woman in this image is a different fictional person who must not resemble Maya: a clearly different face, no dark curly pinned-up hair, no gold hoop earrings and none of Maya's outfits. Expression and body language: lifelong tenderness. Camera: medium-wide shot from the side, the sunset behind them; 85mm, shallow depth of field. Lighting: warm sunset backlight with soft fill. Colour and atmosphere: warm golds and roses. Storytelling detail: honouring love sincerely before the final point. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Natural, aged hands.
```

**CHARACTER CONTINUITY:** Maya does not appear. Supporting characters are fictional and must not look like Maya, so the audience does not mistake them for her.

**CAMERA AND COMPOSITION:** Medium-wide shot from the side, the sunset behind them; 85mm, shallow depth of field.

**LIGHTING AND COLOUR:** Warm sunset backlight with soft fill. Warm golds and roses.

**NEGATIVE INSTRUCTIONS:** Avoid any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs; natural, aged hands.

#### SHOT NUMBER: 56

**FILENAME:** `shot_56.jpg` · starts at **9:44**

**NARRATION:**  
_And choosing to remain single can also be a fulfilling way to live. What matters is whether a person feels respected, connected, secure and comfortable with the choices she makes._

**VISUAL PURPOSE:** Choosing to remain single can also be a fulfilling way to live.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Close-up of Maya on the hilltop in golden sunset light, a serene, contented smile, loose curls moving in the breeze. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: serene, fulfilled, eyes softly looking towards the horizon. Camera: close-up, Maya on the right third; 85mm, very shallow depth of field, golden bokeh. Lighting: warm sunset key light with a glowing hair rim. Colour and atmosphere: rich gold and warm skin tones. Storytelling detail: the emotional peak of the film. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W7**: a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Close-up, Maya on the right third; 85mm, very shallow depth of field, golden bokeh.

**LIGHTING AND COLOUR:** Warm sunset key light with a glowing hair rim. Rich gold and warm skin tones.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W7; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 57

**FILENAME:** `shot_57.jpg` · starts at **9:55**

**NARRATION:**  
_Because a meaningful life is not defined by following a particular timeline. It is defined by discovering what genuinely matters to you._

**VISUAL PURPOSE:** A meaningful life is not defined by a timeline but by what matters to you.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya stands on the hilltop facing the sunset with her arms slightly open and palms relaxed, seen from behind, a wide sky of gold and rose. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: seen from behind; open, free posture. Camera: wide shot, Maya centred, horizon on the lower third; 35mm, deep focus. Lighting: sunset backlight, gentle lens flare. Colour and atmosphere: gold, rose and soft violet. Storytelling detail: freedom, not defiance. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W7**: a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Wide shot, Maya centred, horizon on the lower third; 35mm, deep focus.

**LIGHTING AND COLOUR:** Sunset backlight, gentle lens flare. Gold, rose and soft violet.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W7; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 58

**FILENAME:** `shot_58.jpg` · starts at **10:04**

**NARRATION:**  
_And perhaps the better question isn’t: “Why is she still single?” Perhaps it is: “Is she happy with the life she has chosen?”_

**VISUAL PURPOSE:** The better question: is she happy with the life she has chosen?

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Medium close-up of Maya on the hilltop at dusk turning towards the camera with a gentle, genuine smile, the last light glowing behind her. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: warm, genuinely happy, direct eye contact. Camera: medium close-up, Maya centred; 85mm, very shallow depth of field. Lighting: soft dusk backlight with gentle warm fill. Colour and atmosphere: soft gold fading into blue dusk. Storytelling detail: the answer to the film's question, in her face. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W7**: a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Medium close-up, Maya centred; 85mm, very shallow depth of field.

**LIGHTING AND COLOUR:** Soft dusk backlight with gentle warm fill. Soft gold fading into blue dusk.

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W7; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

#### SHOT NUMBER: 59

**FILENAME:** `shot_59.jpg` · starts at **10:13**

**NARRATION:**  
_This is CS Vault. Explore the psychology behind everyday human behaviour._

**VISUAL PURPOSE:** Closing shot under 'This is CS Vault…', leading into the end screen.

**IMAGE GENERATION PROMPT:**

```text
Photorealistic cinematic documentary still in 16:9 widescreen landscape format. Use the attached reference image of Maya (shot_00) for her identity. Maya walks down a winding hillside path at dusk towards a distant city glittering with lights, seen from behind, small in a vast landscape. Maya is a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. She is wearing a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Keep her face, hairstyle, skin tone, age and body proportions identical to the reference image. Expression and body language: seen from behind; relaxed, unhurried walk. Camera: extreme wide shot, Maya small on the lower-right third, path leading towards the city; 35mm, deep focus. Lighting: blue-hour ambience with warm city lights. Colour and atmosphere: deep blue and teal with gold city lights (CS Vault palette). Storytelling detail: the film ends where it began: the city, her life, her choice. Compose for a 16:9 video frame: keep faces and key action inside the central 80% of the image with comfortable headroom, because the edit crops slightly and adds slow zooms and pans. Photorealistic cinematic documentary photography, 16:9 widescreen composition for a 1920x1080 video. Natural skin texture, realistic anatomy and hands, believable natural expressions, professional film lighting, cinematic depth of field, rich but natural film colour grade with warm highlights and deep blue-black shadows. Avoid: No text, letters, numbers, signs, logos or watermarks. No collage or split image. No cartoon, illustration, anime, CGI or plastic-looking skin. No distorted faces, extra or fused fingers, extra limbs or warped objects. Do not change Maya's face, hair or age.
```

**CHARACTER CONTINUITY:** Maya, identical to `shot_00.jpg`. Wardrobe **W7**: a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers. Gold hoop earrings always.

**CAMERA AND COMPOSITION:** Extreme wide shot, Maya small on the lower-right third, path leading towards the city; 35mm, deep focus.

**LIGHTING AND COLOUR:** Blue-hour ambience with warm city lights. Deep blue and teal with gold city lights (CS Vault palette).

**NEGATIVE INSTRUCTIONS:** Avoid identity drift (a different face, hair texture, skin tone or age from shot_00); clothing other than wardrobe W7; any text, letters, signs, logos or watermarks; collage or split-image layouts; cartoon, CGI, illustration or plastic-looking skin; distorted faces, extra or fused fingers, extra limbs.

## 4. Character continuity guide

**Maya (fixed in every shot):** a South Asian woman in her mid-thirties with thick dark curly hair loosely pinned up with a few loose curls framing her face, warm brown skin, defined dark eyebrows, natural makeup and small gold hoop earrings. Slim build, average height, natural posture. Calm, intelligent and warm, never glamorous or model-like.

| Wardrobe | Outfit | Shots |
|---|---|---|
| W1 | an oversized dark charcoal knit sweater (exactly as in the reference image) | 00, 01, 29, 31, 45 |
| W2 | a deep emerald-green silk kurta with fine gold embroidery at the neckline | 02, 03, 04, 05, 06, 10, 11, 14 |
| W3 | a tailored navy blazer over a cream silk blouse, hair pinned in a neat low bun | 13, 15, 35, 36, 37 |
| W4 | an olive-green utility jacket over a plain white T-shirt, dark jeans and a small brown leather backpack | 16, 17, 18, 21, 38, 40, 43, 49 |
| W5 | a loose oatmeal-coloured linen shirt with sleeves rolled up | 19, 22, 26, 27, 41, 46, 47 |
| W6 | a camel wool coat over a cream knit top, with a soft cream scarf | 32, 33, 34 |
| W7 | a white linen shirt with rolled sleeves and rust-orange wide-leg linen trousers | 48, 51, 54, 56, 57, 58, 59 |

- One outfit per sequence, so the same day never changes clothes mid-scene.
- Gold hoop earrings in every Maya shot. Hair pinned up (a neat low bun for W3), with loose curls framing her face outdoors in the wind.
- No wedding ring and no partner beside Maya. Her romantic status is never shown as "missing"; she is simply complete.
- Recurring supporting characters: none. Each non-Maya shot uses new, distinct fictional people.

## 5. Filename and shot mapping

| File | Starts at | Section | Maya | Wardrobe | Purpose |
|---|---|---|---|---|---|
| `shot_00.jpg` | 0:09 | Introduction | yes | W1 | Introduce Maya: a self-assured woman in her thirties, alone but at ease, looking out at a busy city. Establishes the film's look. |
| `shot_01.jpg` | 0:13 | Introduction | yes | W1 | Show her full independent life: career, income, interests, travel, time alone. |
| `shot_02.jpg` | 0:22 | Introduction | yes | W2 | The family gathering where the question always comes. |
| `shot_03.jpg` | 0:27 | Introduction | yes | W2 | The question: "When are you getting married?" |
| `shot_04.jpg` | 0:31 | Introduction | yes | W2 | She smiles, changes the subject and carries on. |
| `shot_05.jpg` | 0:35 | Introduction | yes | W2 | The real question: what if she genuinely doesn't want to marry, and has chosen this life? |
| `shot_06.jpg` | 0:44 | Introduction | yes | W2 | Set up the film's question: the psychology behind choosing to remain single. |
| `shot_07.jpg` | 1:02 | Society’s Expectations | — | — | Marriage presented for generations as the natural milestone. |
| `shot_08.jpg` | 1:12 | Society’s Expectations | — | — | Growing up, girls hear that one day they will marry and settle down. |
| `shot_09.jpg` | 1:18 | Society’s Expectations | — | — | Expectations so familiar that people rarely question them. |
| `shot_10.jpg` | 1:23 | Society’s Expectations | yes | W2 | When a woman reaches a certain age without a partner, others assume something is missing. |
| `shot_11.jpg` | 1:37 | Society’s Expectations | yes | W2 | These assumptions overlook something important. |
| `shot_12.jpg` | 1:44 | Society’s Expectations | — | — | Some women find deep meaning in marriage and motherhood (left half of a split screen). |
| `shot_13.jpg` | 1:44 | Society’s Expectations | yes | W3 | Other women find meaning in professional achievement and personal freedom (right half of a split screen). |
| `shot_14.jpg` | 2:01 | Society’s Expectations | yes | W2 | Living by her own values rather than other people's expectations. |
| `shot_15.jpg` | 2:11 | The Value of Independence | yes | W3 | Independence as a value: Maya at work. |
| `shot_16.jpg` | 2:24 | The Value of Independence | yes | W4 | Control over everyday decisions: choosing where to live. |
| `shot_17.jpg` | 2:39 | The Value of Independence | yes | W4 | Autonomy: a sense of choice and ownership over one's actions (visual metaphor). |
| `shot_18.jpg` | 2:46 | The Value of Independence | yes | W4 | Organising life around her own priorities: travelling alone. |
| `shot_19.jpg` | 2:52 | The Value of Independence | yes | W5 | Pursuing education, building businesses, investing in personal interests. |
| `shot_20.jpg` | 3:02 | The Value of Independence | — | — | Relationships do not necessarily take away independence; healthy ones support growth. |
| `shot_21.jpg` | 3:11 | The Value of Independence | yes | W4 | Independence as part of her identity, not a temporary phase. |
| `shot_22.jpg` | 3:29 | Emotional Peace and Relationship Quality | yes | W5 | Emotional well-being: a peaceful morning. |
| `shot_23.jpg` | 3:36 | Emotional Peace and Relationship Quality | — | — | What a relationship can offer: companionship, affection, belonging. |
| `shot_24.jpg` | 3:42 | Emotional Peace and Relationship Quality | — | — | But the quality of a relationship matters: conflict and distance. |
| `shot_25.jpg` | 4:03 | Emotional Peace and Relationship Quality | — | — | Not a rejection of love: a preference for peace (still life). |
| `shot_26.jpg` | 4:14 | Emotional Peace and Relationship Quality | yes | W5 | Being alone is not the same as feeling lonely. |
| `shot_27.jpg` | 4:23 | Emotional Peace and Relationship Quality | yes | W5 | Close friends and community: a rich social life. |
| `shot_28.jpg` | 4:30 | Emotional Peace and Relationship Quality | — | — | Someone can be in a relationship and still feel lonely. |
| `shot_29.jpg` | 4:43 | Past Experiences and Personal Boundaries | yes | W1 | Past experiences shape how people approach relationships. |
| `shot_30.jpg` | 5:00 | Past Experiences and Personal Boundaries | — | — | Watching people close to them struggle in unhappy marriages. |
| `shot_31.jpg` | 5:04 | Past Experiences and Personal Boundaries | yes | W1 | Experience makes her more careful and clear about her boundaries. |
| `shot_32.jpg` | 5:18 | Past Experiences and Personal Boundaries | yes | W6 | Some decide not to pursue romantic relationships at all, and step forward. |
| `shot_33.jpg` | 5:23 | Past Experiences and Personal Boundaries | yes | W6 | Not every single woman has experienced heartbreak or trauma. |
| `shot_34.jpg` | 5:39 | Past Experiences and Personal Boundaries | yes | W6 | Being single is not a sign of damage; sometimes it is simply a preference. |
| `shot_35.jpg` | 5:51 | Career, Identity and Personal Goals | yes | W3 | Career and personal ambition as important parts of life. |
| `shot_36.jpg` | 6:09 | Career, Identity and Personal Goals | yes | W3 | Goals require time, energy and difficult decisions. |
| `shot_37.jpg` | 6:13 | Career, Identity and Personal Goals | yes | W3 | Prioritising a career opportunity in another city or country. |
| `shot_38.jpg` | 6:19 | Career, Identity and Personal Goals | yes | W4 | Investing in education and personal development. |
| `shot_39.jpg` | 6:25 | Career, Identity and Personal Goals | — | — | Relationships and ambition can coexist: many people balance both. |
| `shot_40.jpg` | 6:36 | Career, Identity and Personal Goals | yes | W4 | There is no universal timeline (visual metaphor). |
| `shot_41.jpg` | 6:48 | Career, Identity and Personal Goals | yes | W5 | Her identity is built on many things beyond relationships: artist, entrepreneur, explorer. |
| `shot_42.jpg` | 7:06 | What Does Psychology Say about Happiness? | — | — | Are single women happier than married women? (left half of a split screen: a happy couple) |
| `shot_43.jpg` | 7:06 | What Does Psychology Say about Happiness? | yes | W4 | Right half of the split screen: a single woman enjoying time with friends. |
| `shot_44.jpg` | 7:22 | What Does Psychology Say about Happiness? | — | — | Research: a study of 5,941 single adults (Hoan & MacDonald). |
| `shot_45.jpg` | 7:43 | What Does Psychology Say about Happiness? | yes | W1 | Findings are averages, not universal rules; other research shows the opposite pattern. |
| `shot_46.jpg` | 8:06 | What Does Psychology Say about Happiness? | yes | W5 | Happiness depends on friendships, support, security and meaning. |
| `shot_47.jpg` | 8:19 | What Does Psychology Say about Happiness? | yes | W5 | The real question: whether the life someone lives meets their emotional and psychological needs. |
| `shot_48.jpg` | 8:31 | Is Singlehood a Choice? | yes | W7 | Not every single person made the same decision; some actively prefer it. |
| `shot_49.jpg` | 8:41 | Is Singlehood a Choice? | yes | W4 | Some are open to relationships but haven't met someone compatible. |
| `shot_50.jpg` | 8:46 | Is Singlehood a Choice? | — | — | Others want companionship but face circumstances that make it difficult (for example, caregiving). |
| `shot_51.jpg` | 8:58 | Is Singlehood a Choice? | yes | W7 | Choosing singlehood is different from being unable to find a relationship. |
| `shot_52.jpg` | 9:08 | Is Singlehood a Choice? | — | — | People can change their minds: someone single today may want a relationship in the future. |
| `shot_53.jpg` | 9:17 | Is Singlehood a Choice? | — | — | Happily married people may also value independence and personal space. |
| `shot_54.jpg` | 9:29 | Conclusion | yes | W7 | The most important lesson. |
| `shot_55.jpg` | 9:40 | Conclusion | — | — | Marriage can be beautiful. Love can be meaningful. |
| `shot_56.jpg` | 9:44 | Conclusion | yes | W7 | Choosing to remain single can also be a fulfilling way to live. |
| `shot_57.jpg` | 9:55 | Conclusion | yes | W7 | A meaningful life is not defined by a timeline but by what matters to you. |
| `shot_58.jpg` | 10:04 | Conclusion | yes | W7 | The better question: is she happy with the life she has chosen? |
| `shot_59.jpg` | 10:13 | Conclusion | yes | W7 | Closing shot under 'This is CS Vault…', leading into the end screen. |

## 6. Visual quality-control checklist (check each image before saving)

- [ ] Landscape orientation; the subject sits inside the central 80% with headroom.
- [ ] Maya matches shot_00: face shape, eyes, eyebrows, curly dark hair, skin tone, age, gold hoops.
- [ ] Correct wardrobe code for the shot (see section 4).
- [ ] Hands: five fingers each, natural joints, no fused or extra fingers. Regenerate if in doubt.
- [ ] Faces: symmetrical eyes, natural teeth, no waxy or plastic skin.
- [ ] No readable text anywhere (signs, screens, books, papers), no logos, no watermarks.
- [ ] Not a collage, and no split image inside a single picture.
- [ ] Lighting and mood match the prompt (warm, cool or golden), so neighbouring shots cut together smoothly.
- [ ] Saved with the exact file name (`shot_NN.jpg`) in the images folder. PNG or WEBP with the same name also works.
- [ ] After all 60 are saved, run the render. It lists any missing file names before it starts.

## 7. Ambiguities and production risks

- **Image size.** ChatGPT produces 3:2 landscape images (for example 1536×1024), not true 16:9. The pipeline crops the top and bottom slightly and scales to 1920×1080. The prompts keep subjects central to allow for this. Upscaling from 1536 px is mild, but the sharpest results come from the largest download ChatGPT offers.
- **Identity drift.** ChatGPT keeps a character fairly well only inside one chat with the reference attached. Generate all Maya shots in one conversation and compare each against shot_00. Regenerate when the face drifts. Back views and silhouettes (06, 18, 33, 48, 51, 54, 57, 59) reduce the risk.
- **Split-screen shots ("Split-screen showing a happy couple … and a single woman …").** The script asks for a split screen, but a generated collage looks artificial and breaks the no-collage rule. Recommended interpretation: two separate photos (42 and 43) placed side by side in the edit with a thin gold divider. The same treatment is used for the marriage-or-career beat (12 and 13).
- **Research visual (shot 44).** The narration names real researchers (Hoan & MacDonald). Showing them would be inaccurate and could mislead, so the shot shows a fictional researcher and abstract, unreadable data.
- **Fact note (no narration change made).** The Hoan & MacDonald paper (Social Psychological and Personality Science, 5,941 single adults) was published online in late 2024, and the narration says "published in 2025". The sample size and findings match the narration. If you want it exact, change it to "Research by Elaine Hoan and Geoff MacDonald examined…". The narration has not been changed.
- **Cultural setting.** The lead and settings are South Asian and the city is a modern Indian city, matching your reference image. The family and wedding scenes (02–14) depend on this. If the channel targets a global audience, the non-Maya scenes can be made more mixed without breaking continuity.
- **Sensitive beats.** Conflict, unhappy-marriage and caregiving shots (24, 28, 30, 50) are deliberately quiet and dignified: no shouting, tears or villains, in keeping with the script's balanced tone.
- **Hands and detail shots (03, 16, 31, 35, 41, 47, 55)** are the most likely to show anatomy errors. Check these first.
- **Pacing.** A few shots stay on screen for up to about 22 seconds (44 and 45 under the research paragraphs; 06 and 35 include a title or chapter card). The edit re-frames them with a second Ken Burns move every 10 seconds, so the picture keeps moving.
