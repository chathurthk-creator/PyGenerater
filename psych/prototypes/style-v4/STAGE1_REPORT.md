# Stage 1: visual direction (Asha, v4)

*Stage 1 only. No movement tests, scenes or episode work until you approve the direction.*

## Files

| File | Contents |
|---|---|
| `asha_stage1_sheet.png` / `.svg` | Hero ¾ full body, 8 expressions, the hand library and the palette. The `.svg` opens in Inkscape with named layers |
| `asha_body_q.png` | Hero figure on its own |
| `asha_expressions.png` | Neutral, happy, laughing, overthinking, embarrassed, confused, relieved, surprised |
| `asha_hands.png` | Relaxed, open, point, fist, hold, wave and gesture hands |
| `compare_v3_v4.png` | Previous sample (v3) next to this one |

## What changed in the technique

I stopped building characters out of rig geometry. The artwork is now authored as bezier illustration in
`psych/art/`, the same kind of paths an illustrator draws in Inkscape. Three tools help:

- **Tapered brush strokes:** line weight swells and thins, used for lashes, brows, folds, creases and hair strands.
- **Painted shadow and highlight shapes:** clipped inside each part, instead of filters.
- **Named Inkscape layers:** for example `face`, `eye_near`, `brows`, `mouth`, `hair_front`, `braid`, `arm_near`,
  `leg_far` and `torso`. Each layer is a separate animatable part, and any of them can be edited by hand.

What's drawn so far:

- **Face:** features drawn for the ¾ view, with an eye rig (gaze, upper and lower lids, two kinds of closed eyes)
  and brows (raise, worry tilt, asymmetry).
- **Mouths:** 7 drawn mouth shapes, with blush.
- **Hair:** a centre part with individual locks and highlight strands, and a herringbone braid.
- **Hands:** one jointed hand (palm, three-segment fingers, thumb) that makes every hand pose. The same hand can be
  keyframed between poses during gestures.

## Honest assessment

**Better than v3:** the face, expressions, braid, clothing details and adult proportions are clearly better, and the
artwork is now real layered vector art.

**Not yet at the reference standard:**

- **Hands:** they read correctly, but the fist, point and hold poses still look constructed rather than drawn.
- **Body:** the torso and sleeves are simple tubes. There are no clothing folds that follow a pose, and the shoulders
  have no form.
- **Hair:** it has locks but little volume.
- **Turnaround:** front, side and back views of this quality are not drawn yet. Each one is a new drawing.

These are the hardest things to author as coordinates without drawing by hand. I can keep improving them, but each
round gains less. Asha alone in all four views to this standard is several more sessions of work, and Kabir doubles
it.

## Recommendation for reaching professional quality

Split the work by what each method does best:

1. **Master drawings by a human illustrator.** Either commission a one-time character pack for Asha and Kabir, or
   draw over these constructions in Inkscape yourself:
   - four views of each character
   - mouth set and hand set
   - parts on separate layers, matching the layer names here

   This is what gives the "professionally illustrated" finish (hands, hair volume, clothing folds) quickly and
   consistently. It is a one-time cost, not a subscription. I can write the exact brief and layer specification.
2. **I do everything else:**
   - **Rigging:** in Remotion.
   - **Hand-keyed animation:** walk cycles built from contact, down, passing, up and contact keys, with feet locked
     to the floor so they don't slide, heel-to-toe roll, hip and shoulder counter-rotation, and overlap on the braid
     and clothing; plus sit, stand, turn and reach.
   - **Lip sync:** from your recorded voice.
   - **Environments, camera, audio, subtitles and QC:** as before.

   None of this depends on who draws the master art. These v4 drawings work as stand-ins until the final art
   arrives.

**If you'd rather stay entirely self-made and free:**

- I continue with this v4 method and take Asha to the full turnaround next.
- Expect a polished explainer finish, a step below the stock references.

## Decisions for you

1. Is this the right look and the right Asha (face, braid, kurti, colours)?
2. **Art route:** (a) commission or self-draw the masters and I rig and animate them, or (b) I continue the v4
   method for all views?
3. Once the look is approved: should Stage 2 (walk, stop, turn, sit and stand tests) start with these v4 drawings as
   stand-ins?
