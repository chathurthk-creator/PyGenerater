"""
CS Vault signature intro score: an original cinematic build to a logo hit (≈18 s).

Phase 1 (mystery)  0 … P2       sub drone, rumble, distant air, a faint 3-2-1 signal pulse
Phase 2 (buildup)  P2 … P3      deep drums in a 3+3+2 pattern, high "tak" drum, sub pulse, low string ostinato, metal hits
Phase 3 (rise)     P3 … HIT-0.35  accelerating tom rolls, brass-like stabs, rising strings, reverse swell, DHUM-DHUM-DHUM
breath             0.35 s of total silence
HIT                deep sub drop + layered drums + dark brass cluster + metallic clang + crash, long tail
breathe            the tail rings over a low D pad that thins out toward the story's horror bed

Everything is synthesised here with numpy (no samples, no licences, no existing melodies).
Returns the stereo audio and the event times so the visuals can be locked to the music.
"""

from __future__ import annotations

import numpy as np

from src.audio.synth import SR, _bell, _env, _rng, _sweep, _t, _tail, shaped_noise, stereo

D1, D2, EB2, F2, A2, D3, EB3, F3, A3, D4 = 36.71, 73.42, 77.78, 87.31, 110.0, 146.83, 155.56, 174.61, 220.0, 293.66


def _lp(x: np.ndarray, cutoff: float) -> np.ndarray:
    """Zero-phase low-pass in the frequency domain (soft knee)."""
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    spec *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(spec, len(x)).astype(np.float32)


def _saw(f: float | np.ndarray, dur: float, harmonics: int = 14, seed=0) -> np.ndarray:
    """Band-limited sawtooth (additive), f may be a per-sample frequency curve."""
    t = _t(dur)
    f = np.broadcast_to(np.asarray(f, np.float64), t.shape)
    ph = 2 * np.pi * np.cumsum(f) / SR + _rng(seed).uniform(0, 6.28)
    out = np.zeros_like(t, dtype=np.float64)
    for k in range(1, harmonics + 1):
        out += np.where(f * k < SR / 2.2, np.sin(k * ph) / k, 0.0)
    return out.astype(np.float32)


def _ensemble(f: float | np.ndarray, dur: float, voices: int = 5, detune: float = 0.006, seed=0) -> np.ndarray:
    r = _rng(seed)
    return sum(_saw(np.asarray(f) * (1 + r.uniform(-detune, detune)), dur, seed=seed + v) for v in range(voices)) / voices


# ── drums (original synthesis, Indian-cinema scale: dhol/taiko-like low "dhum", sharp "tak") ─────────────────
def big_drum(seed=0, dur=1.4, depth=1.0) -> np.ndarray:
    t = _t(dur)
    body = np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 3.0)
    shell = np.sin(2 * np.pi * 182 * t) * np.exp(-t * 14) * 0.25
    skin = shaped_noise(dur, 300, 4000, seed) * np.exp(-t * 60) * 0.35
    return (depth * body + shell + skin).astype(np.float32)


def mid_tom(seed=0, dur=0.5) -> np.ndarray:
    t = _t(dur)
    body = np.sin(2 * np.pi * np.cumsum(95 + 80 * np.exp(-t * 35)) / SR) * np.exp(-t * 9)
    return (body + shaped_noise(dur, 800, 5000, seed) * np.exp(-t * 70) * 0.3).astype(np.float32)


def tak(seed=0, dur=0.25) -> np.ndarray:
    t = _t(dur)
    ping = np.sin(2 * np.pi * 410 * t) * np.exp(-t * 40)
    return (0.5 * ping + shaped_noise(dur, 1500, 7000, seed) * np.exp(-t * 55)).astype(np.float32)


def metal_hit(seed=0, dur=1.6, f0=233.0) -> np.ndarray:
    x = _bell(dur, f0, seed, bowed=False) * np.exp(-_t(dur) * 2.2)
    return (x / (np.max(np.abs(x)) + 1e-9)).astype(np.float32)


def _place(buf: np.ndarray, x: np.ndarray, at: float, gain: float = 1.0, pan: float = 0.0) -> None:
    i0 = int(at * SR)
    if i0 >= len(buf):
        return
    if x.ndim == 1:
        x = np.stack([x * (1 - max(0.0, pan)), x * (1 + min(0.0, pan))], 1)
    j = min(len(buf), i0 + len(x))
    buf[i0:j] += x[: j - i0] * gain


def cinematic_intro(dur: float = 18.0, hit: float = 12.6, p2: float = 4.0, p3: float = 9.0, bpm: float = 96.0,
                    seed: int = 7, peak_build: float = 0.7, hit_boost_db: float = 8.0) -> tuple[np.ndarray, dict]:
    n = int(dur * SR)
    mus = np.zeros((n, 2), np.float32)          # tonal layers
    drm = np.zeros((n, 2), np.float32)          # percussion
    ev = {"hit": hit, "drums": [], "metal": [], "stabs": [], "pulse": []}
    gap = hit - 0.35                            # the breath before the punch
    beat = 60.0 / bpm

    # Phase 1+: sub drone (D) + rumble + air, slowly opening
    t = _t(dur)
    drone = (0.55 * np.sin(2 * np.pi * D1 * t) + 0.35 * np.sin(2 * np.pi * (A2 / 2) * t + 1.0)
             + 0.25 * np.sin(2 * np.pi * D2 * 1.002 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.07 * t))
    rumble = shaped_noise(dur, 22, 110, seed) * 0.45
    air = shaped_noise(dur, 300, 3500, seed + 1, tilt=-6) * 0.035
    shimmer = _bell(dur, 587.3, seed, bowed=True) * 0.05
    rise = np.clip(t / gap, 0, 1) ** 1.5
    bed = (drone * (0.35 + 0.5 * rise) + rumble * (0.25 + 0.6 * rise) + air * (1 - 0.5 * rise) + shimmer)
    mus += stereo(bed.astype(np.float32), 0.7)
    # the series' 3-2-1 signal pulse, faint and far away
    for k, at in enumerate((2.2, 2.42, 2.64, 3.0, 3.22, 3.6)):
        blip = np.sin(2 * np.pi * 1320 * _t(0.09)) * _env(int(0.09 * SR), 0.005, 0.06)
        _place(mus, _tail(blip.astype(np.float32), 2.0, 0.6), at, 0.06)

    # Phase 2: 3+3+2 drum pattern, sub pulse, low string ostinato, metal hits every 2 bars
    eighth = beat / 2
    pattern = [1, 0, 0, 1, 0, 0, 1, 0]           # 3+3+2
    takp = [0, 0, 1, 0, 0, 1, 0, 1]
    t_ = p2
    k = 0
    while t_ < p3 - 1e-6:
        prog = (t_ - p2) / (p3 - p2)
        if pattern[k % 8]:
            g = 0.55 + 0.35 * prog + (0.15 if k % 8 == 0 else 0)
            _place(drm, big_drum(seed + k), t_, g)
            ev["drums"].append((round(t_, 3), round(g, 2)))
        if takp[k % 8]:
            _place(drm, tak(seed + k), t_, 0.18 + 0.15 * prog, pan=0.35 if k % 2 else -0.35)
        # sub pulse on every eighth (side-chained by the drums)
        sp = np.sin(2 * np.pi * D1 * 2 * _t(eighth)) * _env(int(eighth * SR), 0.03, eighth * 0.7)
        _place(mus, sp.astype(np.float32), t_, 0.12 + 0.12 * prog)
        if k % 16 == 12:
            _place(drm, stereo(metal_hit(seed + k), 0.8), t_, 0.22)
            ev["metal"].append(round(t_, 3))
        t_ += eighth
        k += 1
    # low strings: D–Eb ostinato in eighths, crescendo through phase 2
    notes = [D2, D2, EB2, D2, D2, EB2, D2, F2]
    t_, k = p2, 0
    while t_ < p3:
        prog = (t_ - p2) / (p3 - p2)
        x = _lp(_ensemble(notes[k % 8], eighth * 1.05, seed=seed + k), 900 + 1400 * prog)
        x *= _env(len(x), 0.02, eighth * 0.5)
        _place(mus, stereo(x, 0.6), t_, 0.10 + 0.14 * prog)
        t_ += eighth
        k += 1

    # Phase 3: accelerating tom rolls, brass-like stabs per bar, rising strings, reverse swell, DHUM-DHUM-DHUM
    t_ = p3
    step = eighth / 2
    k = 0
    while t_ < gap - 0.75:
        prog = (t_ - p3) / (gap - 0.75 - p3)
        acc = 1.3 if k % 8 in (0, 3, 6) else 0.7           # keep the 3+3+2 feel inside the roll
        _place(drm, mid_tom(seed + 50 + k), t_, (0.18 + 0.3 * prog) * acc, pan=0.25 * np.sin(k * 1.7))
        if k % 4 == 0:
            _place(drm, big_drum(seed + 90 + k), t_, 0.7 + 0.25 * prog)
            ev["drums"].append((round(t_, 3), round(0.7 + 0.25 * prog, 2)))
        t_ += step * (1 - 0.35 * prog)                        # accelerando
        k += 1
    bar = beat * 2
    for i, at in enumerate(np.arange(p3, gap - 0.8, bar)):
        dur_s = 0.55
        chord = sum(_ensemble(f, dur_s, voices=4, seed=seed + 200 + i + j) for j, f in enumerate((D2, A2, D3, EB3)))
        chord = _lp(chord * _env(len(chord), 0.012, 0.35), 1600 + 500 * i) * 0.6
        _place(mus, stereo(chord.astype(np.float32), 0.5), float(at), 0.30 + 0.06 * i)
        ev["stabs"].append(round(float(at), 3))
    sdur = gap - p3
    gliss = D3 * (D4 / D3) ** (_t(sdur) / sdur) ** 1.6
    strings = _lp(_ensemble(gliss, sdur, voices=6, detune=0.01, seed=seed + 300), 3500)
    trem = 0.75 + 0.25 * np.sin(2 * np.pi * 9 * _t(sdur))
    strings *= trem * (_t(sdur) / sdur) ** 1.4
    _place(mus, stereo(strings.astype(np.float32), 0.8), p3, 0.22)
    rv = _bell(2.4, 146.8, seed, bowed=False)[::-1].copy() * np.linspace(0, 1, int(2.4 * SR)) ** 1.6
    _place(mus, stereo((rv / (np.abs(rv).max() + 1e-9)).astype(np.float32), 0.9), gap - 2.4, 0.35)
    nz = shaped_noise(2.0, 1500, 9000, seed) * np.linspace(0, 1, int(2.0 * SR)) ** 3
    _place(mus, stereo(nz.astype(np.float32), 0.7), gap - 2.0, 0.10)
    for i, at in enumerate((gap - 0.66, gap - 0.42, gap - 0.20)):  # DHUM – DHUM – DHUM
        _place(drm, big_drum(seed + 400 + i, depth=1.2), at, 0.95)
        _place(drm, stereo(metal_hit(seed + 410 + i, 0.9, 196 + 20 * i), 0.6), at, 0.12)
        ev["drums"].append((round(at, 3), 1.0))

    # the build grows steadily: quiet mystery → bigger buildup → the rise
    shape = np.interp(t, [0, p2, p3, gap], [0.22, 0.42, 0.72, peak_build]).astype(np.float32)
    build = (mus + drm) * shape[:, None]
    mus[:] = 0
    drm[:] = 0
    # the breath: everything stops
    i0, i1 = int(gap * SR), int(hit * SR)
    fade = int(0.03 * SR)
    build[i0 - fade:i0] *= np.linspace(1, 0, fade)[:, None]
    build[i0:] = 0

    # Phase 4: THE HIT
    T = dur - hit
    tt = _t(T)
    sub = np.sin(2 * np.pi * np.cumsum(30 + 45 * np.exp(-tt * 6)) / SR) * np.exp(-tt * 0.55)
    boom = big_drum(seed + 500, dur=min(T, 3.0), depth=1.4)
    crash = shaped_noise(T, 2000, 12000, seed + 501) * np.exp(-tt * 1.6) * 0.35
    clang = _bell(T, 103.8, seed + 502, bowed=False) * np.exp(-tt * 0.45) * 0.5
    cluster = sum(_ensemble(f, T, voices=5, seed=seed + 510 + j) for j, f in enumerate((D2, A2, D3, EB3, A3)))
    cluster = _lp(cluster, 1600) * np.exp(-tt * 0.45) * (1 - np.exp(-tt * 60)) * 0.9
    hitmix = np.zeros(len(tt), np.float32)
    hitmix[: len(boom)] += boom
    for k, (off, g) in enumerate(((0.025, 0.8), (0.06, 0.6))):        # layered booms = weight, not just a click
        b2 = big_drum(seed + 520 + k, dur=min(T, 2.5), depth=1.3)
        i = int(off * SR)
        hitmix[i:i + len(b2)] += b2[: len(hitmix) - i] * g
    hitmix += (0.9 * sub + crash + clang / (np.abs(clang).max() + 1e-9) * 0.45 + cluster).astype(np.float32)
    hitmix = _tail(hitmix, decay=3.0, mix=0.55)
    _place(mus, stereo(hitmix.astype(np.float32), 0.8), hit, 0.95)
    # breathe: a low D pad that thins out toward the story bed
    pad = _lp(_ensemble(D2, T, voices=6, detune=0.004, seed=seed + 600), 500) * (1 - np.exp(-tt * 1.5))
    pad *= np.clip(1 - (tt - (T - 2.5)) / 2.5, 0, 1)
    _place(mus, stereo(pad.astype(np.float32), 0.9), hit + 0.3, 0.18)

    # the hit must stand clearly above the whole build: balance by loudness (RMS), then soft-limit peaks
    rms = lambda x: float(np.sqrt(np.mean(x ** 2))) + 1e-9
    b_rms = rms(build[int((gap - 1.25) * SR):int(gap * SR)])
    h_rms = rms(mus[int(hit * SR):int((hit + 1.0) * SR)])
    out = build + mus * (b_rms / h_rms) * 10 ** (hit_boost_db / 20)
    out = np.tanh(out / (np.percentile(np.abs(out), 99.9) + 1e-9) * 1.2) / np.tanh(1.2)
    out[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))[:, None] ** 1.5
    out /= np.abs(out).max() + 1e-9
    return (out * 0.89).astype(np.float32), ev
