# Deliverable 6 — Video Assembly Instructions

> **Don't start this stage until the script and image plan are approved and all 96 images are generated and checked.**
>
> *Revised for the 8:59 cut.* Main documentary: **08:59** (cold open + 15 s logo + 8 chapters). End screen: **+20 s, not counted** in the main runtime. Uploaded file: **09:19**.

## 1. Output specification (CS Vault standard)

| Setting | Value |
|---|---|
| Resolution | 1920 × 1080 (16:9) |
| Frame rate | 24 fps (constant) |
| Container / codec | MP4, H.264 High Profile, level 4.1, progressive |
| Video bitrate | 2-pass VBR, target 12 Mbps, max 16 Mbps (or CRF 18) |
| Colour | Rec.709, full-range off (video levels) |
| Audio | AAC-LC, stereo, 48 kHz, 320 kbps |
| Loudness | −14 LUFS integrated, ≤ −1 dBTP |
| Subtitles | English `.srt` uploaded as a separate caption track (not burned in) |
| Logo intro | The existing CS Vault logo animation, **exactly 15.0 s (360 frames)** |

## 2. Assembly order

1. **Record the narration first.** Use a human voice or the TTS voice from the previous documentary, so the channel sounds the same. Use the *clean read-through* in Deliverable 2, and record each chapter as its own file.
2. **Lock the timeline to the voice.** Place the narration and cut out mistakes. The real voiceover sets the timing. The timestamps in `06b_edit_timeline.csv` are estimates, so slide each image to start on its narration line.
3. **Place the images** `S01.png`–`S96.png` in order, using the scene/narration mapping in `03_storyboard.md`.
4. **Add the logo intro** straight after the hook image S07 (estimated 00:30–00:45).
5. **Apply camera motion** (section 3) and **transitions** (section 4).
6. **Add the chapter title cards and the statistic text** (section 5).
7. **Music, then SFX, then the mix** (Deliverable 5).
8. **Subtitles** (section 6).
9. **Colour pass and grain** (section 7).
10. **Export and QC** (section 8).

> **Logo position (confirmed):** the 15-second CS Vault logo plays immediately after the opening hook.

## 3. Camera motion on still images (Ken Burns)

- **Prepare images:** upscale each image to **2304 × 1296 (120%)** with a good upscaler (Topaz, Real-ESRGAN, or Resolve Super Scale) so zooms stay sharp. If ChatGPT gives you 1536 × 1024 (3:2), crop to 16:9 first, keeping the subject in the central safe area the prompts asked for.
- **Motion types** (each scene's type is listed in the storyboard):
  - *slow push-in*: scale 100% → 108% across the full clip, ease-in-out.
  - *slow pull-out*: 108% → 100%.
  - *pan left→right / right→left*: scale 106%, move the X position by 6–8% of frame width.
  - *tilt up / down*: scale 106%, move Y by 5–6%.
  - *ultra-slow push-in*: 100% → 104% (for intimate close-ups).
  - *static with gentle drift*: 102%, float 1–2%.
  - *slow rotate*: 0° → 1.5° rotation plus 100% → 106% scale (top-down shots only).
- **Never reverse direction within one clip.** Alternate motion direction between neighbouring shots so the edit doesn't feel mechanical.
- **Optional depth:** for a handful of key shots (S01, S07, S18, S38, S42, S73, S95), add a 2.5D parallax by separating foreground and background layers in After Effects or Resolve Fusion. Keep it subtle.

## 4. Transitions

| Type | Use | Length |
|---|---|---|
| Hard cut | Within a scene's emotional beat, for quick memories and impacts | 0 |
| Cross-dissolve | Default between thoughts | 0.8–1.0 s (19–24 frames) |
| Light-leak dissolve | Into or out of memories (S17, S46) | 1.0–1.2 s |
| Dip to black | End of every chapter | 1.0–1.5 s |
| Fade from black | Start of every chapter card | 1.0 s |
| Match cut | S03 ↔ S93 (portrait framing), S01 ↔ S92 (house exterior) | cut |

The transition after each scene is listed in the `transition_out` column of `06b_edit_timeline.csv`.

## 5. On-screen text (CS Vault branding)

Reuse the **same fonts, colours, positions and animation presets as the previous CS Vault documentary.** If no preset exists yet, use this:
- **Documentary title** (over S07, before the logo): serif title (e.g. *Cormorant Garamond SemiBold*), warm off-white `#F3EBDD`, fading in over 1.5 s with a slow letter-spacing expansion.
- **Chapter cards** (S08, S18, S29, S43, S53, S63, S73, S86): a small caps line, "CHAPTER ONE", in copper-gold `#C8834F` (tracking +200), with the chapter title underneath in the title serif. Place it in the negative space every card prompt leaves on the left. On screen for 3.5 s, appearing 0.3 s after the fade and disappearing before the next cut.
- **Statistic** (S16): "More than 1 in 4 U.S. adults report being estranged from a relative" with a small source line underneath: "Pillemer, *Fault Lines* (2020) · Cornell Family Reconciliation Project". On screen for 5 s.
- **Composite-character note** (optional, 3 s at about 01:04, over S11 when Elena is introduced): "Elena and Marcus are composite characters created to illustrate common experiences."
- Keep all text inside the **title-safe area** (90% of the frame).

## 6. Subtitles

- `06c_subtitles_DRAFT_en.srt` holds **all 129 cues** of the narration, timed to the *estimated* timeline. **Re-sync it to the final voiceover before uploading.** Either import it into Resolve or Premiere and nudge it, or run forced alignment (e.g. WhisperX / aeneas) using the narration text plus the recorded audio.
- Rules: at most **2 lines**, at most **42 characters per line**, each cue on screen for **1–7 s**, never across a hard scene cut where you can avoid it, and a 2-frame gap between cues.
- Quoted dialogue keeps its single quotes. The script's spelling is UK English (neighbours, behaviour); keep it consistent with the previous film's choice.
- Upload to YouTube as **English (CC)**. Don't rely on auto-captions.

## 7. Look and finishing

- A light, unified grade across all images: lift the shadows towards teal, keep copper-gold highlights, and apply a soft vignette (−10%).
- Add 35mm **film grain** (4–6% intensity) over the whole film, so 96 separate images feel like one film.
- Optional slow dust particles over the memory scenes (Ch. 2 and S46).

## 8. Export and QC checklist

- [ ] Main documentary (excluding the end screen) is ≤ 9:30, with a target of 8–9 min
- [ ] Logo is exactly 15.0 s, placed straight after the hook, with the brand sting unchanged
- [ ] Every image starts on its narration line, with no dead frames or flashes between clips
- [ ] No image appears twice by mistake (deliberate callbacks are new images)
- [ ] Narration is clear everywhere, including over the Ch. 8 music peak
- [ ] −14 LUFS integrated, ≤ −1 dBTP
- [ ] Subtitles re-synced and spell-checked
- [ ] Chapter timestamps in the description match the final cut (Deliverable 7)
- [ ] Export: 1920×1080, 24 fps, H.264, AAC 48 kHz stereo, `.mp4`
- [ ] Watch the whole film once on a phone and once on a TV-sized screen before publishing

## Estimated timeline (before re-timing to the voiceover)

| Section | Start | Length | Scenes |
|---|---|---|---|
| Cold Open | 00:00 | 0:30 | S01–S07 |
| CS Vault logo | 00:30 | 0:15 | — |
| Ch 1 — The Family Everyone Thinks You Have | 00:45 | 0:54 | S08–S17 |
| Ch 2 — The Child Who Learned to Stay Quiet | 01:39 | 1:06 | S18–S28 |
| Ch 3 — A Thousand Small Goodbyes | 02:45 | 1:16 | S29–S42 |
| Ch 4 — The Weight of Walking Away | 04:01 | 0:57 | S43–S52 |
| Ch 5 — A Gate, Not a Wall | 04:58 | 0:56 | S53–S62 |
| Ch 6 — The Silence After | 05:54 | 0:48 | S63–S72 |
| Ch 7 — Can a Bridge Be Rebuilt? | 06:42 | 1:15 | S73–S85 |
| Ch 8 — What Home Really Means | 07:57 | 1:02 | S86–S96 |
| **Main documentary ends** | **08:59** | | |
| End screen (not counted in the main runtime) | 08:59 | 0:20 | S96 background |
| **Uploaded file ends** | **09:19** | | |

Image durations range from 2.8 s to 10.3 s (average 5.5 s).
Per-image start and end times, durations, motion, transitions and sound cues are in [`06b_edit_timeline.csv`](06b_edit_timeline.csv), which opens in Excel or Google Sheets.
