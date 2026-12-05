# v2 / final production report — Nobody Answered for 41 Days

**Render:** `video/render/NobodyAnswered41Days_v2.mp4`, 1920×1080, 16:9, 30 fps, H.264 High (CRF 17), AAC-LC 320 kb/s 48 kHz stereo, master −14.3 LUFS, true peak −1.3 dBFS.
**Length:** 5:41.4 (story 5:20.3 plus the 21.1 s CS Vault intro after S02). v1 was 6:11.7.

Unchanged from v1: the story, narration words, dialogue, scene order (S01–S35) and on-screen text. The script check `_build/audio_build.py` still passes word for word. v1's scripts, timings and report are kept in `versions/v1/production/`, and the v1 MP4 stays in `video/render/`.

## Final version additions (on top of the approved v2)

**Final render:** `video/render/NobodyAnswered41Days_final.mp4`, 5:50.4 (v2 plus 3 s for the headphone card and 6 s for the end screen). Same export settings; master −14.3 LUFS. The approved v2 MP4 is kept alongside it.

1. **Headphone card (0:33.5–0:36.5).**
   - Placement: straight after the CS Vault intro and before S03. The S01–S02 hook still opens the film unchanged.
   - Text: "For the best experience, wear headphones." in Inter Light.
   - Design: a thin line headphone icon and a short amber rule on a dark radial background.
   - Motion: 0.5 s fade in, a slow 6 px settle, 0.6 s fade out.
   - Sound: a soft air swell over a faint warm low tone (original synth `card_air`); the station bed fades in under its last second.
2. **Part 2 end screen (5:44.4–5:50.4).**
   - Placement: after S35 plays in full. The final narration, the end title and the fade to black are intact, then a brief pause.
   - Content: the CS Vault logo, taken from your intro's final frame and keyed so it floats on a dark navy background; HALO's amber ring breathing slowly behind it; "STAY TUNED FOR PART 2" (Inter Display SemiBold); an amber rule; "The story isn't over yet..." in amber italic.
   - Motion: 1.2 s fade in (the words follow 0.6 s after the logo) and 1.4 s fade out.
   - Sound: an unresolved, slowly beating tritone drone with a faint high whistle and a breath rising into the title (original synth `haunt`), plus a distant, slowed HALO chime at +1.4 s. About 6 dB under the ending: noticeable, curious, no jump scare.
3. **Unchanged:** story, narration, dialogue, scene lengths, visuals. The voice files are byte-identical to v2; only the start times after the intro move by +3 s, and the subtitles follow.

## 1. Narration pace and delivery

- **Diagnosis:** in v1 the voice itself already ran at about 168 wpm. The slowness came from about 100 s of dead air: long pauses, scene padding fixed in advance, and silent stretches.
- **Fix: the performance sets the clock.** Each scene now lasts exactly as long as its delivery needs, plus a 0.25 s tail and a hold only where a moment needs air.
  - Pauses are tighter: a beat is 0.3 s, a long pause 0.55 s, and the gap between dialogue turns 0.3 s.
- **Result:**
  - The narration runs at about 160 wpm inside lines, with no artificial speed-up anywhere.
  - Overall pace is **about 133 wpm**, against v1's 121 (708 spoken words over a 5:20 story; the silent on-screen messages are read at 3.6 words/s).
- **Pace arc** (`DELIVERY` in `_build/audio_direction.py`):

  | Section | Scenes | Delivery |
  |---|---|---|
  | Hook | S01 ×1.04 | Urgent |
  | Storm | S06–S07 ×1.04 | Quicker |
  | Repair montage | S10–S13 ×1.04 | Brisk |
  | Clues | S14, S17, S22 | Slower |
  | Build | S20–S21 | ×1.06–1.07 |
  | HALO's confession | S25 ×0.92 | Slow |
  | Ending | S34 ×0.92, S35 ×0.90 | Slowest |

- **HALO's confession (S25):** HALO keeps the same calm voice, but with a faint sub-octave shadow under it and a longer, colder echo. It sounds gentle and wrong at the same time. HALO and Ira are lifted slightly in the mix for clarity.
- **Limitation:** Kokoro has no emotion control. Emotion comes from pace, pauses, emphasis markup, processing and the music, not from acting. A human narrator or a premium expressive TTS would add more. Every file and timing is ready for a drop-in replacement.

## 2. Music

- **Coverage:** music is now continuous, with 13 cues from the four Pixabay tracks plus original synthesised layers (`video/synth_music.py`):
  - a haunting station bed under the whole film
  - bass pulses in S20–S21, S23–S24 and S25
  - risers into "noise", into "never received" and into the Earth message
  - soft swells at the S03, S10, S20 and S27 transitions
  - a felt-piano motif in E-flat at the ending, over Cold Orbit's outro and in its key
- **Roles by section:**

  | Section | Music |
  |---|---|
  | Opening | Dark pulse (curiosity) |
  | Outpost and routine | Cold Orbit |
  | Storm and vigil | Intersect's haunting pads |
  | Discovery | Dark suspense pulse with bass hits |
  | Build | Cinematic Suspence with accelerating bass pulses |
  | Confession | Felt-not-heard sub pulse |
  | Understanding | Rising strings |
  | Earth message | The big swell (relief) |
  | Ending | Sparse notes and piano |

- **Levels:** louder than v1; each cue plays at −18 to −25 LUFS before ducking.
- **Ducking:** under any voice the speech band drops 12 dB and the bass 6 dB, so the music swells back in every gap.
  - Measured: music in gaps is about 3 dB louder than under speech.
  - Voice sits a median 11.6 dB above music plus SFX in the speech band (300 Hz–4 kHz). Against music alone the median is about 16 dB.
- **Intentional silences only:** the hard stop into the intro, the 1.5 s dropout on "already waiting" (S15), the cut on "noise" (S21), and the 1.6 s digital silence after "never received" (S26).
- **Limitation:** none of the four shortlisted tracks has piano. The ending piano is synthesised (original, licence-free). If you supply a real piano track, it drops in as one cue.

## 3. No empty gaps

- **Room tone** now covers every interior scene, louder than in v1.
- **Exterior ambience** in S03–S04, S06, S12, S20–S22 and S35.
- **Radio interference** in S08, S12, S17 and S30.
- **Electrical life** in S19, S23 and S25.
- **Automatic gap check** (0.4 s windows, intro and the intentional S26 silence excluded): **0 empty windows**.

## 4. Missing scene images: cause and fix

- **Cause:** the renderer was working correctly. Only 16 image files had ever been saved into `video/assets/images/`. The 18 batch-2 images (S17–S34) had only been attached in chat, so the renderer fell back to its "IMAGE PENDING" card.
- **Fix:**
  - Recovered the 18 images from the conversation attachments. They were sent in reverse order (the first attachment is S34), and each one was matched to its scene against the batch-2 review.
  - Saved them as `S17–S34.webp`.
  - S14 and S35 were never generated, so they are built from approved images (see the asset register):
    - S14 is a wider crop of S28's wall.
    - S35 is S03's establishing shot, which is S35's mirror reference.
  - The renderer now runs a preflight check: all 35 images present and scene order S01–S35. A full render refuses to start otherwise, so a placeholder can never reach a final video again.
- **Contact sheet:** `video/render/qc/S01–S35.jpg`. All 35 scenes show the correct approved image, in order.

## 5. Final quality check

| Check | Result |
|---|---|
| Narration pace | ✅ About 133 wpm overall and about 160 inside lines; no speed-ups; varied by act. |
| Music audible throughout | ✅ Continuous bed and cues; only the four intentional silences. |
| Narration clear above music | ✅ Two-band ducking; median 11.6 dB speech-band margin (about 16 dB against music alone). ⚠️ Brief dips at sound hits (chimes, message tones, the static burst), which are intended accents at line edges. |
| No empty audio gaps | ✅ 0 empty windows. |
| All 35 images | ✅ Present, correct, in order; no placeholders. ⚠️ S14 and S35 are derived (above). |
| Scene order and sync | ✅ S01–S35; every line inside its scene; overlays and subtitles follow the measured voice times (209 subtitle cues). |
| Opening hook | ✅ Static, then the day-41 line at 0:00.8, then the hard stop into the CS Vault intro. |
| Emotional payoff | ✅ Riser into the S26 silence, strings at the turn, the Earth-message swell, then piano and sparse notes under the last line, and silence. |

## 6. Still open (your call)

- S09 (face) and S26 (outfit continuity) are used as delivered; regeneration is still advised in `04_image_review.md`. S28's suggested crop is not applied.
- S14 and S35 are stand-ins built from approved images. Generate dedicated images from `03_image_prompts.md` if you want them.
- Content ID: Cold Orbit (M2, M4, M13) and Cinematic Suspence (M7) are registered. Keep your Pixabay certificates ready (`assets/music/LICENCE_EVIDENCE.md`).
- Thumbnail: the screen line is not in the script and hints at the twist; the screen is blue rather than HALO's amber (see the v1 report).
- Disclose the AI narration on YouTube.

## Rebuild

```bash
python3 _build/audio_build.py                        # verify the script, export tts_lines.json
python3 tts/generate_tts.py --retime                 # v2 voices, scene lengths follow the delivery
python3 video/mix_audio.py                           # music, SFX, stems, master and audio QC
python3 video/render_video.py --stills               # 35 QC frames
python3 video/render_video.py                        # final MP4
python3 _build/audio_build.py --docs                 # cue sheet and subtitles
```
