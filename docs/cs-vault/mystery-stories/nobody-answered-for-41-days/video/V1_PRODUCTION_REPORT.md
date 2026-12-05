# v1 production report — Nobody Answered for 41 Days

**Render:** `video/render/NobodyAnswered41Days_v1.mp4`, 6:11.7 (371.7 s), 1920×1080, 16:9, 30 fps, H.264 High (CRF 17, yuv420p), AAC-LC 320 kb/s 48 kHz stereo, about 120 MB.
**Loudness:** −14.3 LUFS integrated, true peak −1.5 dBFS.

## What is complete

- All 35 scenes are in locked order at the locked timings (story 5:50 plus the 21.1 s CS Vault intro after S02). The real intro is 1.1 s longer than the 20 s planned, so everything from S03 on starts 1.1 s later; scene lengths are unchanged.
- **AI narration and dialogue** for all 45 voiced lines (Kokoro, offline): Narrator, Ira and HALO, with HALO processed to sound calm, gentle and slightly artificial.
  - Every line is verified word for word against the locked script.
  - Typed messages (Ira in S17, S29 and S33) and every Earth/Control message are on-screen text only.
- **Overlays:** amber monospace typewriter for HALO/station; cold white for Earth/Control.
- **Picture:** Ken Burns moves (push, pull, pan), dissolves, dips to black (S03, S10, S20), hard cuts (S22, S25, S33), storm flicker (S06/S07), dim (S34).
  - The real CS Vault intro clip (picture and audio, unaltered) after S02; a CS Vault watermark; an end title.
- **Music:** 10 cues from the 4 Pixabay tracks, ducking under voice, with deliberate silences (S06–S09, S17, S22, S24–S26, S30, S33) and a 1.6 s digital silence at the S26 reveal.
- **SFX:** 33 original synthesised effects covering every listed category.
- **Stems, subtitles, audio script, cue sheet, Filmora settings and sync checklist:** `05_audio_direction_and_cues.md`, `video/subtitles_en.srt` (209 cues).
- **Asset and licence list:** `video/ASSET_REGISTER.md`, `video/assets/music/LICENCE_EVIDENCE.md`.

## Quality check

| Check | Result |
|---|---|
| 35 scenes present, order, timing | ✅ All present and in order. ⚠️ 20 of them are placeholder cards (below). |
| Narration sync | ✅ Every line is inside its scene. Two tiny overflows spill into the next scene's silent lead-in: S07 +0.10 s, S23 +0.15 s. |
| Narration pacing | ⚠️ Locked timings are tighter than natural TTS pace, so some scenes needed a speed-up: S03 ×1.08, S08 ×1.04, S16 ×1.08, S26 ×1.08, S07/S23 ×1.12. Others only had pauses tightened. All remain intelligible; S07 and S23 feel slightly brisk. |
| Dialogue and subtitle accuracy | ✅ Machine-checked against `_build/story.py`. Pronunciation respellings are reversed in the subtitles (HALO, Priya, Okafor). |
| Music levels and transitions | ✅ Ducking works; peaks and storm/static were rebalanced after listening checks. ⚠️ Synthetic SFX are serviceable but not library quality. |
| Stretching and cropping | ✅ Every image is centre-cropped to 16:9 with no stretching. ⚠️ The S16 and S28 crop notes from `04_image_review.md` are not applied (S28 has no image yet). |
| Continuity | ⚠️ S09 is used as delivered (face issue unresolved). S26 regeneration is still advised. The dish continuity is in the prompts but cannot be checked for S20–S35 until those images exist. |
| Opening hook | ✅ Static burst, then the day-41 line by 0:00.65, the typed question, and the hard music stop into the intro. |
| Final payoff | ⚠️ Audio is complete (the S31 Earth message swell, S33 "Just me.", the S34–S35 release and end title), but the images are placeholders, so the emotional payoff can only be judged in v2. |

## Missing assets (blocking a final cut)

1. **Scene images S14 and S17–S35 (20 images).** The batch-2 images were shown in chat but never saved into the project.
   - Fix: save each as `video/assets/images/S17.webp` (any of webp/png/jpg) and re-run the render (below). Timings, audio and overlays are unchanged.
   - S14 and S35 were never generated: use their prompts in `03_image_prompts.md`.
2. **Thumbnail file.** The thumbnail exists only inline in chat, so it could not be packaged. Upload it as a file.
3. **Pixabay download certificates** for the two Content ID tracks (owner's account only).

## Known limitations

- **No native Filmora project (.wfp).** The format is proprietary and cannot be generated reliably. Instead you have:
  - aligned full-length stems that all start at 0:00 (VOICE, MUSIC, SFX, master)
  - per-voice stems (Narrator, HALO, Ira)
  - per-line WAVs
  - the SRT
  - the cue sheet
  - the scripted pipeline (`video/render_video.py`, `video/mix_audio.py`), which is the real project file for this render
- **Content ID:** Cold Orbit (M2, M3, M10) and Cinematic Suspence (M5) are registered. A claim may appear on upload; it is not proof of a licence problem, but it may not clear automatically. Keep the certificates ready. To avoid it, swap those cues for A or C.
- **AI voice:** Kokoro is good but not a human performance. HALO's last line (S34) uses lighter processing by design. Disclose AI narration on YouTube.
- **SFX** are synthesised originals; any file in `video/assets/sfx/` can be replaced by a library recording with the same name, then re-run the mix.

## Thumbnail feedback (from the image shared in chat)

- The screen reads "HALO / I was never connected to Earth." This line is **not in the script** and partly spoils the twist. Use a line from the film, or something non-revealing (for example "DAY 41" or "MESSAGE RECEIVED").
- The screen is blue; HALO's established colour is amber. Make it amber for brand and story consistency.
- Ira's face is fully visible. That works well for a thumbnail, but it departs from the faceless/obscured framing used elsewhere. It is your call; just keep it consistent with S09/REF_IRA.
- The title treatment ("41 DAYS" in red) and the "A SCI-FI MYSTERY" tag are clear and readable.

## Re-render (after adding images)

```bash
cd docs/cs-vault/mystery-stories/nobody-answered-for-41-days
python3 _build/audio_build.py --docs        # verify the script, rebuild the cue doc and SRT
python3 tts/generate_tts.py                 # only if voice changes (needs kokoro model files)
python3 video/mix_audio.py                  # stems and master
python3 video/render_video.py               # final MP4 → video/render/
python3 video/render_video.py --stills      # QC frames only
```
