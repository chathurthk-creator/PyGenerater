# QC report: CS VAULT DARK FILES · Episode 01 (review cut, narrator 04)
**The Land They Refused to Sell | The Forgotten Mystery of the Nilgiris** (working title)

File: `CS_VAULT_DARK_FILES_E01_REVIEW_CUT_narrator04_1080p30.mp4`. Everything below was measured on the **delivered MP4**: decoded frames and its audio, not the renderer's internal images.
- `tools/qc.py` (technical checks) writes `render/qc_hm_omega.json`.
- `tools/qc_brand.py` (branding checks) writes `render/qc_brand_hm_omega.json`, plus contact sheets in `render/qc_frames/`.

**Status: REVIEW CUT, not for publication.** Both marks are still burned in:
- the "REVIEW CUT · not for publication" corner mark;
- the ch. 4 "⚑ Passage pending community review" tag.

They come off only once all of these are done:
- the Toda community review is complete and its outcome applied;
- the script is locked;
- the Vasamalli quotation is cleared, or removed;
- the narrator, title and thumbnail are confirmed.

## 1. Branding checks (what you asked for)

| Check | How it was measured | Result |
|---|---|---|
| **Logo animation is really in the video** | 46 frames decoded from 0:00–0:04.6 of the MP4. Average brightness rises from 0.1 to 66.5 (the peak, 1.7 s), and every 0.1 s step after the 0.6 s dark lead-in changes the picture (mean 5.4, minimum 0.5 on a 0–255 scale). There are no static frames. Contact sheet: `qc_frames/logo_intro_sheet.jpg` | ✅ **animated** |
| **Logo not stretched or distorted** | The frame at 0:04.0 is compared with the official `CS_Vault_logo_frame.png`. Horizontal and vertical scale were searched **independently** from 0.97 to 1.03; a stretched logo would fit best with different values. Best fit: **x 1.000, y 1.000** (0.0 % difference), correlation **0.989**. The small remainder is the added light (bloom and motes), not geometry. | ✅ **proportions identical** |
| Logo design, colours and lettering | No redrawing. Every frame is the official logo image with light added, under uniform scaling (`brand.camera` keeps a 16:9 crop box). | ✅ |
| **Headphones message readable** | Text luminance 228 on a 11 background: contrast **15.4 : 1** (WCAG AAA needs 7 : 1). On screen 0:04.6–0:08.2 (**3.6 s**), with a fade-in, so it is fully up for about 3 s. Frame: `qc_frames/headphones.jpg` | ✅ |
| **Hook starts straight after the intro** | The headphones card ends at 0:08.2, then 1.0 s of black, then the first narration word at **0:09.2** (block 0.00, the script's own first line, no greeting). The voice stem is silent before that point. The Kandelmund 1837 image is at full brightness 0.6 s after the first word. Sheet: `qc_frames/hook_transition.jpg` | ✅ |
| Transition logo → headphones → hook | Logo dips to black over its last 0.55 s; headphones card fades up and down; the hook fades up from black | ✅ smooth, no hard flash |
| **Series identity consistent** | "CS VAULT DARK FILES · EPISODE 01" title card **once** (0:53.98–0:59.98). Logo appears **twice only**: the intro and the outro. The old sting is not used anywhere. The thumbnail and the description use the same series line. | ✅ |
| **Review marks visible** | Letter-versus-box brightness of the "REVIEW CUT" mark, sampled every 45 s across the film plus over the logo intro and the outro: 75–105 on every sample (above 20 = present). The ch. 4 tag is present on all **9** ch. 4 shots (8:33.4–9:13.2), scoring about 99 on each. Frame: `qc_frames/ch4_review_tag.jpg` | ✅ |
| **Music not overpowering the narration** | Loudness by section (LUFS): logo −16.1 · headphones −19.6 · **hook −13.2** · series card −20.5 · **chapter 1 −13.7** · outro −19.8. The branding sits below the narration. Under the voice, music is ducked about 25 dB (median) in the speech band, and at least 13 dB at the 5th percentile. | ✅ |
| Outro | Closing line, 1.2 s pause, the animated logo, which settles upward, then "CS VAULT DARK FILES", "MORE FROM THE VAULT" and "Subscribe for the next file". Fade to black. Sheet: `qc_frames/outro_sheet.jpg` | ✅ |

## 2. Technical specification

| Check | Target | Measured | Result |
|---|---|---|---|
| Video | H.264, 1920×1080, 30 fps | H.264 High, yuv420p, 1920×1080, 30/1, **29,152 frames** | ✅ |
| Video bitrate | — | ≈ 25.9 Mb/s (CRF 17, `-tune film`) | ✅ |
| Audio | AAC | AAC-LC, 48 kHz stereo, 320 kb/s setting (≈ 283 kb/s measured) | ✅ |
| Duration | — | **16:11.7** (file 971.73 s vs timeline 971.74 s) | ✅ |
| Fast start | yes | yes | ✅ |
| Integrated loudness | −14 LUFS | **−14.0 LUFS** | ✅ |
| True peak | ≤ −1.0 dBTP | **−1.3 dBTP** | ✅ |
| Loudness range | — | 3.5 LU | ✅ |
| Frozen frames (≥ 4 s) | none | none | ✅ |
| Unreadable or missing images | none | none (every file opens; all are in the register) | ✅ |
| Image shots without a source label | none | none | ✅ |
| AI "Recreation" shots | — | none used | ✅ |
| Audio glitches | none | no clicks, dropouts or clipping: the true peak is under the limit, the spectrogram was checked, and every silence is intentional (§3) | ✅ |

## 3. Black and silence (all intentional)

| Time | Length | What it is |
|---|---|---|
| 0:00.0 | 0.6 s black | The logo starts from darkness |
| 0:07.8–0:09.3 | 1.5 s black | Headphones card fades out, a 1 s breath, then the hook fades in |
| 0:53.9, 0:59.7 | 0.6–0.7 s | Dips into and out of the series card |
| 3:16.9, 4:47.5, 6:39.7, 10:03.0, 11:56.8 | about 0.5 s | Dips into the chapter cards |
| 8:09.0 | 1.9 s near-silence | Scripted silence after the 1837 refusal (block 4.07) |
| 14:35.0 | 2.3 s black | The pause before the close (ch. 7) |
| 15:57.3–16:00.4 | 2.8 s quiet, 2.1 s black | The pause after the last line, before the outro logo |

## 4. Edit rhythm

- **168 shots**, average **5.8 s**.
- Archive and photograph shots run 2.5–8 s; longer images are split into two or three framings.
- 23 shots run over 8 s. All are graphics or brand cards: the quote cards, the animated maps, the "privilege" sequence, the 15 s visual-only map beat, the series card and the 12 s outro.
- 3 shots are under 2.5 s, all deliberate (the chapter dips and the 1 s pre-hook black).

## 5. Overlays, labels and content rules (unchanged from the earlier QC; re-checked)

- Every archive image carries creator, date and holding institution. Present-day photos read "Present day · …". Graphics read "Illustration" or "Schematic". Brand cards carry no source label.
- Timeline bar: 1836, 1837, 1840 and 1843 are each lit only during that year's passage.
- **No AI video, no AI images, no new moving footage.** None cleared for commercial use was found. Movement comes from camera moves on stills, parallax drift, animated maps and the animated title cards.
- The 1837 statement appears only as typed text; the 1848 map only as a labelled schematic; the temple is named in the narration only, never shown.

## 6. Narration

| Check | Measured |
|---|---|
| Text | Unchanged draft 2 (62 blocks, 1,917 words). Whisper check per block: no missing or added words. |
| Rate (04) | 136 wpm including the script's pauses; about 155 between pauses |
| Rate (03, alternative) | 127 wpm including pauses: **below the 135–150 target**. Not in the master. |

## 7. Captions

`…_captions_en.srt`: 220 cues, word for word from draft 2, re-timed to the new structure (first cue at 0:09.2). Within a narration block, cues are spread by text length, so a cue can lead or trail the voice by a fraction of a second. YouTube's auto-sync can tighten them.

## 8. Not done or not supported

- **No moving footage added.** None cleared for commercial YouTube use was found. If you supply licensed clips, the renderer accepts MP4 shots.
- **No AI images or AI video.** No such model is available here, and none is claimed.
- **Narrator 03 picture not rendered.** Its narration and a mix on the new structure are delivered; `render.py bm_fable` renders it in about 45 min.
- **No Premiere or Resolve project.** The edit is `project/timeline_*.json` plus `project/shot_list_narrator04.csv`, rebuilt by the included tools.
- **Headphone icon:** a simple line drawing. It's readable, but it could be refined if you want something more detailed.

## 9. Before publication (your decisions)

1. Toda community review of ch. 4 completed and its outcome applied.
2. Script locked.
3. Vasamalli quotation permission, or the quote removed.
4. Narrator confirmed (04 master, 03 alternative).
5. Final title and thumbnail confirmed (see the title accuracy note in `00_PRODUCTION_CHECKLIST.md` §0).

Then render with `--final` (removes both marks) and re-run both QC scripts.
