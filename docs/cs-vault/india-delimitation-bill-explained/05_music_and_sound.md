# Deliverable 5: Music and sound-design plan

## Principles
- **Neutral, never partisan.** No patriotic anthems, no rally drums, no "villain" cues under either side's argument. The music builds tension only around **process** (votes, deadlines, ratification), never around a party or a state.
- **The voice leads.** Music sits **18–22 dB under** the voice-over. Duck it automatically, with sidechain or ducking set to about 6 dB extra while words are spoken.
- **An Indian texture, kept restrained:**
  - soft tabla or *dholak* pulse
  - a sarangi or *esraj*-like melodic line
  - tanpura drone
  - over a cinematic piano and strings bed

  Avoid clichés such as sitar flourishes and shehnai fanfares.
- **Licensing:** use royalty-free or subscription-licensed music (for example Artlist, Epidemic Sound or Musicbed) with a YouTube-safe licence, and keep the licence PDFs in `licences/`. Don't use film songs or copyrighted Indian classical recordings. Credit tracks in the description.

## Music themes (referenced in the storyboard as "theme A–F")

| Theme | Used in | Character | Search terms | BPM / key |
|---|---|---|---|---|
| **Drone (cold open)** | 0:00–0:34 | Low tanpura-like drone, a single piano note, a slow swell; stops dead before the logo | "tanpura drone ambient", "documentary tension drone" | free time, D |
| **A: Map theme** | Ch 1, Closing | Warm piano and soft strings; curious and hopeful. Returns in full at the closing | "inspiring documentary piano India", "hopeful strings minimal" | 80–90, D major |
| **(A + pulse)** | Ch 2 | Theme A plus a soft clock-like pulse (the freeze, time passing) | same + "ticking pulse" | 85 |
| **B: The dilemma** | Ch 3 | Low strings, a gentle tabla pulse; reflective, not sad | "reflective tabla strings", "thoughtful Indian ambient" | 75, B minor |
| **C: Process** | Ch 4, 5, 8 | Ticking synth pulse, light percussion, forward motion; brighter in Ch 5 (numbers) | "news explainer pulse", "data documentary underscore" | 100–110 |
| **D: Representation** | Ch 6 | A sarangi- or esraj-like melody over soft strings; dignified | "esraj melody cinematic", "sarangi ambient documentary" | 70, G |
| **E: Lines** | Ch 7 | Sparse low strings, a pizzicato motif, a held tension note | "minimal suspense strings", "investigative documentary" | 90, E minor |
| **F: The road** | Ch 9 | Steady piano ostinato, rising gently; open-ended | "steady piano build hopeful" | 95, D major |

**Transitions:** the music dips with every chapter-card "dip to black". The new theme enters under the card over 12 frames, and its first downbeat lands on the card title. In the cold open, cut the music to silence on "And the decision isn't final yet", then the logo sting plays.

## Sound design

| Moment | Sound |
|---|---|
| Polling queues (S001–S002) | Morning birds, a distant auto-rickshaw (Chennai); wind, a bicycle bell and crows (Patna) |
| EVM press (S003) | A short, clean electronic beep, the only "hard" sound in the opening |
| 1971 archival look | A soft film-projector flutter at −30 dB |
| Seat counters and vote counters | Fine tick per increment (decimated: about 12 ticks a second max), with a soft "land" on the final number |
| Padlock (freeze) | Metallic click (S022, and a second click at S024) |
| Threshold not met (April) | A low muted thud, not a fail buzzer |
| Map line draws | Airy pen-scratch whooshes at −28 dB |
| Gerrymandering morphs | Soft swish per boundary change |
| "Disputed" tag | A very subtle digital glitch (8 frames) |
| Calendar 1 → 16 Dec | Page-flip ticks |
| Chamber footage | Natural room tone; keep any speech unintelligible under the VO |
| Closing | Evening ambience: birds, distant traffic, kites. Music resolves, then 2 s of silence before the end screen |

## Mix and loudness targets (YouTube)
- **Integrated loudness: −14 LUFS** (±1). **True peak: −1 dBTP** max.
- **VO:** dialogue −16 to −18 LUFS short-term. High-pass at 80 Hz, gentle de-ess, light compression (3:1).
- **Music bed** under VO: −32 to −36 LUFS short-term. Between chapters it may rise to about −22 LUFS for up to 2 s.
- **SFX:** never louder than the VO; maps and counters stay subtle.
- **Stereo, 48 kHz, 24-bit** stems: VO / Music / SFX / Footage audio (keep separate for any re-edits after new facts).

## Voice-over
- **Voice:** the producer narrates the whole film in their own voice: clear, warm, conversational and neutral, like a documentary narrator (not a newsreader, not a speech). **No AI narration, text-to-speech or synthetic voices.** The full marked-up script, pronunciation guide and recording set-up are in [`09_final_voice_recording_script.md`](09_final_voice_recording_script.md).
- **Pronunciation sheet:**
  - *Lok Sabha* (lohk SUB-haa)
  - *Rajya Sabha* (RAAJ-yuh SUB-haa)
  - *delimitation* (dee-lim-ih-TAY-shun)
  - *Nari Shakti Vandan Adhiniyam* (on screen only)
  - *Patna* (PUT-naa)
  - *Stalin* (STAA-lin)
  - "824" = "eight hundred and twenty-four"
  - "131st" = "hundred and thirty-first"
  - "132nd" = "hundred and thirty-second"
- **Recording:** 48 kHz/24-bit WAV. Record the ⟲ lines in two versions where facts may change: as written, and an "updated" alternative after the re-check.
