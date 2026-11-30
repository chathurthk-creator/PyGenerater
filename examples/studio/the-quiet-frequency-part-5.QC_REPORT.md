# QC report — The Quiet Frequency Part 5

File: `projects/the-quiet-frequency-part-5/render/final.mp4`

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | Scene order | ✅ | cold → intro → s01 → s02 → s03 → s04 → s05 → s06 → s07 → s08 → s09 → s10 → s11 → s12 → s13 → outro |
| 2 | Scenes and images | ✅ | all 13 scenes present with real images |
| 3 | No unintended black frames | ✅ | 6 black stretches, all at intended fades/breaths |
| 4 | No frozen or corrupted video | ✅ | full decode clean; no frozen stretches ≥ 2.5 s |
| 5 | Narration synced to its scenes | ✅ | 176 lines, every one inside its scene (narrator 143, lena 13, orca 15, elena_tape 2, lena_tx 3) |
| 6 | Each voice stays consistent (identity) | ⚠️ | narrator: 116 Hz, pitch within ±1.1 st on 64 sentence-length lines, texture within 2.4 dB of its own average, loudness spread 0.8 dB · lena: 208 Hz, pitch within ±2.3 st on 9 sentence-length lines, texture within 1.9 dB of its own average, loudness spread 0.7 dB · orca: 96 Hz, pitch within ±1.2 st on 9 sentence-length lines, texture within 2.7 dB of its own average, loudness spread 1.3 dB · elena_tape: 183 Hz, pitch within ±0.3 st on 2 sentence-length lines, texture within 1.1 dB of its own average, loudness spread 0.1 dB · lena_tx: 201 Hz, pitch within ±0.0 st on 1 sentence-length lines, texture within 0.0 dB of its own average, loudness spread 0.4 dB |
| 7 | Narrator, Lena, ORCA, Elena and the first call are distinguishable (first call = Lena's own voice) | ✅ | narrator↔lena texture distance 4.3 dB · narrator↔orca texture distance 5.2 dB · narrator↔elena_tape texture distance 4.9 dB · narrator↔lena_tx texture distance 6.5 dB · lena↔orca texture distance 3.8 dB · lena↔elena_tape texture distance 4.5 dB · lena↔lena_tx texture distance 3.8 dB · orca↔elena_tape texture distance 3.1 dB · orca↔lena_tx texture distance 3.2 dB · elena_tape↔lena_tx texture distance 4.4 dB · pitch narrator 116 Hz, lena 208 Hz, orca 96 Hz, elena_tape 183 Hz, lena_tx 201 Hz |
| 8 | Music and effects stay under the narration | ✅ | music: median -28 dB, loudest 1% -12 dB vs voice · sfx: median -71 dB, loudest 1% -1 dB vs voice · ambience: median -31 dB, loudest 1% -16 dB vs voice |
| 9 | Silences at the intended moments | ✅ | 22/22 planned silences have music and ambience fully out; music-out under Elena's tapes: s13 11 s (music/ambience -240 dBFS) |
| 10 | Smooth transitions | ✅ | 15 joins; no clicks (largest sample step 0.067); transitions as planned (cut, dissolve, fade_black) |
| 11 | Subtitles in sync and readable | ✅ | 225 cues from exact line timings, no overlaps; 0 faster than 22 chars/s; all within 2 lines × 44 chars |
| 12 | Resolution / frame rate / audio | ✅ | 1920×1080 h264 30/1 fps · aac 48 kHz 2 ch · 10.32 min · 7.0 Mbit/s |
| 13 | Ending: countdown running, ORCA's line last, nothing after it but one tone | ✅ | countdown 10 → 9 → 8 → 7 → 6 → 5 → 4 → 3; last line (orca): '“This time, you have to send it.”' → one countdown tone (-28 dBFS) → silence (music/voice -240 dBFS, effects -47 dBFS) → 'to be continued' card |
| 14 | CS Vault intro: logo hit in sync | ✅ | silent breath 12.25–12.6 s, then the hit lands at 12.60 s; the logo flash is rendered from the same event time (12.60 s) |

**Problems:** none