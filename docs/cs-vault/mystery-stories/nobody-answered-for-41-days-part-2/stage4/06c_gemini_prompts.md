# Part 2 · Stage 4a — Gemini review and prompts (7 Dec 2026)

You now generate the references in **Gemini**, not ChatGPT. This file adds two things:
1. The review of the first Gemini candidate for REF_MEERA_PHOTO.
2. Gemini-ready versions of the three remaining reference prompts.

The prompts are the approved prompts from `06_reference_assets.md`. Their design, continuity and AVOID lists are unchanged. Only three things were adapted for Gemini:
- **The attached images are listed by upload order.** Gemini doesn't reliably see filenames, so each prompt says "Image 1 = …".
- **No quoted panel labels.** Words like 'before' and 'after' are removed, so Gemini doesn't print them as captions.
- **The resolution line** asks for "1920x1080 or larger".

Nothing in the Stage 3 documents (`03`, `04`, `05`, `_build/`) has changed.

**Generated images:** none by me. The only image so far is your Gemini candidate, kept for the record as `candidates/REF_MEERA_PHOTO_gemini_v1.webp`.

---

## 1. REF_MEERA_PHOTO: review of Gemini candidate v1

**File:** 2000 × 1116 WebP, ratio 1.79, slightly wider than 16:9 (1.78).

| Check | Result |
|---|---|
| Clothing | ✅ Dusty-maroon cotton kurta, long sleeves, matching dupatta over both shoulders. Fully covered and modest. |
| Hair, age, skin, family resemblance | ✅ About 30, medium-brown skin, dark hair loosely tied with strands falling forward. It reads as Ira's sister next to REF_IRA and S28. P14's narration ("Hair undone") fits. |
| Baby | ✅ A convincing newborn, fully wrapped in cream. |
| **Baby's thread vs S17** | ✅ **Good match.** A thin twisted red-and-white cord, the same scale and barber-pole twist as Ira's bracelet in S17 and REF_IRA. It also works for P15's macro and match-cut. |
| Room | ✅ Modest home, printed bedsheet, warm bedside lamp, steel tumbler, folded towel, faded walls. The slightly messy bed fits P14 ("slightly messy room"). |
| Photographic style | ⚠️ Acceptable. Warmer and more "filmic" than a phone snapshot (shallow focus, strong lamp glow), and the walls are more stained than "modest". The window shows grey daylight rather than a blue-to-orange dusk. None of this breaks continuity. |
| **Meera's face** | ❌ **Too visible.** Her three-quarter profile (eye, nose, lips) is clear and fairly well lit. The faceless rule says faces stay soft, obscured or not clearly identifiable, and P14 pushes in on this photo full frame. |
| **Extra thread on Meera's wrist** | ❌ Meera also wears an identical red-and-white thread, on her right wrist. That breaks your "no extra jewellery" rule. It also muddies P15: the macro would show two threads, and the story's thread belongs to Ira and the baby. (A small ear stud is also visible. It's minor, and Ira wears one too, so I'd allow it.) |
| **Framed family photo** | ❌ A framed photo of three people with faces stands on the headboard shelf, and another frame is at the top-left. That breaks "No other people". It would also invite questions (Appa? Amma? Ira?) during P14's push-in. |
| Baby's face | ⚠️ In profile, not turned away as asked. A newborn's profile doesn't strictly break the faceless rule, but turning it further away would be safer. |
| **Gemini watermark** | ❌ A visible sparkle icon at the bottom right. It must be removed. I can crop it out when the file is finalised; no generation is needed for that. |
| As the small print on the bunk wall | ✅ Works well. At print size it reads instantly: a maroon figure, a cream bundle and warm lamp light, which contrasts clearly with the cold station wall. |

### Verdict: not approved yet; close

The thread, the clothing, the resemblance and the room are right. Four fixes are needed: Meera's face, the extra thread, the framed photos and the watermark. The first three can be done by **editing this image in the same Gemini chat**, which keeps the parts that are already right. Send each instruction separately, and check after each that the baby's thread hasn't changed.

**Edit 1: remove the framed photos.**
```
Edit this image: remove the framed family photograph standing on the headboard shelf and the picture frame at the top-left of the wall. Replace them with plain faded wall and an empty shelf. Change nothing else.
```

**Edit 2: remove Meera's thread.**
```
Edit this image: remove the red-and-white thread from the mother's wrist, leaving her wrist bare. Keep the red-and-white thread on the baby's tiny wrist exactly as it is. Change nothing else.
```

**Edit 3: hide Meera's face more.**
```
Edit this image: the mother bends her head a little lower over the baby, and her loose hair falls forward across the side of her face, so that her eye, nose and mouth are hidden by hair and soft shadow. Her face should not be identifiable. Keep her clothing, pose, hands, the baby and the baby's wrist thread exactly as they are.
```

**Edit 4 (optional): the baby's face.**
```
Edit this image: turn the baby's head slightly towards the mother, so the baby's face is turned away from the camera and only the back and side of the head are visible. Keep everything else exactly as it is.
```

**Finishing, done by me after your approval, with no generation:** crop out the watermark and set the frame to 16:9. Cropping 2000 × 1116 to about 1840 × 1035 from the top-left, then scaling to 1920 × 1080, enlarges it by about 4%, which is invisible at this resolution. If the edited version comes back larger, I'll crop without enlarging. I'll save it as `stage4/references/REF_MEERA_PHOTO.webp` and report the final resolution.

**When you're happy with the edited image,** send it and say "approved". REF_WALL waits for that.

---

## How to use these prompts in Gemini

- **Start a new Gemini chat for each reference.** That keeps one image's details from leaking into the next.
- **Upload the listed images in the listed order,** then paste the prompt. The prompt refers to them as Image 1, Image 2 and so on.
- All files to upload are in `stage4/part1_sources/`. They are the byte-identical Part 1 originals.
- **Aspect ratio:** every prompt asks for 16:9. If Gemini returns something slightly off (like 2000 × 1116), that's fine: I crop and scale to exactly 1920 × 1080 during finishing.
- **Watermark:** Gemini adds a sparkle at the bottom right. I'll crop it out, so don't worry about it, but tell me if anything important lands in that corner.
- **Fixing details:** if a detail is wrong, use a short "Edit this image: … Change nothing else." follow-up in the same chat rather than regenerating from scratch.

---

## 2. REF_WALL: Ira's bunk-side wall (master)

> **ON HOLD.** Generate this only after REF_MEERA_PHOTO is approved. Image 5 must be the **approved, finished** REF_MEERA_PHOTO, not candidate v1.

**Upload, in this order:**
1. `S28.webp`: the wall as filmed, the canonical arrangement.
2. `S14.webp`: the wall as filmed, a second angle.
3. `S19.webp`: the bunk-room context and light.
4. `REF_MERIDIAN.webp`: the station interior materials.
5. `REF_MEERA_PHOTO`: the approved version.

**Target:** 16:9 landscape, 1920 × 1080 or larger.

**Prompt:**
```
FORMAT: 16:9 landscape image, 1920x1080 or larger. One single image containing two panels side by side, with no captions or labels.
ATTACHED IMAGES: Image 1 and Image 2 are frames from Part 1 showing Ira's bunk wall exactly as filmed. Image 3 is the bunk room. Image 4 is the station design reference. Image 5 is the photograph of Meera and her baby that gets pinned to the wall.
VISUAL STYLE: Photorealistic cinematic science-fiction film still, grounded near-future realism (worn, practical, lived-in hardware, like a real research station, not glossy), shot on a full-frame cinema camera with anamorphic lenses, shallow depth of field, subtle film grain, soft halation around light sources. Colour palette: cold blue-black shadows and blue-white ice, with a single warm amber accent from the station AI's ring light.
SUBJECT: An environment reference with two photorealistic panels side by side, both showing the same section of Ira's personal wall beside her bunk inside Outpost Meridian, in a flat-on medium close view: a quilted, diamond-stitched, silver-grey padded insulation panel in a riveted metal frame, slightly worn, with a small warm strip lamp at the upper left and the curved metal edge of a round hatch at the far left. Pinned to the padded panel with small domed metal magnet pins, from left to right: (1) a black-and-white ultrasound printout with a white border, slightly tilted; (2) the largest item, a printed beach photograph with a white border: two South Asian women seen from behind, sitting close together on the sand at the shoreline at sunset, both with dark hair tied up in loose buns, the woman on the left in a dark maroon top with her arm around the shoulders of the woman on the right in a loose off-white top; (3) a printed white paper wall calendar with a grid of small numbered day squares, one square in the third row circled in red marker; the calendar has no pencil marks and nothing hanging beside it. Match the arrangement, proportions, pins and circle position in Image 1 and Image 2 exactly, but with no hand in the frame. LEFT PANEL: exactly that. RIGHT PANEL: the identical wall, plus one new item: a small printed copy of the photograph in Image 5, pinned with one domed magnet pin directly over the red-circled square, covering the circle so that only a sliver of red shows at one edge. Soft warm light from the strip lamp, a faint amber edge from the station AI's ring light off-screen to the right.
CONTINUITY: Match Image 1 and Image 2 exactly for every item on the wall, and Image 3 and Image 4 for the bunk-room materials and light. The two women in the beach photo are seen from behind only; no faces. The printed photo in the right panel is a faithful small copy of Image 5, not a new picture. The calendar's numbers are small and soft, not legible.
AVOID: No readable text, letters or numbers anywhere. No captions, panel labels, titles or borders with writing. No logos, flags, watermarks or mission names. No robots, androids or humanoid AI. No aliens, monsters or weapons. No cartoon, anime or 3D-game look. No hands or people in this image. No pencil X marks or crosses on the calendar, no hanging pencil, no other photos or landscape prints on the wall.
```

**Continuity requirements (from the approved decisions):**
- The S14/S28 wall is canonical: ultrasound, then the beach photo (largest), then the printed white calendar, left to right.
- One red circle, in the third row. **No pencil crosses, no hanging pencil, no landscape prints** (Part 1 S16's version is not used).
- The sisters in the beach photo are seen from behind: maroon on the left, off-white on the right, hair in buns.
- In the right panel, Meera's photo covers the red circle, with only a sliver of red showing. This is the wall's state from P17 onwards.
- HALO is not in frame; only a faint amber edge of its light.

**Check before approving:**
- [ ] Two panels, identical except for Meera's photo; no captions or labels.
- [ ] The three items match S28/S14 in order, size, tilt and domed pins.
- [ ] The beach photo shows no faces.
- [ ] Calendar: printed white grid, one red circle in the third row, no crosses, no pencil; numbers not legible.
- [ ] The pinned print is recognisably *our* REF_MEERA_PHOTO (maroon figure, cream bundle, lamp), with a sliver of red visible.
- [ ] No hand, no people, no text, no amber except HALO's faint edge.
- [ ] Padded silver-grey wall, strip lamp at the upper left, hatch edge at the far left.

**Fallback if Gemini struggles with two matching panels:** generate the left panel alone as a single 16:9 image (delete the RIGHT PANEL sentence). Then, in the same chat: "Edit this image: pin a small printed copy of Image 5 with one domed magnet pin directly over the red-circled square, so only a sliver of red shows. Change nothing else." That gives two perfectly matching states. Send me both; it's the same reference, split into two files.

---

## 3. REF_RECORDER: the mission recorder

**Upload, in this order:**
1. `REF_MERIDIAN.webp`: station design and materials.
2. `REF_HALO.webp`: HALO's ring.
3. `S01.webp`: the console nook.
4. `S08.webp`: the console desk and its cabinets.

**Target:** 16:9 landscape, 1920 × 1080 or larger.

**Prompt:**
```
FORMAT: 16:9 landscape image, 1920x1080 or larger, cinematic composition with clear negative space. One single image containing three panels, with no captions or labels.
ATTACHED IMAGES: Image 1 is the station design reference. Image 2 is the station AI's amber ring light. Image 3 and Image 4 are frames from Part 1 showing the console nook and the steel console desk with its cabinets.
VISUAL STYLE: Photorealistic cinematic science-fiction film still, grounded near-future realism (worn, practical, lived-in hardware, like a real research station, not glossy), shot on a full-frame cinema camera with anamorphic lenses, shallow depth of field, subtle film grain, soft halation around light sources. Colour palette: cold blue-black shadows and blue-white ice, with a single warm amber accent from the station AI's ring light.
SUBJECT: A design reference board on a dark grey background with three photorealistic panels of the same object: the station's MISSION RECORDER, a hardware flight-data recorder. It is a black armoured unit the size of a shoebox (about 35 cm long, 18 cm deep, 15 cm tall): matte black scuffed metal, rounded heavily bolted corners, four heavy bolts fixing it to a steel bracket, a small fan grille on one side. Along the bottom of its front face run diagonal burnt-orange hazard stripes, the same burnt orange as the station trim and the EVA suit panels. On the front face: a small recessed monochrome status display, pale green-grey, showing only a few soft abstract bars (no characters); and a single round data port covered by a small domed translucent amber tamper seal with a thin wire loop through it. Panel 1 (left, largest): front three-quarter product view, soft neutral light. Panel 2 (top right): the recorder in place, bolted to the back wall of the kneehole UNDER the steel console desk from Image 3 and Image 4, seen from a low angle at floor level; the desk underside above, a cabinet unit beside it, cables running past; the station AI's amber ring from Image 2 glowing softly high in the background, out of focus. Panel 3 (bottom right): macro close-up of the amber tamper seal over the data port, catching the light.
CONTINUITY: Match the attached images exactly (Image 1, Image 2, Image 3 and Image 4) for the console desk, cabinets, floor grating, materials, lighting and the ring light. Worn and industrial: it has been there since the station was built.
AVOID: No readable text, letters or numbers anywhere (the display shows only soft abstract glowing bars). No captions or panel labels. No logos, flags, watermarks or mission names. No robots, androids or humanoid AI. No aliens, monsters or weapons. No cartoon, anime or 3D-game look. No people or hands at all in this image. No red lights; the only amber is the seal and the AI's ring.
```

**Continuity requirements:**
- It's the only new object in the station, and it sits under the **existing** S01/S08 desk. No new room or furniture.
- **Burnt orange** matches the station trim and the suit. **Amber** appears only on the seal and HALO's ring.
- **HALO** is a ring in a black housing only, out of focus.
- **Exactly one** data port under the seal. P44's climax (the pry bar against the seal) depends on it.

**Check before approving:**
- [ ] Black, armoured, shoebox-sized, four heavy bolts on a bracket, fan grille.
- [ ] Burnt-orange diagonal stripes along the bottom of the front.
- [ ] **One** round port under a domed translucent amber seal with a wire loop.
- [ ] Small pale green-grey display with abstract bars only; no characters.
- [ ] Panel 2's desk, cabinet and floor grating match S01/S08; the recorder is under the desk, at floor level.
- [ ] HALO is a ring only, soft and high in the background.
- [ ] No text, labels, people or red lights anywhere.

---

## 4. REF_HORIZON: Outpost Meridian to the horizon

**Upload, in this order:**
1. `REF_MERIDIAN.webp`: the canonical station exterior and proportions.
2. `S03.webp`: the Part 1 establishing shot, to copy the composition.
3. `S04.webp`: the dish and the Earth point.
4. `S27.webp`: the galley-window view that P54 will use.

**Target:** 16:9 landscape, 1920 × 1080 or larger.

**Prompt:**
```
FORMAT: 16:9 landscape image, 1920x1080 or larger, cinematic composition with clear negative space. One single image, no panels.
ATTACHED IMAGES: Image 1 is the station design reference. Image 2 is the Part 1 establishing shot whose composition this image follows. Image 3 shows the dish and the tiny pale-blue point of Earth. Image 4 shows the same exterior through the galley's round window.
VISUAL STYLE: Photorealistic cinematic science-fiction film still, grounded near-future realism (worn, practical, lived-in hardware, like a real research station, not glossy), shot on a full-frame cinema camera with anamorphic lenses, shallow depth of field, subtle film grain, soft halation around light sources. Colour palette: cold blue-black shadows and blue-white ice, with a single warm amber accent from the station AI's ring light; the gas giant in muted cream, ochre and rust bands.
SUBJECT: Exterior environment reference of Outpost Meridian on the frozen moon at night, after the repair: a wide, low, eye-level view across the ice towards the horizon, composed like Image 2. Middle distance, left of centre: the single white cylindrical habitat module (about 12 metres long) with burnt-orange end rings and small warm windows, frosted and scuffed, half-sunk into the ice, linked by a short tube to the small boxy fabrication shed; beside it, the 30-metre steel lattice relay mast topped by the 4-metre white parabolic dish. The dish is aimed up into the sky at a tiny pale-blue point of light (Earth), high in the upper middle of the frame. A red beacon on top of the mast and two tiny red marker lights on short posts in the ice near the module; no other lights anywhere. Foreground to horizon: a flat plain of cracked, frosted blue-white ice stretching away for kilometres and ending in a low, jagged line of ice ridges along the horizon. Sky: airless black with sharp stars, a small bright distant sun high in the upper left, and the huge banded gas giant (cream, ochre and rust bands) low on the horizon at the right, filling about a third of the sky. The stretch of horizon between the station and the gas giant is clean, dark and empty: no lights, no structures, nothing.
CONTINUITY: Match the attached images exactly (Image 1, Image 2, Image 3 and Image 4) for the module, shed, mast and dish proportions, the gas giant, the sun, the ice texture and the colour palette. The dish points up at Earth, as after the repair, not knocked sideways as during the storm.
AVOID: No readable text, letters or numbers anywhere. No logos, flags, watermarks or mission names. No robots, androids or humanoid AI. No aliens, monsters or weapons. No cartoon, anime or 3D-game look. No people or suits outside. No aurora. No vehicles, other buildings, beacons, lights or signals on the horizon.
```

**Continuity requirements:**
- The **repaired** station: the dish points **up** at Earth in every Part 2 exterior.
- Part 1's **jagged low ridge line** on the horizon, not a flat edge.
- Red lights **only** at the station: the mast beacon and two marker posts.
- **An empty horizon** between the station and the gas giant. P54's single faint **cold white-blue** blink is composited there in the edit. It must **not** be in this image.

**Check before approving:**
- [ ] Module, shed, mast and dish match REF_MERIDIAN/S03 in size and placement.
- [ ] The dish is aimed **up** at a tiny pale-blue point.
- [ ] Jagged low ridge line along the horizon.
- [ ] Gas giant low on the right; small sun at the upper left.
- [ ] Red lights only at the station; no other lights.
- [ ] **The horizon between the station and the planet is empty.** Look closely: Gemini sometimes adds a stray light or structure.
- [ ] No aurora, no people, no text.
- [ ] Nothing important in the bottom-right corner, where the watermark will be cropped.

---

## Order and dependencies

1. **REF_MEERA_PHOTO:** edit candidate v1 (section 1), then send it for approval.
2. **REF_WALL:** only after step 1 is approved, because it uses the approved image.
3. **REF_RECORDER.**
4. **REF_HORIZON.**

REF_RECORDER and REF_HORIZON don't depend on Meera's photo, so you can generate them while REF_MEERA_PHOTO is being fixed if you like. Approval still happens in this order. Scene prompts for the 38 new frames wait until all four references are approved.

---

## Review round 2 (7 Dec 2026): four Gemini candidates

Saved for the record in `candidates/`: `REF_MEERA_PHOTO_gemini_v2.webp` (1920 × 1080), `REF_WALL_gemini_v1.webp`, `REF_RECORDER_gemini_v1.webp` and `REF_HORIZON_gemini_v1.webp` (each 1672 × 941, the same size as Part 1's frames). **None is marked approved yet.**

### REF_MEERA_PHOTO v2: one fix left
| Check | Result |
|---|---|
| Face | ✅ Fixed. Hair and shadow now hide her eye, nose and mouth. |
| Framed photos | ✅ Removed. |
| Thread on Meera's wrist | ✅ Removed. |
| Clothing, resemblance, room | ✅ Unchanged from v1, all good. |
| **Baby's thread** | ❌ **Changed by the edits.** It is now a red band with white dots, like beads, not the thin twisted red-and-white cord of S17 that v1 had. That's your rule 1. |
| Baby's face | ⚠️ Still in profile (the optional edit). Acceptable. |
| Watermark | ⚠️ Partly visible at the right edge, bottom corner. I'll crop it out in finishing. |

**Fix (pick one):**
- **A, in Gemini:** attach S17 and send: `Edit this image: replace the band on the baby's tiny wrist with a thin twisted cord of red and white cotton threads spiralling together, exactly like the bracelet in the attached image. Change nothing else.`
- **B, done by me:** paste v1's baby wrist and thread (which matched S17) into v2. This is a pixel patch of your own two images, with no generation. I'd show you before and after.

### REF_WALL v1: panel A good; panel B must be redone
- **Panel A:** ✅ ultrasound, beach photo and calendar, in S28/S14 order, with domed pins, strip lamp, hatch edge and no hand. The beach photo follows S28 (the off-white sister's arm over the maroon sister's shoulders). Film canon wins over the prompt's wording, so that's correct. ⚠️ The red circle is in the **fourth** row (S28/S14: the **third**). ⚠️ The calendar's numbers are garbled but semi-legible; acceptable.
- **Panel B:** ❌ **The pinned print is not REF_MEERA_PHOTO.** Gemini invented a different picture: Meera standing, short sleeves, face partly visible, a white knit wrap, no lamp or bed. Expected, since it was made before Meera's photo was final.
- **Fix, after REF_MEERA_PHOTO is approved:** in a new chat, upload panel A on its own (I can crop it out for you) plus the approved REF_MEERA_PHOTO, and send: `Edit Image 1: move the red circle on the calendar up one row, to the third row. Then pin a small printed copy of Image 2 with one domed magnet pin directly over the red-circled square, so only a sliver of red shows at one edge. Change nothing else.` Keep the circle-move result as panel A and the pinned result as panel B.

### REF_RECORDER v1: recommended for approval
✅ Black, armoured, shoebox-sized, bolted to a bracket, fan grille. ✅ Burnt-orange diagonal stripes. ✅ **One** port under a domed amber seal with a wire loop. ✅ Pale green-grey display with abstract bars only. ✅ Panel 2: under the dark steel desk at floor level, cabinet beside it, floor grating, HALO's ring soft and high in the background. ✅ No text, people or red lights. No watermark visible.

### REF_HORIZON v1: recommended for approval
✅ Module with burnt-orange rings, the shed, the lattice mast and the dish in REF_MERIDIAN/S03 proportions. ✅ The dish is aimed up towards the pale-blue Earth at the upper middle. ✅ Jagged low ridge line. ✅ Banded gas giant low on the right, small sun at the upper left. ✅ Red mast beacon and two red marker posts only. ✅ **The horizon between the station and the gas giant is empty.** ✅ No aurora, people or text. ⚠️ Watermark sparkle at the bottom right, on plain ice; I'll crop it out.

### Resolution
Three candidates came in at 1672 × 941. That matches Part 1's frames, so it's consistent with the series, but it is below the 1920 × 1080 target. If Gemini's own download button gives you larger files, send those. Otherwise I'll scale to 1920 × 1080 in finishing, as Part 1's edit already did.

---

## Stage 4a approval status (7 Dec 2026): **all four references APPROVED**

| Reference | Status | Final file | Original kept as backup |
|---|---|---|---|
| REF_MEERA_PHOTO | ✅ **APPROVED** (7 Dec 2026) | `references/REF_MEERA_PHOTO_v2_thread_patch.webp` (1920 × 1080, lossless WebP) and `.png` (the same pixels) | `candidates/REF_MEERA_PHOTO_gemini_v1.webp`, `candidates/REF_MEERA_PHOTO_gemini_v2.webp` |
| REF_WALL | ✅ **APPROVED** (7 Dec 2026): ChatGPT board with the exact approved Meera photo composited into the print | `references/REF_WALL.webp` (1920 × 1080, lossless WebP, Lanczos upscale of the approved composite; no visual changes) | `references/REF_WALL_composite_v1.png` (approved composite, 1672 × 941), `candidates/REF_WALL_chatgpt_v1.webp`, `candidates/REF_WALL_gemini_v1.webp` |
| REF_RECORDER | ✅ **APPROVED** | `references/REF_RECORDER.webp` (1672 × 941, byte-identical to the candidate) | `candidates/REF_RECORDER_gemini_v1.webp` |
| REF_HORIZON | ✅ **APPROVED** | `references/REF_HORIZON.webp` (1672 × 941, byte-identical to the candidate). The horizon stays empty; the P54 blink is added in the edit | `candidates/REF_HORIZON_gemini_v1.webp` |

### How the REF_MEERA_PHOTO thread patch was made (option B)
- **Source of the thread:** the first Gemini version (v1), whose twisted red-and-white cord matched S17.
- **Method:** v1 was aligned to v2 with feature matching. The v1 cord was then reshaped to follow the exact path of v2's band, row by row, and blended in with a 1-pixel feathered edge. No colour correction, no generation.
- **What changed:** only **820 pixels**, all inside a 28 × 51 pixel box at the baby's wrist (x 1018–1045, y 656–706). **Every other pixel is identical to v2.** Saved as lossless PNG so the rest of the image isn't re-compressed.
- **Before/after:** `review/REF_MEERA_PHOTO_thread_patch_compare.png` (v2, patched, v1 source, S17).
- **Still to do at finishing, after approval:** the Gemini watermark at the right edge of the bottom corner is unchanged, as you asked ("preserve everything else"). It is cropped out when P14 is finished.

### REF_WALL plan (after REF_MEERA_PHOTO is approved)
1. Correct panel A's red circle from the fourth row to the **third** row, matching S14/S28.
2. Make panel B from the corrected panel A, with the **approved** REF_MEERA_PHOTO pinned over the circle (a sliver of red showing). Gemini's invented photo in candidate v1 is not used.
3. Bring the result to you for approval.
