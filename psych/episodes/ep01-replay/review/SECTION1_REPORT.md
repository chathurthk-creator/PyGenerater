# Episode 1, section 1 review (cold open, title, chapter 1): temporary AI narration

**File:** `ep01_section1_review_v1.mp4`, 3:23, 1920×1080, 30 fps, H.264, AAC 48 kHz stereo. Plus
`ep01_section1_review_v1.srt`. Review only, not for upload.

## Narration (temporary)

**Engine:** Kokoro-82M, free, open (Apache-2.0), running locally. Its voices are synthetic and not modelled on any
real person. Kokoro has no Indian English voice, so it uses its Hindi-trained voices speaking English, which give a
more Indian-sounding delivery than its US or UK voices.

| Role | Voice |
|---|---|
| Narrator | `hm_omega` (male, calm, speed 0.90) |
| Asha's quoted line (N06) | `hf_beta` (female) |
| Kabir's quoted line (N06) | `hm_psi` (a different male) |

**Wording and pacing:**
- The wording is exact from `SCRIPT.md`, generated phrase by phrase, with the pause marks turned into real pauses
  (`/` 0.5 s, `//` 1.1 s, `///` 2 s).
- Pronunciation fixes go into the voice engine only: "Asha" is said "Ah-sha", and the "u" in "bus" is corrected.
  Subtitles keep the script's exact wording.

**Check:** Whisper transcription matches the script in all nine takes. The only differences are two short phrases
where Whisper itself was unsure: "Her sentence." and "Asha,". **Please judge accent and naturalness by ear**; I
can't listen to audio.

**Files:**
- `narration/ai_temp/N01–N09.wav` (voice only, −16 LUFS)
- `.json` timing files, one per take

To replace a take later, add your own recording; nothing else needs rebuilding.

## Pictures

- **Images:** the approved ChatGPT images IL01–IL12 and IL14–IL16, plus IL13, the timeline diagram I made.
- **Shots:** 26 shots, the longest 13.6 s. Slow push-ins and pans of at most 1.3×, cuts, dissolves, a fade into the
  title, and a rewinding replay frame on the pause.
- **Title:** over IL08.
- **Lower third:** "Clark & Wells (1995), post-event processing", checked against `SOURCES.md`.
- **Timeline diagram:** relabelled "0–3 h" instead of clock times, so it no longer conflicts with "ended five hours
  ago".

## Audio mix

| Stem | File |
|---|---|
| Voice | `build/section1_voice.wav` |
| Music and SFX | `build/section1_music_sfx.wav` (original procedural music; clock tick, rewind, café murmur, room tone) |
| Final mix | `build/section1_mix.wav` |

- Music is ducked under speech: a median of 31 dB below the voice in the speech band. 285 of 291 speech windows are
  at least 12 dB below. The six exceptions are brief rewind effects.
- Programme loudness −14.2 LUFS, peak −1.5 dBTP.

## QC

| Check | Result |
|---|---|
| Format | 1920×1080, 30 fps, H.264, AAC 48 kHz stereo |
| Black frames | None |
| Frozen frames | None (a held diagram found in the first render was fixed) |
| Audio gaps | None |
| Subtitles | 44 cues from the exact script phrases, timed to the generated speech |
| Order | Scenes in script order |
| Images | No rejected images used |

## Known points for your review

- **Voice character:** accent, warmth and pace are your call. I can try other voice settings, speeds or another
  free engine if it doesn't suit.
- **Script wording:** two open questions remain. N02's "Dinner" against the café coffee, and "five hours ago". The
  wording is unchanged.
- **Generated text in images:** IL15 has an "Asha's Edit Room" sign and sticky note, and IL16 has a "Memory Rewind"
  note. Both are spelled correctly and left as they are.
