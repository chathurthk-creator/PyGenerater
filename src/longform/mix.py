"""Audio mix: narration + crossfaded section score + SFX, ducked, loudness-normalised.

Targets: -14 LUFS integrated, -1 dBTP true peak (ffmpeg loudnorm, two-pass).
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.io import wavfile

from src.longform import score
from src.longform.timeline import INTRO_S, Timeline
from src.longform.tts import SR

XFADE = 3.0            # seconds of overlap between section cues
MUSIC_LEVEL = 0.32     # music bus level before ducking (relative to narration peak ~0.9)
DUCK_DEPTH = 0.62      # music reduced by this fraction under narration (~-8.4 dB)
SFX_LEVEL = 0.55


def _smooth_env(x: np.ndarray, attack=0.04, release=0.45) -> np.ndarray:
    """Peak follower with separate attack/release, computed at 1 kHz then upsampled."""
    hop = SR // 1000
    n = len(x) // hop + 1
    pk = np.zeros(n)
    ax = np.abs(x)
    for i in range(n):
        seg = ax[i * hop:(i + 1) * hop]
        pk[i] = seg.max() if len(seg) else 0.0
    a_c, r_c = np.exp(-1 / (attack * 1000)), np.exp(-1 / (release * 1000))
    env = np.zeros(n)
    v = 0.0
    for i in range(n):
        c = a_c if pk[i] > v else r_c
        v = c * v + (1 - c) * pk[i]
        env[i] = v
    env = env / (env.max() + 1e-9)
    env = np.clip(env * 3.0, 0, 1)  # anything clearly speech → full duck
    return np.interp(np.arange(len(x)) / hop, np.arange(n), env)


def _gate_curve(n: int, gates: list, floor=0.04, ramp=0.18) -> np.ndarray:
    g = np.ones(n)
    for t0, t1 in gates:
        a, b = int(t0 * SR), int(t1 * SR)
        r = int(ramp * SR)
        a, b = max(a, 0), min(b, n)
        if b <= a:
            continue
        g[a:b] = np.minimum(g[a:b], floor)
        if a - r > 0:
            g[a - r:a] = np.minimum(g[a - r:a], np.linspace(1, floor, r))
        if b + r < n:
            g[b:b + r] = np.minimum(g[b:b + r], np.linspace(floor, 1, r))
    return g


def build_mix(tl: Timeline, out_wav: Path, log=print) -> Path:
    n = int(tl.duration * SR) + SR
    narr = np.zeros(n)
    for ln in tl.lines:
        score.place(narr, ln.audio.astype(np.float64), ln.start)
    narr *= 0.9 / (np.max(np.abs(narr)) + 1e-9)

    # music bus
    log("  scoring sections…")
    music = np.zeros((n, 2))
    segs = [("intro", 0.0, INTRO_S + 1.5)]
    segs += [(s.cue, s.start, s.end) for s in tl.sections]
    segs += [("outro", tl.story_end - 1.0, tl.duration)]
    for k, (cue, a, b) in enumerate(segs):
        a0 = max(a - XFADE / 2, 0) if k else 0.0
        b0 = min(b + XFADE / 2, tl.duration)
        y = score.render_cue(cue, b0 - a0)
        fi = XFADE if k else 0.05
        fo = XFADE if k < len(segs) - 1 else 4.0
        if cue == "intro":
            fo = 2.5
        ni, no = int(fi * SR), int(fo * SR)
        w = np.ones(len(y))
        w[:ni] = np.sin(np.linspace(0, np.pi / 2, ni)) ** 2
        w[-no:] = np.cos(np.linspace(0, np.pi / 2, no)) ** 2
        level = {"reveal": 0.75, "final": 1.15, "ending": 1.05, "intro": 2.0, "outro": 1.8}.get(cue, 1.0)
        i = int(a0 * SR)
        j = min(i + len(y), n)
        music[i:j] += (y * w[:, None])[: j - i] * level

    gate = _gate_curve(n, tl.gates)
    duck = 1 - DUCK_DEPTH * _smooth_env(narr)
    music *= (MUSIC_LEVEL * gate * duck)[:, None]

    # sfx bus
    fx = np.zeros(n)
    cache = {}
    for at, name in tl.sfx:
        if name not in score.SFX:
            continue
        if name not in cache:
            cache[name] = score.SFX[name]()
        score.place(fx, cache[name], at)
    fx *= SFX_LEVEL

    mix = music + (narr + fx)[:, None]
    # gentle bus limiter safety before loudnorm
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    mix = mix[: int(tl.duration * SR)]
    raw = out_wav.with_suffix(".raw.wav")
    wavfile.write(raw, SR, mix.astype(np.float32))
    log("  loudness normalising (-14 LUFS / -1 dBTP)…")
    _loudnorm(raw, out_wav)
    raw.unlink(missing_ok=True)
    return out_wav


def _loudnorm(src: Path, dst: Path, I=-14.0, TP=-1.0, LRA=11.0) -> None:
    first = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(src), "-af",
         f"loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    m = json.loads(re.findall(r"\{[^{}]+\}", first)[-1])
    af = (f"loudnorm=I={I}:TP={TP}:LRA={LRA}:measured_I={m['input_i']}:measured_TP={m['input_tp']}"
          f":measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}"
          f":offset={m['target_offset']}:linear=true:print_format=summary")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-v", "error", "-i", str(src), "-af", af,
                    "-ar", str(SR), "-c:a", "pcm_s16le", str(dst)], check=True)


def measure(path: Path) -> dict:
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af",
                          "loudnorm=print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = json.loads(re.findall(r"\{[^{}]+\}", err)[-1])
    return {"integrated_lufs": float(m["input_i"]), "true_peak_dbtp": float(m["input_tp"]),
            "lra": float(m["input_lra"])}
