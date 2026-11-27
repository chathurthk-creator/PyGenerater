# CS Vault audio system (Step 1 — Foundation)

Separate from the existing pipelines (nothing in `src/` outside this folder
imports it yet). Free, local, CPU-only. No lip-sync by design: narration and
dialogue play over the visuals.

## Install (once)

```bash
pip install -r requirements-audio.txt
python -m src.audio setup                  # downloads Kokoro (~90 MB) to data/models/
python scripts/check_hardware.py --bench    # CPU / RAM / GPU / install-restriction report
```

## Use

```bash
python -m src.audio voices                                   # profiles + available voices
python -m src.audio voice-set hero --voice am_fenrir         # give a speaker a fixed voice
python -m src.audio validate examples/audio/hero_intro.timeline.json
python -m src.audio render-lines examples/audio/hero_intro.timeline.json
python -m src.audio render-lines <timeline> --scene s2_discovery           # one scene
python -m src.audio render-lines <timeline> --line s4_hero_moment.L1       # force one line
python -m src.audio say "What if?" --voice am_fenrir --emotion excited --out test.wav
pytest tests/test_audio_foundation.py -q                     # offline tests
```

## Pieces

| File | Purpose |
|---|---|
| `timeline.py` | Episode → scenes → lines / music / sfx / ambience (JSON), validation, auto line placement, overlap warnings |
| `engines/` | TTS engines with cost labels: `kokoro` (default, Apache-2.0, local), `fake` (tests) |
| `voices.py` | Voice profiles (`data/audio/voices.json`) + emotion presets |
| `lines.py` | Per-line render with content-hash cache → per-scene `voice_stem.wav` + `voice_manifest.json` |
| `hardware.py` | Stdlib-only hardware + install report (Windows / Linux / macOS) |

Outputs go to `generated/audio_episodes/<episode>/<scene>/`. The cache lives in
`data/audio_cache/`; delete it to force a full re-render.

Coming next: Step 2 (character voices + emotions, optional Chatterbox), Step 3
(music + SFX libraries with license records), Step 4 (mixer + ducking + loudness),
Step 5 (episode assembly with intro/outro).
