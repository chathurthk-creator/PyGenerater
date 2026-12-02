# Inside the Quiet Mind: character samples v3 (Option A vs Option B)

*Character samples only. No video production until the designs are approved.*

## Files

| File | Contents |
|---|---|
| `optionA_asha.png`, `optionA_kabir.png` | Option A, the polished dimensional finish. Front, ¾, side, back, two walk keys, a talking or thinking pose and a sitting pose |
| `optionB_asha.png`, `optionB_kabir.png` | Option B, the illustrated 2D finish. The same poses |
| `optionA_expressions.png`, `optionB_expressions.png` | 8 expressions each for Asha and Kabir |
| `optionA_construction_kit.png`, `optionB_construction_kit.png` | Head turnaround, mouth set for lip sync, hand library, and body parts with their pivot joints |
| `motion_test_A_vs_B.mp4` | 7 s. Kabir on a procedural walk cycle; Asha talking with lip shapes, blinks and a hand gesture. Option A and Option B side by side |

## The designs (both original)

- **Asha, about 30:**
  - Centre-parted hair in a long braid over her shoulder.
  - Mustard kurti with a rust and gold embroidered neckline, ¾ sleeves and a hem border.
  - Indigo jeans, tan flats, gold hoops and a bangle.
  - Almond eyes with lashes, fine brows.
- **Kabir, about 32:**
  - Short wavy hair with faded sides.
  - Trimmed beard and moustache.
  - Rolled denim shirt over a white tee, with a chest pocket.
  - Beige chinos, white sneakers and a watch.
  - Broader build and heavier brows.

Both have adult proportions, about 6.5 to 7 heads tall.

## How they're built (both options)

- **Shared skeleton and parts.** Both finishes use the same parts and the same skeleton; only the render finish
  differs, so the choice between A and B can change late.
- **Separate drawings for each view.** Each view (front, ¾, side, back) has its own head, hair and beard drawing,
  not one face slid across the head.
- **Tapered limbs with joints.** Limbs are tapered pieces joined at the shoulder, elbow, wrist, hip, knee and ankle.
  A pose is a list of angles, so poses blend smoothly. The walk cycle is a formula, so a walk of any length costs
  nothing.
- **The face rig** has:
  - eyes with gaze, lids and blinks
  - brows (raise, tilt, asymmetry)
  - 13 mouth shapes, including the lip-sync set (M B P, E I, A, O U)
  - a blush layer
- **Two finishes:**
  - **Option A:** soft inner shadow and highlight on every part (SVG filters), no ink line.
  - **Option B:** warm brown outline plus one crisp cel-shadow tone.
- **Rendering stays in our Remotion pipeline.** Your voice, the audio processing, the subtitles and QC are
  unchanged.

## Option A or B: an honest comparison

| | Option A (polished dimensional) | Option B (illustrated 2D) |
|---|---|---|
| Visual quality | Softer and rounder, closer to the finish of reference 1 at close range. Shapes can look slightly blurry at small sizes | Crisp and readable at every size. Reads as "designed cartoon" |
| Movement | Same rig | Same rig. Outlines hide small joint seams better |
| Expressions | Good close up | Good, and the ink lines make expressions read faster at mid-shot |
| 10-minute consistency | Perfect (same parts every frame) | Perfect |
| Local production / cost | Free; renders slower (the filters) | Free; renders faster |

**My recommendation is Option B as the main finish, with Option A's softer shading as a light layer inside it.**
That means an outline, cel shadow and a subtle gradient on faces and hair. It reads best at YouTube sizes, renders
fastest, and gives CS Vault a clear look of its own.

## What still separates these from your references

These samples are good and consistent, but **they are not yet at the level of references 1–3.** Professional stock
constructors are drawn by an illustrator in a vector app:

- hair has many locks and strands
- clothing has real folds that follow the pose
- hands have properly drawn fingers in each pose
- line weight tapers

Shapes written in code get close but stay simpler. This is the main limit of the code-only approach.

**The practical way to reach that level and keep everything else** (consistency, automatic animation, local
rendering, no subscriptions):

1. **Keep the rig and pipeline exactly as built here.**
2. **Replace the artwork part by part with hand-drawn layered SVG**, drawn in free Inkscape on the same joint
   layout shown in the construction kit:
   - one file per view
   - mouths and hands as swap layers
3. **Who draws it:**
   - **(a) Free:** I keep refining the code-drawn parts with you, a few rounds per part, focused on hair, hands and
     clothing folds.
   - **(b) One-time cost:** commission an illustrator for a layered character pack built to our part list. This is
     the highest quality and the most like the references. It is a one-off payment, not a subscription.

Either way the drawings drop into the same skeleton, so nothing built here is wasted. Stock constructor kits
(Freepik and others) would look like the references, but they are generic and others use them too. Avoid them if CS
Vault should have characters of its own.

## Decisions for you

1. **Finish:** Option A, Option B, or the recommended B with soft shading?
2. **Are Asha and Kabir right as people?** Hairstyle, clothing, colours, build.
3. **Artwork route:** (a) keep refining in code with me, or (b) commission a layered pack built to our rig?
4. **Still open from before:** Kabir's glasses (currently none) and which rooms come first.
