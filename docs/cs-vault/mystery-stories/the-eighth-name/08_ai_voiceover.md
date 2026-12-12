# 08 · AI voice-over

The owner chose an AI-generated voice-over for the complete narration and all dialogue. This replaces the human-recording plan in `05_voice_recording_script.md`, which stays in place in case the owner records later. The script and dialogue are unchanged: all 155 takes are word for word as in `05d_takes.csv`.

## Model and voices

| | |
|---|---|
| Speech model | **Chatterbox TTS** (Resemble AI, MIT licence, commercial use allowed), run locally |
| Voice design | **Parler-TTS Mini v1** (Hugging Face, Apache 2.0). Each voice is an original synthetic voice designed from a text description. **No real person's voice is cloned.** |
| Why not ElevenLabs or similar | They need an API key; the owner chose not to share one. |
| Hidden watermark | Chatterbox embeds Resemble AI's inaudible "Perth" watermark in its output. It cannot be heard. |
| Disclosure | The credits say "Narration and voices: AI-generated". Switch on YouTube's **Altered or synthetic content** setting when uploading. |

| Voice | Description given to the voice designer |
|---|---|
| NARRATOR | Mature man, deep, warm, low-pitched; Indian English accent; slow, calm, measured storytelling |
| KABIR | Man in his forties; calm, slightly husky, medium-low; quiet and thoughtful |
| JOSEPH | Elderly man; soft, gentle, slightly thin and gravelly; slow and hesitant, kind |
| MALIK | Man in his sixties; rich, low, warm, confident; slow, with quiet authority |
| LEENA | Woman in her late thirties; low, steady, composed; quiet and deliberate, controlled emotion |

Reference clips were slowed by 12% with Rubber Band R3 (pitch unchanged), because Chatterbox copies the pace of its reference.

## Delivery

Each take gets its emotion and pace from the direction note in `05d_takes.csv`:
- **Quiet, hushed, slow or reveal lines** are generated slower.
- **Emotional lines** (unsettled, grief, wary, tired) get more expressiveness, also slowed, because added emotion speeds this model up.
- **Name-only lines** (*Leena Varma.*, *Dev Malik.*) are spoken inside a short carrier sentence ("Her name was …"), and only the name is kept. This gives a natural pronunciation instead of an isolated-word reading.
- **Spoken form:** "2:17" is read as "two seventeen". No script words are changed.

## Automatic checks on every take

| Check | Pass rule |
|---|---|
| Wording and pronunciation | Speech recognition (faster-whisper small.en, primed with the character and place names) must return the script **word for word** |
| Voice consistency | Speaker-embedding similarity of at least 0.70 to the character's own voice, and at least 0.03 higher than to any other character |
| Pacing | Narrator 110–165 wpm; dialogue 100–175 wpm. Fast takes are slowed by up to 20% with Rubber Band R3 (no pitch change) |
| Unnatural pauses | No internal silence longer than 1.0 s |
| Level | Peaks above 0.9 are turned down; nothing is clipped |

Failing takes are regenerated with a new seed. The per-take results are in `ai_vo/qc_report.json`.

**What the automatic checks cannot judge:** how natural the voice sounds to a listener, accent, and emotional nuance. Claude cannot listen to audio. Every number above is a measurement, not a listening judgement. **The owner's listen-through is the final check.** Any take can be regenerated on request, by take ID.

## Mix

- **Voice chain:** 75 Hz high-pass, gentle de-esser, 2:1 compression, voice stem at −16 LUFS.
- **Music:** each chapter gets its cue-sheet track, ducked under the voice with a sidechain compressor whenever someone speaks.
- **Master:** −14 LUFS integrated, true peak ≤ −1 dBTP.

The review mix is for listening only; the film's final mix is rebuilt against the picture at render time.

## Results (final check, re-measured on the finished files)

| Measure | Result |
|---|---|
| Takes | 155 of 155 (136 narrator, 19 dialogue), unchanged script |
| Wording | **155 of 155 word for word** as heard by speech recognition |
| Voice consistency | Every take closest to its own character; median similarity 0.87, lowest 0.73 |
| Unnatural pauses | None longer than 1.0 s inside any take |
| Peaks | Highest 0.88 (no clipping) |
| Narration pace | 142.3 wpm over the whole voice-over (target 140–145) |
| Voice-over length | **10:10.7** (story plan 10:00.8; film with intro and outro about 10:46) |
| Review mix | −14.0 LUFS integrated, −1.0 dBTP; voice 23.7 dB above the ducked music during speech |

How the takes got there: 155 generated; 18 needed retries. Of those, 7 failed on the first pass for false alarms (US/UK spelling, same-sounding name spellings) and passed once re-scored. Fixed by regeneration:
- "eights" → **eighth** (T010)
- "Leena" → **Elena** Varga (T021)
- "Raya" → **Rhea** (T022)
- travel → **travelled** (T039)
- contain → **contained** (T070)
- approach → **approached** (T145)
- a garbled "Kabir asked" (T142; **T118 reuses the T142 take**, the same two words)
- a carrier fragment ("She's") in front of **Leena Varma** (T086)
- "The" → **An** eighth name (T085)
- three narrator lines that ran too fast (T097, T135, T148). For T097 only, a comma was added to the model input ("tea, and said:"); the script text is unchanged.

Files in `ai_vo/`:
- `takes/` — 155 FLAC files, 48 kHz, 24-bit, named by take ID
- `voice_references/` — the five voices
- `qc_report.json` — per take: what speech recognition heard, similarity, pace, pauses, peak
- `voiceover_cues.csv` — where each take sits in the assembled voice-over

Listening copies (`*.mp3`) are not committed.
