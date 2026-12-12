"""Procedural cinematic score + sound design (no licensed music needed).

Every cue is synthesised from seeded numpy DSP, so the soundtrack is original,
royalty-free and identical on every re-render.  Cues are rendered per section
and crossfaded; the narration later ducks the whole music bus.

If you prefer licensed tracks (Pixabay / YouTube Audio Library), drop files at
assets/music/<cue>.mp3 and they are used instead of the synthesised cue.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy import signal

SR = 48_000
MUSIC_DIR = Path("assets/music")


# ── primitives ──────────────────────────────────────────────────────────────
def _t(n: int) -> np.ndarray:
    return np.arange(n, dtype=np.float64) / SR


def hz(note: str) -> float:
    names = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7,
             "G#": 8, "A": 9, "A#": 10, "B": 11}
    name, octave = note[:-1], int(note[-1])
    return 440.0 * 2 ** ((names[name] + 12 * (octave + 1) - 69) / 12)


def lowpass(x, fc, order=2):
    b, a = signal.butter(order, min(fc / (SR / 2), 0.99), "low")
    return signal.lfilter(b, a, x)


def highpass(x, fc, order=2):
    b, a = signal.butter(order, fc / (SR / 2), "high")
    return signal.lfilter(b, a, x)


def bandpass(x, lo, hi, order=2):
    b, a = signal.butter(order, [lo / (SR / 2), min(hi / (SR / 2), 0.99)], "band")
    return signal.lfilter(b, a, x)


def saw(f, t, phase=0.0):
    return 2.0 * ((f * t + phase) % 1.0) - 1.0


def env_adsr(n, a, d, s, r):
    e = np.full(n, s, dtype=np.float64)
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    na = min(na, n)
    e[:na] = np.linspace(0, 1, na, endpoint=False) if na else e[:na]
    if nd and na + nd < n:
        e[na:na + nd] = np.linspace(1, s, nd)
    if nr and nr < n:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def fade(x, fin=0.0, fout=0.0):
    x = x.copy()
    ni, no = int(fin * SR), int(fout * SR)
    if ni:
        x[:ni] *= np.linspace(0, 1, ni) ** 2
    if no:
        x[-no:] *= np.linspace(1, 0, no) ** 2
    return x


def place(buf, clip, start_s, gain=1.0):
    i = int(start_s * SR)
    if i >= len(buf) or i + len(clip) <= 0:
        return
    j = min(i + len(clip), len(buf))
    k = max(0, -i)
    buf[max(i, 0):j] += clip[k:j - i] * gain


def reverb_ir(seconds=2.2, seed=3):
    rng = np.random.default_rng(seed)
    n = int(seconds * SR)
    ir = rng.standard_normal(n) * np.exp(-_t(n) * 5.5 / seconds)
    ir = lowpass(ir, 5000)
    ir[0] = 1.0
    return ir / np.sqrt(np.sum(ir ** 2))


def reverb(x, mix=0.3, seconds=2.2, seed=3):
    wet = signal.fftconvolve(x, reverb_ir(seconds, seed))[: len(x)]
    return (1 - mix) * x + mix * wet


# ── instruments ─────────────────────────────────────────────────────────────
def drone(n, root="A1", detune=0.35, cutoff=260, seed=0):
    t = _t(n)
    f = hz(root)
    rng = np.random.default_rng(seed)
    x = sum(saw(f * m * (1 + rng.uniform(-detune, detune) / 100), t, rng.random())
            for m in (1, 1, 1.5, 2))
    lfo = 0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t + rng.random() * 6)
    x = lowpass(x * (0.7 + 0.3 * lfo), cutoff)
    return x / (np.max(np.abs(x)) + 1e-9)


def sub_pulse(n, period=1.6, f=42.0, decay=6.0, offset=0.0):
    out = np.zeros(n)
    m = int(0.9 * SR)
    tt = _t(m)
    hit = np.sin(2 * np.pi * f * tt * (1 + 0.6 * np.exp(-tt * 30))) * np.exp(-tt * decay)
    s = offset
    while s < n / SR:
        place(out, hit, s)
        s += period
    return out


def heartbeat(n, bpm=58.0):
    out = np.zeros(n)
    m = int(0.35 * SR)
    tt = _t(m)
    beat = np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 16)
    p = 60.0 / bpm
    s = 0.2
    while s < n / SR:
        place(out, beat, s, 1.0)
        place(out, beat, s + 0.28, 0.65)
        s += p
    return lowpass(out, 180)


def ticks(n, period=1.0, gain=1.0, seed=1):
    rng = np.random.default_rng(seed)
    out = np.zeros(n)
    m = int(0.03 * SR)
    for k, s in enumerate(np.arange(0.1, n / SR, period)):
        click = bandpass(rng.standard_normal(m), 2500 if k % 2 else 3400, 7000) * np.exp(-_t(m) * 260)
        place(out, click, s, gain)
    return out


def piano_note(f, dur=4.0, vel=1.0):
    n = int(dur * SR)
    t = _t(n)
    x = np.zeros(n)
    for h, amp in enumerate((1.0, 0.45, 0.25, 0.12, 0.06), start=1):
        x += amp * np.sin(2 * np.pi * f * h * t * (1 + 0.0004 * h * h)) * np.exp(-t * (1.1 + 0.9 * h))
    x *= np.minimum(t / 0.004, 1.0)
    return vel * x * 0.5


def string_note(f, dur, attack=1.2, release=1.5, vib=5.0, bright=1800, seed=0):
    n = int(dur * SR)
    t = _t(n)
    rng = np.random.default_rng(seed)
    vibrato = 1 + 0.003 * np.sin(2 * np.pi * vib * t + rng.random() * 6) * np.minimum(t / 1.5, 1)
    x = sum(saw(f * d, t * vibrato, rng.random()) for d in (0.997, 1.0, 1.004))
    x = lowpass(x, bright)
    return x * env_adsr(n, attack, 0.5, 0.85, release) / 3.0


def pad(n, notes, cutoff=1400, seed=0):
    out = np.zeros(n)
    for i, nt in enumerate(notes):
        out += string_note(hz(nt), n / SR, attack=3.0, release=3.0, bright=cutoff, seed=seed + i)
    return out / max(len(notes), 1)


def noise(n, seed=0):
    return np.random.default_rng(seed).standard_normal(n)


def rain(n, seed=0):
    x = noise(n, seed)
    body = lowpass(highpass(x, 400), 6500) * 0.6
    rng = np.random.default_rng(seed + 9)
    drops = np.zeros(n)
    m = int(0.012 * SR)
    for s in rng.uniform(0, n / SR, int(n / SR * 35)):
        place(drops, bandpass(rng.standard_normal(m), 1800, 6000) * np.exp(-_t(m) * 400), s, rng.uniform(0.2, 0.8))
    swell = 0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * _t(n))
    return (body * swell + drops * 0.5) * 0.5


def toms(n, start_period=2.0, end_period=0.5, seed=0):
    out = np.zeros(n)
    m = int(0.6 * SR)
    tt = _t(m)
    hit = np.sin(2 * np.pi * 95 * tt * (1 + 0.5 * np.exp(-tt * 25))) * np.exp(-tt * 7)
    hit += 0.3 * lowpass(noise(m, seed), 900) * np.exp(-tt * 30)
    s = 0.3
    total = n / SR
    while s < total:
        frac = s / total
        place(out, hit, s, 0.4 + 0.6 * frac)
        s += start_period + (end_period - start_period) * frac
    return out


# ── cues (section scores) ──────────────────────────────────────────────────
def _stereo(l, r=None):
    r = l if r is None else r
    return np.stack([l, r], axis=1)


def _widen(x, ms=11):
    d = int(ms / 1000 * SR)
    r = np.concatenate([np.zeros(d), x[:-d]]) if d else x
    return _stereo(x, r)


def cue_opening(n):
    d = drone(n, "A1", cutoff=220) * 0.55
    sp = sub_pulse(n, period=2.4, f=40) * 0.6
    tk = ticks(n, 1.0, 0.18)
    return _widen(reverb(d + sp, 0.25)) + _stereo(tk * 0.9, tk * 0.6)


def cue_names(n, seed=4):
    rng = np.random.default_rng(seed)
    t = _t(n)
    pulse = lowpass(saw(hz("D2"), t) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 2.0 * t))), 300) * 0.18
    pulse *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.5 * t) ** 2
    pn = np.zeros(n)
    scale = ["D4", "F4", "A4", "C5", "E4", "A3", "G4"]
    s = 1.0
    while s < n / SR - 1:
        place(pn, piano_note(hz(rng.choice(scale)), 4.0, rng.uniform(0.5, 0.9)), s)
        s += rng.choice([2.4, 3.2, 4.0])
    d = drone(n, "D2", cutoff=200, seed=5) * 0.3
    tk = ticks(n, 0.5, 0.07, seed=7)
    return _widen(reverb(pulse + d + pn * 0.55, 0.35)) + _stereo(tk)


def cue_kolkata(n, seed=6):
    rng = np.random.default_rng(seed)
    r = rain(n, seed)
    cello = np.zeros(n)
    seq = ["D2", "A#1", "F2", "C2", "D2", "G1"]
    s, i = 0.5, 0
    while s < n / SR:
        dur = 8.0
        place(cello, string_note(hz(seq[i % len(seq)]), dur + 2, attack=2.0, release=2.5, bright=900, seed=i), s, 0.9)
        s += dur
        i += 1
    hum = lowpass(noise(n, seed + 1), 120) * 0.25
    rl, rr = r, np.roll(r, int(0.013 * SR)) * rng.uniform(0.9, 1.0)
    mus = reverb(cello * 0.6 + hum, 0.35)
    return _stereo(rl * 0.55, rr * 0.55) + _widen(mus)


def cue_photo(n):
    t = _t(n)
    ramp = np.clip(t / (n / SR), 0, 1) ** 1.3
    strings = pad(n, ["D3", "A3", "D#4", "F4"], cutoff=1100, seed=11) * (0.25 + 0.75 * ramp)
    hb = heartbeat(n, 56) * 0.7
    return _widen(reverb(strings * 0.8 + hb, 0.3)) + _stereo(lowpass(noise(n, 12), 300) * 0.05)


def cue_meridian(n):
    t = _t(n)
    seq = [hz(x) for x in ("D2", "D2", "F2", "D2", "A#1", "D2", "C2", "D2")]
    step = 0.1875  # 16ths @ 80 bpm
    idx = (t / step).astype(int) % len(seq)
    f = np.array(seq)[idx]
    phase = np.cumsum(f) / SR
    arp = 2 * (phase % 1.0) - 1
    gate = np.exp(-((t % step) / step) * 4)
    cutoff_lfo = lowpass(arp * gate, 700) * 0.25
    low = pad(n, ["D2", "A2", "D3"], cutoff=700, seed=21) * 0.55
    perc = toms(n, 3.2, 2.2, seed=3) * 0.25
    tk = ticks(n, 0.375, 0.05, seed=9)
    return _widen(reverb(cutoff_lfo + low + perc, 0.25), 15) + _stereo(tk)


def cue_reveal(n):
    rumble = lowpass(noise(n, 31), 70) * 1.4 + drone(n, "D1", cutoff=90, seed=8) * 0.25
    air = bandpass(noise(n, 32), 3000, 9000) * 0.015
    return _widen(rumble + air)


def cue_malik(n, seed=41):
    t = _t(n)
    ramp = 0.45 + 0.55 * np.clip(t / (n / SR), 0, 1)
    cello = np.zeros(n)
    pairs = [("D2", "D#2"), ("A1", "A#1"), ("F2", "F#2"), ("D2", "C#2")]
    s, i = 0.3, 0
    while s < n / SR:
        a, b = pairs[i % len(pairs)]
        place(cello, string_note(hz(a), 7.5, attack=1.6, release=2.0, bright=850, seed=i), s, 0.8)
        place(cello, string_note(hz(b), 5.5, attack=2.4, release=2.0, bright=850, seed=i + 50), s + 2.2, 0.45)
        s += 7.0
        i += 1
    bass = sub_pulse(n, period=2.0, f=38, decay=4.5) * 0.7
    perc = toms(n, 4.0, 2.5, seed=seed) * 0.2
    return _widen(reverb((cello + bass + perc) * ramp, 0.3))


def cue_final(n):
    t = _t(n)
    ramp = np.clip(t / (n / SR), 0, 1)
    strings = pad(n, ["D3", "F3", "A3", "D4", "E4"], cutoff=900 + 2200 * float(ramp[-1]), seed=51)
    strings *= 0.3 + 0.7 * ramp ** 1.5
    perc = toms(n, 2.0, 0.45, seed=52) * (0.25 + 0.75 * ramp)
    bass = sub_pulse(n, period=1.0, f=40) * 0.5 * ramp
    return _widen(reverb(strings * 0.8 + perc * 0.6 + bass, 0.28))


def cue_ending(n, seed=61):
    rng = np.random.default_rng(seed)
    chords = [["A2", "E3", "A3", "C4"], ["F2", "C3", "A3", "C4"],
              ["C3", "G3", "C4", "E4"], ["G2", "D3", "G3", "B3"]]
    pn = np.zeros(n)
    s, i = 0.5, 0
    while s < n / SR - 1:
        ch = chords[i % 4]
        for k, nt in enumerate(ch):
            place(pn, piano_note(hz(nt), 5.0, rng.uniform(0.45, 0.65)), s + k * 0.55)
        s += 4.4
        i += 1
    warm = pad(n, ["A2", "E3", "C4"], cutoff=1300, seed=62) * 0.35
    return _widen(reverb(pn * 0.7 + warm, 0.45, 2.8))


def cue_intro(n):
    """20 s brand sting: riser drone → impact → tail."""
    t = _t(n)
    d = drone(n, "A1", cutoff=180) * np.clip(t / 6, 0, 1) * 0.6
    riser = bandpass(noise(n, 71), 400, 4000) * np.clip((t - 2) / 5, 0, 1) ** 2 * (t < 7.2) * 0.12
    out = d + riser + sub_pulse(n, 2.4, 40) * 0.35 * (t > 7.2)
    place(out, sfx_impact(1.4), 7.2)
    place(out, sfx_impact(1.0), 8.6)
    return _widen(reverb(out, 0.25))


def cue_outro(n):
    return cue_ending(n, seed=71) * 0.9


CUES = {"opening": cue_opening, "names": cue_names, "kolkata": cue_kolkata,
        "photo": cue_photo, "meridian": cue_meridian, "reveal": cue_reveal,
        "malik": cue_malik, "final": cue_final, "ending": cue_ending,
        "intro": cue_intro, "outro": cue_outro}


def render_cue(name: str, seconds: float) -> np.ndarray:
    n = int(seconds * SR)
    override = MUSIC_DIR / f"{name}.mp3"
    if override.exists():
        from src.longform.tts import decode
        x = decode(override)
        x = np.resize(x, n)
        y = _stereo(x)
    else:
        y = CUES[name](n)
    # loudness-consistent cues: normalise RMS to -14 dBFS, then keep peaks sane
    rms = np.sqrt(np.mean(y ** 2)) + 1e-9
    y = y * (10 ** (-14 / 20) / rms)
    return np.tanh(y * 1.2) / 1.2


# ── sound effects (mono) ────────────────────────────────────────────────────
def sfx_impact(gain=1.0, seed=81):
    n = int(3.2 * SR)
    t = _t(n)
    f = 30 + 70 * np.exp(-t * 6)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.6)
    crack = lowpass(noise(n, seed), 2500) * np.exp(-t * 18) * 0.5
    x = reverb(boom + crack, 0.35, 2.5)
    return gain * x / (np.max(np.abs(x)) + 1e-9)


def sfx_paper(seed=82):
    n = int(0.9 * SR)
    t = _t(n)
    x = bandpass(noise(n, seed), 1500, 9000)
    am = np.abs(lowpass(noise(n, seed + 1), 25)) * 6
    x *= np.clip(am, 0, 1) * np.sin(np.pi * t / t[-1]) ** 0.5
    return 0.35 * x / (np.max(np.abs(x)) + 1e-9)


def sfx_tick_burst():
    x = ticks(int(4.5 * SR), 0.5, 1.0, seed=83)
    return 0.4 * fade(x, 0.0, 1.0)


def sfx_train(seed=84):
    n = int(7 * SR)
    t = _t(n)
    rumble = lowpass(noise(n, seed), 140) * (1 + 0.5 * np.sin(2 * np.pi * 1.6 * t))
    horn = sum(saw(f, t) for f in (311.0, 370.0)) * np.clip((t - 1.0) / 0.3, 0, 1) * np.clip((3.6 - t) / 0.5, 0, 1)
    x = reverb(rumble * 2 + lowpass(horn, 1400) * 0.12, 0.6, 3.0)
    x = fade(x, 1.5, 2.5)
    return 0.5 * x / (np.max(np.abs(x)) + 1e-9)


def sfx_pour(seed=85):
    n = int(2.6 * SR)
    t = _t(n)
    x = bandpass(noise(n, seed), 500, 3500) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t))
    x = fade(x, 0.15, 0.6)
    place(x, np.sin(2 * np.pi * 2200 * t[:4000]) * np.exp(-t[:4000] * 60) * 0.4, 2.3)
    return 0.25 * x / (np.max(np.abs(x)) + 1e-9)


def sfx_door(seed=86):
    n = int(2.2 * SR)
    t = _t(n)
    f = 240 + 120 * np.sin(2 * np.pi * 0.6 * t) + 40 * np.sin(2 * np.pi * 7 * t)
    creak = np.sin(2 * np.pi * np.cumsum(f) / SR) * (np.abs(noise(n, seed)) > 1.2) * np.clip(1.4 - t, 0, 1)
    creak = bandpass(creak, 300, 3000)
    x = reverb(creak * 0.6, 0.4, 1.6)
    return 0.35 * x / (np.max(np.abs(x)) + 1e-9)


def sfx_drawer(seed=87):
    n = int(1.2 * SR)
    t = _t(n)
    slide = bandpass(noise(n, seed), 200, 1600) * np.clip(1 - t / 0.8, 0, 1)
    thunk = np.sin(2 * np.pi * 120 * t) * np.exp(-t * 25)
    x = slide * 0.5 + np.roll(thunk, int(0.75 * SR)) * (t > 0.75)
    return 0.35 * x / (np.max(np.abs(x)) + 1e-9)


def sfx_sirens():
    n = int(12 * SR)
    t = _t(n)
    f = np.where((t % 1.4) < 0.7, 740.0, 590.0)
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    approach = np.clip(t / 10, 0, 1) ** 2
    x = reverb(lowpass(tone, 1500 + 2500 * approach[-1]) * approach, 0.55, 2.5)
    x = fade(x, 0.5, 1.5)
    return 0.35 * x / (np.max(np.abs(x)) + 1e-9)


SFX = {"impact": lambda: sfx_impact(0.9), "impact_low": lambda: sfx_impact(0.5, 88),
       "paper": sfx_paper, "tick_burst": sfx_tick_burst, "train": sfx_train,
       "pour": sfx_pour, "door": sfx_door, "drawer": sfx_drawer, "sirens": sfx_sirens,
       "silence_hit": lambda: sfx_impact(0.35, 89)}
