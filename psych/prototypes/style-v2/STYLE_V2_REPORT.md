# Inside the Quiet Mind: visual direction v2 (outlined cartoon)

*Research, evaluation and visual samples. No full video yet.*

## Samples in this folder

| File | What it shows |
|---|---|
| `asha_design_sheet.png`, `kabir_design_sheet.png` | New original designs: 4-view turnaround (front, ¾, other ¾, back) and 9 expressions each |
| `poses.png` | 6 reusable body poses on both characters (wave, thinking, phone, shrug, cringe, explaining) |
| `hand_library.png` | 9 reusable hand shapes in both skin tones |
| `scene_bedroom.png` | Detailed bedroom, evening; Asha on her phone |
| `scene_bedroom_mood_device.png` | **Mood device**: the room drains to blue-grey and Asha stays in colour (her inner state) |
| `scene_cafe.png` | Detailed café; Kabir telling a story with his hands, Asha laughing |
| `motion_test.mp4` | 11 s: walk in → turn → sit → phone → mood shift; then a café conversation (gestures, talking, nodding, laugh, picking up and sipping from a mug, camera push) |
| `compare_old_new.png` | Lamplight Cutout v1 against outlined v2, side by side |

## 1. Research: practical ways to make this style with free or local tools

| Approach | How it works | Quality | Consistency | Animation | Cost | Verdict |
|---|---|---|---|---|---|---|
| **A. Code-built vector rig** (what we have, now v2) | Characters and rooms are SVG generated in code; a skeleton poses them; Remotion renders | Good, and improving with each art pass | **Perfect**: the same rig every time | Strong: blending poses, walk, sit, gestures, face, camera | Free | **Recommended base** |
| **B. Hybrid: hand-drawn vector parts + our rig** | Heads, hair, hands and clothing drawn as layered SVG (in free Inkscape) and loaded into the same rig; animation stays automatic | Higher: hand-drawn line quality and detail | Perfect once drawn | The same as A | Free (your or my time), or a one-time illustrator fee | **Recommended upgrade path** for the hero characters |
| C. Moho or Cartoon Animator | Commercial 2D rigging apps | High | High | Strong, but manual keyframing | One-time licence; Cartoon Animator's stock look risks feeling generic | Not needed |
| D. Spine 2D | Game-animation rigging | High | High | Strong, manual | One-time licence (Essential/Pro); price unconfirmed, sources conflict | Not needed |
| E. AI image or video generation | Generate every scene | Varies | **Weak**: characters drift between images | Little control | Subscriptions | **Avoid for final frames** (consistency, plus YouTube's inauthentic-content risk); acceptable only for early mood references |

**About the reference image:** it carries a "Veo" mark, so it was likely generated with Google's Veo, an AI video
tool. We take only its broad category (outlined, expressive characters in detailed rooms). Our characters, palette,
rooms and devices are all original.

## 2. Can our existing SVG rig reach this quality?

**Yes, after a real upgrade.** The v1 rig (heads only, no skeleton) could not. The v2 rig now has:

- **A real skeleton:** shoulders, elbows, hips, knees, lean, head tilt, nod and turn. Poses are numbers, so any two
  blend smoothly, which is how walking, sitting, gesturing and reaching animate automatically.
- **Head turns (front ↔ ¾ ↔ back):** features, ears, hair and beard slide around the head, the classic cartoon turn.
- **An expressive face:** almond eyes with gaze, resting lids and blinks; brows (raise, tilt, asymmetry); 10 mouth
  shapes; blush.
- **Cel shading:** two-tone limbs, a torso shadow side, face shading, nose and lip structure.
- **A hand library:** 9 shapes, mirrored for either hand.
- **Interaction:** holding a phone or mug, picking things up, reacting to another character.
- **Environments:** one-point-perspective rooms from shared helpers (walls, floor planks or tiles, plants, frames,
  furniture).
- **Render speed:** about 2.4× real time for this style, so a 10-minute episode is about 25 minutes. That's faster
  than v1.

**Where pure code still limits quality:**

- **Line feel:** code lines are uniform, while hand-drawn lines taper and vary. This is the biggest visible difference
  from professional reference sheets.
- **Hair, hands and clothing folds** are simplified.
- **No true profile view:** the ¾ turn is a feature slide. It reads well up to about ¾, but a full profile would need
  its own drawing.
- **Walking** works but is generic; it needs per-character personality, such as Kabir's bounce or Asha's smaller
  steps.

## 3. Recommendation

**Keep our pipeline (Remotion, the v2 skeleton rig, your voice, our audio, subtitles and QC). Use the hybrid
approach (B) for the artwork only:**

1. **The rig and animation stay code.** Consistency, speed and automatic timing to your voice are our biggest
   advantages, and no paid tool beats them.
2. **Upgrade the hero artwork as layered SVG drawings:**
   - head shapes per angle (front, ¾, profile, back)
   - hair
   - hands
   - clothing folds
   - tapered line work

   These load into the same rig, part by part.
   - **Option 1 (free):** I redraw these parts as hand-authored SVG with tapered strokes, iterating with you, as with
     these sheets.
   - **Option 2 (one-time cost, highest quality):** commission an illustrator for a character pack (turnarounds,
     expression sheet, hand set) delivered as layered SVG; we rig it. A paid option only if Option 1 doesn't meet
     your bar.
3. **Environments:** continue as reusable SVG rooms. Each new episode re-dresses existing rooms (props, colours,
   time of day) rather than building from scratch. Planned set: bedroom, café, living room, kitchen, office,
   street, workplace.
4. **AI images:** only as private mood references, never as final frames.

**Our own identity**, so it's CS Vault and not a copy:

- **Line colour:** warm brown, never pure black.
- **Palette:** terracotta, teal, navy, mustard and cream.
- **Characters:** Indian adult characters with almond eyes and restrained expressions.
- **Shading:** cel shading.
- **The mood device:** the world drains to blue-grey while the character stays in colour.
- **The signal-blue line:** carried over from v1 and The Quiet Frequency, used only when the evidence or the insight
  arrives.

## 4. What I'd refine next (before locking)

1. Tapered, hand-feel lines on characters (Option 1).
2. A profile head for each character, and per-character walks.
3. More hand shapes (holding a cup properly, typing, a hand on the chest).
4. Clothing folds and a second outfit each (home and work).
5. Three more rooms: living room, office and street.
6. A lip-sync mouth set driven by your recording, ready for a real voice test.

## 5. Decisions for you

- **Direction:** is this the right category and look, and are Asha and Kabir right as people?
- **Artwork upgrade:** Option 1 (free, iterate with me) or Option 2 (commission a character pack)?
- **Kabir:** keep him without glasses (more distinct from the first reference), or add glasses, as in your
  expression-sheet reference?
- **Which rooms come first** after the bedroom and café?
