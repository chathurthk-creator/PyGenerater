# Episode 1: image intake review 1 (visual check against the character sheets, STYLE_REFERENCE_cafe and CONTINUITY_NOTES)

**Status:**
- About 40 images were reviewed by eye from the chat.
- **None are on disk yet.** Images pasted into the chat aren't saved as files here.
- Please attach them as files named by ID (`IL01.png` …) so `ingest_images.py` can process them.

## Chapter 1 (IL01–IL17): 17 of 17 usable

| ID | Image | Verdict |
|---|---|---|
| IL01 | Asha in bed with phone, clock "2:07" | ✅ Use. Master bedroom |
| IL02 | Clock "2:07", glass, phone | ✅ Use. Digits correct |
| IL03 | The Corner Cup exterior | ✅ Use. Sign spelled correctly |
| IL04 | Two-shot laughing at the table | ✅ Use |
| IL05 | Asha speaking eagerly | ✅ Use |
| IL06 | Kabir neutral, fist at chin | ✅ Use. Thoughtful, not upset |
| IL07 | Asha on the bed edge, chin on hand | ✅ Use. Minor: no phone beside her, and she's looking up, not at the floor |
| IL08 | Night city through the window | ✅ Use. No text; title goes on the left |
| IL09 | Kabir telling the story, Asha amused | ✅ Use |
| IL10 | Asha laughing, cup and croissant | ✅ Use |
| IL11 | Kabir serious, gesturing | ✅ Use |
| IL12 | Kabir laughing, head on hand | ✅ Use |
| IL14 | Asha in bed, thought bubble of the café | ✅ Use. Hand behind her head, not on her chest; the narration still fits |
| IL15 | Asha at a desk, monitor showing the café | ⚠ Usable. Profile view, not from behind. It has generated text ("Asha's Edit Room", "Rewind Replay Edit?"), spelled correctly. Your call |
| IL16 | Monitor close-up, REWIND, timeline | ✅ Use. The sticky note says "Memory Rewind ♥"; it can be cropped out |
| IL17 | Asha at the window, arms folded, moon | ✅ Use |

## Chapters 2–5 and ending: received

| ID | Verdict | Issue |
|---|---|---|
| IL23 puzzle | ✅ Use | — |
| IL25 Kabir walking, warm thought | ✅ Use | — |
| IL26 Kabir rubbing his head | ⚠ Usable | The thought bubble contains "The Corner Cup" text and a rewind bar; your notes say no thought-bubble text |
| IL28 Room 204, students busy | ✅ Use | — |
| IL29 spotlight stage | ⚠ Usable | Asha wears **white trousers**, not indigo jeans |
| IL31 Asha, phone, sad-face thought | ✅ Use | — |
| IL35 memory jars | ⚠ Usable | Labels read correctly. Kabir in the jar is off-model (curly hair, no beard) but seen from behind |
| IL36 Asha journaling | ✅ Use | — |
| IL38 two paths | ⚠ Regenerate recommended | Signs say "Replay, Analyse, Worry, Assume / Be Present…". These aren't the script's terms (reflection against brooding). Ask for **no signs**; I'll add the labels |
| IL39 Asha onto the forward path | ✅ Use | A backpack was added; harmless |
| IL40 Asha thoughtful | ✅ Use | Hair looser and curlier than the sheet; acceptable |
| IL41 counselling room | ✅ Use | — |
| IL44 Asha comforting a friend | ✅ Use | — |
| IL46 reminder 6:00 PM | ✅ Use | The inset phone circle can stay or be cropped |
| IL47 Asha asleep | ✅ Use | — |
| IL48 hands typing | ✅ Use | No readable text; correct |
| IL49 morning phone notification | ✅ Use | The morning bedroom bedding differs from IL01; acceptable for daylight |
| IL50 Kabir's message | ✅ Use | Message text is exactly right. The avatar has no beard; I can cover it |
| IL51 Asha smiling at her phone, morning | ✅ Use | — |

## Rejected: please regenerate

| Image | Why |
|---|---|
| ~~**IL27**~~ **Replaced and accepted** (red T-shirt newcomer; nobody looks up). Saved as `images/IL27.webp`. Old version: | Your notes require an **unfamiliar student, not Asha**. The seated students are also looking at her, which contradicts the spotlight-effect point |
| **IL32** (Kabir with a hoodie and glasses) | Off-model: your notes forbid glasses and hoodies. Needs the denim shirt, beard and fade |
| **IL37** (Kabir texting) | Off-model: no beard, green shirt, looks younger. The bubble is also confusing: the header says "Asha" and the message is addressed to Asha |
| **IL45**, three versions | None match the script (N28). The evidence must be **what Kabir actually did**: he laughed, stayed three hours, walked her to the bus. The "You & Me" hug version also implies a romance the story doesn't have. Ask for **no captions**; I'll add the labels |
| Extra: Corner Cup daylight two-shot | Kabir is off-model (no fade, longer hair), and Asha wears a dupatta. Not in the storyboard |
| Extra: two latte cups, daylight | Not in the storyboard. Could be a spare b-roll shot if you want it |
| Extra: Asha alone under one spotlight | Not needed if IL29 is used |

## Still missing

| ID | Image | Status |
|---|---|---|
| IL18 | Balance scale | Missing |
| IL19 | Door corridor | Missing |
| IL20 | Asha opening a door | Missing |
| IL21 | Awkward goodbye outside the café | Missing |
| IL22 | Two head silhouettes | Missing |
| IL27 | Redo | Missing |
| IL30 | Frosted-glass panel | Missing |
| IL32 | Redo | Missing |
| IL37 | Redo | Missing |
| IL42 | Pausing the replay loop | Missing |
| IL43 | Asha seen from above | Missing |
| IL45 | Redo | Missing |
| IL13, IL24, IL33, IL34, IL52 | Graphics | **Made by me in editing** |

## Update: IL27 replacement accepted

- **Image:** an unfamiliar student in a red T-shirt enters; every seated student stays focused on their own work.
  This matches the spotlight-effect point.
- **Processing:** ingested to `public/ep01/IL27/bg.png` (1672×941 source, enlarged to 2880×1620 for camera moves).
- **Continuity issue with IL28:** the IL28 received earlier (the "University Room 204" image) is a different room,
  with different desks, windows and wall sign. It doesn't show the same classroom from the opposite side. To match
  your continuity note, regenerate IL28 as **the same classroom as IL27, from the front by the whiteboard, looking
  back toward the door**: the same students (hoodie and glasses at a laptop, green T-shirt with headphones, purple
  sweater with a book, plaid shirt), the same daylight, the red-T-shirt student visible small in the doorway, and
  nobody looking at him. No wall sign or text.

## Update: IL28 replacement accepted

- **Image:** the reverse view of the IL27 classroom. The windows are now on the left, which is correct for the
  opposite side.
- **Continuity with IL27:** the same students are recognisable (beige hoodie and glasses at a laptop, purple
  sweater reading, plaid shirt, green T-shirt with headphones). The red-T-shirt student stands in the doorway, and
  nobody looks at him. No signs or text.
- **Minor:** faces are rendered a little more realistically than in the rest of the episode. Acceptable for
  background students.
- **Edit:** IL27 (wide shot, push toward the newcomer), then a cut to IL28 (slow pan across the busy students,
  ending on the doorway).

## Update: IL32 replacement accepted

- **Kabir is on-model:** wavy top with faded sides, trimmed beard and heavier brows, rolled denim shirt over a
  white T-shirt, dark watch on his left wrist. No glasses and no hoodie.
- **Scene:** a warm kitchen at night; he pours tea, smiling to himself. That matches "thinking warmly about the
  evening".
- **Edit:** a slow push-in, held while the narration contrasts Asha's estimate with what Kabir actually felt.

## Update: IL37 replacement accepted

- **Kabir is on-model:** fade and wavy top, trimmed beard, rolled denim shirt over a white T-shirt, beige chinos,
  dark watch on his left wrist.
- **Scene:** on his sofa, typing a message, with a slightly concerned but caring expression. The phone faces away,
  so there's no confusing message text.
- **Edit:** a gentle push-in during N21 ("how we notice we hurt someone…").

## Update: IL45 replacement accepted

- **Script match:** the three pinned photos match N28 exactly: Kabir laughing, the two of them chatting over
  coffee, and Kabir walking Asha to the bus stop. They're connected by red thread, with no captions and no text,
  and the friendship tone is right.
- **Characters:** both on-model.
- **Edit:** a pan across the board, with one photo highlighted per clause ("Kabir laughed. He stayed for three
  hours. He walked her to the bus."). I'll add these as editing labels, spelled to match the script.

## Update: IL18 received, accepted provisionally

- **Works:**
  - The brass scale is in the approved finish.
  - Many warm café memories sit on one side, with Asha and Kabir on-model (café, laughing, bus stop) and no labels.
  - The beam tips toward the single photo, so the one moment "wins", as N11 needs.
- **Concern 1, the dark photo:** it shows Kabir with his head in his hand, distressed. That never happened. The
  story's point is that his pause was neutral and he was fine, and the ending depends on that. A viewer could read
  this as "Kabir was hurt".
- **Concern 2, the pans:** the pans sit at almost the same height while the beam tilts, so the tip reads
  ambiguously.
- **Regenerate option:** "Same brass scale and style. The single photo on the right pan is a dark, cold,
  desaturated frame of the café pause moment (Kabir's neutral face with lowered eyes, as in IL06), not distress.
  The right pan hangs clearly lower and the pile of warm photos clearly rises."
- **If kept:** I'll darken that photo and keep the camera on the whole scale, so it reads as Asha's distorted
  memory.

## Update: IL19 accepted

- **Scene:** a blue-and-amber surreal corridor, as your continuity notes ask. The open doors show alternate
  versions of the evening (the café table, the bus stop, sunsets), which fits the "if only" idea in N12.
- **Asha:** seen from behind, with her braid, gold hoop and embroidered mustard kurti.
- **Minor:**
  - She has a backpack, which isn't on her sheet but is harmless in a mind space and also appears in IL38 and
    IL39.
  - Her braid hangs down her back rather than forward over her right shoulder, which is natural when seen from
    behind.
- **IL20 must match this corridor:** same doors, lanterns and reflective floor. Asha at one door, opening it
  hesitantly, warm light on her face.
- **Edit:** a slow forward move down the corridor toward the light.

## Update: IL20 accepted

- **Corridor matches IL19:** arched ceiling, lanterns, reflective floor, glowing doors, blue-and-amber light, and
  the same backpack.
- **Asha:** in profile, hesitant, her hand on the handle; the café table and two cups glow through the door.
- **Minor:** her face is drawn a little more angular than on the sheet. Acceptable at this distance. No text.
- **Edit (from your production note):**
  1. IL19.
  2. Cut to IL20.
  3. A slow push toward her hand on the handle.
  4. A gentle light-bloom dissolve through the door into the café memory: IL04, or IL05 for N12's alternate
     sentence.

## Update: IL21 accepted (two small edit fixes)

- **Characters:** both on-model. Asha smiles, slightly unsure; Kabir rubs his neck, sheepish. Friendly and
  hesitant, not upset or romantic.
- **Sign:** "The Corner Cup" is spelled correctly, so it needs no correction.
- **Fix 1, chalkboard:** the A-frame chalkboard has a garbled generated word ("Cothhhen…"). I'll blur or soften it
  in the edit; the camera push also moves past it.
- **Fix 2, the storefront:** it differs from IL03. There's no red-and-white striped awning or flowers, and the
  wooden sign and glass front look different. The close framing hides most of it, so it's acceptable. A
  regeneration with "the striped awning and flower pots from IL03 visible above them" would make it exact. Your
  call.
- **Edit:** a slow push-in, a brief hold on their expressions, then on to the next scene.

## Update: IL22 accepted

- **Matches your notes exactly:**
  - Two profile silhouettes face each other, readable as Asha (braid) and Kabir (wavy hair, beard) without any
    detailed faces.
  - Soft, blurred thought clouds sit between them, with no text, labels or bubbles.
  - Deep-blue background with warm amber rim light.
- **Style note:** it's more photographic, with real-lens bokeh, than the illustrated scenes. As a symbolic
  interlude this works, and the cut from IL21 and into IL23 bridges it.
- **Edit:** a very slow push toward the gap between them (N13, "an incomplete picture of the other person's
  mind").

## Update: IL30 accepted (one minor drift)

- **The metaphor reads clearly:** Asha is calm and smiling at the café table, and the red alarm glows only behind
  frosted glass. No text. Kurti, hoops, braid and café style match.
- **Drift:** she wears a **brown leather wristwatch** instead of her thin gold bangle. The watch is Kabir's prop,
  so a careful viewer could notice. It's small at normal framing, and the push-in keeps her wrist low in the frame.
  For an exact match, regenerate with "a thin gold bangle on her wrist, no watch".
- **Edit (your note):** a slow push toward her calm face, then a gentle drift right toward the alarm behind the
  glass (N18).

## Update: IL42 accepted

- **The idea:** Asha sits up calmly, looking at a glowing loop of arrows around a pause symbol. It reads instantly
  as "naming the replay" (N26). Braid, kurti and hoops are consistent, with cool moonlight and warm lamp light. No
  text.
- **Continuity:** this bedroom uses the blue leaf-print bedding and lattice lamp seen in IL46, IL47 and IL49. IL01,
  IL07 and IL14 use a classic lampshade and different bedding. Chapters 1 and 5 are about 8 minutes apart, so this
  is acceptable. I'll keep each chapter's bedroom shots within its own version.
- **Edit (your note):** a slow zoom toward Asha, a drift to the symbol, then a short hold on the pause icon. I can
  add a soft "settle" glow to the icon in the edit.

## Update: IL43 accepted. All new and redo images are now received

- **Scene:** a high, wide, foliage-framed view. Asha sits small on her bed, hugging her knees under the quilt, with
  a thoughtful expression. Moonlight and a warm lattice lamp. No text or symbols.
- **Continuity:** the same bedroom version as IL42, IL46 and IL47 (leaf-print bedding, lattice lamp, curtains), so
  chapter 5 is consistent.
- **Edit (your note):** a very slow pull-back during N27 (self-distancing), with the foreground leaves giving a
  little natural depth.
- **On file:** 13 images (IL18–IL22, IL27, IL28, IL30, IL32, IL37, IL42, IL43, IL45).
- **Remaining:** attach the images that were pasted earlier as files. That's IL01–IL12, IL14–IL17, IL23, IL25,
  IL26, IL29, IL31, IL35, IL36, IL38–IL41, IL44 and IL46–IL51.
