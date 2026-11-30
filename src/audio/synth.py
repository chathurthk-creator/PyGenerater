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
    gate = np.repeat((r.random(int(np.ceil(dur * 60)) + 1) > 0.45).astype(np.float32), int(SR / 60) + 1)[: len(x)]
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


# ══════════════════════════════════════════════════════════════════════════════
#  Part 2 additions: countdown motif, transition sounds, story SFX, adaptive score
# ══════════════════════════════════════════════════════════════════════════════
def _tail(x: np.ndarray, decay: float = 1.2, mix: float = 0.35) -> np.ndarray:
    """Cheap reverb-like tail: a few decaying, slightly detuned echoes."""
    out = x.copy()
    for k, (d, g) in enumerate(((0.043, 0.5), (0.071, 0.4), (0.113, 0.3), (0.167, 0.22), (0.241, 0.15))):
        n = int(d * SR * decay)
        if n < len(x):
            out[n:] += x[:-n] * g * mix * 2
    return out


def count_tone(n: int, seed=0) -> np.ndarray:
    """Countdown motif: n = 10 … 1. Lower numbers = higher pitch, more layers, more weight."""
    k = max(0, min(9, 10 - int(n)))            # 0 (ten) … 9 (one)
    dur = 1.6 + 0.12 * k
    t = _t(dur)
    f = 440 * 2 ** (k / 12)                     # rises a semitone per count
    env = np.exp(-t * (5.5 - 0.3 * k))
    tone = np.sin(2 * np.pi * f * t) * env + 0.35 * np.sin(2 * np.pi * f * 2.01 * t) * env * (k / 9)
    sub = np.sin(2 * np.pi * 55 * t) * np.exp(-t * 3.0) * (0.3 + 0.07 * k)
    click = shaped_noise(dur, 2000, 9000, seed + n) * np.exp(-t * 60) * 0.4
    x = _tail(tone * 0.55 + sub + click, mix=0.4)
    return stereo((x / (np.max(np.abs(x)) + 1e-9) * (0.55 + 0.04 * k)).astype(np.float32), 0.4)


def sub_drop(seed=0, dur=2.2):
    t = _t(dur)
    x = np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 1.6) + 28) / SR) * np.exp(-t * 1.4)
    return stereo((x * 0.9).astype(np.float32))


def thump(seed=0, dur=0.8):
    t = _t(dur)
    x = np.sin(2 * np.pi * (60 + 40 * np.exp(-t * 30)) * t) * np.exp(-t * 7) + shaped_noise(dur, 80, 600, seed) * np.exp(-t * 20) * 0.3
    return stereo((x * 0.8).astype(np.float32))


def swell(seed=0, dur=1.6):
    """Reverse-cymbal-like swell that ends on the cut."""
    x = shaped_noise(dur, 1500, 11000, seed) * np.linspace(0, 1, int(dur * SR)) ** 3
    return stereo((x * 0.6).astype(np.float32), 0.7)


def soft_whoosh(seed=0, dur=1.2):
    return whoosh(seed, dur) * 0.6


def breaker_clunk(seed=0, dur=1.2):
    t = _t(dur)
    x = (np.sin(2 * np.pi * 95 * t) * np.exp(-t * 18) + shaped_noise(dur, 300, 5000, seed) * np.exp(-t * 35) * 0.8)
    return stereo(_tail(x, mix=0.25).astype(np.float32) * 0.9, 0.3)


def sparks(seed=0, dur=1.4):
    r = _rng(seed)
    t = _t(dur)
    x = np.zeros_like(t)
    for st in r.uniform(0, dur * 0.7, 40):
        tt = t - st
        m = (tt >= 0) & (tt < 0.04)
        x[m] += r.uniform(0.3, 1) * np.sin(2 * np.pi * r.uniform(3000, 7000) * tt[m]) * np.exp(-tt[m] * 120)
    return stereo((x + shaped_noise(dur, 2000, 10000, seed) * np.exp(-t * 4) * 0.25).astype(np.float32) * 0.7, 0.8)


def power_down(seed=0, dur=2.5):
    t = _t(dur)
    f = 180 * np.exp(-t * 1.5) + 20
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.2) * 0.6
    return stereo((x + np.sin(2 * np.pi * np.cumsum(f * 3) / SR) * np.exp(-t * 2) * 0.2).astype(np.float32))


def phone_buzz(seed=0, dur=1.1):
    t = _t(dur)
    gate = ((t % 0.5) < 0.32).astype(np.float32)
    x = np.sign(np.sin(2 * np.pi * 160 * t)) * 0.25 * gate + np.sin(2 * np.pi * 880 * t) * 0.15 * (t < 0.25)
    return stereo((x * _env(len(t), 0.01, 0.1)).astype(np.float32))


def rumble(seed=0, dur=4.0):
    x = shaped_noise(dur, 20, 120, seed, -6)
    return stereo((x * np.sin(np.pi * np.linspace(0, 1, len(x))) ** 1.5 * 0.9).astype(np.float32), 0.5)


def heartbeat_fast(seed=0, dur=6.0):
    return heartbeat(seed, dur, bpm=110)


SFX.update({"count_" + str(i): (lambda seed=0, i=i: count_tone(i, seed)) for i in range(1, 11)})
SFX.update({"sub_drop": sub_drop, "thump": thump, "swell": swell, "soft_whoosh": soft_whoosh,
            "breaker_clunk": breaker_clunk, "sparks": sparks, "power_down": power_down,
            "phone_buzz": phone_buzz, "rumble": rumble, "heartbeat_fast": heartbeat_fast})


def adaptive_score(tension: np.ndarray, seed: int = 0) -> np.ndarray:
    """A generative suspense score whose layers follow `tension` (0..1 per sample at SR):
    drone (always) → minor harmony that brightens → pulsing bass that speeds up →
    ticking at high tension → low hits at the peak. Returns stereo float32."""
    n = len(tension)
    T = tension.astype(np.float32)
    t = np.arange(n, dtype=np.float32) / SR
    out = np.zeros(n, np.float32)
    # drone: low fifth + dark air
    out += (0.32 * np.sin(2 * np.pi * 55 * t) + 0.2 * np.sin(2 * np.pi * 82.41 * t + 1.1)) * (0.6 + 0.4 * T)
    out += shaped_noise(n / SR, 40, 300, seed + 1, -6)[:n] * 0.18
    # harmony: Am – F – Dm – E, 8 s per chord, brighter with tension
    chords = [[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 56, 59]]
    seg = int(8 * SR)
    for c0 in range(0, n, seg):
        a, b = c0, min(n, c0 + seg + int(2 * SR))
        tt = t[a:b] - t[a]
        env = _env(b - a, 2.0, 2.0, 1.4)
        notes = chords[(c0 // seg) % len(chords)]
        layer = np.zeros(b - a, np.float32)
        for m in notes:
            fq = 440 * 2 ** ((m - 69) / 12)
            for h, amp in ((1, 1.0), (2, 0.5), (3, 0.28), (4, 0.15)):
                layer += amp * np.sin(2 * np.pi * fq * h * tt * (1 + 0.002 * np.sin(2 * np.pi * 0.2 * tt + m))) \
                         * (1.0 if h == 1 else T[a:b] ** 0.8)
        out[a:b] += layer * env * (0.06 + 0.1 * T[a:b])
    # pulsing bass: bpm 64 → 132 with tension, phase-continuous
    bpm = 64 + 68 * T
    phase = np.cumsum(bpm / 60.0 / SR)
    beat = phase % 1.0
    pulse_env = np.exp(-beat * 9.0)
    pulse_gain = np.clip((T - 0.3) / 0.3, 0, 1)
    out += np.sin(2 * np.pi * 55 * t) * pulse_env * pulse_gain * 0.5
    # ticking (half-beats) at high tension
    half = (phase * 2) % 1.0
    tick_gain = np.clip((T - 0.55) / 0.25, 0, 1)
    out += np.sin(2 * np.pi * 2600 * t) * np.exp(-half * 140) * tick_gain * 0.12
    # low hits on every 4th beat near the peak
    bar = (phase / 4) % 1.0
    hit_gain = np.clip((T - 0.8) / 0.15, 0, 1)
    out += np.sin(2 * np.pi * (48 + 30 * np.exp(-bar * 40)) * t) * np.exp(-bar * 14) * hit_gain * 0.55
    # shimmer that rises with tension
    out += shaped_noise(n / SR, 4000, 10000, seed + 3)[:n] * 0.035 * T
    out /= (np.max(np.abs(out)) + 1e-9)
    return stereo(out * 0.8, 0.8)


# ══════════════════════════════════════════════════════════════════════════════
#  Psychological / sci-fi horror palette (unease over shocks)
# ══════════════════════════════════════════════════════════════════════════════
def _bell(dur=6.0, f0=110.0, seed=0, bowed=True) -> np.ndarray:
    """Inharmonic metallic tone (bowed metal / struck plate) with a long tail."""
    t = _t(dur)
    r = _rng(seed)
    out = np.zeros_like(t)
    for ratio, amp in ((1.0, 1.0), (2.76, 0.6), (5.4, 0.35), (8.93, 0.2), (13.34, 0.1)):
        fq = f0 * ratio * (1 + r.uniform(-0.004, 0.004))
        out += amp * np.sin(2 * np.pi * fq * t + r.uniform(0, 6.28)) * np.exp(-t * (0.5 + ratio * 0.12))
    env = (1 - np.exp(-t / 1.2)) if bowed else np.ones_like(t)
    return _tail(out * env, decay=2.5, mix=0.5)


def metal_swell(seed=0, dur=5.0) -> np.ndarray:
    x = _bell(dur, 98 * 2 ** (_rng(seed).integers(0, 5) / 12), seed)
    return stereo((x / (np.max(np.abs(x)) + 1e-9) * 0.5).astype(np.float32), 0.9)


def reverse_metal(seed=0, dur=2.2) -> np.ndarray:
    """A metallic tail played backwards — swells INTO the cut."""
    x = _bell(dur, 130.8, seed, bowed=False)[::-1].copy()
    x *= np.linspace(0, 1, len(x)) ** 1.5
    return stereo((x / (np.max(np.abs(x)) + 1e-9) * 0.55).astype(np.float32), 0.8)


def dark_thump(seed=0, dur=1.6) -> np.ndarray:
    t = _t(dur)
    x = np.sin(2 * np.pi * (34 + 30 * np.exp(-t * 25)) * t) * np.exp(-t * 3.5)
    tick = glitch(seed, 0.12)[:, 0]
    x[: len(tick)] += tick * 0.25
    return stereo((x * 0.9).astype(np.float32))


def deep_drop(seed=0, dur=3.5) -> np.ndarray:
    t = _t(dur)
    x = np.sin(2 * np.pi * np.cumsum(55 * np.exp(-t * 1.3) + 22) / SR) * np.exp(-t * 0.9)
    m = _bell(dur, 82.4, seed, bowed=False) * 0.12
    return stereo(((x + m[: len(x)]) * 0.85).astype(np.float32), 0.6)


def count_tone_dark(n: int, seed=0) -> np.ndarray:
    """Horror countdown: a low metallic strike + sub, echoing; heavier as it nears one."""
    k = max(0, min(9, 10 - int(n)))
    dur = 3.2 + 0.15 * k
    t = _t(dur)
    strike = _bell(dur, 110 * 2 ** (k / 12), seed + n, bowed=False)
    sub = np.sin(2 * np.pi * 41 * t) * np.exp(-t * 2.2) * (0.35 + 0.06 * k)
    beep = np.sin(2 * np.pi * 880 * 2 ** (k / 12) * t) * np.exp(-t * 14) * 0.25
    x = _tail(strike * 0.6 + sub + beep, decay=2.0, mix=0.45)
    return stereo((x / (np.max(np.abs(x)) + 1e-9) * (0.5 + 0.045 * k)).astype(np.float32), 0.6)


def horror_build(seed=0, dur=4.0) -> np.ndarray:
    """A dissonant cluster that slowly rises and thickens, ending abruptly (for the silence)."""
    t = _t(dur)
    u = t / dur
    out = np.zeros_like(t)
    for semi in (0, 1, 6, 11, 13):                       # minor seconds + tritone
        f = 110 * 2 ** (semi / 12) * (1 + 0.06 * u ** 2)
        out += np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * u)
    out += shaped_noise(dur, 300, 6000, seed) * u ** 2 * 1.5
    out *= u ** 1.8
    return stereo((out / (np.max(np.abs(out)) + 1e-9) * 0.7).astype(np.float32), 0.8)


SFX.update({"metal_swell": metal_swell, "reverse_metal": reverse_metal, "dark_thump": dark_thump,
            "deep_drop": deep_drop, "horror_build": horror_build})
SFX.update({"dark_count_" + str(i): (lambda seed=0, i=i: count_tone_dark(i, seed)) for i in range(1, 11)})


def horror_score(tension: np.ndarray, seed: int = 0) -> np.ndarray:
    """Psychological sci-fi horror bed driven by `tension` (0..1 per sample at SR).
    Always: dissonant sub drone + evolving noise textures. Rising with tension: metallic
    blooms, radio interference, a distant signal motif, a heartbeat, a dissonant cluster."""
    n = len(tension)
    T = tension.astype(np.float32)
    t = np.arange(n, dtype=np.float32) / SR
    r = _rng(seed + 77)
    out = np.zeros(n, np.float32)
    dur = n / SR
    # 1) drone: a minor second beating slowly + sub rumble
    out += (0.30 * np.sin(2 * np.pi * 55.0 * t) + 0.24 * np.sin(2 * np.pi * 58.27 * t + 0.7)
            + 0.18 * np.sin(2 * np.pi * 36.7 * t)) * (0.7 + 0.3 * T)
    out += shaped_noise(dur, 22, 90, seed + 1, -6)[:n] * 0.25
    # 2) evolving texture: noise bands crossfaded by slow random walks
    bands = [(150, 400), (400, 900), (900, 2000), (2000, 4500)]
    hop = SR // 10
    for i, (lo, hi) in enumerate(bands):
        walk = np.cumsum(r.normal(0, 0.06, n // hop + 2))
        walk = (np.sin(walk) + 1) / 2
        w = np.interp(np.arange(n) / hop, np.arange(len(walk)), walk).astype(np.float32)
        out += shaped_noise(dur, lo, hi, seed + 10 + i)[:n] * w * (0.07 + 0.05 * T) * (1.0 - i * 0.15)
    # 3) metallic blooms, some reversed; more frequent with tension
    tpos = 2.0
    while tpos < dur - 1:
        k = int(tpos * SR)
        tt = float(T[min(k, n - 1)])
        b = (reverse_metal(int(tpos), 2.6) if r.random() < 0.35 else metal_swell(int(tpos), 6.0))[:, 0]
        e = min(n, k + len(b))
        out[k:e] += b[: e - k] * (0.12 + 0.25 * tt)
        tpos += r.uniform(9, 16) * (1.15 - 0.6 * tt)
    # 4) radio interference: warbling carrier + crackle bursts, denser with tension
    tpos = 4.0
    while tpos < dur - 1:
        k = int(tpos * SR)
        tt = float(T[min(k, n - 1)])
        if r.random() < 0.3 + 0.6 * tt:
            b = interference(int(tpos), r.uniform(0.6, 1.8))[:, 0]
            e = min(n, k + len(b))
            out[k:e] += b[: e - k] * (0.08 + 0.18 * tt)
        tpos += r.uniform(5, 11) * (1.2 - 0.7 * tt)
    # 5) the signal motif, far away (3-2-1 pulses with echo), recurring
    tpos = 6.0
    while tpos < dur - 5:
        k = int(tpos * SR)
        tt = float(T[min(k, n - 1)])
        b = _tail(signal_pulses(int(tpos))[:, 0], decay=2.2, mix=0.6)
        e = min(n, k + len(b))
        out[k:e] += b[: e - k] * (0.06 + 0.1 * tt)
        tpos += r.uniform(22, 34)
    # 6) heartbeat that fades in and speeds up with danger
    bpm = 52 + 50 * T
    phase = np.cumsum(bpm / 60.0 / SR)
    beat = phase % 1.0
    hb = (np.sin(2 * np.pi * 48 * t) * (np.exp(-beat * 26) + 0.7 * np.exp(-np.clip(beat - 0.22, 0, None) * 26)
                                         * (beat > 0.22)))
    out += hb * np.clip((T - 0.45) / 0.3, 0, 1) * 0.55
    # 7) dissonant cluster rising with tension (the "dread" layer)
    g = np.clip((T - 0.35) / 0.5, 0, 1) ** 1.6
    for semi, a in ((0, 1.0), (1, 0.8), (6, 0.6), (13, 0.35)):
        f = 220 * 2 ** (semi / 12) * (1 + 0.015 * T)
        out += np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t + semi)) * a * g * 0.07
    out /= (np.max(np.abs(out)) + 1e-9)
    return stereo(out * 0.85, 0.9)


# ── Part 3 additions ─────────────────────────────────────────────────────────
def power_up(seed=0, dur=2.4) -> np.ndarray:
    """The observatory waking: a reversed power-down, ending in a steady hum."""
    x = power_down(seed, dur)[::-1].copy()
    t = _t(dur)
    hum = (np.sin(2 * np.pi * 50 * t) + 0.4 * np.sin(2 * np.pi * 100 * t)) * np.clip((t - dur * 0.6) / (dur * 0.4), 0, 1)
    return (x + stereo((hum * 0.18).astype(np.float32))).astype(np.float32)


def breath(seed=0, dur=3.2) -> np.ndarray:
    """Slow, close breathing buried in tape hiss (the 41-year-old recording)."""
    t = _t(dur)
    air = shaped_noise(dur, 250, 2600, seed, tilt=-3)
    env = np.clip(np.sin(2 * np.pi * t / 1.6 - 1.2), 0, 1) ** 2.2          # in … out … in
    return stereo((air * env * 0.5).astype(np.float32), 0.2)


def whisper_word(seed=0, dur=0.7) -> np.ndarray:
    """One unintelligible whispered syllable."""
    t = _t(dur)
    x = shaped_noise(dur, 900, 6500, seed) * np.exp(-((t - 0.3) / 0.14) ** 2)
    x += shaped_noise(dur, 300, 900, seed + 1) * np.exp(-((t - 0.36) / 0.1) ** 2) * 0.5
    return stereo((x * 0.6).astype(np.float32), 0.3)


def tape_hiss(seed=0, dur=6.0) -> np.ndarray:
    x = shaped_noise(dur, 1500, 9000, seed, tilt=-2) * 0.35
    wow = 1 + 0.15 * np.sin(2 * np.pi * 0.9 * _t(dur))
    return stereo((x * wow).astype(np.float32), 0.3)


def radio_broadcast(seed=0, dur=6.0) -> np.ndarray:
    """A small valley radio station: warm lo-fi music and a murmuring presenter, band-limited (original)."""
    t = _t(dur)
    r = _rng(seed)
    chords = [[0, 4, 7], [5, 9, 12], [-3, 0, 4], [7, 11, 14]]
    mus = np.zeros_like(t)
    for k, ch in enumerate(chords * 3):
        i0, i1 = int(k * 1.2 * SR), int((k + 1) * 1.2 * SR)
        if i0 >= len(t):
            break
        seg = t[: min(len(t), i1) - i0]
        for st in ch:
            mus[i0:i0 + len(seg)] += np.sin(2 * np.pi * 261.6 * 2 ** (st / 12) * seg) * np.exp(-seg * 1.2) * 0.25
    syll = np.clip(np.sin(2 * np.pi * 4.3 * t + r.uniform(0, 6)), 0, 1) ** 3 * (0.6 + 0.4 * np.sin(2 * np.pi * 0.5 * t))
    talk = shaped_noise(dur, 300, 2500, seed + 3) * syll * 0.35
    x = mus * 0.5 + talk
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    spec *= (f > 250) & (f < 3800)
    x = np.fft.irfft(spec, len(x))
    return stereo((x / (np.abs(x).max() + 1e-9) * 0.5).astype(np.float32))


def radio_tune(seed=0, dur=0.8) -> np.ndarray:
    return static(seed, dur) * np.linspace(1, 0.3, int(dur * SR))[:, None]


def shimmer(seed=0, dur=3.0) -> np.ndarray:
    """A high crystalline shimmer (the second shadow)."""
    x = _bell(dur, 1174.7, seed, bowed=True) * 0.5 + _bell(dur, 1567.98, seed + 1, bowed=True) * 0.3
    return stereo((x / (np.abs(x).max() + 1e-9) * 0.4).astype(np.float32), 0.9)


def speaker_crackle(seed=0, dur=0.6) -> np.ndarray:
    x = static(seed, dur)[:, 0] * np.exp(-_t(dur) * 6)
    return stereo((x * 0.8).astype(np.float32))


SFX.update({"power_up": power_up, "breath": breath, "whisper_word": whisper_word, "tape_hiss": tape_hiss,
            "radio_broadcast": radio_broadcast, "radio_tune": radio_tune, "shimmer": shimmer,
            "speaker_crackle": speaker_crackle})


# ── Part 4 additions ─────────────────────────────────────────────────────────
def hum_lullaby(seed=0, dur=7.0) -> np.ndarray:
    """A woman softly humming an original, simple lullaby ("mm" vowel: low formants, gentle vibrato)."""
    notes = [(62, 0.7), (65, 0.5), (64, 0.5), (62, 0.9), (57, 0.6), (60, 0.6), (62, 1.4), (0, 0.3), (65, 0.6),
             (64, 0.6), (60, 1.2)]
    out = np.zeros(int(dur * SR), np.float32)
    t0 = 0.2
    for midi, d in notes:
        if t0 + d > dur:
            break
        if midi:
            n = int(d * SR)
            t = np.arange(n) / SR
            f0 = 440 * 2 ** ((midi - 69) / 12) * (1 + 0.006 * np.sin(2 * np.pi * 5.2 * t))
            ph = 2 * np.pi * np.cumsum(f0) / SR
            x = sum(np.sin(k * ph) * (1 / k) * np.exp(-((k * f0.mean() - 260) / 380) ** 2) for k in range(1, 12))
            env = np.minimum(1, t / 0.08) * np.minimum(1, (d - t) / 0.12) ** 1.5
            i = int(t0 * SR)
            out[i:i + n] += (x * env).astype(np.float32)
        t0 += d
    breath = shaped_noise(dur, 300, 2500, seed) * 0.02
    x = out / (np.abs(out).max() + 1e-9) * 0.5 + breath
    return stereo(x.astype(np.float32))


def tape_start(seed=0, dur=1.2) -> np.ndarray:
    """Reel-to-reel play: a mechanical clunk, then the motor and the hiss coming up."""
    t = _t(dur)
    clunk = shaped_noise(dur, 150, 2500, seed) * np.exp(-t * 40) * 0.9
    motor = np.sin(2 * np.pi * (55 + 5 * np.minimum(1, t / 0.4)) * t) * np.minimum(1, t / 0.3) * 0.12
    hiss = shaped_noise(dur, 2000, 9000, seed + 1) * np.minimum(1, t / 0.5) * 0.12
    return stereo((clunk + motor + hiss).astype(np.float32), 0.2)


def tape_stop(seed=0, dur=0.6) -> np.ndarray:
    t = _t(dur)
    return stereo((shaped_noise(dur, 150, 3000, seed) * np.exp(-t * 35) * 0.8).astype(np.float32))


def page_turn(seed=0, dur=0.7) -> np.ndarray:
    t = _t(dur)
    x = shaped_noise(dur, 1200, 9000, seed) * np.exp(-((t - 0.25) / 0.12) ** 2) * 0.6
    return stereo(x.astype(np.float32), 0.4)


def heavy_door(seed=0, dur=2.4) -> np.ndarray:
    t = _t(dur)
    groan = np.sin(2 * np.pi * np.cumsum(95 + 25 * np.sin(2 * np.pi * 0.8 * t)) / SR) * np.exp(-t * 0.9) * 0.4
    scrape = shaped_noise(dur, 300, 3000, seed) * np.exp(-t * 1.2) * 0.25
    thud = np.sin(2 * np.pi * 50 * t) * np.exp(-(t - 1.6).clip(0) * 9) * (t > 1.6) * 0.8
    return stereo((groan + scrape + thud).astype(np.float32), 0.5)


def flicker_buzz(seed=0, dur=2.5) -> np.ndarray:
    """Lights dimming: a mains buzz that stutters and drops out."""
    t = _t(dur)
    r = _rng(seed)
    buzz = (np.sign(np.sin(2 * np.pi * 100 * t)) * 0.3 + np.sin(2 * np.pi * 50 * t)) * 0.25
    gate = np.repeat((r.random(int(dur * 14) + 1) > 0.35).astype(np.float32), int(SR / 14) + 1)[: len(t)]
    return stereo((buzz * gate * np.exp(-t * 0.4)).astype(np.float32), 0.3)


def torch_click(seed=0, dur=0.3) -> np.ndarray:
    t = _t(dur)
    return stereo((shaped_noise(dur, 2000, 8000, seed) * np.exp(-t * 120) * 0.7).astype(np.float32))


SFX.update({"hum_lullaby": hum_lullaby, "tape_start": tape_start, "tape_stop": tape_stop, "page_turn": page_turn,
            "heavy_door": heavy_door, "flicker_buzz": flicker_buzz, "torch_click": torch_click})


# ── Part 5 additions ─────────────────────────────────────────────────────────
def radio_dropout(seed=0, dur=17.0) -> np.ndarray:
    """A station mid-broadcast that drops to dead air for exactly eleven seconds, then carries on."""
    on = radio_broadcast(seed, dur)
    t = _t(dur)
    gate = np.where((t > 3.0) & (t < 14.0), 0.0, 1.0)
    k = int(0.03 * SR)
    gate = np.convolve(gate, np.ones(k) / k, mode="same")              # tiny ramps, no clicks
    air = shaped_noise(dur, 2000, 7000, seed + 5) * 0.012 * (1 - gate)   # the faint hiss of a dead carrier
    return (on * gate[:, None] + stereo(air.astype(np.float32))).astype(np.float32)


def car_climb(seed=0, dur=9.0) -> np.ndarray:
    """An old car labouring up a mountain road at night, heard as if through its own radio static."""
    t = _t(dur)
    rpm = 38 + 10 * np.minimum(1, t / dur) + 2.5 * np.sin(2 * np.pi * 0.21 * t)
    ph = 2 * np.pi * np.cumsum(rpm) / SR
    eng = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph + 0.4)) * 0.22
    tyres = shaped_noise(dur, 120, 900, seed) * 0.10
    x = (eng + tyres) * np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 1.5)
    return stereo(x.astype(np.float32), 0.2)


def long_tone(seed=0, dur=6.0) -> np.ndarray:
    """A thin tone rising out of radio static, then cut off."""
    t = _t(dur)
    f = 900 + 500 * (t / dur) ** 1.5
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.minimum(1, t / 1.0) * 0.18
    x = x * (t < dur - 0.05) + shaped_noise(dur, 1500, 6000, seed) * 0.05 * np.exp(-t * 0.4)
    return stereo(x.astype(np.float32))


def dish_motor(seed=0, dur=7.0) -> np.ndarray:
    """The dish slewing on its own: a deep geared groan with metal creaks."""
    t = _t(dur)
    g = motor_groan(seed, dur)
    creak = np.sin(2 * np.pi * np.cumsum(420 + 60 * np.sin(2 * np.pi * 0.7 * t)) / SR)
    creak *= (np.sin(2 * np.pi * 0.35 * t) > 0.92) * 0.08
    return (g + stereo(creak.astype(np.float32), 0.6)).astype(np.float32)


def mic_on(seed=0, dur=2.0) -> np.ndarray:
    """An old console microphone switching on: a click, then a faint live hum."""
    t = _t(dur)
    click = shaped_noise(dur, 1500, 7000, seed) * np.exp(-t * 90) * 0.8
    hum = (np.sin(2 * np.pi * 50 * t) + 0.4 * np.sin(2 * np.pi * 150 * t)) * 0.05 * np.minimum(1, t / 0.3)
    return stereo((click + hum).astype(np.float32))


def pencil(seed=0, dur=2.6) -> np.ndarray:
    """A pencil writing quickly on paper."""
    t = _t(dur)
    r = _rng(seed)
    strokes = np.clip(np.sin(2 * np.pi * 5.5 * t + r.uniform(0, 6)), 0, 1) ** 2
    x = shaped_noise(dur, 2500, 9000, seed) * strokes * 0.25
    return stereo(x.astype(np.float32), 0.2)


SFX.update({"radio_dropout": radio_dropout, "car_climb": car_climb, "long_tone": long_tone,
            "dish_motor": dish_motor, "mic_on": mic_on, "pencil": pencil})
