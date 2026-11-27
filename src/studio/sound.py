"""
Soundtrack for a project: narration + music + ambience + sound effects,
mixed with ducking and normalised to -14 LUFS.

Music comes from the licensed library by mood (assets/audio/library.json);
when no track fits, a generative pad from synth.py is used (and reported, so
you know to add a real track). SFX/ambience: library first, synth fallback.
"""

from __future__ import annotations

import json

import numpy as np

from src.audio import synth
from src.audio.library import Library, decode
from src.audio.mixer import SR, Clip, Mix, normalize, upsample_2x, write_stereo
from src.audio.wavio import read_wav
from src.studio.project import Project
from src.studio.timeline import segments, total_length

MIN_MUSIC_SEGMENT = 25.0      # seconds — avoid changing music every scene
XFADE = 3.0


def _voice_stem(p: Project, sid: str) -> np.ndarray:
    a, sr = read_wav(p.dir / "audio" / "voice" / sid / "voice_stem.wav")
    if sr == 24000:
        a = upsample_2x(a)
    elif sr != SR:
        a = np.interp(np.linspace(0, len(a) - 1, int(len(a) * SR / sr)), np.arange(len(a)), a).astype(np.float32)
    return np.stack([a, a], 1)


def music_segments(p: Project) -> list[dict]:
    """Group consecutive scenes by mood, merging short runs into the previous one."""
    segs = {s.id: s for s in segments(p)}
    runs: list[dict] = []
    for sc in p.scenes:
        seg = segs[sc.id]
        if runs and runs[-1]["mood"] == sc.mood:
            runs[-1]["end"] = seg.end
        else:
            runs.append({"mood": sc.mood, "start": seg.start, "end": seg.end})
    merged: list[dict] = []
    for r in runs:
        if merged and (r["end"] - r["start"] < MIN_MUSIC_SEGMENT):
            merged[-1]["end"] = r["end"]
        else:
            merged.append(r)
    if len(merged) > 1 and merged[0]["end"] - merged[0]["start"] < MIN_MUSIC_SEGMENT:
        merged[1]["start"] = merged[0]["start"]
        merged.pop(0)
    return merged


def _fit(a: np.ndarray, dur: float) -> np.ndarray:
    n = int(dur * SR)
    if len(a) >= n:
        return a[:n]
    reps = int(np.ceil(n / max(1, len(a))))
    return np.concatenate([a] * reps)[:n]


def _sfx_audio(lib: Library, tag: str, seed: int):
    e = lib.pick("sfx", tag, seed)
    if e:
        return decode(e.path), e
    return synth.sfx(tag, seed), None


def build_soundtrack(p: Project, log=print) -> dict:
    lib = Library.load()
    length = total_length(p)
    mix = Mix(length=length + 0.5)
    segs = {s.id: s for s in segments(p)}
    credits, synth_used, missing = [], [], []

    # narration (+ voiced intro / ending message)
    for sc in p.scenes:
        mix.add("voice", Clip(_voice_stem(p, sc.id), segs[sc.id].start, label=sc.id))
    for kind in ("intro", "outro"):
        if kind in segs and (p.dir / "audio" / "voice" / kind / "voice_stem.wav").exists():
            mix.add("voice", Clip(_voice_stem(p, kind), segs[kind].start, label=kind))

    # intro: the logo lands with a riser → impact at LOGO_HIT, then a warm bed under the welcome
    LOGO_HIT = 1.6
    if "intro" in segs:
        I = segs["intro"].length
        mix.add("sfx", Clip(synth.riser(seed=1, dur=LOGO_HIT), 0.0, -9, fade_in=0.2))
        mix.add("sfx", Clip(synth.impact(seed=2), LOGO_HIT, -6))
        mix.add("ambience", Clip(synth.ambience("space_hum", I + 1.0), 0.0, -20, 0.5, 1.5))
        e = lib.pick("music", "intro") or lib.pick("music", "adventure")
        if e:
            bed, gain = _fit(decode(e.path), I + 1.5), -17.0
            credits.append(e.credit)
        else:
            bed, gain = synth.music_pad("adventure", I + 1.5, seed=7), -22.0
            synth_used.append("music:intro")
        mix.add("music", Clip(bed, LOGO_HIT * 0.5, gain, fade_in=1.5, fade_out=3.0, label="music:intro"))
    if "outro" in segs:                  # "To be continued" lands on a low impact
        mix.add("sfx", Clip(synth.impact(seed=9), segs["outro"].start + 0.4, -7))

    # music
    msegs = music_segments(p)
    if "outro" in segs:
        msegs[-1]["end"] = segs["outro"].end
    for k, m in enumerate(msegs):
        start = max(0.0, m["start"] - (XFADE / 2 if k else 0))
        end = min(length, m["end"] + (XFADE / 2 if k < len(msegs) - 1 else 0))
        e = lib.pick("music", m["mood"], k)
        if e:
            audio, gain = _fit(decode(e.path), end - start), -16.0
            credits.append(e.credit)
        else:
            audio, gain = synth.music_pad(m["mood"], end - start, seed=k), -21.0
            synth_used.append(f"music:{m['mood']}")
        mix.add("music", Clip(audio, start, gain, fade_in=XFADE if k else 2.5,
                              fade_out=XFADE if k < len(msegs) - 1 else 4.0, label=f"music:{m['mood']}"))

    # ambience: merge contiguous scenes with the same tag
    runs: list[list] = []
    for sc in p.scenes:
        if not sc.ambience:
            continue
        seg = segs[sc.id]
        if runs and runs[-1][0] == sc.ambience and abs(runs[-1][2] - seg.start) < 0.01:
            runs[-1][2] = seg.end
        else:
            runs.append([sc.ambience, seg.start, seg.end])
    for tag, a, b in runs:
        e = lib.pick("sfx", tag)
        if e:
            audio = _fit(decode(e.path), b - a)
            credits.append(e.credit)
        else:
            audio = synth.ambience(tag, b - a)
            if audio is None:
                missing.append(f"ambience:{tag}")
                continue
            synth_used.append(f"ambience:{tag}")
        mix.add("ambience", Clip(audio, a, -24.0, 1.5, 1.5, label=f"amb:{tag}"))

    # sound effects + transition whooshes
    for i, sc in enumerate(p.scenes):
        seg = segs[sc.id]
        for j, fx in enumerate(sc.sfx):
            audio, e = _sfx_audio(lib, fx.tag, seed=i * 10 + j)
            if audio is None:
                missing.append(f"sfx:{fx.tag}")
                continue
            dur = len(audio) / SR
            if fx.when == "middle":
                at = seg.start + seg.length / 2 - min(dur, 1.0) / 2
            elif fx.when == "end":
                at = seg.end - dur if fx.tag in ("riser",) else seg.end - min(dur, 1.2)
            elif fx.when == "start":
                at = seg.start + (0.25 if i == 0 else p.render.transition * 0.5)
            else:
                at = seg.start + fx.at
            fx.at = round(max(seg.start, at) - seg.start, 3)
            mix.add("sfx", Clip(audio, seg.start + fx.at, fx.volume_db, label=fx.tag))
            (credits if e else synth_used).append(e.credit if e else f"sfx:{fx.tag}")
        if sc.transition == "whip" and i > 0:
            mix.add("sfx", Clip(synth.whoosh(seed=i), seg.start - 0.35, -10, label="whip"))

    master, stems = mix.render()
    adir = p.dir / "audio"
    for name, st in stems.items():
        write_stereo(adir / "stems" / f"{name}.wav", st)
    write_stereo(adir / "mix_raw.wav", master)
    loud = normalize(adir / "mix_raw.wav", adir / "mix.wav")
    info = {"length": round(length, 2), "music_segments": len(msegs), "credits": sorted(set(credits)),
            "synthesized": sorted(set(synth_used)), "missing": sorted(set(missing)),
            "library_rejected": lib.rejected, **loud}
    (adir / "mix.json").write_text(json.dumps(info, indent=2), encoding="utf-8")
    if missing:
        log(f"  ⚠ no sound for: {', '.join(sorted(set(missing)))}")
    if any(s.startswith("music:") for s in synth_used):
        log("  ⚠ using built-in generative music — add licensed tracks to assets/audio/library.json for best results")
    return info
