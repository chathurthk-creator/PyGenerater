# Part 2 · Stage 5 — Voice naturalness review (12 Dec 2026)

No episode audio has been recorded. Every sample uses approved script lines, copied word for word (`_build/stage5_voice/lines.py`). The comparison reels are in `stage5/auditions/round2/`.

- **Processing in the reels:** a 60 Hz high-pass and level matching to −18 LUFS. No filters, reverb or compression, so you hear the voice itself.
- **How the measurements were made:**
  - Pitch movement: semitone standard deviation, measured with pYIN.
  - Pauses: gaps longer than 120 ms.
  - Pace: words per minute inside the speech.
  - Intelligibility: an offline Whisper `small.en` transcript scored against the script.
- **Limit:** I cannot hear the audio. The numbers show symptoms. Only your ears can judge naturalness.

## 1. Why the current Kokoro output sounds synthetic

| Symptom | Cause found |
|---|---|
| Uniform pace | The first auditions rendered each whole line in one call at one fixed speed (0.92). Inside phrases Kokoro runs at 180–225 wpm, then stops abruptly at punctuation. |
| Mechanical pauses | kokoro-onnx puts the same fixed gap after every sentence (0.25 s) and every comma (0.10 s). Real speakers vary their gaps with meaning. |
| Flat intonation (Ira) | `af_nicole` is a soft, near-whispered voice. Its pitch moves only 1.2–2.2 semitones (SD), about half of a natural conversational read. Per-sentence rendering made it flatter still (1.3). |
| Wrong family terms | The phonemiser reads **Appa** as "APP-uh", **akka** as "ACK-uh" and **Amma** as "AM-uh". With hf_alpha, Whisper heard "Akbar", "Aga", "Nappa's watch" and "Apa's watch". |
| No emotion | Kokoro has no emotion or emphasis control. The emotion can only come from pace, pauses and the mix. |
| Thin "phone" sound | The first auditions applied the planned deep-space filter (250 Hz–5 kHz plus compression). That makes any voice sound thinner and more synthetic. It is left out of the reels. |

**What "Kokoro improved" changes:**
- It renders one sentence at a time.
- Each sentence gets its own speed, from 0.86 to 1.0.
- Each pause is set by meaning, from 0.3 to 0.9 s.
- The silence around each sentence is trimmed.
- The family terms are fed as phonemes: UP-pah, UCK-kah, UM-mah.
- For Meera, it also tries a blend of hf_alpha (65%) and af_heart (35%).

## 2. Local open-source alternatives

This machine has a 4-core CPU and no GPU.

| Engine | Licence (model card) | Hardware | Status |
|---|---|---|---|
| **Kokoro-82M** (current) | Apache-2.0; kokoro-onnx MIT | CPU, real time | Tested |
| **Chatterbox** (Resemble AI, 0.5B) | **MIT**, commercial use allowed. Every output carries Resemble's inaudible *Perth* watermark. | CPU about 4× slower than real time (a 12-min episode is about 45–60 min) | **Tested.** Voice identity is cloned from a reference clip. Here I used each character's established Kokoro voice, so the identity is preserved. |
| **Chatterbox Turbo** (350M) | MIT, Perth watermark | CPU, similar speed here | Tested. It ignores the emotion and pacing controls. |
| Dia-1.6B, Orpheus-3B, Sesame CSM-1B, Zonos | Apache-2.0 | Need a GPU (CPU would take hours per minute of audio) | Not tested here |
| Kyutai TTS 1.6B | CC-BY-4.0 (attribution required) | GPU | Not tested |
| MeloTTS | MIT | CPU | Not tested. It has an Indian-English accent, but it is an older VITS model and is unlikely to beat Kokoro. |
| NeuTTS Air | Apache-2.0 (gated download) | CPU | Not tested: the download needs a Hugging Face login |
| F5-TTS | **CC-BY-NC-4.0, non-commercial** | — | **Excluded:** not allowed for monetisation |
| Coqui XTTS-v2 | **Coqui Public Model Licence, non-commercial** | — | **Excluded** |
| StyleTTS2 (LibriTTS) | MIT code; the README requires telling listeners the speech is synthesised | — | Excluded |

**YouTube:** a realistic synthetic voice may need YouTube's "altered or synthetic content" disclosure at upload, whichever engine is used.

## 3. Measured comparison

Average pitch movement (semitone SD; natural read speech is usually about 2.5–4.5) and pace inside speech:

| Voice | Kokoro current | Kokoro improved | Chatterbox | Chatterbox Turbo |
|---|---|---|---|---|
| Narrator (am_michael) | 3.3 · 180 wpm | 2.9 · **158** | 3.1 · 195 | 3.0 · 180 |
| HALO (af_heart) | 2.7 · 224 | 2.6 · **186** | 2.9 · 229 (rushed) | 3.3 · 209 |
| Ira (af_nicole) | 2.2 · 176 | 1.3 · 152 (flat) | **2.2 · 142** | 1.7 · 174 |
| Meera · af_bella | — | 2.3 · 166 | 3.0 · 162 | 2.8 · 165 |
| Meera · af_sarah | — | 4.2 · 168 | 4.4 · 167 | 4.2 · 186 |
| Meera · hf_alpha | — | 3.8 · 146 | **4.4 · 148** | 3.7 · 155 |

**Intelligibility (Whisper against the script):**
- Everything is clean apart from proper names and the family terms.
- "Meera" is heard as "Mira" by all engines. That is the transcriber's spelling, not a mistake in the voice.
- Ira's "Your Meera was funnier" was heard as "Yomira" (Chatterbox) and "Your mirror" (Kokoro, Turbo).
- Family terms:

| Engine | What Whisper heard |
|---|---|
| Chatterbox | "Appa", "Akka" and "Ama", the closest to natural |
| Kokoro improved | "Akka" in some takes, and an "N" artefact before "Appa" with af_bella and the blend |
| Turbo | "Apple's watch" and "Padaka" |

- **Possible glitch:** Chatterbox hf_alpha line 1 shows a very large pitch jump at one point. Please listen for it in reel 7, sample 5.

## 4. Recommendation (to confirm by ear)

| Character | Recommended | Why |
|---|---|---|
| **Narrator** | Kokoro improved (`am_michael`, sentence by sentence, Part 1 speed) | Keeps Part 1's locked voice and pace exactly. Chatterbox is a close alternative if it sounds more human to you, but it runs about 20% faster. |
| **HALO** | Kokoro improved (`af_heart`), with Part 1's light speaker chain | HALO is the station AI, so a slight evenness suits it. This keeps the Part 1 identity and gives the best pace control. |
| **Ira** | Chatterbox cloned from Part 1's `af_nicole` | Same identity, with clearly more life in it than af_nicole (pitch movement 2.2 against 1.3). |
| **Meera** | Chatterbox cloned from `hf_alpha` | Meera is a new voice, so there's no Part 1 constraint. She is Indian-accented, gets the most natural family terms, and has the most varied delivery. Use the deep-space filter lightly (about 150 Hz–7 kHz) or only on the first syllable, not the full 250 Hz–5 kHz. |

**Honest limit:** every local engine still sounds somewhat synthetic on long emotional passages. Chatterbox can clone any voice from a 10-second clip. With a real person's recorded and consented voice as the reference (for example a voice actor you hire, or yourself), Ira and Meera would sound far more human than any built-in voice. That is the single biggest improvement available locally.
