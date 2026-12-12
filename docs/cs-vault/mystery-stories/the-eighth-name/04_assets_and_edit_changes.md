# THE EIGHTH NAME — Assets needed and edit changes (v2 plan)

Nothing below has been rendered. The final edit starts only after you approve the images and the music.

## 1. What you need to generate or supply

| # | Asset | From | Status |
|---|---|---|---|
| 0 | **Voice recordings**: all narration and character dialogue, 155 takes (`T###_SPEAKER.wav`) | You, using `05_voice_recording_script.md` | **To record.** No AI narration or TTS anywhere in the film |
| 1 | 10 reference images (`REF_KABIR` … `REF_APARTMENT`) | Gemini, Part A of `02_gemini_image_package.md` | **To generate first** |
| 2 | 85 scene images (`P01` … `P90`; P10 is three images `P10a/b/c`) | Gemini, Part B | To generate after the references are approved |
| 3 | Track 5 MP3: *Dark Cinematic*, Pixabay 628051 | https://pixabay.com/music/ambient-dark-cinematic-628051/ | **Not received.** You listed five tracks but uploaded four. Please upload `ambient-dark-cinematic-628051.mp3` |
| 4 | An emotional piano/strings track for the ending (M7b, about 1:40) | Pixabay | Needed **only if** track 5 is not a piano/strings piece |
| 5 | Pixabay licence certificates/records for all five tracks | Your Pixabay account (download page) | **Needed.** I cannot sign in or open Pixabay from here (HTTP 403) |
| 6 | Which **three** tracks are Content ID registered | Shield label on each Pixabay page | **Please confirm**; the licence record has a column for it |
| 7 | Mixkit sound effects | mixkit.co | **No links or files received.** Upload the files you shortlisted, or approve the original synthesised fallbacks (list in `03_soundtrack_cue_sheet.md`) |
| 8 | CS VAULT intro | Already in the project: `video/assets/intro/CS_Vault_intro.mp4` from *Nobody Answered for 41 Days* (branch `claude/cs-vault-family-estrangement-doc-4aylua`) | Found. **Decision needed** (section 2) |
| 9 | CS VAULT logo artwork for the outro | Same project: `video/assets/branding/CS_Vault_logo_frame.png` (the approved logo used on the Part 2 thumbnail and end card) | Found |

## 2. CS VAULT intro and outro (reuse, not redesign)

- **Intro:** the approved intro is used as-is: same shield-and-wings emblem, wordmark, colours, animation and its own audio. It is 1920×1080, 30 fps, **21.1 s**, but your target is exactly 20.0 s. Options:
  - **A (recommended):** play it unchanged to 19.4 s, then fade to black over 0.6 s, so the last 1.7 s of its own fade-out are shortened. The logo animation and the impact are untouched; only the tail fade is quicker.
  - **B:** keep the full 21.1 s; the total becomes 10:36.9.
  - *(Not recommended: speeding it up 5.5%, which changes the approved animation.)*
- **Outro (15 s):** built the same way as the *41 Days* end card: the approved logo artwork (`CS_Vault_logo_frame.png`, not redrawn) on the dark navy background, credits in the same type, "SUBSCRIBE FOR MORE DARK FILES". No AI-generated logo anywhere.
- The v1 code-drawn "vault dial" intro and outro are **removed**.
- **Placement:** intro at 0:00 as your brief specifies. (*41 Days* used a 6-second cold open before the intro. Say if you want that here; it would move all story times by about 6 s.)

## 3. Edit changes in the current project

**Picture**
- Replace every code-drawn plate (ledger, dossiers, map, board, silhouettes, interiors, envelope, SD card, newspaper) with the approved Gemini images. v1 had 56 shots averaging 12.3 s; v2 has **96 shots averaging 6.3 s** (the longest is 11.7 s).
- Mix of establishing, wide, medium, close-up, extreme close-up, insert, reaction and two-shots in every chapter (listed per shot in the image package).
- Clue graphics are **built in the edit** and perspective-matched onto Gemini plates, so they stay accurate and sharp: ledger entries, signatures, margin note, eighth-name reveals, photo-back handwriting, access log, 'NO RECORD', the file-status card, the timeline. Text-only full-screen quote cards are removed; quotes are carried by narration and subtitles.
- Camera: slow push-ins and drifts (3–8% over a shot), matched to the emotion. No Ken Burns on faces in dialogue close-ups beyond 3%.
- Transitions: one style everywhere. Hard cuts or 0.5 s crossfades within a chapter; a 1.0 s dip to black between chapters. No flashes or whooshes.
- One grade for the whole film (teal shadows, amber practicals, light grain), with a cooler, slightly bloomed look for the 2014 flashbacks and the first warm grade at the dawn ending.

**Titles and labels**
- **Chapter titles** now have their own beat: the title card appears over the first 2.5 s of the chapter's establishing image, top-left, and the location lower-third appears only **after** the title has faded (minimum 0.5 s gap). This fixes the Chapter IV "THE CONNECTION" / "BENGALURU" overlap; the big centred city title is removed.
- **Location labels** move to the top-left safe area (5% inset), small caps, on screen for 3 s, and never at the same time as a chapter title. Labels that only repeated the narration are removed.
- **Subtitles:** bottom-centre inside the 90% title-safe area on a translucent dark plate (already readable on bright paper in v1), max two lines and 42 characters per line, re-timed from the new word timings. Nothing else is ever placed in the bottom 20% of the frame.
- One type family for all on-screen text (Inter for subtitles and labels, Playfair Display for chapter titles), one fade-in/out style (0.4 s).
- The small "CS VAULT · DARK FILES | FICTION" corner tag is removed (no watermark). The fiction disclaimer stays as a card straight after the intro, plus the credits and the description.

**Voice:** your recordings replace all synthetic narration. On receipt: (1) check every take against `05d_takes.csv` (missing, duplicate or clipped takes are reported back to you, never filled in with TTS); (2) trim breaths and clicks and keep natural pauses; (3) assemble the takes in script order, with pause lengths following the v2 direction; (4) re-time every shot, graphic, subtitle and music cue to your actual delivery; (5) re-measure the runtime. If your pace runs long or short, I adjust the pauses first, and only then propose any further script changes, for your approval.

**Sound:** see `03_soundtrack_cue_sheet.md`. The procedural v1 score is replaced by the licensed Pixabay cues; synthesised layers remain only where the plan says so (sub rumble in Chapter V, and SFX fallbacks).

## 4. Final QC checklist (run before delivery)

| Area | Check |
|---|---|
| Runtime | Intro 20.0 s · story about 10:00 · outro 15.0 s · total about 10:35 |
| Narration | Your recordings only (no TTS), all 155 takes present, natural and clear, no clipped words, consistent tone across sessions; pace measured and reported |
| Loudness | -14 LUFS integrated ±0.5, true peak ≤ -1.0 dBTP, no clipping |
| Music | Below narration everywhere (ducking), no volume jumps at cue joins, only the planned silences (automatic gap scan) |
| Sync | Subtitles and graphics checked against the word timings; SRT regenerated from the final timeline |
| Picture | Every shot is an approved image, no shot over 12 s, no visible AI artefacts (hands, text, faces) |
| Export | 1920×1080, 16:9, 30 fps, H.264 High, AAC 48 kHz, no watermark; plus a 720p review copy |
| Image intake | Every on-screen image passes `_build/check_watermark.py` and a full-size visual check for marks, text and logos; any Gemini watermark means a clean regeneration or re-export, never a crop or cover-up |
| Delivery | Final MP4, 720p review, SRT, YouTube description with chapters, QC report, updated licence register |
