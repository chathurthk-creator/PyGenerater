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

**Watermark.** Every image carries the visible Gemini sparkle in the bottom-right corner, around x 1885–1935 and y 1015–1065 of 2000×1125. It doesn't matter on the reference sheets, but the QC calls for **no watermark** in the film. For the scene images, either:
- (a) generate them through a Gemini/Google route that outputs without the visible mark on your plan; or
- (b) let me reframe each shot so the bottom-right ~7% never enters the frame. To allow (b), keep important detail out of that corner.

I will not paint the mark out. Separately, Gemini images also carry Google's invisible SynthID marker, and the film shows realistic people who don't exist. When you upload, switch on YouTube's **"Altered or synthetic content"** disclosure.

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
