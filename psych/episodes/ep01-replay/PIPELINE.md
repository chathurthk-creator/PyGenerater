# Episode 1: production pipeline (reusing what already exists)

| Step | Tool (all free and local) | Reuses |
|---|---|---|
| Character parts | The Python art generators (`psych/art/*.py`) export each character's named layers as separate part SVGs plus `rig.json` (pivots, draw order, swap sets) | The locked Asha v7 and Kabir v2 sources |
| Puppet and animation | Remotion `Puppet` component. Poses are keyframed. The walk is built from contact, down, passing and up keys with locked feet. Gestures use the swap hands. Blink and breathing run on per-character idle cycles | The v2 rig approach, upgraded to the approved parts |
| Environments | Hand-authored layered SVG built with the same `brush.py` tools; parallax in Remotion | `brush.py`, `Doc` layers |
| Voice | `psych/tools/voice.py process`: the approved gentle chain, −16 LUFS, tone check | Existing and approved |
| Alignment | faster-whisper word timestamps against the script text, written to `timeline.json` (take start and end times, word times) | The existing prototype `build_audio.py` |
| Scene timing | Each scene's duration comes from its takes in `timeline.json`, so animation beats key off word times | Existing pattern from *The Replay* prototype |
| Lip-sync | Rhubarb Lip Sync (MIT licence, offline) on A01, K01 and K02 only; its mouth cues map to the 8-shape mouth set | New; free |
| Music and SFX | Procedural Python synthesis, with a speech-band ducking check (music at least 12 dB below the voice) | *The Quiet Frequency* mixer |
| Subtitles | SRT from the script text with Whisper timings; orphan-word merging; no subtitle covers a face | `studio/subtitles.py` |
| Render | Remotion H.264, 1920×1080, 30 fps; FFmpeg muxes AAC at 48 kHz stereo, programme loudness −14 LUFS | Existing |
| QC | Automated: loudness, peaks, silence gaps, subtitle sync (word-time deltas), frame checks. Then a manual visual review per scene, using still frames every 2 s | The existing QC system, extended |

## Checkpoints (as you asked)

1. Storyboard and visual direction: `SCRIPT.md`, `STORYBOARD.md`, `SOURCES.md`. **Awaiting your approval.**
2. Assets and requirements: `ASSETS.md`, `RECORDING_GUIDE.md`. **Awaiting your approval.**
3. First section (cold open and chapter 1, about 3:30) rendered as a review version once batch 1 narration
   arrives. The rig export, bedroom, café and lying pose are built first.
4. Review: consistency, animation, lip-sync, subtitles, audio and transitions.
5. Fixes.
6. Remaining chapters.
7. Full 15:00 assembly and render.
8. Full end-to-end QC report, plus the list of known limitations.

## Honest effort estimate

This is a large build. The parts that take the most work are:
- the rig export
- new poses (lying down, the walk cycle, standing up from the table)
- about 6 environments
- about 9 metaphor sets

Expect several working sessions before the first review cut. Each later chapter then gets faster, because
everything is reused. I'll redo any scene that falls short rather than accept a weak result, as you asked.

## Update: approved workflow

| Stage | Tool | Status |
|---|---|---|
| Images | **ChatGPT, run by you** (`IMAGE_PROMPTS.md`, style reference `style/STYLE_REFERENCE_cafe.png`) | Waiting for IL01–IL16 |
| Intake | `ingest_images.py`: 16:9 centre crop (focus adjustable), Lanczos upscale to 2880×1620, written to `public/ep01/<ID>/bg.png` | Ready |
| Shots and camera | `build_review.py` (the full-episode version follows): gentle Ken Burns moves (≤ 1.3×), cuts, dissolves, replay effect | Ready |
| Graphics | Remotion: title, citation lower thirds, timeline diagram, research cards, subtitles | Ready |
| Narration | `voice.py` processing, Whisper alignment to the script, then cut points follow your words | Waiting for N01–N09 |
| Music and SFX | `ep01_audio.py`: original procedural bed and effects; final mix keeps music at least 12 dB under the voice, programme −14 LUFS | Ready |
| Render | Remotion and FFmpeg: 1920×1080, 30 fps, H.264, AAC 48 kHz stereo | Ready |

The **review render (3–3.5 min)** happens only after IL01–IL16 and narration takes N01–N09 arrive.
