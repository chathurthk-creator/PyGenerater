# CS Vault — *When Family Stops Feeling Like Home*
### The Psychology of People Who Walk Away From Their Families

**⏸ PAUSED (on hold at the user's request; resume later from the image stage).** **Revision 2 (8–9 minute cut).** Status: PRE-PRODUCTION. Waiting for approval of the script and image plan. Don't generate images or render video until this is approved.**

| # | Deliverable | File |
|---|---|---|
| 1 | Concept, central message, audience, storytelling direction | [`01_concept.md`](01_concept.md) |
| 2 | Complete narration script with timestamps and chapters | [`02_narration_script.md`](02_narration_script.md) |
| 3 | Scene-by-scene storyboard (narration → visual → motion → sound) | [`03_storyboard.md`](03_storyboard.md) |
| 4 | 96 standalone image prompts for ChatGPT (`S01.png` → `S96.png`) | [`04_image_prompts.md`](04_image_prompts.md) · copy-paste version: [`04b_image_prompts_plain.txt`](04b_image_prompts_plain.txt) |
| 4c | Character reference sheets: generate these first (`REF_*.png`) | [`04c_character_reference_prompts.md`](04c_character_reference_prompts.md) |
| 5 | Music and sound-design plan | [`05_music_and_sound.md`](05_music_and_sound.md) |
| 6 | Video assembly instructions | [`06_assembly_instructions.md`](06_assembly_instructions.md) · edit timeline: [`06b_edit_timeline.csv`](06b_edit_timeline.csv) · draft subtitles: [`06c_subtitles_DRAFT_en.srt`](06c_subtitles_DRAFT_en.srt) |
| 7 | YouTube titles, description, chapters, tags, thumbnail | [`07_youtube_package.md`](07_youtube_package.md) |

## Key numbers

- **Main documentary runtime: 8:59** (cold open, 15 s logo immediately after the hook, 8 chapters). Target 8–9 min, 9:30 maximum.
- **End screen:** +20 s, not counted in the main runtime. Uploaded file ≈ **9:19**.
- **Narration:** 1,211 words at ≈ 153 wpm, with natural pauses kept. All 8 chapters have a spoken intro.
- **Images:** 96 unique illustrations (S01–S96), averaging 5.5 s on screen. No filler repeats.
- **Format:** 1920×1080 · 24 fps · MP4 H.264 · AAC stereo 48 kHz · English subtitles.

## About the reference video

The full reference video (*The psychology of people who cut off contact with their families*, Koo Psychology, 18:27) was reviewed. That included the transcribed narration, frames sampled every 10 s, and an automated overlap test against our script. After the revisions, the script shares **no 5-word or longer phrasing** with the reference. The full breakdown, and every change made to keep CS Vault distinct, is in **`01_concept.md` → Reference video analysis**.

## How the files stay in sync

Every scene (narration, visual, characters, camera, lighting, motion, transition, sound) lives in one data file, [`_build/scenes.py`](_build/scenes.py). Running `python _build/build.py` regenerates the script, storyboard, prompts, timeline CSV and draft subtitles. If you change a line of narration or a character's outfit, edit `scenes.py` and rebuild, and every deliverable updates together.

Scene files are numbered `S01`–`S96` (two digits, so they sort correctly).

## Image production workflow (approved, PAUSED; no images generated yet)

Images are generated in ChatGPT from the approved prompts. This environment has no image model, so the images can't be produced here.

1. **Reference sheets first:** generate the 11 sheets in `04c_character_reference_prompts.md` and save them to `generated/images/cs-vault-family/refs/`.
2. **One chapter per ChatGPT chat**, in order S01 → S96. Paste the Session Primer, then each prompt, attaching the reference sheet for every character in the shot. Save each image under its exact name (`S01.png` …) in `generated/images/cs-vault-family/`.
3. **After each chapter, run the checker:**
   `python docs/cs-vault/when-family-stops-feeling-like-home/_build/check_images.py --chapter C1`
   It checks names, PNG format, 16:9 (3:2 accepted for cropping), resolution and duplicate reuse. It also writes `review/C1_….jpg`, a contact sheet with each image labelled with its scene ID and narration, for checking against the storyboard. Tick the manual columns (storyboard match, character consistency, no text) in `IMAGE_CHECK_REPORT.md`.
4. **When all 96 are done:** run it without `--chapter` for the final S01–S96 checklist, and add `--export-1080` to write 1920×1080, 16:9 copies to `1080p/` for the edit.

## Approval checklist (before images or rendering)

- [ ] Central message and balance (Deliverable 1)
- [ ] Script wording and chapter titles (Deliverable 2)
- [ ] Recurring cast designs and colour arc (Visual Bible in Deliverable 4)
- [ ] Image plan and scene count (Deliverables 3–4)
- [x] Logo placement: immediately after the hook (confirmed)
