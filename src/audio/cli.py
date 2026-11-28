"""
Command line for the audio system.

  python -m src.audio hardware [--bench] [--json out.json]
  python -m src.audio setup [--voices am_michael am_fenrir ...]
  python -m src.audio setup-indic          (Kannada voice: Indic Parler-TTS ONNX, ~4.6 GB, one time)
  python -m src.audio engines
  python -m src.audio voices
  python -m src.audio voice-set hero --voice am_fenrir [--speed 1.0] [--engine kokoro]
  python -m src.audio validate examples/audio/hero_intro.timeline.json
  python -m src.audio render-lines <timeline.json> [--scene s1] [--line s1.L2] [--engine fake]
  python -m src.audio say "Hello there" --voice am_michael [--emotion excited] [--out hello.wav]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m src.audio", description="CS Vault audio system")
    sub = ap.add_subparsers(dest="cmd", required=True)

    h = sub.add_parser("hardware", help="report CPU/RAM/GPU/install restrictions")
    h.add_argument("--bench", action="store_true", help="also time Kokoro on this machine")
    h.add_argument("--json", help="write the report to this JSON file")

    s = sub.add_parser("setup", help="download the Kokoro model + voices (one time)")
    s.add_argument("--voices", nargs="*", default=["am_michael", "am_fenrir"])

    sub.add_parser("setup-indic", help="download the Kannada / Indic voice model (one time, ~4.6 GB)")
    sub.add_parser("engines", help="list TTS engines and their cost")
    sub.add_parser("voices", help="list voice profiles and available Kokoro voices")

    vs = sub.add_parser("voice-set", help="create/update a speaker's voice profile")
    vs.add_argument("speaker")
    vs.add_argument("--voice", required=True)
    vs.add_argument("--engine", default="kokoro")
    vs.add_argument("--speed", type=float, default=1.0)
    vs.add_argument("--volume-db", type=float, default=0.0)
    vs.add_argument("--notes", default="")

    v = sub.add_parser("validate", help="check a timeline file")
    v.add_argument("timeline")

    r = sub.add_parser("render-lines", help="render voice lines + per-scene voice stems")
    r.add_argument("timeline")
    r.add_argument("--scene", action="append", help="only these scenes (repeatable)")
    r.add_argument("--line", action="append", help="force re-render these line ids")
    r.add_argument("--engine", help="override every profile's engine (e.g. fake)")

    sy = sub.add_parser("say", help="render one sentence to a WAV")
    sy.add_argument("text")
    sy.add_argument("--voice", default="am_michael")
    sy.add_argument("--emotion", default="neutral")
    sy.add_argument("--speed", type=float, default=1.0)
    sy.add_argument("--out", default="say.wav")
    sy.add_argument("--engine", default="kokoro")

    a = ap.parse_args(argv)

    if a.cmd == "hardware":
        from src.audio.hardware import print_report, report
        rep = report(bench=a.bench)
        print_report(rep)
        if a.json:
            Path(a.json).write_text(json.dumps(rep, indent=2))
            print(f"saved → {a.json}")
        return 0

    if a.cmd == "setup":
        from src.audio.engines.kokoro import KokoroEngine
        eng = KokoroEngine()
        print(f"Downloading Kokoro ({eng.variant}) → {eng.dir}")
        eng.ensure_model()
        for vname in a.voices:
            eng.ensure_voice(vname)
            print(f"  voice {vname} ✓")
        print("Done. Everything now works offline.")
        return 0

    if a.cmd == "setup-indic":
        from src.audio.engines.indic_parler import IndicParlerEngine
        eng = IndicParlerEngine()
        print(f"Downloading Indic Parler-TTS (ONNX) → {eng.dir}")
        eng.ensure_model()
        ok, why = eng.available()
        print("Done. Kannada narration now works offline." if ok else f"Not ready: {why}")
        return 0 if ok else 1

    if a.cmd == "engines":
        from src.audio.engines import get_engine, list_engines
        for e in list_engines():
            ok, why = get_engine(e["name"]).available()
            print(f"{e['name']:<8} [{e['cost']}] {e['license']:<10} {'ready' if ok else 'NOT READY: ' + why}")
            print(f"         {e['description']}")
        return 0

    if a.cmd == "voices":
        from src.audio.engines.kokoro import VOICES
        from src.audio.voices import VoiceBook
        book = VoiceBook.load()
        print(f"Profiles ({book.path}):")
        for p in book.profiles.values():
            print(f"  {p.name:<12} {p.engine}:{p.voice:<12} speed={p.speed}  {p.notes}")
        print("\nKokoro voices: " + ", ".join(VOICES))
        return 0

    if a.cmd == "voice-set":
        from src.audio.voices import VoiceBook, VoiceProfile
        book = VoiceBook.load()
        book.set(VoiceProfile(a.speaker, engine=a.engine, voice=a.voice, speed=a.speed,
                              volume_db=a.volume_db, notes=a.notes))
        print(f"saved profile '{a.speaker}' → {a.engine}:{a.voice}")
        return 0

    if a.cmd == "validate":
        from src.audio.timeline import load_episode
        ep = load_episode(a.timeline)
        n = sum(len(s.lines) for s in ep.scenes)
        print(f"OK: episode '{ep.id}' — {len(ep.scenes)} scenes, {n} lines, "
              f"{sum(len(s.sfx) for s in ep.scenes)} sfx cues, "
              f"{sum(len(s.music) for s in ep.scenes)} music cues")
        return 0

    if a.cmd == "render-lines":
        from src.audio.lines import render_scene_voice
        from src.audio.timeline import load_episode
        ep = load_episode(a.timeline)
        scenes = [ep.scene(s) for s in a.scene] if a.scene else ep.scenes
        rc = 0
        for sc in scenes:
            print(f"Scene {sc.id}:")
            m = render_scene_voice(ep, sc, engine_override=a.engine, only_lines=set(a.line or []))
            st = m["stats"]
            print(f"  → {m['stem']}  ({m['length']}s; {st['rendered']} rendered, {st['cached']} cached, {st['seconds']}s)")
            for w in m["warnings"]:
                print(f"  ⚠ {w}")
        return rc

    if a.cmd == "say":
        from src.audio.engines import get_engine
        from src.audio.timeline import Emotion
        from src.audio.voices import EMOTIONS, styled_text
        from src.audio.wavio import write_wav
        emo = Emotion(a.emotion)
        eng = get_engine(a.engine)
        syn = eng.synthesize(styled_text(a.text, emo), a.voice, speed=a.speed * EMOTIONS[emo].speed)
        write_wav(a.out, syn.audio, syn.sample_rate)
        print(f"{a.out}  ({syn.duration:.2f}s)")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
