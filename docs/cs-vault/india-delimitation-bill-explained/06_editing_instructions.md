# Deliverable 6: Video-editing instructions

Works in Premiere Pro + After Effects, DaVinci Resolve (Edit + Fusion), or Final Cut + Motion. The scene list, timings and assets are in [`06b_edit_timeline.csv`](06b_edit_timeline.csv); every visual and graphic is described in [`03_storyboard.md`](03_storyboard.md) and [`04d_graphics_and_maps_spec.md`](04d_graphics_and_maps_spec.md).

## 1. Project setup
- **Sequence:** 1920×1080, 16:9, **24 fps** (23.976 is not acceptable: use true 24), square pixels, progressive, Rec.709.
- **Audio:** 48 kHz stereo. Tracks: A1 VO · A2 music · A3 SFX · A4 footage audio.
- **Folder structure**
  ```
  cs-vault-delimitation/
    images/       CH##_S##.png from ChatGPT (+ refs/REF_KAVITHA.png, REF_MANOJ.png)
    graphics/     S###_vec / S###_map project comps and renders (ProRes 4444 with alpha)
    maps/         SoI base map (source file + vector trace), ECI constituency layer
    footage/      licensed clips CH##_S##.mp4 + licences/
    logo/         cs_vault_logo_15s.mov (unchanged CS Vault sting)
    audio/        vo/ (your recordings, VO_01 … VO_13 + VO_PU_S### pick-ups), music/, sfx/
    subs/         06c_subtitles_en.srt (re-timed)
  ```
- **Video tracks:** V1 base images/footage/maps · V2 vector graphics · V3 overlays (lower-thirds, source lines, tags) · V4 chapter cards · V5 grain and vignette adjustment.

## 2. Order of work
1. **Voice-over: the producer's own voice.** The producer records the narration from [`09_final_voice_recording_script.md`](09_final_voice_recording_script.md) after the day-of-recording fact re-check (`08_sources_and_fact_check.md`). **No AI narration, text-to-speech or synthetic voices.** Until the recordings arrive, A1 holds a placeholder (silence or a "VO PENDING" slug) so picture, graphics, music and SFX can be built on the estimated timings.
2. **Lay the VO** on A1 and sync it with [`09b_vo_sync_sheet.csv`](09b_vo_sync_sheet.csv) (Section 2a). Re-time every scene to the real VO; the CSV durations are estimates. Keep the CSV `hold` before chapter openings (2 s chapter card) and the `post` holds after S054 and S064 (graphic landing).
3. **Place the stills and footage** on V1 using the `asset_file` column.
4. **Build the graphics and maps** (Section 4) and drop them on V2.
5. **Music and SFX** per `05_music_and_sound.md`.
6. **Subtitles:** re-sync `06c_subtitles_en.srt` to the recorded VO (Section 7).
7. **QC** (Section 9), then export (Section 8).

## 2a. Syncing the recorded narration
- **Files:** one WAV per section (`VO_01_cold_open.wav` … `VO_13_end_screen_subscribe.wav`, 48 kHz/24-bit). Pick-ups are named by scene (`VO_PU_S102.wav`) and replace that line only.
- **Clean-up:** use the 5 s of room tone at the head of each file for noise reduction; cut the spoken slates. Then apply the VO chain in `05_music_and_sound.md`.
- **Cut into lines:** split each section file into one clip per scene, using the `scene` and `narration` columns of `09b_vo_sync_sheet.csv` (every line in the recording script starts with its scene number).
- **Place:** put each clip at its scene's `vo_in_estimate`, then ripple the picture to the voice. The voice leads: stretch or trim the scene, never the voice. Keep a natural breath (0.2–0.4 s) between lines and the `||` pauses marked in the script.
- **Chapter cards:** keep the 2 s card before each chapter's first line. If the producer approves the optional spoken chapter titles, they sit inside that 2 s.
- **CS Vault intro (if approved):** over the first ~8 s of the logo sting, with the sting's music ducked about 8 dB. The sting's picture stays unchanged.
- **Subscribe close (if approved):** over the end screen, starting about 1 s after it appears.
- **After sync:** update the CSV timings and chapter timestamps (YouTube description) from the real cut, and re-sync the SRT (Section 7). Facts or wording changes go through `scenes.py` so every file stays in step.

## 3. Motion on stills: no slideshow look
Every ChatGPT image moves. Use the camera column in the storyboard:

| Move | Setting (over the scene) |
|---|---|
| Slow push-in | scale 100% → 108%, ease-in-out, anchor on the subject's eyes or focal point |
| Slow pull-out | 110% → 102% |
| Lateral drift / slide | position shift 3–4% of frame width, scale 106% to hide edges |
| Tilt up/down | vertical shift 4%, scale 108% |
| Macro slide / follow | 112% scale, horizontal move 5% |
| Mirrored shots (S001/S002, closing pair) | the same move in opposite directions so the cut "rhymes" |

**Polish:**
- Add a gentle parallax on 6–8 key images: split foreground and background with a mask and move them at different speeds (S001, S002, S017, S038, S089, S110, S126, S127).
- Add 3–5% film grain and a soft vignette over everything (V5).
- Colour-grade the stills to the navy, amber and teal look; keep skin tones natural.
- **1970s look (S005, S019):** faded colour, slightly lifted blacks, warm cast, 6% grain, a light gate weave (±1 px).

## 4. Vector graphics and maps
- **Specification:** follow [`04d_graphics_and_maps_spec.md`](04d_graphics_and_maps_spec.md): the design tokens, the seat table, and every graphic listed by scene.
- **Animation:** counters run 1.0–1.5 s; ease-in-out 12–18 frames; line-draws use trim paths; hold each finished state for at least 1.5 s so it can be read.
- **On-screen text:**
  - maximum 8 words per line
  - minimum 42 px
  - stays within the title-safe area (90%)
  - every data graphic carries its source line
- **Maps:**
  - Use the Survey of India base only, so the boundaries are accurate (see the map rules in 04d).
  - Don't distort shapes when animating: scale uniformly and animate colour and opacity, not geometry.
  - The "redraw" animations inside states are tagged **illustration**.
  - The ratification map (S114) starts with **no state filled**. Fill a state only after its ratification is confirmed.
- **Hemicycle chart (S057–S064, S072–S074):** dots in concentric arcs. 543 → 824 dots; the 850 ceiling is a dashed amber arc above them, with a visible gap.
- **Neutrality:** no party symbols or colours; no faces or names on the cross-voting graphic.

## 5. Chapter cards and lower-thirds
- **Chapter cards:** over the first 2 s of each chapter. "CHAPTER 4" in amber small caps (32 px) above the title in Inter Bold (72 px), centred, with a 12-frame fade in and out. The previous scene dips to black for 12 frames.
- **Lower-thirds:** 48 px on a 60% navy bar, bottom-left. Use them for dates and places (for example "Joint Action Committee, Chennai, March 2025"; "1 December 2026, Lok Sabha").
- **Footage credits:** bottom-right, 22 px, for every licensed clip (for example "Footage: Sansad TV").

## 6. Logo and branding
- **The CS Vault logo sting (15 s)** goes exactly at **0:34**, right after "And the decision isn't final yet." It is unchanged from previous CS Vault videos, with a hard cut in and out. If the producer approves the spoken CS Vault introduction (`09`, Section 02), it plays over the sting's first ~8 s with the sting music ducked; the picture is untouched.
- **Watermark:** a small CS Vault bug (bottom-right, 60% opacity, 90 px wide) from 0:49 to the end of the closing, hidden during footage that carries a credit.
- **End screen (+20 s after 9:42):** a navy background with a slow drift of the final map. A subscribe element on the left and two video elements on the right. Keep the centre clear.

## 7. Subtitles
- `06c_subtitles_en.srt` is generated from the estimated timings. **Re-sync it to the final VO.** Use your editor's auto-transcription or alignment and keep our wording, which is checked against the script.
- **Rules:**
  - at most 2 lines and 42 characters per line
  - at least 1.0 s and at most 7 s on screen
  - no cue crosses a scene cut by more than 6 frames
- **Upload to YouTube as English (CC)**; don't burn in captions (the on-screen graphics already carry key numbers).

## 8. Export settings (final master)
| Setting | Value |
|---|---|
| Container / codec | **MP4, H.264** (High profile, level 4.2) |
| Resolution / aspect | **1920×1080, 16:9**, square pixels |
| Frame rate | **24 fps constant** |
| Bitrate | VBR 2-pass, target 16 Mbps, max 24 Mbps |
| Colour | Rec.709, full-range flag off |
| Audio | **AAC-LC, 48 kHz, stereo, 320 kbps**; −14 LUFS integrated, −1 dBTP |
| Length | main documentary about **9:42** + 20 s end screen ≈ **10:02** file |
| File name | `CSVault_Delimitation_Bill_Explained_1080p24_v1.mp4` |

Also export a ProRes 422 HQ master and keep stems: VO, music, SFX, footage.

## 9. Quality control before export
**Facts**
- Run through the re-check list in `08_sources_and_fact_check.md`: division list, condonation and petitions, number of ratifications, assent, Commission news.
- Every number on screen matches the seat table and the sources.
- 850 is always labelled "maximum" and 824 always "PRS estimate".

**Images**
- No ChatGPT image contains text, maps, flags with lettering, real people or distorted hands.
- Run `python _build/check_images.py` and review the contact sheets.

**Maps**
- Every map matches the Survey of India outline at 200% zoom, including J&K, Ladakh and the islands.

**Neutrality**
- No party colours or symbols.
- Kavitha and Manoj each have the same screen time in the closing.
- Every claim is attributed.

**Technical**
- No black frames, no jump in audio level, and the music ducks under every line.
- The subtitles are synced.
- The logo sits at 0:34 and the end screen runs 20 s.
