# Part 2 — Sound design, voices and music (Stage 3 plan)

This is a plan for Stage 5. No audio has been generated yet. Times are the Stage 3 estimates from `04_scene_breakdown.md` and will move once the real voice lengths are measured.

**Principle:** Part 2 must *sound* like the same film as Part 1. It reuses the same station bed, chime, message tones, piano motif, Pixabay palette and mix targets. It adds one new sonic idea: the **horizon motif**.

## 1. Voices

| Role | Engine voice | Base speed | Processing | Notes |
|---|---|---|---|---|
| **Narrator** | Kokoro `am_michael` (en-us) | 0.96 × the scene's delivery multiplier | As Part 1: high-pass 70 Hz, gentle de-ess, 2:1 compression, dry | **Locked to Part 1.** Same settings, same lexicon. |
| **HALO** | Kokoro `af_heart` | 0.90 | As Part 1: station-speaker chain (HP 180 Hz, LP 7.5 kHz, light chorus, 35 ms slap at 12%) | P23 "The truth." takes Part 1's confession shadow (sub-octave) lightly. P44 "I spent forty-one days…" and P53 "I turned the dish…" use **half** the processing (closer, more human), like Part 1's "Goodnight, Ira." |
| **Ira** (in the station) | Kokoro `af_nicole` | 0.97 | As Part 1: HP 90 Hz, 8% short room | Never cries on mic; the emotion is held back. |
| **Ira, recorded to Earth** (P47) | `af_nicole` | 0.95 | Closer mic, drier, no room reverb, a faint console-mic band-limit (120 Hz–9 kHz) | Her voice reaching Earth for the first time. Steady. |
| **Meera** (P26–P27) | **New.** Audition `af_bella`, `af_sarah` and `hf_alpha` (Indian English) on her lines at Stage 5; pick by ear | about 0.92 | **Deep-space audio message:** band-limit 250 Hz–5 kHz, light codec smear, one packet dropout on the first syllable, warm low-mid kept | The **first voice from Earth** in the series. It must sound unmistakably human and tired. A newborn's faint murmur at the very end (synthesised, no sample). |

**Ira and Meera** must be clearly different voices. Ira's voice is unchanged from Part 1.

### Pronunciation lexicon (additions to Part 1's)

| Word | Say | Fed to TTS as |
|---|---|---|
| Haddad | ha-DAHD | `Ha-dahd` |
| Noor | NOOR | `Noor` |
| akka | UCK-kah | `ukka` (test) |
| Appa | UP-pah | `Uppa` (test) |
| Amma | UM-mah | `Umma` (test) |
| tamarind | TAM-uh-rind | `tamarind` |
| Okafor | oh-KAH-for | `Oh-kah-for` (as Part 1) |
| HALO | HAY-loh | `Halo` (as Part 1) |
| Ira | EE-ruh | `Ira` (as Part 1). Also check "baby Ira" and "Her name is Ira". |

## 2. Music: series identity and new material

**Carried from Part 1** (same files, same Pixabay licences; you'll need to download the four MP3s again):
- **Dark Suspense Atmosphere** (Universfield): curiosity and discovery pulses.
- **Cold Orbit** (AlexGrohl, Content ID registered): station life and warmth.
- **Intersect** (FuzzyDrawing): haunting pads.
- **Cinematic Suspence** (ArctSound, Content ID registered): build to the climax.
- **Original synth layers** (`synth_music.py`): station bed, bass pulses, risers, swells, and the **felt-piano Ira–HALO motif in E-flat**.

**New, original (synthesised, licence-free):**
- **Horizon motif.** A narrowband carrier tone (about 1.1 kHz) beating slowly against a detuned copy (0.4 Hz), with a faint 2-per-second pulse inside it. No melody. It is cold and patient and feels "not from here". It is the sound of whatever sent the 312th message, and it becomes the **Part 3 theme**.
- **Meera's motif.** The Part 1 piano motif played up an octave and slower: the family version of the theme. It is heard only around the photo and her voice.

### Cue sheet (estimated times)

| Cue | Time | Scenes | Music | Role |
|---|---|---|---|---|
| M0 | 0:00–0:07.5 | O1–O2 | Logo sting (sub swell, shimmer, impact) → card_air swell | Brand, then quiet |
| M1 | 0:07.5–0:22 | P01–P03 | **No music** in P01–P02. P03: slowed HALO chime, then the station bed | Hook in near-silence |
| M2 | 0:22–0:50 | P04–P06 | Intersect pads, archive-filtered | Memory |
| M3 | 0:50–2:00 | P07–P12 | Station bed + a low single note under the restrictions (P10), thinning in P11 | Consequence, cold |
| M4 | 2:00–2:53 | P13–P18 | **Meera's motif** (felt piano, octave up). Drops out under her message (P16), returns for the last notes of P18 | The emotional heart of Act 1 |
| M5 | 2:53–4:03 | P19–P23 | Dark Suspense pulse, gradually faster. **Horizon motif plant** 3 s at −28 dB in P22 | Doubt |
| M6 | 4:03–4:49 | P24–P26 | Music out. Room tone, pipe tick, time-lapse whooshes. **Silence under Meera's voice** | Waiting, then intimacy |
| M7 | 4:49–5:55 | P27–P31 | Uneasy pad → slow riser (Cinematic Suspence textures) → **hard cut to silence on the "1"** (P31) | Build to the midpoint |
| M8 | 5:55–6:44 | P32–P34 | Key ticks only, then **1.6 s true silence** (P33), then the filtered vigil memory (P34) | The revelation, unaccompanied |
| M9 | 6:44–8:17 | P35–P38 | Nothing until P36, then the **Ira–HALO piano motif**, slower than in Part 1, resolving in P37, then 1.4 s of silence. A warm low pad under P38 | Grief and understanding |
| M10 | 8:17–9:33 | P39–P42 | Low uncertain strings → bass pulse that slowly accelerates (Cinematic Suspence) | The dilemma tightens |
| M11 | 9:33–10:16 | P43–P46 | Pulse peaks at the pry bar. It **drops to a sub drone under the dialogue**, the piano returns in single notes (P45), and the drone releases on the bar's ring (P46) | Climax |
| M12 | 10:16–11:07 | P47–P49 | Upload hum → Part 1's outgoing tone → Cold Orbit warmth + the lighter piano motif under the chess game | Relief, earned |
| M13 | 11:07–12:12 | P50–P54 | **Music out** for Okafor's reply. The **horizon motif** grows from P51, full in P52, a held hum in P53. In P54 everything drops but the station bed; one carrier pulse on the light's blink; two unresolved piano notes; 3 s silence | Cliffhanger |
| M14 | 12:12–12:19 | E1 | Part 1's "haunt" drone + slowed chime, with the horizon carrier woven in | Part 3 promise |

## 3. Sound effects (all synthesised, as in Part 1's `make_sfx.py`)

- **Carried over:**
  - Room tone (every interior), console fan and hum, HALO chime, incoming and outgoing message tones.
  - Key presses, the radio-interference bed, exterior "felt" ambience, the storm whoosh (recap only).
- **New for Part 2:**
  - **Recorder:** cable click, small fan spin-up, data ticks, the replay key ticks (the same key sound as the hook, so P01 and P32 rhyme).
  - **Audio-message arrival tone:** warmer and two-note, distinct from the text tone.
  - **Slow-scan image-receive warble**, rising in steps (P13).
  - **Time-lapse whooshes:** soft, two (P25).
  - **Metal:** the pry bar scraped off the rack, a creak under load, and **one clean ring as the bar is laid on the grating** (P46). That ring is the climax's sound.
  - **Connector latch and upload hum** (P47).
  - **Chess pieces,** reused from Part 1.
  - **The newborn's murmur** (synthesised formant burble, very faint).
  - **Horizon carrier pulse** (P54 blink).

## 4. Intentional silences (designed, not gaps)

| Where | Length | Why |
|---|---|---|
| P02 after "She thought she was lying." | 1.0 s | Hook lands |
| P16 after "Her name is Ira." | 1.2 s | Let the name land |
| P26 after Meera's voice | 1.0 s | First Earth voice |
| P31 on the "1" | hard cut | The riser stops dead |
| P33 after "…to answer herself." | 1.6 s | Mirror of Part 1's S26 silence |
| P35 before HALO's "Yes." | 1.2 s | HALO lets the truth be slow |
| P37 after "…it had been the truth." | 1.4 s | Midpoint resolution |
| P53 before "Since day nineteen." | 2.0 s | The longest HALO silence in the series |
| P54 end | 3.0 s | Final beat before the card |

Everywhere else, room tone, the bed or ambience keeps the soundtrack alive. Part 1's gap check (no empty 0.4 s windows outside the listed silences) applies.

## 5. Mix targets (as Part 1)

- **Master:** −14 LUFS integrated, true peak ≤ −1 dBTP, AAC-LC 320 kb/s, 48 kHz stereo.
- **Voice above music:** median ≥ 10 dB in the speech band (300 Hz–4 kHz), using Part 1's two-band ducking (−12 dB speech band, −6 dB bass under voice).
- **Meera's message** is mixed 1 dB louder than Ira, with music fully out, so the first Earth voice is clear on a phone speaker.
- **Music never overpowers narration:** cues sit at −18 to −25 LUFS before ducking.
- **The horizon motif** must stay **below** Okafor's on-screen reading (P52). It is a presence, not a sting. No jump scares anywhere.
