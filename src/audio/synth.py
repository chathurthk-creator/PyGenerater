"""
Built-in sound design, synthesised with numpy (no samples, no licences needed).

These are the always-available fallbacks: sound effects, ambience beds and a
generative music pad per mood. Real library files (CC0 / YouTube Audio Library)
always win when present — see library.py. Everything is 48 kHz stereo float32.

All filtering is done in the frequency domain (vectorised), so even a
10-minute ambience bed renders in well under a second on a laptop CPU.
"""

from __future__ import annotations

import numpy as np

SR = 48000


def _rng(seed: int | str = 0) -> np.random.Generator:
    if isinstance(seed, str):
        seed = sum(ord(c) * (i + 1) for i, c in enumerate(seed))
    return np.random.default_rng(seed)


def _t(dur: float) -> np.ndarray:
    return np.arange(int(dur * SR), dtype=np.float32) / SR


def _env(n: int, a: float, r: float, curve: float = 2.0) -> np.ndarray:
    """Attack/release envelope (seconds)."""
    e = np.ones(n, np.float32)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na:
        e[:na] = np.linspace(0, 1, na) ** curve
    if nr:
        e[n - nr:] *= np.linspace(1, 0, nr) ** curve
    return e


def shaped_noise(dur: float, lo: float, hi: float, seed=0, tilt: float = 0.0) -> np.ndarray:
    """Band-limited noise (lo..hi Hz) with an optional spectral tilt (dB/octave)."""
    n = max(2, int(dur * SR))
    spec = np.fft.rfft(_rng(seed).standard_normal(n))
    f = np.fft.rfftfreq(n, 1 / SR)
    mask = ((f >= lo) & (f <= hi)).astype(np.float64)
    edge = 0.15  # soft band edges
    mask = np.where(f < lo, np.exp(-((lo - f) / (lo * edge + 1)) ** 2), mask)
    mask = np.where(f > hi, np.exp(-((f - hi) / (hi * edge + 1)) ** 2), mask)
    if tilt:
        mask *= np.power(np.maximum(f, 20) / 1000.0, tilt / 6.02)
    x = np.fft.irfft(spec * mask, n).astype(np.float32)
    return x / (np.max(np.abs(x)) + 1e-9)


def stereo(x: np.ndarray, width: float = 0.0, seed=0) -> np.ndarray:
    if width <= 0:
        return np.stack([x, x], 1)
    d = int(0.012 * SR * width)
    y = np.concatenate([np.zeros(d, np.float32), x[:-d] if d else x])
    return np.stack([x, (1 - width * 0.5) * x + width * 0.5 * y], 1)


def _sweep(dur: float, f0: float, f1: float) -> np.ndarray:
    t = _t(dur)
    f = f0 * (f1 / f0) ** (t / dur)
    return np.sin(2 * np.pi * np.cumsum(f) / SR).astype(np.float32)


# ── sound effects ────────────────────────────────────────────────────────────
def whoosh(seed=0, dur=0.9):
    n = int(dur * SR)
    x = shaped_noise(dur, 300, 6000, seed, tilt=-3)
    t = np.linspace(0, 1, n)
    swell = np.sin(np.pi * t) ** 2.2
    return stereo(x * swell * 0.8, 0.6)


def riser(seed=0, dur=2.5):
    x = 0.5 * shaped_noise(dur, 800, 9000, seed) + 0.35 * _sweep(dur, 120, 900)
    return stereo(x * _env(len(x), dur * 0.95, 0.05, 2.5), 0.4)


def impact(seed=0, dur=1.8):
    t = _t(dur)
    body = np.sin(2 * np.pi * (48 + 30 * np.exp(-t * 18)) * t) * np.exp(-t * 3.2)
    crack = shaped_noise(dur, 1500, 9000, seed) * np.exp(-t * 28)
    return stereo((0.9 * body + 0.35 * crack).astype(np.float32), 0.3)


def heartbeat(seed=0, dur=1.6, bpm=70):
    t = _t(dur)
    x = np.zeros_like(t)
    beat = 60 / bpm
    for start in np.arange(0, dur, beat):
        for off, amp in ((0, 1.0), (0.22, 0.7)):
            tt = t - start - off
            m = tt >= 0
            x[m] += amp * np.sin(2 * np.pi * 52 * tt[m]) * np.exp(-tt[m] * 22)
    return stereo(x * 0.9)


def digital_beep(seed=0, dur=0.35):
    t = _t(dur)
    f = 1320 if _rng(seed).random() > 0.5 else 990
    x = np.sin(2 * np.pi * f * t) * _env(len(t), 0.005, 0.12)
    return stereo(x * 0.45)


def glitch(seed=0, dur=0.6):
    r = _rng(seed)
    x = shaped_noise(dur, 200, 12000, seed)
    gate = np.repeat((r.random(int(dur * 60)) > 0.45).astype(np.float32), int(SR / 60) + 1)[: len(x)]
    bit = np.round(x * 6) / 6
    return stereo((bit * gate * 0.6).astype(np.float32), 0.8)


def static(seed=0, dur=1.5):
    x = shaped_noise(dur, 1000, 10000, seed) * 0.4
    return stereo(x * _env(len(x), 0.05, 0.3), 0.5)


def clock_tick(seed=0, dur=2.0):
    t = _t(dur)
    x = np.zeros_like(t)
    for k, start in enumerate(np.arange(0, dur, 0.5)):
        tt = t - start
        m = tt >= 0
        x[m] += np.sin(2 * np.pi * (3200 if k % 2 else 2600) * tt[m]) * np.exp(-tt[m] * 160)
    return stereo(x * 0.5)


def footsteps(seed=0, dur=2.2, rate=1.9):
    r = _rng(seed)
    t = _t(dur)
    x = np.zeros_like(t)
    for start in np.arange(0.05, dur - 0.1, 1 / rate):
        tt = t - start - r.uniform(-0.03, 0.03)
        m = (tt >= 0) & (tt < 0.25)
        x[m] += np.sin(2 * np.pi * 90 * tt[m]) * np.exp(-tt[m] * 35)
    crunch = shaped_noise(dur, 400, 4000, seed) * 0.25
    env = np.convolve(np.abs(x), np.ones(400) / 400, "same")
    return stereo(0.8 * x + crunch * env * 3, 0.3)


def door_creak(seed=0, dur=1.6):
    t = _t(dur)
    f = 260 + 120 * np.sin(2 * np.pi * 0.9 * t) + 40 * _rng(seed).standard_normal(len(t)).cumsum() / SR
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25
    x = x * shaped_noise(dur, 100, 3000, seed) ** 2
    return stereo(x * _env(len(t), 0.1, 0.3) * 1.8, 0.2)


def thunder(seed=0, dur=4.0):
    x = shaped_noise(dur, 25, 900, seed, tilt=-6)
    t = _t(dur)
    return stereo(x * (np.exp(-t * 0.9) * (1 - np.exp(-t * 30))), 0.9)


def signal_pulses(seed=0, dur=4.2):
    """The story's countdown: three pulses, pause, two, pause, one — radio-like."""
    t = _t(dur)
    x = np.zeros_like(t)
    starts, at = [], 0.15
    for group in (3, 2, 1):
        for _ in range(group):
            starts.append(at)
            at += 0.32
        at += 0.55
    for st in starts:
        tt = t - st
        m = (tt >= 0) & (tt < 0.22)
        x[m] += np.sin(2 * np.pi * 880 * tt[m]) * np.sin(np.pi * tt[m] / 0.22)
    hiss = shaped_noise(dur, 1500, 7000, seed) * 0.12
    return stereo((x * 0.5 + hiss * (0.5 + 0.5 * (x != 0))).astype(np.float32), 0.3)


def interference(seed=0, dur=2.0):
    t = _t(dur)
    wob = np.sin(2 * np.pi * (600 + 500 * np.sin(2 * np.pi * 3.1 * t)) * t) * 0.25
    x = 0.6 * shaped_noise(dur, 800, 9000, seed) * (0.4 + 0.6 * (np.sin(2 * np.pi * 7 * t) > 0)) + wob
    return stereo(x * _env(len(t), 0.05, 0.4), 0.6)


def motor_groan(seed=0, dur=3.0):
    t = _t(dur)
    f = 38 + 6 * np.sin(2 * np.pi * 0.4 * t)
    x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.3 + shaped_noise(dur, 40, 400, seed) * 0.5
    lo = np.fft.irfft(np.fft.rfft(x) * (np.fft.rfftfreq(len(x), 1 / SR) < 300), len(x)).astype(np.float32)
    return stereo(lo / (np.max(np.abs(lo)) + 1e-9) * 0.8 * _env(len(t), 0.6, 0.8), 0.5)


SFX = {"signal_pulses": signal_pulses, "signal": signal_pulses, "interference": interference,
       "motor_groan": motor_groan, "whoosh": whoosh, "riser": riser, "impact": impact, "boom": impact, "hit": impact,
       "heartbeat": heartbeat, "digital_beep": digital_beep, "beep": digital_beep,
       "glitch": glitch, "static": static, "clock_tick": clock_tick, "footsteps": footsteps,
       "door_creak": door_creak, "thunder": thunder, "transition": whoosh}


def sfx(tag: str, seed=0) -> np.ndarray | None:
    fn = SFX.get(tag)
    return fn(seed=seed) if fn else None


# ── ambience beds ────────────────────────────────────────────────────────────
AMBIENCE = {
    "room_tone": (40, 700, -6), "server_room": (60, 3000, -3), "wind": (80, 1200, -4),
    "rain": (800, 9000, -1), "city_night": (60, 1500, -5), "space_hum": (30, 300, -6),
    "forest_night": (300, 5000, -3), "ocean": (60, 2000, -5), "suspense_drone": (25, 160, -6),
}


def ambience(tag: str, dur: float, seed=0) -> np.ndarray | None:
    if tag not in AMBIENCE:
        return None
    lo, hi, tilt = AMBIENCE[tag]
    x = shaped_noise(dur, lo, hi, seed or tag, tilt)
    t = _t(dur)
    if tag in ("wind", "ocean"):         # slow gusts / swells
        x *= 0.55 + 0.45 * np.sin(2 * np.pi * (0.07 if tag == "wind" else 0.11) * t + 1.3) ** 2
    if tag == "server_room":
        x = 0.7 * x + 0.3 * np.sin(2 * np.pi * 120 * t)
    if tag == "suspense_drone":    # low beating fifths that slowly breathe
        x = (0.5 * x + 0.35 * np.sin(2 * np.pi * 41.2 * t) + 0.25 * np.sin(2 * np.pi * 61.7 * t + 1)
             + 0.15 * np.sin(2 * np.pi * 82.0 * t)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.05 * t))
    return stereo(x.astype(np.float32) * 0.6, 0.9)


# ── generative music pad (fallback when no library track fits) ───────────────
_CHORDS = {   # semitone offsets from A2 per chord
    "mysterious": [[0, 3, 7, 10], [-4, 0, 3, 7], [-2, 2, 5, 9], [-7, -3, 0, 5]],
    "tense":      [[0, 3, 6, 10], [1, 4, 8], [0, 3, 6], [-1, 3, 6]],
    "dark":       [[0, 3, 7], [-4, 0, 3], [1, 5, 8], [0, 3, 7]],
    "calm":       [[0, 4, 7, 11], [5, 9, 12, 16], [-3, 0, 4, 7], [2, 5, 9, 12]],
    "emotional":  [[0, 3, 7], [-4, 0, 3, 7], [-9, -5, -2, 3], [-2, 2, 5, 10]],
    "hopeful":    [[0, 4, 7, 11], [7, 11, 14], [9, 12, 16], [5, 9, 12, 16]],
    "adventure":  [[0, 4, 7], [-2, 2, 5], [5, 9, 12], [7, 11, 14]],
}


def music_pad(mood: str, dur: float, seed=0, chord_sec: float = 6.0) -> np.ndarray:
    chords = _CHORDS.get(mood, _CHORDS["mysterious"])
    n = int(dur * SR)
    out = np.zeros(n, np.float32)
    t_all = np.arange(n, dtype=np.float32) / SR
    base = 110.0
    k = 0
    for start in np.arange(0, dur, chord_sec):
        a, b = int(start * SR), min(n, int((start + chord_sec + 2.0) * SR))   # 2s overlap
        t = t_all[a:b] - start
        seg = np.zeros(b - a, np.float32)
        for semi in chords[k % len(chords)]:
            f = base * 2 ** (semi / 12)
            for h, amp in ((1, 1.0), (2, 0.35), (3, 0.12)):
                det = 1 + 0.0025 * np.sin(2 * np.pi * 0.13 * h * t + semi)
                seg += amp * np.sin(2 * np.pi * f * h * det * t + semi * 0.7)
        seg *= _env(len(seg), 2.2, 2.4, 1.5) / 4
        out[a:b] += seg
        k += 1
    if mood in ("tense", "adventure"):        # soft pulse
        out *= 0.8 + 0.2 * (np.sin(2 * np.pi * (1.6 if mood == "tense" else 2.0) * t_all) > 0)
    air = shaped_noise(dur, 2000, 8000, seed or mood) * 0.03
    x = out / (np.max(np.abs(out)) + 1e-9) * 0.7 + air
    if mood in ("mysterious", "tense", "dark", "emotional"):   # cinematic sub-bass bed
        x = x + 0.32 * np.sin(2 * np.pi * 55 * t_all) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.04 * t_all))
    return stereo(x.astype(np.float32), 0.7)
