# Part 2: "Someone Had to Answer". 7-minute cut (v2): production and QC report

Rendered and checked on 12 Dec 2026, from the plan you approved (`stage5/03_seven_minute_cut_plan.md`). The QC figures below were measured on the final encoded MP4 and on the master, not on intermediate files.

**Status:** for your review. Nothing in this version is marked approved, and **P02 is still pending** your review in this render.

## 1. Deliverables

| Item | Where | Notes |
|---|---|---|
| **7-minute MP4** | `stage5/v2/work/render/NobodyAnswered41Days_Part2_SomeoneHadToAnswer_7min.mp4` (166.5 MB, md5 `6d5da5c2…3689d569`) | Sent to you directly. **Not committed:** GitHub refuses files over 100 MB. |
| Contact sheet (from the encoded MP4) | `stage5/v2/contact_sheet_7min.jpg` | One frame per segment, P01 → E1 (48 tiles). |
| Voice lines (80) | `stage5/v2/audio/vo/*.flac` + `vo_report.json`, `script_check.json` | Processed voice chains as heard in the mix. |
| Master and stems | `stage5/v2/audio/mix/master.flac`, `stem_VO/MUSIC/SFX.flac` | The master is the exact audio in the MP4, before AAC encoding. |
| Cue log, audio QC, video QC | `stage5/v2/audio/mix/mix_report.json` (43 music-cue entries, 57 SFX placements, 80 voice placements), `qc_audio.json`, `stage5/v2/work/qc_video.json` | |
| Build scripts | `_build/stage5_v2/` (`cut.py`, `vo.py`, `timeline.py`, `synth_v2.py`, `mix.py`, `qc_audio.py`, `render.py`, `qc_video.py`) | The v1 scripts in `_build/stage5/` are unchanged. |
| **v1 archive (unchanged)** | `stage5/archive_v1_11m52/NobodyAnswered41Days_Part2_v1_11m52.mp4` | md5 re-checked after the v2 render: `002e796e…6ec5e`, identical to the delivered 11:52 master. |

## 2. Runtime and export specification

| | Measured | Requested |
|---|---|---|
| **Runtime** | **6:58.2** (418.2 s, hook to end card included) | target 6:40–6:45, absolute maximum 7:00 (see §6.1) |
| Container | MP4, faststart | MP4 |
| Video | H.264 High, 1920×1080, 30 fps constant, yuv420p, BT.709, CRF 17 (average 3.1 Mb/s), **12,547 frames** (= 418.23 s × 30, none dropped) | H.264 1920×1080 16:9 |
| Audio | AAC-LC, 48 kHz stereo, requested at 320 kb/s (the encoder averaged 250 kb/s) | AAC |
| A/V sync | Both streams start at 0.000 s; lengths differ by 13 ms (under one video frame, no drift) | |
| Watermark | **None.** The only branding is the 2 s logo sting and the end card. | none |

## 3. What changed from the 11:52 version (all as approved)

- **Opening:** the hook comes first (P01 key press from frame one, then P02 "She thought she was lying." and true silence). Then the **2.0 s CS VAULT logo sting**, then the title. **The headphone card is removed.**
  - The sting is the approved logo reveal, time-compressed: the logo lands on the audio impact at 1.15 s, and "CS VAULT ORIGINALS" appears before the cut.
- **Story:** 45 story scenes, in the order and with the wording of the approved plan. Every kept line is taken from `story.py` by reference, so its words cannot drift. Only the approved rewordings are new text.
- **Removed:** Dr. Haddad (P19) and Lin's coffee message, and the other cuts listed in the plan.
- **Images:** approved images only; **nothing was regenerated, replaced or modified.**
  - P17 is now a cutaway at the start of P18.
  - P20 opens P21.
  - P29 dissolves in halfway through P28's line.
  - P07, P09, P12 (S15), P19 and P34 (S08) are no longer shown.
- **Meera:** both approved Chatterbox HF Alpha takes are used unchanged. P27 is cut in her own pause after "…You asked me on day seventeen too." **No new Meera audio was generated.**

## 4. Picture QC

- **Scene order:** P01, P02, O1, P03 … P54, E1, exactly as in `cut.py`. The renderer refuses to start if the timeline order differs.
- **Missing assets:** none. The preflight loaded all 41 sources: the approved finals in `stage4/scenes/`, the approved Meera photo, and the Part 1 reuses S06, S09, S17, S25, S33 and S35.
- **Black-frame detection** (`blackdetect`, d ≥ 0.25 s, pixel threshold 0.06) found 5 stretches, all expected:

  | Scene | Time | Mean / max luma | Reason |
  |---|---|---|---|
  | P02 | 0:06.3–0:06.6 | 0.3 / 13 | designed glow-down to almost black, in the true silence |
  | P22 | 1:45.7–1:46.5 | 6 / 138 | inbox rows scrolling in (dark UI, text visible) |
  | P52 | 6:14.4–6:31.1 | 9 / 245 | Okafor's screens, then the 312th card: dark screens with readable text |
  | P52 | 6:33.4–6:33.7 | 6 / 238 | the 312th card (dark, text visible) |
  | P54 | 6:52.7–6:53.3 | 0 / 0 | "Silence, then black" |

- **Frozen-frame detection** (`freezedetect`, ≥ 2 s) found 12 stretches. All are held graphics or shots that are static by design:
  - Held graphics: P22 inbox at rest, P31 the "1", P32 end of replay, P37 "Just me." fading, P52 Okafor's screens.
  - Static by design: P25 locked-off time-lapse, P53 (designed silence), the E1 hold.
  - P15 B is static (Stage 3).
  - P45: the photo on the screen is held before the slow dissolve.
- **Unintended black or frozen frames: none.**
- **The 312th message** (6:30.3): Okafor's last screen falls to black over 0.3 s. The message then surfaces out of the dark, full frame, in its own cold white-blue, with a slow push (9 %). A faint interference band drifts down the frame, and the text brightness breathes with the carrier. It is the same message, word for word, that appeared in P22's inbox.
- **Transitions:** dissolves are now 0.35–0.4 s and are used only on time or place changes. Hard cuts land on the dialogue beats: P18, P25, P26, P30–P32, P43, P44, P46 and P52. The only dips to black are the opening and the ending.

## 5. Audio QC

| Check | Result |
|---|---|
| Integrated loudness (MP4) | **−14.3 LUFS** (target −14) |
| True peak (MP4) | **−1.4 dBTP** (limit −1.0) |
| Sample peak / clipping (master) | −2.05 dBFS, **0 clipped samples** |
| Loudness range | 7.2 LU |
| Dialogue over music and SFX, speech band 300 Hz–4 kHz, windows **fully inside speech** (490 windows) | median **+25.1 dB**, 5th percentile **+13.7 dB**, lowest +7.3 dB |
| Same, all windows that contain any voice (698, including word onsets, tails and breaths) | median +23.4 dB, 5th percentile +5.9 dB |
| Music level: under voice / in narration gaps (pre-master median) | **−37.9 / −31.7 dBFS**. The score now comes forward about 6 dB in the gaps; v1 was −42.7 / −39.8. |

**The two lowest full-speech windows were checked by level, stem by stem, in 0.1 s steps:**
- **P13 (0:56.4):** the photo-arrival warble and the first piano note. The warble was lowered by 5 dB.
- **P41 (4:42.0):** the Intersect build under the narration. Track C was lowered by 2 dB through P41–P42.

In both windows the voice now sits about 15 dB above music in level. The low speech-band figure comes from quiet word endings sharing frequencies with the pad. **No music or SFX covers a spoken word.**

Changes made during this QC for dialogue clarity:
- Track C was pulled back by 3.5 dB under HALO's "I spent forty-one days deciding…" (P44).
- The P45 piano was lowered by 2 dB.
- The P43 scrape was lowered by 2 dB.
- The P54 piano notes were lowered by 5 dB.

**Designed silences, measured on the master (none contains voice):**
- **True digital silence (−240 dBFS):** P02 (0.8 s), P33 (1.0 s), P53 (1.5 s, HALO's longest silence, right after the 312th reveal).
- **P54 (1.5 s):** the two unresolved piano notes decay into the first 0.6 s of the silence, then it is digital silence to black (−48 dBFS averaged over the whole hold).
- **Faint room tone only, no music:** P16 −71, P26 −52 and P37 −60 dBFS.

**Script check (speech recognition):** I ran faster-whisper `small.en` on the 78 Kokoro lines (743 words). The 2 Meera lines are the approved takes and were not re-checked. Six lines differ, all recognition errors of the kind already seen in v1:
- Meera → "mirror"; Lin → "Lynn" (twice).
- Ira → "yira"; "No" → "now".
- "writing" → "rioting". Kokoro says "writing" the same way in v1, where the recogniser heard "riding".

**Story logic**, checked in every line and screen of the cut:
- P08: Earth finds **312** messages.
- P31: one of them was typed at a keyboard.
- P47: Ira says she wrote **one**.
- P48: "HALO · COMPOSITION LOG · **310** MESSAGES", and "Three hundred and ten."
- P50: "That's **311**. Your station's log holds **312**."
- P51: "One message didn't have an author."

## 6. Music and licences

- **Licensed tracks:** only **A** "Dark Suspense Atmosphere" (Universfield) and **C** "Intersect" (FuzzyDrawing) are used.
- **Dropped:** B "Cold Orbit" and D "Cinematic Suspence" (Content ID registered) are not used anywhere in this version.
- **Re-checked today (12 Dec 2026):** both pages show "Free for use under the Pixabay Content License", and no Content ID label is shown. The re-check is recorded in `stage5/assets/music/LICENCE_EVIDENCE.md`.
  - The Pixabay download records are still yours to add, from your account.
- **Everything else is original synthesis**, made in `_build/stage5_v2/synth_v2.py` and the v1 synth modules:
  - glass tone, logo sting, heartbeat, ticking and accelerating pulses, metallic overtones
  - **the 312th sting:** a narrowband carrier beating against itself, a reversed "breath" and a sub drop at 1.6 s
  - Meera's piano motif, pads, cello note, risers and the horizon signal
- **Cues MC1–MC10 follow plan §8:**

  | Cue | Where | What you hear |
  |---|---|---|
  | MC1 | hook | sub drone and glass tone, then a hard silence on "She thought she was lying." |
  | MC2 | Okafor's message | heartbeat that stops dead on "We sent none of them." |
  | MC3 | Meera | her motif, dropping out for "Her name is Ira" |
  | MC4 | the wait | ticking pulse through the wait for Meera's answer |
  | MC5 | the "1" | accelerating pulse and riser, hard cut to silence on the "1" |
  | MC6 | HALO's confession | detuned pads and far metallic overtones; one low piano note under "I was here." |
  | MC7 | pry bar | Intersect rising to the pry bar; the sub drone releases as the bar rings |
  | MC8 | the send | pulse and warmth under the send and the chess game |
  | MC9 | 312th message | music out for Okafor's reply; the horizon signal builds into the sting; hard cut to silence |
  | MC10 | ending | the blink pulse, two unresolved notes, silence, black |

- **Dynamic automation:**
  - Under speech, the music is ducked by about 9 dB in the speech band and about 4.5 dB in the low band.
  - In narration gaps and transitions it swells by +4.5 dB. The swell starts receding 0.6 s before the next line, so it never covers a word onset.

## 7. Deviations and items for your review

1. **Runtime 6:58.2, not 6:40–6:45.** It is within the 7:00 maximum.
   - Every approved line is in, at the approved voices' natural speeds. Screens keep their reading time (words ÷ 3.6 per second + 0.4 s), and every designed silence keeps its approved length.
   - The plan's 6:40–6:45 was estimated before the lines were recorded. The measured recordings and screen reading times add about 15 s.
   - Reaching 6:45 would need more dialogue cuts, faster screens or faster speech, which you asked me not to do. The only tightening applied was shorter narrator sentence pauses (scale 1.30 → 1.15, speed unchanged) and the approved shorter holds.
   - If you want 6:45, the least damaging options are trimming P52's first Okafor screen (about 3 s) and the P41 screen hold (about 2 s), or cutting one more exchange. None of these is done without your OK.
2. **P02 is still PENDING your review:** watch 0:03.9–0:06.5. It is the same animation as v1, ending almost black in the true silence before the logo.
3. **The 2 s logo sting** is a time-compressed version of the approved reveal, not a new design. Please check it at 0:06.5–0:08.5.
4. **Choices made where the plan left room:**
   - **P18:** the P17 cutaway holds until HALO's "Yes."
   - **P21:** the P20 shot holds for 3 s, then the outbox.
   - **P28 → P29:** the dissolve is at 45 % of the line, with the cable click as it lands.
   - **P26:** the audio card holds through the narrator line, and the photo arrives with Meera's voice. The mini player still reads "0:21", the length of her whole message.
   - **P41:** the RECORDER → TRANSMITTER schematic now appears with the narrator line, not with Okafor's screen.
5. **Chatterbox watermark:** Meera's two takes carry Chatterbox's inaudible Perth watermark. It is part of the MIT-licensed model, as in v1.

Nothing was regenerated or replaced:
- No approved image, reference or voice assignment was changed.
- No Stage 3 document was modified; `story.py` is unchanged.
- The 11:52 master is archived unchanged.
