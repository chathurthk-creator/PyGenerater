"""New original score elements for the v2 cut (numpy synthesis: no samples, no third-party rights).
Builds on the v1 synth modules (synth_p2.py, synth_music_p1.py), which are imported unchanged."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "stage5"))
import synth_music_p1 as P1, synth_p2 as SY  # noqa: E402
SR = 48000
R = np.random.default_rng(712)
band, norm, reverb, T, env_ar = P1._fft_band, P1._norm, P1.reverb, SY.T, SY.env_ar


def glass(d, f=1567.98):
    """MC1: one cold, glassy tone (G6 with a faint 3:2 partial), slow tremolo, long air."""
    t = T(d); x = np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * 1.5 * t + .7) + .12 * np.sin(2 * np.pi * f * 2.01 * t)
    x *= (.8 + .2 * np.sin(2 * np.pi * .9 * t)) * env_ar(len(t), min(1.2, d / 3), min(1.5, d / 3))
    return norm(reverb(x, 3.0, .45, 6000)[:len(t)], .6)


def logo_sting2(d=2.0, hit=1.15):
    """The approved logo sting, compressed to 2 s: sub swell and shimmer into one soft, deep impact."""
    t = T(d); sub = np.sin(2 * np.pi * (36 + 8 * t / hit) * t) * np.clip(t / hit, 0, 1) ** 2 * (t < hit)
    sh = band(R.standard_normal(len(t)), 3500, 9000, 3); sh = sh / np.std(sh) * .16 * np.clip(t / hit, 0, 1) ** 2 * (t < hit + .05)
    sh += .05 * sum(np.sin(2 * np.pi * f * t) for f in (3135.96, 4186.0, 4698.6)) * np.clip(t / hit, 0, 1) * (t < hit + .05)
    imp = np.zeros(len(t)); bp = P1.bass_pulse(.95); s = int(hit * SR); imp[s:s + len(bp)] = bp[:len(t) - s]
    x = reverb(sub * .6 + sh + imp * .85, 2.4, .3, 3000)[:len(t)]
    return norm(x * np.clip((d - t) / .35, 0, 1), .85)


def heartbeat(d, bpm=58):
    """MC2: a slow low double-pulse, like a held breath (lub-dub on a 38-70 Hz drop)."""
    out = np.zeros(int(d * SR)); bp = P1.bass_pulse(.7); step = 60 / bpm; t = 0.0
    while t < d - .3:
        for dt, g in ((0, 1.0), (.28, .55)):
            s = int((t + dt) * SR); e = min(len(out), s + len(bp)); out[s:e] += bp[:e - s] * g
        t += step
    return norm(out, .8)


def clock_pulse(d, start=1.6, end=1.0):
    """MC4/MC8: a soft low tick-pulse whose interval tightens from start to end seconds."""
    out = np.zeros(int(d * SR)); bp = P1.bass_pulse(.5)[:int(.7 * SR)]; t = 0.0; k = 0
    while t < d - .3:
        s = int(t * SR); e = min(len(out), s + len(bp)); out[s:e] += bp[:e - s] * (.6 + .4 * t / d); k += 1
        t += start + (end - start) * (t / d)
    return norm(out, .8)


def accel_pulse(d, start=2.2, end=.7):
    out = np.zeros(int(d * SR)); bp = P1.bass_pulse(.85); t = .2
    while t < d - .15:
        s = int(t * SR); e = min(len(out), s + len(bp)); out[s:e] += bp[:e - s] * (.55 + .45 * t / d)
        t += start * (end / start) ** (t / d)
    return norm(out, .85)


def metal_tones(d, seed=3):
    """MC6: sparse inharmonic metallic overtones, far away (bowed-metal colour), irregular."""
    rr = np.random.default_rng(seed); out = np.zeros(int(d * SR)); t = 1.0
    while t < d - 2.0:
        n = int(3.5 * SR); tt = np.arange(n) / SR; f0 = rr.choice([311.1, 415.3, 466.2, 622.3])
        x = sum(np.sin(2 * np.pi * f0 * r * tt + rr.uniform(0, 6)) * a for r, a in ((1, 1), (2.76, .5), (5.40, .25), (8.93, .12)))
        x *= (1 - np.exp(-tt / .6)) * np.exp(-tt / 1.4)
        s = int(t * SR); e = min(len(out), s + n); out[s:e] += x[:e - s]; t += rr.uniform(2.6, 4.2)
    return norm(reverb(out, 3.5, .55, 4000)[:len(out)], .6)


def sting_312(d=4.0):
    """MC9, the 312th message: the horizon carrier swells out of nothing behind a reversed 'breath', meets a
    sub drop, and is cut. Distinctive: the only sound in the score built from the carrier at full width."""
    t = T(d); f = 1100.0
    car = (np.sin(2 * np.pi * f * t) + np.sin(2 * np.pi * (f + .4) * t + 1) + .5 * np.sin(2 * np.pi * f * 1.5 * t)
           + .35 * np.sin(2 * np.pi * (f / 2) * t)) * (np.clip(t / 1.6, 0, 1) ** 2)
    car *= .78 + .22 * (np.sin(2 * np.pi * 2.0 * t) > .6)
    nz = band(R.standard_normal(int(2.0 * SR)), 400, 6000, 2) * np.exp(-np.arange(int(2.0 * SR)) / SR / .5)
    breath = reverb(nz, 2.6, .9, 5000)[:int(2.0 * SR)][::-1] * .5      # reversed reverb swell into the reveal
    x = car * .55; x[:len(breath)] += breath[:len(x)]
    drop = np.sin(2 * np.pi * np.cumsum(60 * np.exp(-np.clip(t - 1.6, 0, None) / .9) + 24) / SR) * (t >= 1.6) * np.exp(-np.clip(t - 1.6, 0, None) / 1.6)
    x += drop * .9
    return norm(reverb(x, 2.0, .3, 5000)[:len(t)] * np.clip((d - t) / .25, 0, 1), .85)
