# CS Vault · Inside the Quiet Mind — Narration Voice Standard

**Status:** APPROVED REFERENCE (version 1)

**Reference:** Recording 1, `psych/voice/reference/recording1_original.m4a`. This is the creator's own voice, reading
the prototype narration.

**The rule:** Recording 1 is the permanent reference voice for the series. **The voice's identity, style and these
standards do not change without the creator's approval.**

**Machine-readable version:** `psych/voice/voice_profile.json`, used automatically by `psych/tools/voice.py`.

---

## 1. Who the narrator is

A thoughtful person sharing an interesting observation with a friend.

| The narrator is | The narrator is never |
|---|---|
| calm, warm, curious | a motivational speaker |
| conversational and clear | a news presenter or announcer |
| gently expressive | a therapist diagnosing the listener |
| natural Indian English | a documentary "voice of God" |
| unhurried, with room to breathe | dramatic, breathy or performed |

The natural Indian English accent is part of the identity. We never coach toward an American or British sound.

---

## 2. The reference, measured

These are measured from Recording 1 and stored in `voice_profile.json`.

| Quality | Recording 1 | What it means in practice |
|---|---|---|
| Speaking pace (while speaking) | **about 155 words per minute** | relaxed and clear, never rushed |
| Overall pace (including pauses) | **about 106 words per minute** | the pauses are a big part of the style |
| Pause between sentences | **about 1.1 s**, very consistent (1.0–1.2 s) | a full breath after each thought |
| Voice pitch | **median about 110 Hz** | the voice's natural register |
| Expressiveness | **about 7 semitones of natural movement** (10th–90th percentile) | gentle melody, not monotone, not theatrical |
| Emphasis | turning points spoken about **3–4 dB stronger** ("Here's the strange part.") | emphasis by weight, not volume jumps |
| Consistency between sentences | within about 5 dB before processing | even, controlled energy |
| Breathing | natural breaths present and kept | breaths are part of a human voice |
| Recording | phone voice-recorder app, AAC (m4a) 44.1 kHz mono about 64 kbps; the app applies its own noise suppression (pauses are near-silent) | clean and usable; a higher-quality setting is preferred next time (section 4) |

**For script planning:** at the reference pace, **one minute of narration is about 100–110 words.** A 10-minute video
is about **950–1,100 narration words**, fewer than The Quiet Frequency's synthetic narrator used. Scripts must be
written for this pace, not squeezed to fit.

---

## 3. Direction for every script

- Short sentences, one idea each, mostly under 18 words.
- Natural spoken English: contractions are fine ("here's", "it's").
- Avoid stacked clauses and words that are hard to say.
- **Pause marks:**
  - `/` is a short pause (about 0.5 s)
  - `//` is a sentence pause (about 1.1 s, the reference)
  - `///` is a deliberate silence (2 s or more), used rarely, for weight
- Mark the **one or two turning-point lines** per section that get natural weight, as in "Here's the strange part."
- Each script includes a **pronunciation list** for names and terms (for example *Gilovich*, *Sandstrom*,
  *rumination*), with simple spellings.
- **Recording sections:** 60–90 s each, numbered, with the section text and pause marks only.
- Emotional variation is welcome when a scene asks for it (softer for grief, lighter for humour), always within the
  same calm, restrained identity.

---

## 4. Recording standard

- **The same setup as Recording 1:** same device, same app and settings, same room, same distance. The tone check
  (section 6) flags any change of microphone or distance.
- **The device is to confirm:** which device and app recorded Recording 1? It becomes the standard setup.
- **Quality setting:** if the app offers a higher quality (WAV, Lossless, or 128 kbps or more), use it, keeping the
  same device and distance. If not, Recording 1's setting is acceptable.
- **Takes:** 2 per section. Say the section number before each take. Record 10 s of room tone per session.
- **File names:** `qmNN_sSS_tT.ext`, for example `qm01_s03_t2.m4a` (video, section, take).

---

## 5. Processing rules (applied automatically)

`python psych/tools/voice.py process <in> <out.wav>`. **Every step is conditional: if a recording doesn't need it, it
isn't applied.**

| Step | Rule | Recording 1 result |
|---|---|---|
| High-pass | 70 Hz, gentle (removes rumble only) | applied |
| Noise reduction | **only if** the pause noise floor is above −60 dBFS, at most 10 dB, never gating | **not needed** (floor −79 dBFS) |
| De-essing | **only if** sibilance is 4 dB or more above the reference | not needed |
| Levelling | 2:1, slow knee, 10 ms attack, 150 ms release | applied |
| Peak ceiling | adaptive: lowered only until the target loudness fits; it mostly catches the 5 ms bursts at sentence starts that the phone's noise gate creates | ceiling −22 dBFS; loud moments turned down by a **median of 1.8 dB** |
| Loudness | voice stem **−16 LUFS**, true peak **≤ −1.5 dBTP** | −16.0 LUFS, −1.9 dBTP |
| Over-processing guard | stop if loud moments would be turned down by a median of more than 2.5 dB (accept slightly lower loudness instead); the **tonal shape must change by 1 dB or less** | tone changed **0.3 dB** |

**Never:**
- aggressive noise removal
- gating or deleting breaths
- pitch or formant changes
- time-stretching the voice
- EQ that changes the voice's character
- heavy limiting

**Breaths:** kept. Only an unusually loud breath (louder than the speech around it) may be lowered, never removed.

**Pauses:** the narrator's pauses are kept.
- A sentence pause is never shortened below 0.8 s.
- Only accidental gaps over 2 s are trimmed (to about 1.2 s), unless the script marks a silence.

---

## 6. Consistency check for every new recording

`python psych/tools/voice.py analyze <file> --script <section.txt>` compares a take with Recording 1. Each check returns
**OK**, **CHECK** (listen), or **FIX** (re-record or reprocess).

| Check | Tolerance |
|---|---|
| Voice pitch (identity and energy) | within ±1.5 semitones of 110 Hz |
| Expressiveness | 4.5–10.5 semitones of movement (reference about 7) |
| Speaking pace | within ±12% of about 155 wpm while speaking |
| Sentence pauses | 0.8–1.5 s (reference about 1.1 s) |
| Tone (same mic and distance) | voiced-sound shape within 2 dB in every band |
| Clipping | none (FIX) |
| Background noise in pauses | at or below −55 dBFS (above this, gentle noise reduction is applied) |
| Recording level | not quieter than −34 LUFS (FIX) |
| Words match the approved script | 97% or more (numbers and contractions count as equal); below 90% is a FIX |

The reference run on the processed Recording 1 passes every check.

---

## 7. Mix rules (every episode)

- **Final programme loudness:** **−14 LUFS** integrated, true peak ≤ −1 dBTP, the same for every episode.
- **Music under the voice:** median at least **12 dB below** the voice in the speech band (300–3400 Hz) while the
  narrator speaks; the loudest 1% never above the voice.
- **Sound effects:** never louder than the voice while it speaks.
- **Silence:** keep the narrator's pauses as they are; they are part of the style.
- **Checked automatically** by the episode QC: voice-over-music level, loudness and true peak.

---

## 8. Files

| File | What |
|---|---|
| `psych/voice/reference/recording1_original.m4a` | Recording 1, untouched: **the reference** |
| `psych/voice/reference/recording1_processed.wav` | Recording 1 through the standard chain (for A/B listening) |
| `psych/voice/voice_profile.json` | the measured reference, tolerances and processing settings |
| `psych/tools/voice.py` | `analyze` / `process` / `reference` |

**Changing this standard:** only with the creator's approval. When approved, record the reason and bump `"version"`
in `voice_profile.json`.
