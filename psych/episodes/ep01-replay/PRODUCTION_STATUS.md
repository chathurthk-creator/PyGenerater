# Episode 1: production readiness check (before full assembly)

**Result:** full assembly is **blocked**. Two required inputs are missing, and nothing has been substituted.

## 1. Narration: missing

| Found | What it is | Usable for the episode? |
|---|---|---|
| `psych/voice/reference/recording1_original.m4a` (25 s) and `recording1_processed.wav` | Recording 1, the approved **voice reference**. It contains the prototype lines ("It's almost two in the morning… The other person is probably not replaying it at all.") | **No.** It's a reference, not episode narration, and its wording differs from the final script |
| Any other narration recordings | None found anywhere in the project or session uploads | — |

**Required:** 34 takes, one file each (`N01.m4a` … `N33.m4a`, plus `N19b.m4a`), read from `SCRIPT.md`, about 13.6
minutes in total. See `RECORDING_GUIDE.md`.

| Batch | Takes | Approx. length |
|---|---|---|
| 1 | N01–N09 | 3:00 |
| 2 | N10–N14 | 2:30 |
| 3 | N15–N20, N19b | 3:20 |
| 4 | N21–N24 | 2:10 |
| 5 | N25–N33 | 3:00 |

I won't generate, clone or imitate your voice, and I won't stretch Recording 1 over the episode.

## 2. Images: 13 of 41 on disk

**On disk, checked and approved:** IL18, IL19, IL20, IL21, IL22, IL27, IL28, IL30, IL32, IL37, IL42, IL43, IL45.

**Missing as files (28):**

| Range | IDs |
|---|---|
| Chapter 1 | IL01, IL02, IL03, IL04, IL05, IL06, IL07, IL08, IL09, IL10, IL11, IL12, IL14, IL15, IL16, IL17 |
| Chapters 2–3 | IL23, IL25, IL26, IL29, IL31, IL35, IL36 |
| Chapters 4–5 and ending | IL38, IL39, IL40, IL41, IL44, IL46, IL47, IL48, IL49, IL50, IL51 |

These were pasted into the chat as pictures. Pasted pictures aren't saved to disk; only **file attachments** are
(for example, `IL27`–`IL45` came through as files). Please re-send them as attachments, ideally in batches with
the ID in the message.

**Made by me in editing (not needed from ChatGPT):** IL13 (timeline), IL24 (chapter card), IL33/IL34 (research
and limitations cards), IL52 (outro and sources), plus title and citation captions.

## 3. Ready and waiting

| Component | Status |
|---|---|
| Image intake (16:9, upscale, originals untouched) | Ready |
| Remotion episode renderer (camera moves, dissolves, replay effect, lower thirds, diagrams, subtitles) | Ready |
| Voice processing (`voice.py`, approved profile, −16 LUFS, no heavy processing) | Ready |
| Whisper alignment to the script, then subtitles from the real speech, corrected to the script | Ready |
| Original music bed and SFX (bedroom, café, classroom, street ambience); music ≥ 12 dB under the voice; −14 LUFS | Ready |
| QC (format, loudness, black and frozen frames, gaps, subtitle sync, scene order) | Ready |

## When the inputs arrive

1. **Ingest and check** every image against the continuity notes.
2. **Process and align** the narration takes.
3. **Build the full shot list** from the real timing.
4. **Render** the complete review MP4, the audio mix and the SRT.
5. **Run full QC** and write the production report.

**Partial option:** with batch 1 (N01–N09) plus IL01–IL17, I can first render the 3–3.5 min review section.

---
## Update: all images recovered, nothing to re-create

The images pasted into the chat were recovered from this session's history and matched to scene IDs.

**All 47 scene images are now on disk** (`images/IL01–IL51.webp`) and processed. The only exceptions are the
graphics I make: IL13, IL24, IL33, IL34 and IL52.

**Kept aside, not used** (in `images/_not_used/`):
- the older versions of IL18–IL21, IL27 and IL28
- the rejected IL32, IL37 and three IL45 boards
- three extra images

**Handled in the edit, no regeneration needed:**

| ID | Fix |
|---|---|
| IL38 | Blur the two signs ("Replay, Analyse…"), whose words aren't the script's; add the script's own labels (reflection, brooding) |
| IL21 | Blur the garbled chalkboard |
| IL16 | Optional crop of the sticky note |
| IL18 | Darken the single photo |

**Only remaining blocker: the narration recordings (N01–N33, N19b).**
