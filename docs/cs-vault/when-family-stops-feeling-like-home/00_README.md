# CS Vault — *When Family Stops Feeling Like Home*
### The Psychology of People Who Walk Away From Their Families

**Status: PRE-PRODUCTION. Waiting for approval of the script and image plan. Don't generate images or render video until this is approved.**

| # | Deliverable | File |
|---|---|---|
| 1 | Concept, central message, audience, storytelling direction | [`01_concept.md`](01_concept.md) |
| 2 | Complete narration script with timestamps and chapters | [`02_narration_script.md`](02_narration_script.md) |
| 3 | Scene-by-scene storyboard (narration → visual → motion → sound) | [`03_storyboard.md`](03_storyboard.md) |
| 4 | 149 standalone image prompts for ChatGPT (`S001.png` → `S149.png`) | [`04_image_prompts.md`](04_image_prompts.md) · copy-paste version: [`04b_image_prompts_plain.txt`](04b_image_prompts_plain.txt) |
| 5 | Music and sound-design plan | [`05_music_and_sound.md`](05_music_and_sound.md) |
| 6 | Video assembly instructions | [`06_assembly_instructions.md`](06_assembly_instructions.md) · edit timeline: [`06b_edit_timeline.csv`](06b_edit_timeline.csv) · draft subtitles: [`06c_subtitles_DRAFT_en.srt`](06c_subtitles_DRAFT_en.srt) |
| 7 | YouTube titles, description, chapters, tags, thumbnail | [`07_youtube_package.md`](07_youtube_package.md) |

## Key numbers

- **Runtime:** about 14:04 of documentary (cold open, 15 s logo, 8 chapters), plus a 20 s end screen, for **≈ 14:24** in total.
- **Narration:** 1,932 words at ≈ 153 wpm, with deliberate pauses.
- **Images:** 149 unique illustrations, averaging 5.6 s on screen. No filler repeats.
- **Format:** 1920×1080 · 24 fps · MP4 H.264 · AAC stereo 48 kHz · English subtitles.

## About the reference video

The reference video (*The Psychology of People Who Cut Off Contact With Their Families*) **wasn't attached to this session**. It isn't in the repository, and no file or link was provided. So it couldn't be watched or transcribed, and nothing here is based on its narration, characters or scenes.

The storytelling direction in `01_concept.md` is therefore built from your brief and from the common conventions of illustrated psychology documentaries. To get a true side-by-side analysis (pacing, chapter lengths, narration style), upload the video file or its transcript. I can then check this script against it for any accidental overlap before production.

## How the files stay in sync

Every scene (narration, visual, characters, camera, lighting, motion, transition, sound) lives in one data file, [`_build/scenes.py`](_build/scenes.py). Running `python _build/build.py` regenerates the script, storyboard, prompts, timeline CSV and draft subtitles. If you change a line of narration or a character's outfit, edit `scenes.py` and rebuild, and every deliverable updates together.

Scene files are numbered with three digits (`S001`–`S149`) so they sort correctly in editing software.

## Approval checklist (before images or rendering)

- [ ] Central message and balance (Deliverable 1)
- [ ] Script wording and chapter titles (Deliverable 2)
- [ ] Recurring cast designs and colour arc (Visual Bible in Deliverable 4)
- [ ] Image plan and scene count (Deliverables 3–4)
- [ ] Logo placement after the hook (see the open question in Deliverable 6)
