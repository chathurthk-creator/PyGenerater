"""v3 original sound for the 20 s branded opening (numpy synthesis: no samples, no third-party rights).
  intro_cue(15.0)   the CS VAULT intro: a slow build out of the dark, one deep impact as the shield locks (5.0 s),
                    a light-sweep shimmer, a warm swelling chord under the wordmark, a three-note gold chime on
                    'ORIGINALS' (9.6 s), a long sustain and a fade into near-silence. Restrained, no stock whooshes.
  headphone_air(5)  the headphone card: a wide, slow air swell over a faint warm low tone, no hit.
Timing marks are shared with render.py (INTRO_HIT, INTRO_SWEEP, INTRO_WORD, INTRO_ORIG, INTRO_OUT)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import synth_v2 as S2  # noqa: E402  (puts the v1 synth modules on the path)
import synth_music_p1 as P1, synth_p2 as SY  # noqa: E402
SR = 48000
R = np.random.default_rng(2026)
band, norm, reverb, T = P1._fft_band, P1._norm, P1.reverb, SY.T
INTRO_HIT, INTRO_SWEEP, INTRO_WORD, INTRO_ORIG, INTRO_SWEEP2, INTRO_OUT = 5.0, 5.6, 6.8, 9.6, 12.0, 13.6


def _place(out, x, t0, g=1.0):
    s = int(t0 * SR); e = min(len(out), s + len(x))
    if e > s: out[s:e] += x[:e - s] * g


def _tone(f, d, partials=((1, 1.0), (2, .35), (3, .15)), det=0.0015):
    t = T(d); return sum(a * (np.sin(2 * np.pi * f * k * t) + np.sin(2 * np.pi * f * k * (1 + det) * t + 1.3)) for k, a in partials)


def _bell(f, d=5.0):
    t = T(d); x = sum(a * np.sin(2 * np.pi * f * r * t + R.uniform(0, 6)) * np.exp(-t / (dd)) for r, a, dd in
                      ((1, 1.0, 2.6), (2.0, .45, 1.6), (2.76, .25, 1.0), (5.4, .1, .5)))
    x[:int(.004 * SR)] *= np.linspace(0, 1, int(.004 * SR)); return x


def intro_cue(d=15.0):
    t = T(d); n = len(t); out = np.zeros(n); hit = INTRO_HIT
    # 1. the build: a sub rising out of nothing, high air and a pale 'blue' tone cluster leaning into the hit
    up = np.clip(t / hit, 0, 1)
    sub = np.sin(2 * np.pi * np.cumsum(33 + 8 * up) / SR) * up ** 2.2 * (t < hit)
    air = band(R.standard_normal(n), 2500, 9000, 3); air = air / np.std(air) * .10 * up ** 2.5 * (t < hit + .03)
    cl = sum(_tone(f, d, ((1, 1),)) for f in (466.16, 622.25, 783.99)) * .05 * up ** 3 * (t < hit)
    nz = band(R.standard_normal(int(2.2 * SR)), 500, 7000, 2) * np.exp(-np.arange(int(2.2 * SR)) / SR / .6)
    breath = reverb(nz, 2.4, .9, 6000)[:int(2.2 * SR)][::-1] * .35        # reversed breath into the impact
    out += sub * .55 + air + cl; _place(out, breath, hit - 2.2)
    # 2. the impact: one deep, soft hit and a bright metallic bloom with a long tail
    _place(out, P1.bass_pulse(1.0), hit, .9)
    bloom = sum(_bell(f, 6.0) * a for f, a in ((155.56, .5), (311.13, .45), (466.16, .3), (932.33, .12)))
    _place(out, reverb(bloom, 4.5, .55, 5000), hit, .30)
    # 3. the light sweep: a narrow band of filtered air rising across the shield
    sw = band(R.standard_normal(int(1.6 * SR)), 1800, 8000, 3); ts = np.arange(len(sw)) / SR
    sw = sw / np.std(sw) * np.sin(np.pi * ts / 1.6) ** 2 * .07
    _place(out, sw, INTRO_SWEEP); _place(out, sw * .6, INTRO_SWEEP2)
    # 4. the wordmark: a warm Eb-major chord swells in and sustains (low-passed, slow detune)
    pd = INTRO_OUT - INTRO_WORD + 1.5; tp = T(pd)
    chord = sum(_tone(f, pd, ((1, 1), (2, .3), (3, .1)), .0025) * a for f, a in ((77.78, .55), (116.54, .45), (155.56, .5), (196.0, .35), (233.08, .25), (311.13, .18)))
    chord = band(chord, 40, 1800, 2) * np.clip(tp / 2.2, 0, 1) ** 1.6 * np.clip((pd - tp) / 1.8, 0, 1)
    _place(out, reverb(chord, 3.0, .4, 3000)[:len(tp)], INTRO_WORD, .16)
    # 5. 'ORIGINALS': three soft gold chimes (G5, Bb5, Eb6), then the chord holds
    for k, f in enumerate((783.99, 932.33, 1244.51)): _place(out, reverb(_bell(f, 4.0), 3.5, .5, 7000), INTRO_ORIG + k * .2, .09)
    # 6. the end: a slow fade into near-silence before the headphone card
    out *= np.clip((d - t) / (d - INTRO_OUT), 0, 1) ** 1.3
    out[:int(.05 * SR)] *= np.linspace(0, 1, int(.05 * SR))
    return norm(out, .85)


def headphone_air(d=5.0):
    t = T(d); n = len(t); env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    air = band(R.standard_normal(n), 300, 4500, 2); air = air / np.std(air) * .30 * (0.8 + 0.2 * np.sin(2 * np.pi * t / 4.0))
    tone = .45 * np.sin(2 * np.pi * 98 * t) + .22 * np.sin(2 * np.pi * 147 * t) + .1 * np.sin(2 * np.pi * 196.4 * t + .4)
    return norm(reverb((air + tone) * env, 2.0, .35, 4000)[:n] * np.clip((d - t) / .6, 0, 1), .7)
