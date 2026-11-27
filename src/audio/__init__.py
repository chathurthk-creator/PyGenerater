"""
CS Vault audio production system (Step 1 — Foundation).

A self-contained package that does NOT touch the existing kids/legacy
pipelines. It provides:

  * timeline.py  — the episode/scene audio timeline schema (JSON) + validation
  * engines/     — pluggable text-to-speech engines with cost labels
                   (Kokoro = free, local, CPU; Fake = offline tests)
  * voices.py    — voice profiles per speaker + emotion presets
  * lines.py     — per-line rendering with a content-hash cache, scene voice stems
  * hardware.py  — hardware / install-restriction report for the target laptop
  * cli.py       — `python -m src.audio ...`

No lip-sync anywhere by design: narration and dialogue play over the visuals.
"""

__all__ = ["timeline", "voices", "lines", "hardware"]
