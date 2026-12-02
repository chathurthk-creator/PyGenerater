# Kabir: character design v2 (for review, not yet approved; v1 kept for comparison)

Kabir is drawn with Asha v7's system: tapered warm ink, flat-cel shadow and highlight shapes, light from screen-right,
and named layers. His shapes are his own.

| Sheet | Contents |
|---|---|
| `kabir_turnaround_v1` | Front, ¾, side and back on measurement guides |
| `kabir_expr_sheet_v1` | Neutral, happy, laughing, concerned, surprised, thoughtful, explaining, sheepish |
| `kabir_hand_sheet_v1` | Relaxed, open/wave, point, fist, phone, explaining |
| `kabir_poses_v1` | Standing, sitting (café chair), talking, using his phone |

Each sheet comes as a PNG at 2× and as an SVG with named layers. The source is `psych/art/kabir.py`,
`kabir_views.py` and `kabir_sheets.py`.

## Measurements (body units)

| Point | Value |
|---|---|
| Crown | −222 |
| Eyes | 62 |
| Chin | 280 |
| Shoulder | 372 |
| Waist | 880 |
| Hips | 1300 |
| Knee | 1840 |
| Ankle | 2392 |
| Sole | 2504 |

He is about 3.5% taller than Asha, with broader shoulders (about ±290 against her ±250).

## Design notes

- **Face:** squarer face and longer jaw, a neatly trimmed beard that follows the jaw, and a short moustache.
- **Brows and eyes:** heavier, straighter brows; eyes 2% smaller than Asha's, with no lashes.
- **Hair:** short and wavy, with volume on top and a lighter faded band above the ears and at the nape.
- **Clothes:** rolled-sleeve denim shirt worn open over a white tee, with chest pockets; beige chinos; white
  sneakers.
- **Watch:** on his left wrist.
- **Hands:** each pose is its own drawing. They derive from Asha's approved hand drawings, widened about 12% for
  broader palms and fingers and in his skin tone. If you want his hands drawn independently (heavier knuckles,
  squarer nails), that's a separate pass.

## v2 refinements (only the four requested areas)

**Hair:**
- The faded sides now blend with a soft gradient, from dark under the top hair into the skin, with short
  hair-stroke texture instead of a flat stripe.
- More strand detail on top in the ¾ view and on the back.
- The hairstyle and silhouette are unchanged.

**Expressions:**
- **Happy** is warmer: a visible upper-teeth smile, raised cheeks, a slight squint and smile creases.
- **Sheepish** now differs clearly from **thoughtful**: a lopsided closed smile, eyes down and away, inner brows
  up, a blush and a slight head tilt. Thoughtful keeps its upward glance, one raised brow and pressed lips.
- The moustache is thinner, and the mouth always sits above the beard.

**Hands:** six new drawings in `psych/art/kabir_hands.py`, not derived from Asha's.
- Broader palms, thicker fingers, knuckle bumps on the outline, squarer fingertips and short square nails.
- **Phone grip:** the palm cradles the back, three fingers wrap the left edge with their pads visible, the little
  finger supports the base and the thumb steadies the right edge.

**Sitting:** a ¾ view on a café chair.
- His shoulders and torso are relaxed.
- His thighs come toward the viewer, his shins go down and both feet are planted.
- His near hand rests on his thigh and his far hand on his knee, with the watch visible. His face is shown with a
  warm smile.

## Hand-library check (before lock)

- **Source:** `psych/art/kabir_hands.py`. It imports only the generic drawing helpers in `tools/brush.py` and
  nothing from Asha's hand code (`hands5.py`).
- **Drawings:** each of the six poses has its own outline, knuckle bumps, finger creases and square nails.
- **Layers:** `kabir_hand_sheet_v2.svg` now has one named layer per pose:
  - `hand_relaxed`
  - `hand_open`
  - `hand_point`
  - `hand_fist`
  - `hand_phone`
  - `hand_explaining`

  The re-rendered sheet is pixel-identical to the reviewed PNG.
- **Other sheets:** the turnaround, expression and pose SVGs have named part layers (54, 81 and 66).
