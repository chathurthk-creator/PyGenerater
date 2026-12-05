# CS Vault: *India's Delimitation Bill Explained: Who Gains, Who Loses?*
### 850 Seats, Women's Reservation and the Battle Over Federal Representation

**Status: ON HOLD (5 Dec 2026).** CS Vault has moved to mystery storytelling. Everything here is preserved unchanged so the project can be resumed: the approved Stage 4 package, the 40 reviewed ChatGPT images (stored outside the repo), the voice-recording script (`09`) and the unapproved story-driven draft (`10`). Do not continue the rewrite or generate assets until the producer resumes it.

*Previous status:* Stage 4 package complete; ChatGPT images in review; voice-recording script ready. The producer records the narration in their own voice (no AI narration or TTS).
- **ChatGPT generates every image.** Claude prepares the prompts only.
- No images have been generated and no video has been rendered.
- Image generation starts only after you approve this package.
- This is a separate project. The paused family documentary in `../when-family-stops-feeling-like-home/` is untouched.

## Deliverables

| # | Deliverable | File |
|---|---|---|
| 1 | Concept and documentary direction | [`01_concept.md`](01_concept.md) |
| 1a | Analysis of the four reference videos (Stage 1) | [`01a_reference_analysis.md`](01a_reference_analysis.md) |
| 2 | **Final narration script** (1,249 words, timestamps) | [`02_narration_script.md`](02_narration_script.md) |
| 3 | **Scene-by-scene storyboard** (128 scenes: narration, duration, asset type, visual, camera, transition, sound) | [`03_storyboard.md`](03_storyboard.md) |
| 4 | **ChatGPT image prompts**, chapter by chapter, one detailed prompt per image (`CH00_S01.png` … `CH10_S03.png`): 32 required + 8 footage fallbacks + 2 thumbnails | [`04_image_prompts.md`](04_image_prompts.md) · plain text: [`04b_image_prompts_plain.txt`](04b_image_prompts_plain.txt) |
| 4e | **Image prompt checklist**: totals by chapter, every file to tick off | [`04e_image_prompt_checklist.md`](04e_image_prompt_checklist.md) |
| 5 | **Character reference prompts** (Kavitha, Manoj: generate first) and a consistency checklist | [`04c_character_reference_prompts.md`](04c_character_reference_prompts.md) |
| 6 | **Graphics, maps and seat-count specification** (design system, map rules, full state seat table, graphic list) | [`04d_graphics_and_maps_spec.md`](04d_graphics_and_maps_spec.md) |
| 7 | Music and sound-design plan | [`05_music_and_sound.md`](05_music_and_sound.md) |
| 8 | Video-editing instructions (setup, motion, graphics, export, QC) | [`06_editing_instructions.md`](06_editing_instructions.md) |
| 9 | Edit timeline (CSV) | [`06b_edit_timeline.csv`](06b_edit_timeline.csv) |
| 10 | English subtitles (SRT, 137 cues; re-sync to the final VO) | [`06c_subtitles_en.srt`](06c_subtitles_en.srt) |
| 11 | YouTube titles, description, chapters, tags, thumbnail | [`07_youtube_package.md`](07_youtube_package.md) |
| 12 | **Sources and fact-check** (every claim classified, line-by-line check of the final script, re-check list) | [`08_sources_and_fact_check.md`](08_sources_and_fact_check.md) |
| 13 | **Final voice-recording script** (13 sections, delivery marks, durations, pronunciation, consistency check) · plain text · VO sync sheet | [`09_final_voice_recording_script.md`](09_final_voice_recording_script.md) · [`09a_voice_recording_script_plain.txt`](09a_voice_recording_script_plain.txt) · [`09b_vo_sync_sheet.csv`](09b_vo_sync_sheet.csv) |

## Key numbers

| | |
|---|---|
| Main runtime | **9:42** (cold open 0:34, 15 s CS Vault logo at 0:34, 9 chapters, closing). The target was 9–10 min |
| End screen | +20 s, not counted. Uploaded file ≈ **10:02** |
| Narration | **1,249 words** at about 147 wpm, with chapter-card and graphic holds |
| Scenes | **128** (average 4.6 s) |
| ChatGPT images | **32 required** (28 stills + 4 stills with vector overlays) + **2 character reference sheets** + **2 thumbnail backgrounds** |
| Licensed-footage slots | **8** (Parliament, the JAC meeting, Rashtrapati Bhavan), each with a ChatGPT fallback prompt. Worst case: 40 images in total |
| Vector graphics | **69** (charts, counters, timelines, quote cards, flowcharts) + **10 chapter cards** |
| Map animations | **18** (Survey of India base) |
| Overlays on images or footage | 10 |
| Format | 1920×1080 · 16:9 · 24 fps · MP4 H.264 · AAC 48 kHz stereo · English SRT |

## Chapters

| Start | Chapter |
|---|---|
| 0:00 | Cold open: Two Voters |
| 0:34 | CS Vault logo (15 s) |
| 0:49 | 1. Drawing the Map |
| 1:28 | 2. The Freeze |
| 2:16 | 3. The Southern Question |
| 3:08 | 4. April to November |
| 4:16 | 5. 850 or 824? |
| 5:13 | 6. The Women's Reservation Link |
| 6:09 | 7. Lines on a Map |
| 7:11 | 8. The Vote |
| 8:14 | 9. What Happens Next |
| 9:06 | Closing: What Is Fair? |
| 9:42 | End screen (+20 s) |

## How the files stay in sync

Every scene lives in one data file, [`_build/scenes.py`](_build/scenes.py): its narration, asset type, visual, camera move, transition, sound and graphic spec. Running `python _build/build.py` regenerates:
- the script
- the storyboard
- the prompts and reference sheets
- the graphics spec and seat table
- the CSV and the SRT
- the voice-recording script, its plain-text copy and the VO sync sheet (and it checks that their wording matches the approved script, storyboard, subtitles and timeline)

To change a fact, edit `scenes.py` and rebuild; every deliverable updates together. The seat table is computed from current seats with PRS's rounding rule (×1.5, odd counts rounded up). It reconciles exactly with PRS's total of 824 (792 from states, 32 from UTs).

## Workflow after your approval

1. **Reference sheets:** generate `REF_KAVITHA.png` and `REF_MANOJ.png` from `04c`, and save them to `generated/images/cs-vault-delimitation/refs/`.
2. **Scene images:** one chapter per ChatGPT chat, in order. Paste the session primer, then each prompt (attaching the reference sheet where noted). Save under the exact name (`CH00_S01.png` …) in `generated/images/cs-vault-delimitation/`.
3. **Check each chapter:** `python docs/cs-vault/india-delimitation-bill-explained/_build/check_images.py --chapter C3`. It checks names, PNG, aspect, resolution and duplicates, and writes labelled contact sheets to `review/`. Reject any image with text, maps, real people or bad hands.
4. **Footage:** request licences for the 8 FOOT slots; use the fallback image wherever a licence isn't confirmed.
5. **Graphics and maps:** build them in the editor from `04d` on the **Survey of India** base map. Never use AI-generated maps.
6. **Voice-over (your own voice):** do the day-of-recording re-check first (`08`, re-check list), then record from `09` (or the plain-text `09a`), one WAV per section. The edit keeps a placeholder on the VO track until your files arrive.
7. **Edit:** assemble per `06_editing_instructions.md` and the CSV, re-sync the SRT, and run QC. **Render only when you ask.**

## Main sources (full list with links in `08`)

- **PRS Legislative Research:**
  - [Constitution (132nd Amendment) Bill, 2026](https://prsindia.org/billtrack/the-constitution-132nd-amendment-bill-2026)
  - [Delimitation (Second) Bill, 2026](https://prsindia.org/billtrack/the-delimitation-second-bill-2026)
  - [UT Laws (Amendment) Second Bill, 2026](https://prsindia.org/billtrack/the-union-territories-laws-amendment-second-bill-2026)
  - [Constitution (131st Amendment) Bill, 2026](https://prsindia.org/billtrack/the-constitution-131st-amendment-bill-2026)
  - [Issues for Consideration (April 2026)](https://prsindia.org/billtrack/prs-products/issues-for-consideration-1776322954)
- **Constitution of India:** Articles 81, 82, 170, 329, 334A, 367, 368; Tenth Schedule; General Clauses Act, 1897, s.9 (the 15-day count)
- **Akashvani:** [Rajya Sabha passage, 3 Dec 2026](https://newsonair.gov.in/rajya-sabha-takes-up-three-key-bills-for-consideration-and-passing-pm-modi-urges-mps-to-rise-above-politics-and-unanimously-pass-bills/)
- **State ratification:** [Outlook](https://www.outlookindia.com/national/delimitation-bills-passed-by-parliament-but-implementation-is-still-far-off-what-the-government-needs-to-do-next), [Oneindia](https://www.oneindia.com/india/delimitation-bills-passed-in-parliament-what-happens-next-6-steps-explained-8278043.html)
- **Cross-voting (reported and disputed):** [India TV](https://www.indiatvnews.com/news/india/misha-bharti-pappu-yadav-engineer-rashid-among-9-mps-who-cross-voted-in-favour-of-delimitation-bill-2026-12-02-1060920), [Maktoob](https://maktoobmedia.com/post?id=117076&slug=who-really-voted-for-delimitation-purported-lok-sabha-list-names-nine-opposition-mps-as-cross-voters)
- **Court challenges:** [LiveLaw on court review of Commission orders](https://www.livelaw.in/top-stories/can-delimitation-commissions-decisions-be-challenged-in-courts-explained-561099)
- **Not yet attached:** Indian Express, Hindustan Times and the PIB withdrawal statement blocked automated access. Please add the links.

## Open items

- **Facts:** re-check the ⟲ lines on the day of recording: division list, condonation and petitions (window closes 16 Dec), ratification count, assent.
- **Footage:** confirm footage licences, or use the fallbacks.
- **Music:** choose and license tracks per `05`.
