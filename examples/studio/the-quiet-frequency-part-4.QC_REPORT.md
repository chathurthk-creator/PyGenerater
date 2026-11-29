# QC report — The Quiet Frequency Part 4

File: `projects/the-quiet-frequency-part-4/render/final.mp4`

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | Scene order | ✅ | cold → intro → s01 → s02 → s03 → s04 → s05 → s06 → s07 → s08 → s09 → s10 → s11 → s12 → s13 → outro |
| 2 | Scenes and images | ⚠️ | all 13 scenes present; 1 real images, 12 labelled placeholders (s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13) |
| 3 | No unintended black frames | ✅ | 5 black stretches, all at intended fades/breaths |
| 4 | No frozen or corrupted video | ✅ | full decode clean; no frozen stretches ≥ 2.5 s |
| 5 | Narration synced to its scenes | ✅ | 175 lines, every one inside its scene (narrator 150, lena 11, orca 10, elena_tape 3, lena_tx 1) |
| 6 | Each voice stays consistent (identity) | ✅ | narrator: 116 Hz, pitch within ±1.1 st on 75 sentence-length lines, texture within 2.7 dB of its own average, loudness spread 0.8 dB · lena: 201 Hz, pitch within ±1.6 st on 4 sentence-length lines, texture within 1.8 dB of its own average, loudness spread 0.7 dB · orca: 93 Hz, pitch within ±2.0 st on 3 sentence-length lines, texture within 2.7 dB of its own average, loudness spread 1.1 dB · elena_tape: 182 Hz, pitch within ±0.4 st on 3 sentence-length lines, texture within 1.6 dB of its own average, loudness spread 0.0 dB |
| 7 | Narrator, Lena, ORCA and Elena's tapes are distinguishable | ✅ | narrator↔lena texture distance 3.6 dB · narrator↔orca texture distance 5.4 dB · narrator↔elena_tape texture distance 4.5 dB · lena↔orca texture distance 3.7 dB · lena↔elena_tape texture distance 3.7 dB · orca↔elena_tape texture distance 3.5 dB · pitch narrator 116 Hz, lena 201 Hz, orca 93 Hz, elena_tape 182 Hz |
| 8 | Music and effects stay under the narration | ✅ | music: median -30 dB, loudest 1% -13 dB vs voice · sfx: median -64 dB, loudest 1% -8 dB vs voice · ambience: median -34 dB, loudest 1% -20 dB vs voice |
| 9 | Silences at the intended moments | ✅ | 16/16 planned silences have music and ambience fully out; music-out under Elena's tapes: s06 12 s (music/ambience -240 dBFS), s13 11 s (music/ambience -240 dBFS) |
| 10 | Smooth transitions | ✅ | 15 joins; no clicks (largest sample step 0.063); transitions as planned (cut, dissolve) |
| 11 | Subtitles in sync and readable | ✅ | 223 cues from exact line timings, no overlaps; 0 faster than 22 chars/s; all within 2 lines × 44 chars |
| 12 | Resolution / frame rate / audio | ✅ | 1920×1080 h264 30/1 fps · aac 48 kHz 2 ch · 10.18 min · 6.4 Mbit/s |
| 13 | Ending: Elena's final line, nothing after it | ✅ | last line (elena_tape): "“Lena, if you're hearing this… don't cut the power.”" → 3.7 s of silence (loudest music/voice/sfx -240 dBFS) → 'to be continued' card |
| 14 | CS Vault intro: logo hit in sync | ✅ | silent breath 12.25–12.6 s, then the hit lands at 12.60 s; the logo flash is rendered from the same event time (12.60 s) |

**Problems:** none