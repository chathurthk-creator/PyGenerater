# 06 · Reference review (round 1)

Review copies of the ten reference sheets are in `references/` (`REF_*_v1.webp`).
These are the copies received in chat (2000×1125 WebP). For the edit, please also send the original Gemini downloads at full resolution.

## Verdicts

| Reference | Verdict | Notes |
|---|---|---|
| REF_KABIR | **Approved** | No jawline scar is visible. The scar is not in the script, so it has been removed from the character description; every scene prompt now matches this sheet. The charcoal T-shirt is now part of the description. |
| REF_LEENA_2014 | **Approved** | The mole sits above the left corner of her lip (viewer's right), as specified. This sheet is now the anchor for the mole. |
| REF_LEENA_NOW | **Fix (small edit)** | The face, hair and wardrobe are right. The mole is on the **opposite side** (her right, beside the lip) from REF_LEENA_2014. The P46 match-cut and the 7:41 reveal depend on her reading as the same woman, so the mole must match. Use the edit prompt below. The "grey strands" detail has been dropped from the description, because it was not visible and is not in the script. |
| REF_MALIK_NOW | **Approved** | — |
| REF_MALIK_2014 | **Regenerate** | Good wardrobe, with no badges. However, the face (long and narrow, a different nose) does not read as the same man as REF_MALIK_NOW (round face). Story-critical: at 8:15 the audience must recognise Malik in the old photograph beside Sethi. The prompt has been strengthened. Attach REF_MALIK_NOW and regenerate. |
| REF_JOSEPH | **Approved** | The "missing button" detail has been dropped from the description, because it is not in the script. |
| REF_SETHI | **Approved** | — |
| REF_REGISTER | **Approved** | The pages are blank and there is no lettering. This is exactly what the edit needs for the names and signatures. |
| REF_APARTMENT | **Approved** | — |
| REF_STATION_PHOTO | **Regenerate** | Three problems. (1) The narration at 3:58.8 says *"Her face was partially hidden"*, but her face is fully visible. (2) The sixth woman wears a white shirt and black trousers, the same look as Leena, so viewers can't tell which woman is "apart". (3) It looks like a modern studio photo, not a faded 2014 snapshot. I can grade (3) in the edit, but not (1) or (2). The prompt has been updated. |

**Watermark: every image is checked, none may carry a mark.** All ten references carry the visible Gemini sparkle in the bottom-right corner. That is fine for references, which never appear in the film. The rule for anything that goes on screen:

- **Every** image used in the film (scene images, close-ups, inserts and background plates) must be a clean, watermark-free original export at full resolution and 16:9.
- An image with a Gemini mark, logo or any AI-generated text is **regenerated or re-exported clean**. It is never cropped, blurred, covered or painted out. The original composition, quality and character consistency are kept.
- On intake I run `_build/check_watermark.py` on every file. It searches the corner where Gemini places its mark. Tested on these ten references (all flagged, scores 0.69–1.00) and on ten known-clean CS VAULT frames (all passed, scores ≤ 0.36). After that, I visually inspect every image at full size, edges and backgrounds included, for stray text, letters, logos or signage. An image is cleared for the edit only when it passes both.
- Any flagged image comes back to you on a list with its shot ID, for a clean regeneration.

Google's invisible SynthID marker remains in Gemini images; it is not visible and doesn't affect the picture. Because the film shows realistic people who don't exist, switch on YouTube's **"Altered or synthetic content"** disclosure when you upload.

## Fix prompts

### REF_LEENA_NOW — edit (attach REF_LEENA_NOW_v1 and REF_LEENA_2014_v1)

```
Edit the first attached image only. Keep everything exactly the same — her face, hair, expression, clothing, shawl, bracelet, lighting, grey backdrop, framing and all four views. One change only: remove the mole beside the corner of her mouth and place a single small dark mole just above the LEFT corner of her upper lip (on the viewer's right in the front view), in the same place as in the second attached image. Show it in every view where that side of her face is visible. No other changes, no text, no watermark.
```

### REF_MALIK_2014 — regenerate (attach REF_MALIK_NOW_v1)

Use the updated REF_MALIK_2014 block in `02b_gemini_prompts_plain.txt`, which leads with: *"Exactly the same face as the attached man — same round face shape, broad nose, heavy-lidded eyes and moustache shape — only younger, with darker hair and moustache."*

### REF_STATION_PHOTO — regenerate (attach REF_LEENA_2014_v1; once fixed, the updated REF_LEENA_NOW is not needed here)

Use the updated REF_STATION_PHOTO block in `02b_gemini_prompts_plain.txt`. What it adds:
- none of the six wears a white shirt;
- a pillar's shadow and the end of her dupatta hide the left half of her face;
- a soft, faded, grainy 2010s consumer-camera look.

## Next

Once the three fixes are approved, start the scene images from P01 and attach the references each prompt lists. Send them in batches, ideally one chapter at a time, and I'll review each batch the same way before the edit.

---

# Round 2

Review copies: `references/REF_LEENA_NOW_v2.webp`, `REF_MALIK_2014_v2.webp`, `REF_STATION_PHOTO_v2.webp`.

| Reference | Verdict | Notes |
|---|---|---|
| REF_LEENA_NOW v2 | **Approved** | The mole now sits just above the left corner of her lip (viewer's right) in the front view, and it shows in the profile. It matches REF_LEENA_2014 and the Leena in the station photo. Nothing else changed. |
| REF_MALIK_2014 v2 | **Face approved, one edit** | He is now clearly the same man as REF_MALIK_NOW. However, he also looks the same **age**: same wrinkles, grey moustache and reading glasses. At 8:15 the photo beside Sethi has to read as eleven years old. Use the edit prompt below on this image. Editing keeps the face, where a fresh generation might lose it again. |
| REF_STATION_PHOTO v2 | **Nearly there, one edit** | Fixed: nobody else wears a white shirt; she stands a step apart; her mole matches. Still wrong: her face is fully visible and front-on, but the narration at 3:58.8 says *"Her face was partially hidden"*. Use the edit prompt below on this image. The faded 2014 look will be done as a gentle colour grade in the edit; the picture itself is not altered. |

### REF_MALIK_2014 — edit (attach REF_MALIK_2014_v2)

```
Edit the attached image only. Keep exactly the same man — the same face shape, nose, eyes, ears, build, moustache shape, khaki shirt, leather jacket, gold ring, grey backdrop, lighting and all three views. One change only: make him look about eleven years younger, early fifties. Smoother skin with fewer and shallower wrinkles, firmer jaw, slightly leaner face, dark-grey hair, moustache mostly black with a little grey, and no glasses. He must still be instantly recognisable as the same man. No text, no watermark.
```

### REF_STATION_PHOTO — edit (attach REF_STATION_PHOTO_v2)

```
Edit the attached image only. Keep everything exactly the same — the six women on the left, their faces, clothes and poses, the station, the light, the framing. Change only the young woman standing apart on the far right holding the leather register. Turn her head slightly away to her left with her eyes lowered. The shadow of the brick pillar and the loose end of her dark dupatta, lifted over her shoulder, now hide the right side of her face (viewer's left) so it cannot be clearly seen. The other side of her face, with the small mole above her lip, stays just visible. Same woman, same braid, white shirt, lanyard and register. No text, no watermark.
```

Hiding the right side and keeping the mole side visible lets the 5:12 match-cut with her ID photo work, while the 3:58 line stays true.

All three round-2 images still carry the Gemini sparkle (checker scores 0.73–0.91). That's fine for references. The scene images used in the film must be clean exports.

---

# Round 3 — all ten references approved

| Reference | Verdict | Notes |
|---|---|---|
| REF_MALIK_2014 v3 | **Approved** | The edit darkened his hair and moustache but left the wrinkles and glasses unchanged. Two edits have now failed to de-age the face, and each attempt risks losing the likeness. The old photo with Sethi appears in the film as a small print, so the near-black hair against his present-day silver hair is the age cue the audience will read. The description now matches this sheet (near-black hair, same glasses), so scene prompts won't contradict it. |
| REF_STATION_PHOTO v3 | **Approved** | Only Leena changed; the other six women are untouched (pixel difference 2.6 on the left versus 15.6 on her side). A dark dupatta drawn across the lower half of her face hides it, which makes the 3:58.8 narration true. Her eyes, brow, braid, shirt and lanyard stay clear for the 5:12 match with her ID photo. The faded-2014 look will be a light grade in the edit. The description now matches this version. |

**Final reference set:** `REF_KABIR_v1`, `REF_LEENA_NOW_v2`, `REF_LEENA_2014_v1`, `REF_MALIK_NOW_v1`, `REF_MALIK_2014_v3`, `REF_JOSEPH_v1`, `REF_SETHI_v1`, `REF_REGISTER_v1`, `REF_STATION_PHOTO_v3`, `REF_APARTMENT_v1`.
For scene prompts, attach these versions.
