# CS Vault: documentary production guide

How a CS Vault documentary goes from script to upload-ready video. The worked
example is **Why Some Women Choose to Stay Single for Life**.

| File | What it is |
|---|---|
| `why_some_women_stay_single.md` | Narration script (source of truth for the voice and subtitles) |
| `../scripts/plans/why_some_women_stay_single.py` → `why_some_women_stay_single.shots.json` | Shot plan (edit the .py, run it): image file names and prompts for each section, the lead character, the shared style and research references |
| `why_some_women_stay_single_PROMPTS.md` | ChatGPT-ready prompt pack, generated from the shot plan |
| `why_some_women_stay_single_images/` | The images you generate (`shot_00.jpg` … `shot_18.jpg`, `shot_16b.jpg`, `broll_*.jpg`) |
| `../assets/brand/cs_vault_intro_original.mp4` | Original logo animation (source of every logo pixel) |

## 1. Intro (once per channel)

```bash
python scripts/make_intro.py      # → generated/brand/cs_vault_intro_1080p.mp4
```

The intro is about 8 seconds at 1920×1080 and 30 fps. The logo is **not** redrawn:

1. **0.0–1.05 s.** Two blue energy streaks race into the centre over a navy void. The animation starts on the first frame.
2. **1.05 s.** A flash and an impact, then a ring of blue energy expands from the shield and reveals the original logo animation. That animation comes from the original intro (13.3–19.6 s), upscaled ×4 with Real-ESRGAN and scaled to 1080p.
3. **About 2.6 s.** A gold glint runs across the CS VAULT lettering, with a slow 5 % push-in throughout.
4. **0.75–6.5 s.** Voiceover: *"Welcome to CS Vault, where we explore psychology, knowledge and the science behind everyday life."*
5. **Last 0.85 s.** A blue light sweep and a fade to black. The documentary fades up from black.

The sound design is synthesised in code: a riser into the reveal, a sub impact with a high shimmer, a soft pad under the voice, and a whoosh out.

## 2. Images (ChatGPT)

```bash
python scripts/plans/why_some_women_stay_single.py      # (only after editing the plan) → .shots.json
python scripts/build_prompt_pack.py documentaries/why_some_women_stay_single.md
```

This writes `why_some_women_stay_single_PROMPTS.md`: visual direction, the lead reference prompt,
60 shot cards (narration, purpose, a ready-to-paste prompt, continuity, camera, lighting, negatives),
the wardrobe continuity guide, a file-to-time map, a QC checklist and production risks. It also writes
`why_some_women_stay_single_prompts.json`, which feeds the interactive prompt board.

- **Files** are `shot_00.jpg` … `shot_59.jpg`, sequential with no gaps. `shot_00` is the lead reference (your Maya image).
- **Sync.** Every shot is tied to the narration paragraph it starts on, so the picture changes with the voice rather than at even intervals.
- **Continuity.** Use one ChatGPT chat with `shot_00.jpg` attached. Maya keeps one outfit per sequence (wardrobe codes W1–W7).
- **Split screens.** Shots 12+13 and 42+43 are generated as normal photos and placed side by side in the edit with a thin gold divider. Never ask ChatGPT for a collage.
- **Check each image before saving.** Look for natural faces, five fingers per hand, and no text or logos. Regenerate anything that looks off.

## 3. Render

```bash
python generate_documentary.py documentaries/why_some_women_stay_single.md
```

- **Missing images stop the render.** It lists every missing file name. `--allow-missing` renders red-labelled placeholders, for drafts only.
- **Timeline.** Cold open (intro narration), then the title card, then for each chapter a black/blue/gold chapter card and the narration. After the conclusion comes an 18 s end screen. Each image starts on its narration paragraph (minimum 4 s on screen). A picture is re-framed after 10 s at most and crossfades over 1 s.
- **Grade.** Every image goes through the same grade: exposure normalised part-way, lifted blacks, slight desaturation, blue shadows and gold highlights, and a vignette. Images from different ChatGPT sessions therefore sit together.
- **Branding.** The watermark (shield and CS VAULT, 62 % opacity) sits bottom-right and hides under cards and the end screen. Subtitles are limited to the centre 1300 px, so they never overlap it.
- **End screen.** It shows the logo, two 640×360 slots with gold borders ("Watch next" and "Recommended", for YouTube end-screen elements) and a gold Subscribe pill. Voiceover: *"If you enjoyed this video, subscribe to CS Vault for more fascinating insights into psychology and human behaviour."*
- **Audio.** Narration peaks at −1 dBFS. An ambient pad drops about 7 dB under the voice and its chords crossfade over 3 s, so there are no abrupt music changes.
- **Final file.** The intro and documentary are joined and re-encoded once: H.264 1920×1080 at 24 fps, AAC 48 kHz stereo.

To check one part quickly, render a short preview from any point:
`--preview 40 --preview-start 600` renders 40 seconds starting at 10:00.

## 4. Outputs (`generated/documentaries/why_some_women_stay_single/`)

| File | Notes |
|---|---|
| `video.mp4` | Upload this |
| `subtitles.srt` | Already shifted for the intro; upload it to YouTube as English captions |
| `description.txt` / `youtube.json` | Title, description, tags and chapters, with timestamps shifted for the intro (the first chapter stays at 0:00, as YouTube requires) |
| `thumbnail.jpg` | 1280×720 with the logo and gold/white title, over `shot_00` |
| `narration.wav`, `shotlist.json`, `plates/` | For re-editing and QA |

## 5. Final QA checklist

- [ ] `ffprobe video.mp4`: 1920×1080, 16:9, audio present, total ≈ intro + documentary
- [ ] Spot-check frames at every chapter card, a few mid-chapter frames and the end screen
- [ ] No black frames except the deliberate fades (`ffmpeg -vf blackdetect`)
- [ ] Subtitles follow the voice; no two cues overlap (the writer clamps cue ends)
- [ ] Faces and hands look natural in every image
- [ ] Watermark visible and never under a subtitle
- [ ] Chapter timestamps in `description.txt` match the chapter cards in the video
