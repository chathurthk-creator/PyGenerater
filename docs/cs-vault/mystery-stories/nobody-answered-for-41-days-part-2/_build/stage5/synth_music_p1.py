#!/usr/bin/env python3
"""
Original score layers for v2, synthesised from scratch with numpy (no samples, no licence needed).

  bed(n)            haunting sci-fi ambience: slow-breathing filtered air + a sub hum (unpitched enough to sit
                    under any of the four Pixabay tracks without clashing)
  bass_pulse()      a cinematic low 'heartbeat' hit (pitch-dropping sine + soft body)
  riser(sec)        a filtered-noise swell that builds into a reveal
  swell(sec)        a short, soft air swell for transitions
  piano_phrase(...) a soft felt-piano phrase (additive partials, hammer noise, synthetic hall reverb)
All functions return float32 mono arrays at 48 kHz, peak-normalised to about -1 dBFS unless noted.
"""
import numpy as np

SR = 48000
RNG = np.random.default_rng(41)


def _norm(x, peak=0.89):
    m = np.max(np.abs(x)) or 1.0
    return (x / m * peak).astype(np.float32)


def _onepole_lp(x, fc):
    """One-pole low-pass; fc may be an array (time-varying)."""
    a = np.exp(-2 * np.pi * np.asarray(fc, dtype=np.float64) / SR)
    y = np.empty_like(x, dtype=np.float64)
    acc = 0.0
    if np.ndim(a) == 0:
        a = np.full(len(x), float(a))
    for i in range(len(x)):
        acc = a[i] * acc + (1 - a[i]) * x[i]
        y[i] = acc
    return y


def _fft_band(x, lo, hi, slope=4):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-9
    h = 1 / np.sqrt(1 + (lo / f) ** (2 * slope)) / np.sqrt(1 + (f / hi) ** (2 * slope))
    return np.fft.irfft(X * h, len(x))


def reverb(x, seconds=2.8, wet=0.45, tone=3500):
    """Synthetic hall: exponentially decaying, darkened noise impulse response (stereo-decorrelated mono)."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = RNG.standard_normal(n) * np.exp(-6.9 * t / seconds)
    ir = _fft_band(ir, 120, tone, 2)
    ir[: int(0.012 * SR)] = 0  # pre-delay
    ir /= np.sqrt(np.sum(ir ** 2))
    L = len(x) + n
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)
    out = np.zeros(L)
    out[: len(x)] += x * (1 - wet)
    out += y * wet * 3.0
    return out


def bed(seconds):
    """Haunting station ambience: two layers of slowly 'breathing' band-limited air plus a 41 Hz hum."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    air = _fft_band(RNG.standard_normal(n), 180, 900, 3)
    air *= 0.55 + 0.45 * np.sin(2 * np.pi * t / 11.0) ** 2          # slow breath (11 s)
    hiss = _fft_band(RNG.standard_normal(n), 2500, 7000, 3)
    hiss *= 0.15 * (0.6 + 0.4 * np.sin(2 * np.pi * t / 7.3 + 1.0))
    hum = 0.9 * np.sin(2 * np.pi * 41 * t) + 0.25 * np.sin(2 * np.pi * 82.3 * t)
    hum *= 0.7 + 0.3 * np.sin(2 * np.pi * t / 5.1)
    x = air / np.std(air) * 0.5 + hiss / (np.std(hiss) + 1e-9) * 0.12 + hum * 0.22
    return _norm(x, 0.5)


def bass_pulse(strength=1.0):
    """Cinematic low hit: a sine that drops from 70 to 38 Hz, a soft knock on top, ~1.4 s tail."""
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = 38 + 32 * np.exp(-t / 0.06)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-t / 0.42)
    knock = _fft_band(RNG.standard_normal(n), 60, 400, 2) * np.exp(-t / 0.018) * 0.15
    x = (body + knock) * strength
    x[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    return _norm(x, 0.89 * strength)


def riser(seconds):
    """Filtered noise swell with a rising band and a low rumble, ending at full level (cut it on the hit)."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    env = (t / seconds) ** 2.2
    noise = RNG.standard_normal(n)
    fc = 300 + 5200 * (t / seconds) ** 2
    y = _onepole_lp(noise, fc) - _onepole_lp(noise, fc * 0.35)
    rumble = np.sin(2 * np.pi * np.cumsum(35 + 25 * t / seconds) / SR) * 0.6
    x = (y / (np.std(y) + 1e-9) * 0.5 + rumble) * env
    return _norm(x, 0.8)


def swell(seconds=2.2):
    """Soft air swell for transitions: in and out, no hit."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    env = np.sin(np.pi * t / seconds) ** 2
    x = _fft_band(RNG.standard_normal(n), 250, 2400, 2) * env
    return _norm(x, 0.6)


def _piano_note(freq, seconds, vel=0.7):
    n = int(seconds * SR)
    t = np.arange(n) / SR
    B = 0.0004  # string inharmonicity
    x = np.zeros(n)
    for k in range(1, 11):
        fk = freq * k * np.sqrt(1 + B * k * k)
        if fk > 9000:
            break
        amp = (1.0 / k ** 1.25) * (vel ** (0.5 + 0.15 * k))
        dec = 2.8 / (1 + 0.35 * (k - 1)) * (220 / freq) ** 0.3
        x += amp * np.sin(2 * np.pi * fk * t + RNG.uniform(0, 6.28)) * np.exp(-t / dec)
    # two slightly detuned strings: slow beating gives the felt-piano warmth
    x += 0.35 * np.sin(2 * np.pi * freq * 1.0012 * t) * np.exp(-t / 2.6)
    hammer = _fft_band(RNG.standard_normal(n), 400, 3000, 2) * np.exp(-t / 0.008) * 0.05
    x = x + hammer
    a = int(0.006 * SR)
    x[:a] *= np.linspace(0, 1, a)
    r = int(0.4 * SR)
    x[-r:] *= np.linspace(1, 0, r)
    return x


def card_air(seconds=3.0):
    """Headphone card: a soft stereo-feeling air swell over a faint, warm low tone (no hit)."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / seconds, 0, 1)) ** 1.5
    air = _fft_band(RNG.standard_normal(n), 400, 5000, 2)
    air = air / np.std(air) * 0.35
    tone = 0.5 * np.sin(2 * np.pi * 98 * t) + 0.25 * np.sin(2 * np.pi * 147 * t) + 0.12 * np.sin(2 * np.pi * 196.4 * t)
    return _norm((air + tone) * env, 0.7)


def haunt(seconds=6.0):
    """End screen: a slow, unresolved low drone (Eb + A, a tritone) with beating, a faint high whistle
    and a reversed-reverb breath rising into the title. Haunting, curious, no jump scare."""
    n = int(seconds * SR)
    t = np.arange(n) / SR
    drone = (np.sin(2 * np.pi * 77.78 * t) + np.sin(2 * np.pi * 78.2 * t) + 0.6 * np.sin(2 * np.pi * 110.0 * t)
             + 0.35 * np.sin(2 * np.pi * 155.56 * t + 0.5 * np.sin(2 * np.pi * 0.3 * t)))
    whistle = 0.06 * np.sin(2 * np.pi * (1244.5 + 6 * np.sin(2 * np.pi * 0.5 * t)) * t)
    breath = _fft_band(RNG.standard_normal(n), 300, 3000, 2)
    breath = breath / np.std(breath) * 0.25 * np.clip(t / 2.0, 0, 1) ** 3 * (t < 2.2)
    breath = reverb(breath, 2.5, 0.8)[:n]
    env = np.minimum(1, t / 1.2) * np.minimum(1, (seconds - t) / 1.8)
    return _norm((drone * 0.4 + whistle + breath) * np.clip(env, 0, 1), 0.75)


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def piano_phrase(notes, total_seconds):
    """notes: list of (time_s, midi_note or [chord], duration_s, velocity). Returns a reverberant mono phrase."""
    n = int(total_seconds * SR)
    x = np.zeros(n)
    for t0, m, d, v in notes:
        for mm in (m if isinstance(m, (list, tuple)) else [m]):
            nt = _piano_note(midi(mm), d, v)
            s = int(t0 * SR)
            e = min(n, s + len(nt))
            x[s:e] += nt[: e - s]
    x = _fft_band(x, 60, 5500, 2)  # felt: soften the top
    y = reverb(x, 3.2, 0.5, 3000)[:n]
    return _norm(y, 0.85)


# The ending motif, in E-flat to sit on Cold Orbit's outro (its notes centre on Eb / Bb / Ab / G).
# Bar 1: Bb  G  F  Eb (over Eb); bar 2: Ab-chord colour, G, Eb; final: a held Eb-major chord, low.
ENDING_NOTES = [
    (0.0, [51, 58], 5.0, 0.45), (0.6, 70, 2.5, 0.55), (2.0, 67, 2.5, 0.5), (3.4, 65, 2.5, 0.48), (4.8, 63, 4.0, 0.5),
    (8.0, [44, 56, 60], 5.0, 0.42), (8.7, 68, 2.4, 0.5), (10.0, 67, 2.6, 0.46), (11.6, 63, 4.5, 0.44),
    (15.5, [39, 51, 55, 58], 8.0, 0.4), (16.4, 70, 6.0, 0.32),
]


if __name__ == "__main__":
    import soundfile as sf
    import os
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render", "audio", "synth_preview")
    os.makedirs(d, exist_ok=True)
    sf.write(os.path.join(d, "bed.wav"), bed(20), SR)
    sf.write(os.path.join(d, "bass_pulse.wav"), bass_pulse(), SR)
    sf.write(os.path.join(d, "riser.wav"), riser(4), SR)
    sf.write(os.path.join(d, "swell.wav"), swell(), SR)
    sf.write(os.path.join(d, "piano_ending.wav"), piano_phrase(ENDING_NOTES, 26), SR)
    print("previews in", d)
