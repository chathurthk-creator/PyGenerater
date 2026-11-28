# QC report — The Quiet Frequency Part 3

File: `projects/the-quiet-frequency-part-3/render/final.mp4`

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | Scene order | ✅ | cold → intro → s01 → s02 → s03 → s04 → s05 → s06 → s07 → s08 → s09 → s10 → s11 → s12 → s13 → s14 → outro |
| 2 | Scenes and images | ⚠️ | all 14 scenes present; 1 real images, 13 labelled placeholders (s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14) |
| 3 | No unintended black frames | ✅ | 5 black stretches, all at intended fades/breaths |
| 4 | No frozen or corrupted video | ✅ | full decode clean; no frozen stretches ≥ 2.5 s |
| 5 | Narration synced to its scenes | ✅ | 202 lines, every one inside its scene (narrator 188, ORCA 11, Lena transmission 3) |
| 6 | Each voice stays consistent (identity) | ✅ | narrator: 116 Hz, pitch within ±1.2 st on 82 sentence-length lines, texture within 3.3 dB of its own average, loudness spread 0.8 dB · orca: 90 Hz, pitch within ±1.0 st on 4 sentence-length lines, texture within 2.8 dB of its own average, loudness spread 0.8 dB · lena_tx: 196 Hz, pitch within ±0.4 st on 2 sentence-length lines, texture within 1.9 dB of its own average, loudness spread 0.3 dB |
| 7 | ORCA, Lena's transmission and the narrator are distinguishable | ✅ | narrator↔orca texture distance 5.4 dB · narrator↔lena_tx texture distance 6.3 dB · orca↔lena_tx texture distance 3.2 dB · Lena's pitch 196 Hz vs narrator 116 Hz |
| 8 | Music and effects stay under the narration | ✅ | music: median -29 dB, loudest 1% -13 dB vs voice · sfx: median -79 dB, loudest 1% -1 dB vs voice · ambience: median -32 dB, loudest 1% -16 dB vs voice |
| 9 | Silences at the intended moments | ✅ | 11/11 planned silences have music and ambience fully out; the 2:16 silence (7 s) is silent on every bus (loudest -240 dBFS) |
| 10 | Smooth transitions | ✅ | 16 joins; no clicks (largest sample step 0.170); transitions as planned (cut, dissolve, light) |
| 11 | Subtitles in sync and readable | ✅ | 245 cues from exact line timings, no overlaps; 0 faster than 22 chars/s; all within 2 lines × 44 chars |
| 12 | Resolution / frame rate / audio | ✅ | 1920×1080 h264 30/1 fps · aac 48 kHz 2 ch · 10.56 min · 6.7 Mbit/s |
| 13 | Ending cliffhanger lands | ✅ | final line → impact (-19 dBFS) → 3.3 s with no music or voice (loudest -240 dBFS) → ending card |
| 14 | CS Vault intro: logo hit in sync | ✅ | silent breath 12.25–12.6 s, then the hit lands at 12.60 s; the logo flash is rendered from the same event time (12.60 s) |

**Problems:** none
## What was real, and what was the QC script (first QC run → this run)

**Real problems found and fixed in the production**
- **Subtitles:** two cues had a line over the 44-character limit (46 and 47 characters), and one cue broke mid-sentence ("…It was a / call…"). Fixed by tightening the rules for mobile:
  - at most 2 lines of 38 characters per cue
  - cues follow whole sentences and clauses
  - balanced line breaks, preferably after a comma
  - a line never ends on "the", "of", "to"…
  - compound nouns like "control room" are never split

  Verified: 245 cues, longest line 38 characters, none ending on a weak word, none splitting a compound.
- **Packaging step:** it failed because it needs an AI model for titles, and this hand-written project has none. Replaced with a hand-written YouTube package, as requested.

**QC-script bugs (false positives); the video was fine, the checks were wrong**
- **Checks 7, 9, 13:** marked ❌ although every measurement passed. The script treated numpy's true/false values as failures.
- **Check 14:** measured the intro hit's loudest *peak* (12.75 s) instead of its *onset*. The onset is exactly 12.60 s, the same moment as the logo flash.
- **Check 6:** compared pitch across one-word lines like "No," and "It answers.", where intonation rises and falls. ORCA uses one fixed voice. Its unprocessed takes show the same pattern, so the processing isn't the cause. On sentence-length lines its pitch is stable within ±1.0 semitones. The check now measures voice *identity*: pitch on sentence-length lines plus each line's voice texture against that character's own average.

**Still open (by design):** check 2. Scenes s02–s14 show clearly labelled placeholders until the 13 images are generated. This is a **temporary preview, not the final video.**
