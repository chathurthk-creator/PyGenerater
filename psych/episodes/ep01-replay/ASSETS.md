# Episode 1: scene and asset requirements

> **Updated:** the episode is now produced as **static illustrations with a cinematic camera**. See
> `STORYBOARD_STATIC.md` for the illustration and shot list. The rig export, walk cycle, lip-sync mouth set,
> stand-up motion and A01/K01/K02 recordings below are **dropped**. The characters, environments, graphics and
> audio sections still apply.


The status column uses these labels:

| Label | Meaning |
|---|---|
| ✅ | Exists |
| 🔧 | Exists and needs adapting |
| 🆕 | Needs to be made |

## 1. Characters (locked designs; new poses use the same drawn parts)

| Item | Needed for | Status |
|---|---|---|
| Asha: turnaround, expressions, hands, standing, sitting, phone | Most scenes | ✅ (v7) |
| Kabir: turnaround, expressions, hands, standing, sitting, talking, phone | Café, street | ✅ (v2) |
| **Rig export:** each character split into parts (head views, eyes, brows, mouth, braid or hair, torso, upper arm, forearm, hand swaps, thigh, shin, foot), with pivot points, loaded by a Remotion `Puppet` component | Every animated shot | 🆕 (the source parts already exist as named layers) |
| **Lip-sync mouth set:** 8 mouth shapes per character, in the approved style, for M/B/P, ee, ah, oh, oo, f/v, l/th and rest | A01, K01, K02 | 🔧 (Asha has 7 mouths and Kabir 9. I'll add the missing speech shapes to match) |
| **Asha lying in bed (on her side or back), and the lie-to-sit movement** | S01, S04, S30, S32 | 🆕 (new pose) |
| **Asha seated at a café table, ¾, holding a mug, then laughing; Kabir the same, facing her** | S06–S08 | 🔧 (from the approved sitting poses) |
| **Kabir walk cycle, side and ¾** (contact, down, passing, up, contact; planted feet; arm swing) | S17 | 🆕 |
| **Both characters standing up from the table, a lingering goodbye, and Asha walking a few steps** | S14 | 🆕 |
| **Asha typing on her phone** (thumb movement) | S31 | 🔧 (from the phone pose) |
| **Asha writing in a notebook; Kabir texting** | S23 | 🆕 (short vignettes) |
| **Head turns front ↔ ¾ ↔ side**, as swap drawings with a 2–3 frame in-between | Throughout | 🔧 |

## 2. Environments

All environments are original layered SVG, drawn in the same ink and flat-cel style, with foreground, midground
and background layers for parallax.

| Environment | Variants | Scenes |
|---|---|---|
| Asha's bedroom | Night (lamp and phone glow), dawn, morning | S01–S04, S11, S27–S33 |
| Café interior | Evening (string lights, window, counter); table close-up | S06–S08 |
| Café door and night street | Night; bus stop | S14, S17 |
| The edit room (mind space) | Dark desk, monitor, timeline | S09, S10 |
| Metaphor stages | Scale, door corridor, puzzle, spotlight stage, glass panel, gauges, memory jars, two paths, evidence board | S12–S24, S29 |
| A quiet neutral room | Help card | S26 |

The v2 bedroom and café (`psych/remotion/src/toon/env.tsx`) are a starting layout only. They'll be redrawn to
match the new character style.

## 3. Graphics

- Title card and chapter cards (5)
- Lower-third citation style
- Replay device: film frame, scrub bar and desaturation
- On-screen phone UI for Kabir's message
- Outro source list
- Subtitle style: Inter, white with a soft shadow, bottom-centre, never covering faces (this is the existing
  `subtitle_top` logic)

## 4. Audio

| Item | Source | Rights |
|---|---|---|
| Narration N01–N33 (and N19b) | **Your recordings** | Yours |
| Dialogue A01 (Asha) and K01/K02 (Kabir) | **Your recordings, or a voice you choose** (see the recording guide) | Yours or theirs, with written OK |
| Music: a gentle piano and pad theme with 4 variations (night, café warmth, metaphor, morning) | Composed procedurally in Python, as for *The Quiet Frequency* | Original, owned by you |
| SFX: clock tick, phone buzz, café ambience, cups, footsteps, street, page turns | Synthesised locally where possible; any CC0 recordings logged with source URL and licence in `audio/LICENSES.md` | Original or CC0 only |

## 5. What I need from you

These are covered in the recording guide.

1. Narration takes N01–N33 (N19b included).
2. Who voices Asha and Kabir's three short lines.
3. Approval of the script and storyboard.
4. Confirmation of what "Lamplight Cutout" means here.
