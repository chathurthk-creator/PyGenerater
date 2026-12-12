# Part 2: "Someone Had to Answer". v3 (20 s branded opening): production and QC report

Rendered and checked on 12 Dec 2026, after you approved the v3 proposal (`stage5/05_v3_opening_and_timeline_proposal.md`):
- the opening as in the preview;
- the P23 and P26 overlaps;
- no P22 change;
- 7:12.2.

The figures below were measured on the final encoded MP4 and the master.

**Status:** for your final review. Nothing is marked approved, and **P02 is still pending**.

## 1. Deliverables

| Item | Where | Notes |
|---|---|---|
| **v3 MP4** | `stage5/v3/work/render/NobodyAnswered41Days_Part2_SomeoneHadToAnswer_v3.mp4` (176.6 MB, md5 `ab38ff18…1578d`) | Sent to you directly. Not committed (over GitHub's 100 MB limit). |
| Contact sheet (from the encoded MP4) | `stage5/v3/contact_sheet_v3.jpg` | 50 tiles: P01, P02, O1, O2, P03 … P54, E1 |
| Master and stems | `stage5/v3/audio/mix/master.flac`, `stem_VO/MUSIC/SFX.flac` | The voice lines are the v2 recordings, unchanged (`stage5/v2/audio/vo/`). |
| Cue log, audio QC, video QC | `stage5/v3/audio/mix/mix_report.json` (44 music-cue entries, 57 SFX, 80 voice placements), `qc_audio.json`, `stage5/v3/work/qc_video.json` | |
| Build scripts | `_build/stage5_v3/` (`cut.py`, `timeline.py`, `synth_v3.py`, `mix.py`, `render.py`, `qc_audio.py`, `qc_video.py`) | v1 and v2 scripts are unchanged. |
| Earlier versions (unchanged) | v2 6:58.2: `stage5/v2/work/render/…_7min.mp4` (md5 `6d5da5c2…`); v1 11:52: `stage5/archive_v1_11m52/` (md5 `002e796e…`) | Both md5s re-checked after this render. |

## 2. Runtime and export

| | Measured |
|---|---|
| **Runtime** | **7:12.2** (432.2 s), exactly as in the approved timeline |
| Video | H.264 High, 1920×1080, 30 fps constant, yuv420p, BT.709, CRF 17 (average 3.2 Mb/s), **12,967 frames** (= 432.23 s × 30; none dropped) |
| Audio | AAC-LC, 48 kHz stereo, requested at 320 kb/s (the encoder averaged 249 kb/s) |
| A/V sync | Both streams start at 0.000 s; lengths differ by 18 ms (under one frame, no drift) |
| Watermark | None. The only branding is the CS VAULT intro and the end card. |

## 3. Opening (as approved in the preview)

| Time | Segment |
|---|---|
| 0:00.0–0:06.5 | Hook: P01, P02 |
| 0:06.5–0:21.5 | CS VAULT intro (15.0 s): particles gather into the approved shield and wings; the mark locks at 0:11.5; light sweep; the CS VAULT wordmark is revealed; the full approved artwork blooms in; **ORIGINALS** appears at 0:16.1; slow push; fade to black |
| 0:21.5–0:26.5 | Headphone card: icon and **"For the best experience, wear headphones."** with a soft air swell |
| 0:26.5–0:29.4 | Episode title |
| 0:29.4 → | Story (P04 onward) |

The picture and sound of the opening are identical to the preview you approved.

## 4. Picture QC

- **Scene order:** P01, P02, O1, O2, P03 … P54, E1, as in `cut.py`. The renderer checks the order against the timeline before it starts.
- **Missing assets:** none. Approved images and the approved logo artwork only; nothing was regenerated, replaced or modified.
- **Black-frame detection** (d ≥ 0.25 s, pixel threshold 0.06) found 7 stretches, all intended:

  | Scene | Time | Mean / max luma | Reason |
  |---|---|---|---|
  | P02 → O1 | 0:06.3–0:07.6 | 1.0 / 3 | P02's glow-down and true silence, then the intro rising out of black |
  | O1 | 0:21.2–0:22.2 | 2.8 / 8 | the intro's fade to black into the headphone card |
  | O2 | 0:25.8–0:26.6 | 1.5 / 39 | the card's fade out before the title fades in |
  | P22 | 2:03.7–2:04.5 | 6 / 136 | inbox rows scrolling in (dark UI, text visible) |
  | P52 | 6:28.4–6:45.1, 6:47.4–6:47.7 | 9 / 245, 6 / 237 | Okafor's screens and the 312th card (dark, text readable) |
  | P54 | 7:06.7–7:07.3 | 0 / 0 | "Silence, then black" |

- **Frozen-frame detection** (≥ 2 s) found 13 stretches. All are held graphics or static by design:
  - Held graphics: the headphone card text; P22 inbox at rest; P31 "1"; P32 end of replay; P37 "Just me."; P52 screens.
  - Static by design: P25 time-lapse; P53 (locked off, with the designed silence); E1.
  - P15 B is static, and P45 holds the photo before the dissolve.
- **Unintended black or frozen frames: none.**

## 5. Audio QC

| Check | Result |
|---|---|
| Integrated loudness (MP4) | **−14.3 LUFS** (target −14) |
| True peak (MP4) | **−1.4 dBTP** (limit −1.0) |
| Sample peak / clipping (master) | −2.05 dBFS, **0 clipped samples** |
| Loudness range | 8.5 LU |
| Dialogue over music and SFX, speech band, windows fully inside speech (490) | median **+24.9 dB**, 5th percentile **+13.6 dB** |
| Same, all windows with any voice (698) | median +23.4 dB, 5th percentile +5.8 dB |
| Music under voice / in narration gaps (pre-master median) | −37.0 / −31.6 dBFS |
| Intro and card level (3 s windows) | intro up to about −13.3 LUFS, just under the narration around it; card about −21.5 LUFS |

**Low-margin windows checked.** I checked the four full-speech windows under +10 dB, stem by stem, in 0.1 s steps:
- 1:24.8 (P15)
- 4:56.0 (P41)
- 5:40.4 and 5:40.8 (P47)

In each one the voice sits at −17 to −22 dB and the music at −33 to −38 dB, which is 12–18 dB clear. The low speech-band figure comes from quiet syllables sharing frequencies with the pad or piano. **No music or SFX covers a spoken word.** These are the same music levels as v2.

**Designed silences** (none contains voice):
- **True digital silence:** P02 (0.8 s), P33 (1.0 s), P53 (1.5 s, after the 312th reveal).
- **P54 (1.5 s):** the two unresolved piano notes decay into its first 0.6 s, then silence to black.
- **Faint room tone only:** P16, P26 and P37.

Story logic, voices, Meera's approved takes and the 312th sting are as in v2: unchanged.

## 6. Licences

- **Licensed music:** only Pixabay tracks A ("Dark Suspense Atmosphere") and C ("Intersect"), re-checked today. Both are under the Pixabay Content License with no Content ID label; see `stage5/assets/music/LICENCE_EVIDENCE.md`.
- **The new intro and card sound** is original synthesis (`_build/stage5_v3/synth_v3.py`): no samples and no third-party music.
- **The intro picture** uses only your approved logo artwork, `CS_Vault_logo_frame.png`.

## 7. For your review

1. **P02 is still pending** (0:03.9–0:06.5).
2. **Runtime 7:12.2:** over 7:00 by 12.2 s, as you accepted in the proposal.
3. The intro reaches its full artwork at about 0:17. The tagline from the approved artwork, "MYSTERIES · SECRETS · STORIES BEYOND THE IMAGINABLE", is visible under ORIGINALS, as drawn in the artwork.
