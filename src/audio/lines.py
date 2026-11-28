"""
Per-line voice rendering with a content-hash cache, plus a per-scene voice stem.

Regenerating ONE line or ONE scene never touches the others: each line's WAV is
cached under a key built from (engine, model version, voice, speed, language,
styled text). Change a line's text or emotion and only that line re-renders.

Output layout (per episode):
    generated/audio_episodes/<episode>/<scene>/lines/<line_id>.wav
    generated/audio_episodes/<episode>/<scene>/voice_stem.wav
    generated/audio_episodes/<episode>/<scene>/voice_manifest.json
"""

from __future__ import annotations

import hashlib
import json
import shutil
import time
from pathlib import Path

import numpy as np

from src.audio import settings
from src.audio.engines import get_engine
from src.audio.timeline import Episode, Line, Scene, check_scene, place_lines, scene_length
from src.audio.voices import EMOTIONS, VoiceBook, styled_text
from src.audio.wavio import db_to_gain, read_wav, write_wav


def line_key(line: Line, book: VoiceBook, engine_override: str | None = None) -> tuple[str, dict]:
    prof = book.get(line.speaker)
    style = EMOTIONS[line.emotion]
    engine = get_engine(engine_override or prof.engine)
    spec = {
        "engine": engine.name, "version": engine.version, "voice": prof.voice,
        "speed": round(prof.speed * style.speed * line.speed, 4), "lang": prof.lang,
        "text": styled_text(line.text, line.emotion),
    }
    key = hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:20]
    return key, spec


def render_line(line: Line, book: VoiceBook, *, engine_override: str | None = None,
                force: bool = False) -> tuple[Path, float, bool]:
    """Render (or reuse) one line. Returns (cached wav path, seconds, was_cached)."""
    key, spec = line_key(line, book, engine_override)
    path = settings.CACHE_DIR / "lines" / f"{key}.wav"
    if path.exists() and not force:
        a, sr = read_wav(path)
        return path, len(a) / sr, True
    engine = get_engine(spec["engine"])
    syn = engine.synthesize(spec["text"], spec["voice"], speed=spec["speed"], lang=spec["lang"])
    audio = _trim_silence(syn.audio, syn.sample_rate)
    write_wav(path, audio, syn.sample_rate)
    qa = getattr(engine, "last_info", None) or {}        # e.g. retries / issues from a sampled engine
    path.with_suffix(".json").write_text(json.dumps({**spec, "created": time.time(), "qa": qa}, indent=2,
                                                    ensure_ascii=False))
    return path, len(audio) / syn.sample_rate, False


LINE_LEVEL_DB = -24.0


def _level_gain(a: np.ndarray, sr: int, target_db: float = LINE_LEVEL_DB) -> float:
    """Gain that brings a sentence's SPEECH (not its pauses) to the common narration level."""
    hop = max(1, int(0.02 * sr))
    n = len(a) // hop
    if n < 3:
        return 1.0
    rms = np.sqrt((a[: n * hop].reshape(n, hop).astype(np.float64) ** 2).mean(1))
    speech = rms[rms > max(1e-4, np.percentile(rms, 90) * 0.25)]
    if not speech.size:
        return 1.0
    lvl = 20 * np.log10(np.sqrt(np.mean(speech ** 2)) + 1e-9)
    return float(np.clip(10 ** ((target_db - lvl) / 20), 0.25, 4.0))


def _trim_silence(a: np.ndarray, sr: int, thresh: float = 0.01, pad: float = 0.05) -> np.ndarray:
    idx = np.where(np.abs(a) > thresh)[0]
    if idx.size == 0:
        return a
    p = int(pad * sr)
    return a[max(0, idx[0] - p): min(len(a), idx[-1] + p)]


def render_scene_voice(episode: Episode, scene: Scene, *, book: VoiceBook | None = None,
                       out_root: Path | None = None, engine_override: str | None = None,
                       only_lines: set[str] | None = None, progress=print) -> dict:
    """Render all lines of one scene (cached), place them on the scene timeline,
    write the voice stem + manifest, and return the manifest."""
    book = book or VoiceBook.load()
    out = (out_root or settings.OUTPUT_DIR) / episode.id / scene.id
    (out / "lines").mkdir(parents=True, exist_ok=True)

    durations, files, stats = {}, {}, {"rendered": 0, "cached": 0, "seconds": 0.0}
    t0 = time.time()
    for ln in scene.lines:
        force = bool(only_lines and ln.id in only_lines)
        path, dur, cached = render_line(ln, book, engine_override=engine_override, force=force)
        durations[ln.id], files[ln.id] = dur, path
        stats["cached" if cached else "rendered"] += 1
        shutil.copyfile(path, out / "lines" / f"{ln.id}.wav")
        progress(f"  {'·' if cached else '✓'} {ln.id:<10} {ln.speaker:<10} {dur:5.2f}s  {ln.text[:60]}")

    # emotions may add a trailing pause to auto-placed lines
    extra = {ln.id: EMOTIONS[ln.emotion].pause_after for ln in scene.lines}
    spans = place_lines(scene, durations, extra)
    length = scene_length(scene, spans)

    sr = 24000
    stem = np.zeros(int(length * sr) + 1, dtype=np.float32)
    for ln, span in zip(scene.lines, spans):
        a, lsr = read_wav(files[ln.id])
        if lsr != sr:  # engines in one scene normally share a rate; resample if not
            a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * sr / lsr)), np.arange(len(a)), a)
        prof = book.get(ln.speaker)
        gain = db_to_gain(ln.volume_db + prof.volume_db + EMOTIONS[ln.emotion].volume_db)
        i0 = int(span["start"] * sr)
        a = a.astype(np.float32).copy()
        if getattr(book.get(ln.speaker), "fx", None):          # character processing (ORCA, transmissions)
            from src.audio.voicefx import apply as voice_fx
            a = voice_fx(a, sr, book.get(ln.speaker).fx, seed=abs(hash(ln.id)) % 10000)
        a *= _level_gain(a, sr)                          # same speech loudness for every sentence
        fi, fo = min(len(a) // 4, int(0.012 * sr)), min(len(a) // 4, int(0.045 * sr))
        if fi:
            a[:fi] *= np.linspace(0, 1, fi)              # no clicks or hard starts between sentences
        if fo:
            a[-fo:] *= np.linspace(1, 0, fo) ** 2
        seg = a[: max(0, len(stem) - i0)] * gain
        stem[i0: i0 + len(seg)] += seg
    peak = float(np.max(np.abs(stem))) if stem.size else 0.0
    if peak > 0.98:
        stem *= 0.98 / peak
    write_wav(out / "voice_stem.wav", stem, sr)

    warnings = check_scene(scene, spans)
    stats["seconds"] = round(time.time() - t0, 2)
    manifest = {"episode": episode.id, "scene": scene.id, "length": length, "sample_rate": sr,
                "lines": spans, "warnings": warnings, "stats": stats,
                "stem": str(out / "voice_stem.wav")}
    (out / "voice_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return manifest
