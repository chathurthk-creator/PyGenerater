# QC report — The Quiet Frequency Part 6

File: `projects/the-quiet-frequency-part-6/render/final.mp4`

| # | Check | Result | Detail |
|---|---|---|---|
| 1 | Scene order | ✅ | cold → intro → s01 → s02 → s03 → s04 → s05 → s06 → s07 → s08 → s09 → s10 → s11 → s12 → s13 → s14 → outro |
| 2 | Scenes and images | ✅ | all 14 scenes present with real images |
| 3 | No unintended black frames | ✅ | 4 black stretches, all at intended fades/breaths |
| 4 | No frozen or corrupted video | ✅ | full decode clean; no frozen stretches ≥ 2.5 s |
| 5 | Narration synced to its scenes | ✅ | 151 lines, every one inside its scene (narrator 124, lena 15, orca 12, elena_tape 0, lena_tx 0) |
| 6 | Each voice stays consistent (identity) | ✅ | narrator: 115 Hz, pitch within ±1.0 st on 67 sentence-length lines, texture within 2.7 dB of its own average, loudness spread 0.7 dB · lena: 198 Hz, pitch within ±0.5 st on 12 sentence-length lines, texture within 1.9 dB of its own average, loudness spread 0.5 dB · orca: 94 Hz, pitch within ±0.9 st on 10 sentence-length lines, texture within 1.4 dB of its own average, loudness spread 0.5 dB |
| 7 | Narrator, Lena and ORCA are distinguishable | ✅ | narrator↔lena texture distance 3.9 dB · narrator↔orca texture distance 4.9 dB · lena↔orca texture distance 3.6 dB · pitch narrator 115 Hz, lena 198 Hz, orca 94 Hz |
| 8 | Music and effects stay under the narration | ✅ | music: median -30 dB, loudest 1% -13 dB vs voice · sfx: median -75 dB, loudest 1% -2 dB vs voice · ambience: median -31 dB, loudest 1% -16 dB vs voice |
| 9 | Silences at the intended moments | ✅ | 23/23 planned silences have music and ambience fully out; long silences: s07 11 s (music/ambience -240 dBFS) |
| 10 | Smooth transitions | ✅ | 16 joins; no clicks (largest sample step 0.261); transitions as planned (cut, dissolve, fade_black) |
| 11 | Subtitles in sync and readable | ✅ | 199 cues from exact line timings, no overlaps; 1 faster than 22 chars/s; all within 2 lines × 44 chars; fast: ['“Like that. Like she knew some'] |
| 12 | Resolution / frame rate / audio | ✅ | 1920×1080 h264 30/1 fps · aac 48 kHz 2 ch · 10.17 min · 6.3 Mbit/s |
| 13 | Ending: closing line, held image, no new sound, then THE END | ✅ | last line: 'But she will spend the rest of her life loving it.' → 5.7 s held (voice -240 dBFS, effects -240 dBFS, music's last chord -28 dBFS) → THE END card |
| 14 | CS Vault intro: logo hit in sync | ✅ | silent breath 12.25–12.6 s, then the hit lands at 12.60 s; the logo flash is rendered from the same event time (12.60 s) |

**Problems:** none