# Part 2 · Stage 5 — Asset audit before rendering (12 Dec 2026)

Nothing has been rendered. This audit checks every scene and every audio asset against the approved tracker (`stage4/07_scene_status.json`) and the Stage 3 documents (`03_script.md`, `04_scene_breakdown.md`, `05_sound_design.md`).

## 1. Pictures: 54 scenes, plus O1, O2 and E1

All 54 scenes (P01–P54) are accounted for. Each one has an approved image, an approved reuse, or a graphic built in the edit. No pending or rejected candidate is used anywhere.

| Source | Scenes | Status |
|---|---|---|
| Approved Part 2 frames in `stage4/scenes/` (37) | P01, P07–P11, P13, P15 (P15a), P17–P20, P23, P24, P25 (P25a + P25b), P26–P29, P33, P35, P36, P38–P40, P42–P47, P49–P51, P53, P54 | ✅ all 1920×1080 |
| P14 · the photo | P14, and inside P16 and P45 | ✅ `stage4/references/REF_MEERA_PHOTO_v2_thread_patch.webp` (approved 7 Dec 2026) |
| P02 | P02 | ⏳ Built in the edit from the approved P01 (Option 3, `stage4/07_stage5_edit_notes.md`). It stays **pending** until you review the Stage 5 result. |
| Part 1 reuses in `stage4/part1_sources/` | P05 (S25), P06 (S33), P15 B (REF_IRA / S17), P32 (S09 ghost), P34 (S08) | ✅ |
| Part 1 reuses **not yet copied** into Part 2 | P03 (**S35**), P04 (**S06**), P12 (**S15**) | ⚠️ They are in the repo as Part 1's approved originals on branch `claude/cs-vault-family-estrangement-doc-4aylua` (`…/nobody-answered-for-41-days/video/assets/images/`). I will copy them byte for byte. |
| Graphics built in the edit | O1, O2, P21, P22, P30, P31, P32, P37, P41, P48, P52, E1, plus the text layers in P01, P03, P06, P09, P12, P16, P26, P39, P45 | Built in render from the script text. Logo from Part 1's `CS_Vault_logo_frame.png` (same branch). |

Latest approved versions confirmed: P24 v5, P25b v2, P33 v1, P36 v1, P43 v1, P45 v1, P46 v1, P53 v1 (new frame, not the S25 reuse) and P54 v2.

## 2. Sound

| Asset | Status |
|---|---|
| Narration, HALO, Ira, Ira's recording (P47) | ❌ **Not generated yet** (`05_sound_design.md`: "No audio has been generated yet"). Kokoro v1.0 is now installed here with the locked Part 1 voices (`am_michael`, `af_heart`, `af_nicole`). It can be generated from the approved script, word for word. |
| **Meera's voice (P26–P27)** | ❌ **Not selected.** The Stage 3 plan says you choose from three auditions. They are in `stage5/auditions/`, with deep-space band-limiting applied (`af_bella`, `af_sarah`, `hf_alpha`). They use the test spellings for akka / Appa / Amma. |
| Part 1 music (4 Pixabay tracks + licence evidence) | ✅ In the repo on the Part 1 branch (`…/video/assets/music/`), with `LICENCE_EVIDENCE.md`. Two of the tracks are Content ID registered (Cold Orbit, Cinematic Suspence), as in Part 1. |
| Part 1 original synth layers (`synth_music.py`) and SFX (33 files, `make_sfx.py`) | ✅ On the Part 1 branch. The new Part 2 sounds (horizon motif, Meera's motif, recorder seal, pry bar, packet dropout, newborn murmur) are synthesised, as planned in Stage 3. |

## 3. Decisions needed before rendering

1. **Meera's voice:** `af_bella`, `af_sarah` or `hf_alpha`.
2. **Pronunciation tests:** whether "ukka", "Uppa" and "Umma" sound right for akka, Appa and Amma in the auditions.
3. **Runtime:** the 12:27.8 clock is a Stage 3 estimate. Under the approved method, the measured voice lengths set the final clock, so the final runtime will be close to 12:27.8 but not exact.

## 4. Limits of the quality check

- I cannot watch or listen the way a person does.
- My check will be measured:
  - black-frame and frozen-frame detection;
  - loudness and true-peak measurements;
  - voice-over-music level in the speech band;
  - silence measurements at every designed hold;
  - an audio and video sync check;
  - contact sheets of every scene, which I look at.
- The final watch-through and listen-through, and approval, are yours.
