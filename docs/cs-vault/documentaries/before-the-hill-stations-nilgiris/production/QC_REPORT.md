# QC report: *Before the Hill Stations* (review cut, narrator 04)

File: `Before_the_Hill_Stations_REVIEW_CUT_narrator04_1080p30.mp4` (in the delivery ZIP). Measured by `tools/qc.py`; raw output is in `render/qc_hm_omega.json`.

**Status: REVIEW CUT, not for publication.** The Kandelmund passage (ch. 4) is pending community review and the script isn't locked. Two marks are burned into this cut until both are cleared: the "REVIEW CUT" corner mark and the "⚑ Passage pending community review" tag.

## 1. Technical specification

| Check | Target | Measured | Result |
|---|---|---|---|
| Video codec | H.264 | H.264 High, yuv420p | ✅ |
| Resolution and frame rate | 1920×1080, 30 fps | 1920×1080, 30/1, 28,660 frames | ✅ |
| Video bitrate | — | ≈ 26 Mb/s (CRF 17, `-tune film`) | ✅ above YouTube's 1080p recommendation |
| Audio codec | AAC | AAC-LC, 48 kHz stereo, 320 kb/s setting (≈ 281 kb/s measured) | ✅ |
| Duration | 15–18 min | **15:55.3** (picture and timeline match within 0.01 s) | ✅ |
| Fast start (moov atom first) | yes | yes | ✅ |
| Integrated loudness | −14 LUFS | **−14.0 LUFS** | ✅ |
| True peak | ≤ −1.0 dBTP | **−1.4 dBTP** | ✅ |
| Loudness range | — | 3.1 LU | ✅ (narration-led) |
| Frozen frames (≥ 4 s, no motion) | none | none | ✅ (every shot moves) |
| Unreadable asset files | none | none (66 images; every file opens) | ✅ |
| Image shots without a source label | none | none | ✅ |
| AI "Recreation" shots | labelled if used | none used | ✅ |

## 2. Black and silence (all intentional)

| Time | Length | What it is |
|---|---|---|
| 0:00.0 | 2.1 s black | Fade up from black into the hook |
| 0:50.7 | 0.5 s black | Dip after the logo sting, into chapter 1 |
| 3:07.7, 6:30.5, 11:47.6 | 0.4–0.5 s black | Dips between chapters |
| 7:59.8 | 1.9 s near-silence | Scripted silence after the 1837 refusal (block 4.07) |
| 14:25.8 | 2.3 s black | The pause before the close (ch. 7) |
| 15:47.9 to 15:49.6 | 1.5 s silence, 0.6 s black | The pause after the reflective last line, before the end screen |

## 3. Edit rhythm

- **165 shots**, average **5.8 s**.
- Every photograph or archive shot is between 2.5 and 8 s; images longer than 7.5 s were split into two or three framings.
- **22 shots run longer than 8 s, and all are graphics:**
  - quote cards, held long enough to read the full quotation and its source line;
  - the animated plateau maps and the area-to-scale graphic;
  - the "privilege" typographic sequence (15.8 s);
  - the 15 s visual-only map beat the script asks for.
- Two shots under 2.5 s, both deliberate short blacks (chapter dips).

## 4. Overlays and labels

- Source labels: every archive image carries creator, date and holding institution. Present-day photos read "Present day · …". Designed graphics read "Illustration" or "Schematic".
- Long labels wrap onto two lines so they never run under the timeline bar (fixed during QC).
- Timeline bar (chapters 0 and 3–5): 1836, 1837, 1840 and 1843 are each lit only in the passages about that year.
  - 1836: the marks.
  - 1837: the refusal.
  - 1840: the cession.
  - 1843: the despatch.
  - Unlit, with no year highlighted, everywhere else.
- Chapter 4: the held attribution line ("As reported by the Todas of Kandelmund … quoted in Cederlöf 2002") stays up for the whole passage the script specifies, and the ⚑ review tag sits top-right.
- The 1837 statement appears only as typed text on a plain card; there's no imitation document. The 1848 map appears only as a labelled schematic, and the grassland change as areas to scale ("not a map").
- The temple is named in the narration only, never shown. There are no sacred spaces, rituals or funerals, and no archive portrait is presented as a named person.

## 5. Audio

| Check | Measured |
|---|---|
| Narration rate (04), whole film | **136 wpm** including the script's pauses (1,917 words in 845 s of chapter audio): inside 135–150. Per chapter 130–145 wpm. The articulation rate *between* pauses is ≈ 155 wpm (146–162 by chapter), so the voice speaks briskly and the pauses carry the pace. If it feels fast, lower `speed` from 0.96 to about 0.92 in `tools/narration.py` and rebuild. |
| Narration rate (03, alternative) | **127 wpm** including pauses (143 between pauses): **below the 135–150 target.** Not used in the master; raise its `speed` (0.97 → about 1.04) if you choose 03. |
| Narration accuracy | Each of the 62 blocks was transcribed with Whisper and compared with draft 2 (`narration/<voice>/qc_blocks.json`). **No missing or added words.** The lower-scoring blocks are transcription spelling only: numerals ("210" for *two hundred and ten*, "90%", "21st"), and Toda, Kota, Kurumba and Irula names spelled phonetically by the recogniser ("Todor", "coaters"). |
| Narration level | Chapter files −18 LUFS each; in the mix the voice sits ≈ 25 dB (median) above the music in the speech band, and ≥ 13 dB at the 5th percentile |
| Music ducking | Two-band (speech band −12 dB, lows −6 dB), 80 ms attack, 450 ms release |
| Music / SFX | Original score and synthesised wind/bell, made in code for this film: no third-party audio, no Content ID exposure |
| Logo sting | The existing CS VAULT sting with its own audio, unchanged, at 0:46.8; music and SFX clear for it |

## 5a. Captions

`…_captions_en.srt` has 220 cues, taken word for word from draft 2. Each narration block's start and end are measured exactly. Within a block, cues are spread by text length, so a cue can lead or trail the voice by a fraction of a second. YouTube's auto-sync ("Upload file → with timing" or "Auto-sync") can tighten them if you want.

## 6. Problems found during production, and what was done

1. **Narration noise build-up (fixed).**
   - Symptom: the processing chain ran a 12 kHz low-pass at a 24 kHz sample rate (the Nyquist limit), so a hiss slowly built up through each chapter.
   - Fix: audio is now resampled to 48 kHz before filtering.
   - Check: every block's crest factor came back to ≥ 5.
2. **Years read as plain numbers (fixed).**
   - Symptom: the voice read "1840" as "one thousand eight hundred and forty".
   - Fix: years are converted to spoken form in the text sent to the voice model only ("eighteen forty").
   - The script itself is unchanged.
3. **Citation correction (made).** Sullivan's letter of 31 Dec 1829 is on **p. 329** of Grigg (1880), not p. 330. Corrected in `../02_verification_log.md` (rows 31 and 45) after checking the scan; the on-screen label reads p. 329.
4. **Wikimedia rate limiting (worked around).**
   - Problem: the image server refused most requests (HTTP 429).
   - Workaround: images were fetched from Wikimedia's thumbnail service at 3840 or 1920 px, or at original size when smaller.
   - Thirteen archive originals are under 1920×1080 (the smallest is 320 px). They're framed over a blurred copy of themselves at no more than 2.2× enlargement, never blown up to fill the frame.
5. **Album page (fixed).** The Rijksmuseum scans show a whole album page; the edit crops to the mounted print. The full scans are in `assets/images/`.
6. **Render memory (fixed).** The first full render was killed for lack of memory, because frames queued faster than the encoder could take them. The renderer now works in bounded batches; the delivered file is a complete, clean render (28,660 frames checked).
7. **An empty download** from an interrupted session was found by the asset check and downloaded again.

## 7. Not done or not supported (see `00_PRODUCTION_CHECKLIST.md` §3)

- **No photoreal AI images or AI video:** this environment has no image or video model. The Recreation prompts are in `02_scene_plan.md`.
- **No moving footage:** none cleared for commercial use was found, so stills with controlled moves are used.
- **Narrator 03 picture not rendered.** Its narration, timeline and finished mix are delivered; `tools/render.py bm_fable` renders it in 30–40 minutes.
- **No Premiere or Resolve project file.** The edit lives in `project/timeline_*.json` (every shot, move, overlay and narration placement) and `project/shot_list_narrator04.csv`, which the included tools render.

## 8. Before publication (your decisions)

- Community review of ch. 4 completed and its outcome applied.
- Script locked.
- Narrator confirmed.
- Vasamalli quotation permission.
- End-screen next video.
- Title and thumbnail.

After that, render with `--final` to remove the review marks and re-run this QC.
