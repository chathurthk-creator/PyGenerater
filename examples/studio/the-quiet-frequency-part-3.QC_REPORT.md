# QC report — The Quiet Frequency Part 3

File: `projects/the-quiet-frequency-part-3/render/final.mp4`

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | Scene order | ✅ | cold → intro → s01 → s02 → s03 → s04 → s05 → s06 → s07 → s08 → s09 → s10 → s11 → s12 → s13 → s14 → outro |
| 2 | Scenes and images | ✅ | all 14 scenes present with real images |
| 3 | No unintended black frames | ✅ | 5 black stretches, all at intended fades/breaths |
| 4 | No frozen or corrupted video | ✅ | full decode clean; no frozen stretches ≥ 2.5 s |
| 5 | Narration synced to its scenes | ✅ | 202 lines, every one inside its scene (narrator 188, ORCA 11, Lena transmission 3) |
| 6 | Each voice stays consistent (identity) | ✅ | narrator: 116 Hz, pitch within ±1.2 st on 82 sentence-length lines, texture within 3.3 dB of its own average, loudness spread 0.8 dB · orca: 90 Hz, pitch within ±1.0 st on 4 sentence-length lines, texture within 2.8 dB of its own average, loudness spread 0.8 dB · lena_tx: 196 Hz, pitch within ±0.4 st on 2 sentence-length lines, texture within 1.6 dB of its own average, loudness spread 0.3 dB |
| 7 | ORCA, Lena's transmission and the narrator are distinguishable | ✅ | narrator↔orca texture distance 5.4 dB · narrator↔lena_tx texture distance 6.2 dB · orca↔lena_tx texture distance 3.2 dB · Lena's pitch 196 Hz vs narrator 116 Hz |
| 8 | Music and effects stay under the narration | ✅ | music: median -29 dB, loudest 1% -13 dB vs voice · sfx: median -77 dB, loudest 1% -1 dB vs voice · ambience: median -32 dB, loudest 1% -16 dB vs voice |
| 9 | Silences at the intended moments | ✅ | 11/11 planned silences have music and ambience fully out; the 2:16 silence (7 s) is silent on every bus (loudest -240 dBFS) |
| 10 | Smooth transitions | ✅ | 16 joins; no clicks (largest sample step 0.182); transitions as planned (cut, dissolve, light) |
| 11 | Subtitles in sync and readable | ✅ | 248 cues from exact line timings, no overlaps; 0 faster than 22 chars/s; all within 2 lines × 44 chars |
| 12 | Resolution / frame rate / audio | ✅ | 1920×1080 h264 30/1 fps · aac 48 kHz 2 ch · 10.62 min · 6.8 Mbit/s |
| 13 | Ending cliffhanger lands | ✅ | final line → impact (-19 dBFS) → 3.3 s with no music or voice (loudest -240 dBFS) → ending card |
| 14 | CS Vault intro: logo hit in sync | ✅ | silent breath 12.25–12.6 s, then the hit lands at 12.60 s; the logo flash is rendered from the same event time (12.60 s) |

**Problems:** none