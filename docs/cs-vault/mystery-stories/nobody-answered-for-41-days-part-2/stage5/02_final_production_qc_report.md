# Part 2: "Someone Had to Answer". Final production and QC report

Rendered and checked on 12 Dec 2026. The QC figures below were measured on the final encoded MP4, not on intermediate files.

## 1. Deliverables

| Item | Where | Notes |
|---|---|---|
| **Final MP4** | `stage5/work/render/NobodyAnswered41Days_Part2_SomeoneHadToAnswer.mp4` (277 MB, md5 `002e796e…6ec5e`) | Sent to you directly. **Not committed:** GitHub refuses files over 100 MB. |
| Narration and dialogue, one file per line (109 lines) | `stage5/audio/vo/*.flac` (48 kHz, 24-bit) + `vo_report.json` | Processed voice chains as heard in the mix, before music. |
| Mixed soundtrack: master | `stage5/audio/mix/master.flac` (48 kHz, 24-bit) | The exact audio in the MP4, before AAC encoding. |
| Stems | `stage5/audio/mix/stem_VO.flac`, `stem_MUSIC.flac`, `stem_SFX.flac` | Pre-master levels; the master is their sum plus master gain and limiter. |
| Cue and SFX log, audio QC | `stage5/audio/mix/mix_report.json`, `qc_audio.json` | 33 music-cue entries, 68 SFX placements, every voice placement. |
| Video QC data | `stage5/work/qc_video.json` (copy of the render QC) | |
| Contact sheet (from the encoded MP4) | `stage5/contact_sheet.jpg` | One frame per segment, O1 → E1. |
| Build scripts | `_build/stage5/` (`vo.py`, `timeline.py`, `synth_p2.py`, `mix.py`, `qc_audio.py`, `render.py`, `qc_video.py`, `script_check.py`) | Re-running them in order reproduces everything. |

## 2. Runtime and export specification

| | Measured | Requested |
|---|---|---|
| Runtime | **11:52.2** (712.2 s) | about 12:27.8 "subject to the approved recorded dialogue and timing method" (see §6.1) |
| Container | MP4, faststart | MP4 |
| Video | H.264 High, 1920×1080, square pixels (16:9), 30 fps constant, yuv420p, BT.709, CRF 17 (average 3.0 Mb/s), 21,366 frames | H.264 1920×1080 16:9 |
| Audio | AAC-LC, 48 kHz stereo, requested at 320 kb/s (the encoder averaged 248 kb/s on this material) | AAC |
| A/V sync | Both streams start at 0.000 s; lengths differ by one video frame (no drift) | |
| Watermark / branding overlays | **None.** The only branding is the approved O1 logo reveal and the E1 end card. | none |

## 3. Picture QC

- **Scene order:** O1, O2, P01–P54 and E1 are all present, in Stage 3 order. The renderer refuses to start if the order differs from `story.py`.
- **Missing assets:** none. The preflight loaded every source: the 37 approved finals in `stage4/scenes/` (P02 handled as below), the approved `REF_MEERA_PHOTO_v2_thread_patch`, and the Part 1 reuses S06, S08, S09, S15, S17, S25, S33 and S35.
- **Black-frame detection** (`blackdetect`, d ≥ 0.25 s, pixel threshold 0.06) found 8 stretches, all expected:

  | Scene | Time | Mean / max luma | Reason |
  |---|---|---|---|
  | O1 | 0.0–0.4, 4.4–4.9 | 1 / 63, 6 / 102 | logo reveal from black; fade out before the headphone card |
  | O2 | 7.0–7.7 | 2 / 40 | card fades out; P01 opens on "Black." |
  | P02 | 16.7–17.4 | 0.1 / 5 | designed glow-down to almost black, during the true silence |
  | P22 | 212.6–213.4 | 6 / 139 | inbox rows scrolling in (dark UI, text visible) |
  | P52 | 657.4–672.7, 680.3–682.7 | 9 / 249, 5 / 229 | Okafor's messages and the 312th message: dark screens with readable text |
  | P54 | 704.0–705.3 | 0 / 0 | "Silence, then black" |

- **Frozen-frame detection** (`freezedetect`, ≥ 2 s) found 15 stretches. All are locked-off or static shots by Stage 3's camera column, or held graphics:
  - Locked-off or static shots: P25 (locked-off time-lapse), P53 (locked off), E1 hold.
  - Held graphics: P22 inbox at rest, P31 the "1", P32 replay, P37 "Just me." fading, P52.
  - P07: the slow tilt falls below the detector threshold, then "holds on the horizon a beat too long".
  - P15: B is static.
  - P45: the photo on the screen is held before the slow cross-dissolve.
- **Contact sheet:** `stage5/contact_sheet.jpg`.
- **HALO:** HALO appears only as the approved amber ring with a dark centre lens: P05, P36, P53 and in-frame rings. The E1 ring is Part 1's end-card ring. There is no robot or humanoid anywhere.

## 4. Audio QC

| Check | Result |
|---|---|
| Integrated loudness (MP4) | **−14.3 LUFS** (target −14) |
| True peak (MP4) | **−1.5 dBTP** (limit −1.0) |
| Sample peak / clipping (master) | −2.05 dBFS, **0 clipped samples** |
| Loudness range | 12.4 LU (dynamic, cinematic; the quiet scenes are intended) |
| Dialogue over music and SFX, speech band 300 Hz–4 kHz, 0.4 s windows | median **+22.6 dB**, 5th percentile +7.5 dB |
| Music under voice / in voice gaps (pre-master) | −42.7 / −39.8 dBFS median: automatic two-band ducking (Part 1 settings) |

The 87 voiced windows under +10 dB were all checked. Every one is a breath gap or a trailing word decay, with the voice at −42 to −58 dB. **None has music or SFX over a spoken word.** Three real overlaps were found and fixed during the mix:
- **P43:** the metal scrape was lowered.
- **P46/P47:** the bar ring was shortened, and the connector latch now lands before Ira's first word.
- **P53:** the slowed chime now sits in the gap before "No.".

**Silences** were measured on the master. None contains voice.
- **True digital silence:** P02 (1.0 s), P33 (1.6 s) and P54 (3.0 s), all at −240 dBFS.
- **Faint room tone only, no music:** P16 −69.5, P26 −53.1, P35 −53.6, P37 −58.9 and P53 (2.0 s, HALO's longest silence) −59.0 dBFS.

**Script check (ASR):** faster-whisper on all 109 lines; 1,324 words. Ten lines differ, all of them ASR spelling, not delivery:
- Meera → "mirror", Lin → "Lynn"
- Haddad → "hadad", Ira → "yira"
- "every one" → "everyone", "No" → "now"
- writing/riding, talked/talk, a/the, me/may

The phonemes were checked in Kokoro:
- Ira is ˈiəɹə ("EE-ruh").
- akka, Appa and Amma are in Meera's approved Chatterbox takes, as auditioned.

No line was rewritten, shortened or added.

## 5. Voices (as approved)

| Role | Engine and voice | Processing |
|---|---|---|
| Narrator | Kokoro `am_michael`, Part 1 settings (speed 0.95–0.96) | Part 1 chain: HPF 70 Hz, gentle 2:1 compressor |
| Ira | Kokoro `af_nicole` 0.97, Part 1 pronunciation lexicon | Part 1 chain: HPF 90 Hz, small room echo; recorded statement (P47) mic'd closer (HPF 120, LPF 9 kHz) |
| HALO | Kokoro `af_heart` 0.90, Part 1 | Part 1 chain: band-limit, chorus, short echo ("half processing" lines use Part 1's HALO_LIGHT) |
| Meera | **Chatterbox, HF Alpha configuration of the approved `Meera_7_Chatterbox_hf_alpha.m4a`** (reference `ref_meera_hf_alpha`, exaggeration 0.6, cfg 0.35, temperature 0.75, seed 7). Her two lines are the approved takes themselves. | Subtle deep-space band (150 Hz–7 kHz) and one brief −8 dB dropout |

Natural delivery, with no change to the voice assignments:
- Pauses vary by sentence length and punctuation (0.27–0.6 s), with longer turn gaps in slow scenes.
- HALO is phrased in clauses.
- There is no pitch shifting, no added breathing and no heavy filtering.

## 6. Deviations and remaining issues. Please review.

1. **Runtime 11:52.2 instead of about 12:27.8.**
   - Stage 3's 12:27.8 was an estimate from Part 1 speaking rates. The episode is now timed by the Stage 3 method on the measured lengths of the recorded lines.
   - Every Stage 3 hold and silence is kept at its scripted length.
   - Reaching 12:27.8 would mean slowing the voices further, which caused Kokoro artefacts below about 0.86× speed, or padding the holds. I did neither without asking.
2. **P02 is still PENDING your review.** It was made exactly per the edit notes:
   - It animates from the approved P01: a 4.5 px soft local fingertip lift, anchored at the knuckle, with the key, bracelet and sleeve masked.
   - It glows down to the P02 grade (−2.3 stops, blue −35 %, left side darkened), then to almost black in the true silence.
   - The camera is static.
   - Watch 0:14.4–0:17.3.
3. **How each graphic scene was built in the edit.** Stage 3 specified "Graphic" for these scenes; these are my layout choices, so check them:
   - **P21 outbox, P22 inbox:** the rows other than the scripted message show only time, route and an unreadable bar. No message text was invented.
   - **P26:** the audio card's waveform is drawn from Meera's actual takes.
   - **P30:** the day-17 keystroke rows are the keystrokes of the approved message "Do you remember the tamarind tree?".
   - **P31:** the search on the handheld.
   - **P32:** the replay types with one typo and its correction ("strom" → "storm"), with "REPLAY 4 MIN 02 S".
   - **P41:** the schematic labels are RECORDER and TRANSMITTER only.
   - **P48:** the send bar.
   - **P52:** Okafor's screens, then the 312th message in a distinct cold white-blue.
4. **Interpretations where Stage 3 left a choice:**
   - **P25:** the two jump cuts go P25a → P25b → P25a, with the ELAPSED counter at +40 MIN, +80 MIN and +83 MIN.
   - **P15 B:** uses Part 1 S17, framed on the left-wrist bracelet.
   - **P13, P16 and P45:** the approved photo is perspective-composited into P13's centre screen. In P13 it loads line by line.
   - **P37:** "Just me." appears as Part 1's panel, fading over a darkened P35.
   - **E1:** uses Part 1's logo crop, with "CS VAULT ORIGINALS" small beneath it.
5. **Music rights:** two of the four Pixabay tracks are Content ID registered: B "Cold Orbit" and D "Cinematic Suspence". The licence evidence is in `stage5/assets/music/LICENCE_EVIDENCE.md`. YouTube may show a claim, which can be disputed with that licence.
6. **Chatterbox watermark:** Chatterbox embeds an inaudible Perth watermark in Meera's two lines. It is part of the MIT-licensed model.
7. **One mix change to the timing of a cue:** the P28–P31 riser now stops exactly on the picture cut into P31. It used to stop 0.35 s later.
8. **Render incident (fixed):** the first full render stalled at frame 19,800 because the frame cache used up the memory. It was re-rendered in segments with a bounded cache.
   - Joining the MP4 segments directly dropped 3 frames. The segments were therefore joined as raw H.264 streams.
   - The final file has all 21,366 frames, and both streams start at 0.

Nothing was regenerated or replaced:
- No approved image was modified.
- No Stage 3 document, script line, scene order or timing method was changed.
