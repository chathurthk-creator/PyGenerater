#!/usr/bin/env python3
"""
Synthesises every sound effect for the film from scratch (numpy only), so all SFX are original and
licence-free. Output: ../video/assets/sfx/*.wav (48 kHz, 24-bit mono). Deterministic (fixed seed).
These are first-version sounds; any of them can be swapped for a library recording with the same filename.
"""
import os

import numpy as np
import soundfile as sf

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "video", "assets", "sfx")
rng = np.random.default_rng(41)


def t(d):
    return np.arange(int(d * SR)) / SR


def db(x):
    return 10 ** (x / 20)


def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):  # small files only
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def fft_filter(x, lo=None, hi=None):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo:
        m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi:
        m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x))


def noise(d):
    return rng.standard_normal(int(d * SR))


def env_adsr(n, a=0.01, r=0.2):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def verb(x, mix=0.25, taps=((0.031, .6), (0.047, .5), (0.071, .4), (0.113, .3), (0.167, .2), (0.241, .12))):
    y = x.copy()
    tail = np.zeros(len(x) + int(0.3 * SR))
    tail[:len(x)] = x
    out = tail.copy()
    for d, g in taps:
        k = int(d * SR)
        out[k:] += tail[:len(tail) - k] * g * mix
    return out


def norm(x, peak_db):
    p = np.max(np.abs(x)) or 1
    return x * db(peak_db) / p


def save(name, x, peak=-6):
    x = norm(np.asarray(x, dtype=np.float64), peak)
    sf.write(os.path.join(OUT, name + ".wav"), x.astype(np.float32), SR, subtype="PCM_24")


def chime(f1, f2, d=1.3, stretch=1.0):
    tt = t(d * stretch)
    out = np.zeros_like(tt)
    for k, f in enumerate((f1, f2)):
        st = int(0.16 * k * stretch * SR)
        tk = tt[: len(tt) - st]
        tone = (np.sin(2 * np.pi * f * tk) + 0.25 * np.sin(2 * np.pi * f * 2.76 * tk) * np.exp(-tk * 6)
                + 0.12 * np.sin(2 * np.pi * f * 1.003 * tk))
        e = (1 - np.exp(-tk / 0.012)) * np.exp(-tk / (0.45 * stretch))
        out[st:] += tone * e
    return verb(out, 0.35)


def clicks(times, d, f_modes=(2100, 3400, 5200), decay=0.02, level=1.0):
    x = np.zeros(int(d * SR))
    for tm in times:
        s = int(tm * SR)
        n = int(0.06 * SR)
        tk = np.arange(n) / SR
        c = sum(np.sin(2 * np.pi * f * tk) * np.exp(-tk / (decay * (1 + j * .4))) for j, f in enumerate(f_modes))
        c += rng.standard_normal(n) * np.exp(-tk / 0.003) * 0.8
        x[s:s + n] += c[: len(x) - s] * level
    return x


def breathing(d, period):
    x = np.zeros(int(d * SR))
    tt = 0.2
    while tt < d - 0.5:
        for inhale, length, lvl in ((True, period * 0.38, 0.8), (False, period * 0.5, 1.0)):
            n = int(length * SR)
            s = int(tt * SR)
            if s + n > len(x):
                break
            e = np.sin(np.linspace(0, np.pi, n)) ** 1.5
            nz = fft_filter(rng.standard_normal(n), 250 if inhale else 180, 2200 if inhale else 1500)
            x[s:s + n] += nz * e * lvl
            tt += length + period * 0.06
    # helmet resonance: short comb
    k = int(0.0021 * SR)
    y = x.copy()
    y[k:] += 0.45 * x[:-k]
    return y


def main():
    os.makedirs(OUT, exist_ok=True)
    # --- station ambience
    d = 60
    tt = t(d)
    hum = sum(a * np.sin(2 * np.pi * f * tt + p) for f, a, p in ((50, 1, 0), (100, .5, 1), (150, .25, 2), (300, .06, 3)))
    vent = fft_filter(noise(d), 40, 420) * 3
    lfo = 1 + 0.08 * np.sin(2 * np.pi * 0.07 * tt)
    room = (hum * 0.35 + vent) * lfo
    fade = int(0.5 * SR)
    room[:fade] *= np.linspace(0, 1, fade)
    room[-fade:] *= np.linspace(1, 0, fade)
    save("room_tone_loop", room, -14)
    # --- storm ambience (airless: electronic, plasma-like)
    d = 24
    tt = t(d)
    base = fft_filter(noise(d), 60, 900)
    sweep = np.zeros(len(tt))
    for k in range(6):
        seg = fft_filter(noise(d), 300 + 250 * k, 600 + 400 * k)
        sweep += seg * (0.5 + 0.5 * np.sin(2 * np.pi * (0.05 + 0.03 * k) * tt + k))
    crack = np.zeros(len(tt))
    for s in rng.uniform(0.5, d - 0.5, 40):
        n = int(0.02 * SR)
        crack[int(s * SR): int(s * SR) + n] += rng.standard_normal(n) * np.exp(-np.arange(n) / (0.003 * SR)) * 3
    storm = base * 1.5 + sweep * 0.8 + fft_filter(crack, 800, 6000)
    storm *= env_adsr(len(storm), 2.0, 3.0)
    save("storm_ambience", storm, -8)
    # --- electrical flicker + power down
    d = 3
    tt = t(d)
    buzz = np.zeros(len(tt))
    for s, ln in ((0.1, .35), (0.7, .2), (1.15, .55)):
        a, b = int(s * SR), int((s + ln) * SR)
        seg = tt[: b - a]
        bz = np.sign(np.sin(2 * np.pi * 100 * seg)) * 0.4 + np.sin(2 * np.pi * 200 * seg) * 0.3
        bz += rng.standard_normal(b - a) * 0.4 * (rng.random(b - a) > 0.97)
        buzz[a:b] += fft_filter(bz, 80, 5000) * env_adsr(b - a, 0.005, 0.03)
    save("electrical_flicker", buzz, -6)
    d = 2.6
    tt = t(d)
    f = 110 * np.exp(-tt * 1.4) + 28
    pd = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 1.1)
    thud = np.sin(2 * np.pi * 42 * tt) * np.exp(-tt / 0.18)
    save("power_down", pd + thud * 1.2, -4)
    # --- radio static
    d = 1.6
    st = fft_filter(noise(d), 300, 4500) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 13 * t(d))))
    st *= env_adsr(len(st), 0.004, 0.5)
    save("static_burst", st, -3)
    d = 14
    tt = t(d)
    bed = fft_filter(noise(d), 400, 3800) * 0.35
    for s in np.arange(0.2, d - 1.2, 1.7):
        n = int(1.1 * SR)
        a = int(s * SR)
        seg = fft_filter(rng.standard_normal(n), 600, 3000) * env_adsr(n, 0.01, 0.6)
        carrier = np.sin(2 * np.pi * (700 + 30 * np.sin(2 * np.pi * 6 * np.arange(n) / SR)) * np.arange(n) / SR)
        bed[a:a + n] += seg * 0.8 + carrier * 0.15 * env_adsr(n, 0.05, 0.6)
    bed *= env_adsr(len(bed), 0.01, 0.4)
    save("static_bed", bed, -5)
    # --- HALO chimes
    save("halo_chime", chime(659.3, 987.8), -10)
    save("halo_chime_low", chime(659.3 * 0.667, 987.8 * 0.667, stretch=1.7), -10)
    save("halo_chime_soft", fft_filter(chime(659.3, 987.8, stretch=1.3), None, 3500), -16)
    # --- message tones
    d = 0.7
    x = np.zeros(int(d * SR))
    for k, (s, f) in enumerate(((0, 1175), (0.12, 1397), (0.24, 1760))):
        n = int(0.11 * SR)
        tk = np.arange(n) / SR
        x[int(s * SR): int(s * SR) + n] += np.sin(2 * np.pi * f * tk) * np.exp(-tk / 0.05)
    save("msg_incoming_station", verb(x, 0.2), -12)
    d = 1.4
    tt = t(d)
    f = 1400 * np.exp(-tt * 1.8) + 300
    out = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 2.2)
    out += fft_filter(noise(d), 1000, 6000) * 0.08 * np.exp(-tt * 3)
    save("msg_outgoing", out, -12)
    d = 2.2
    tt = t(d)
    warble = (np.sin(2 * np.pi * (880 + 40 * np.sin(2 * np.pi * 7 * tt)) * tt) * 0.6
              + np.sin(2 * np.pi * (1320 + 30 * np.sin(2 * np.pi * 5 * tt)) * tt) * 0.4)
    warble = np.round(warble * 12) / 12  # bit-crush
    warble += fft_filter(noise(d), 500, 5000) * 0.25
    save("earth_incoming_distorted", warble * env_adsr(len(tt), 0.05, 0.6), -9)
    # --- clock tick and heartbeat-like sub pulse
    d = 60
    x = clicks(np.arange(0.5, d, 1.0), d, f_modes=(1800, 2600), decay=0.006, level=0.5)
    save("tick_loop", fft_filter(x, 500, 5000), -20)
    d = 12
    x = np.zeros(int(d * SR))
    for s in np.arange(0.3, d - 1, 1.25):
        for off, g in ((0, 1.0), (0.28, 0.6)):
            n = int(0.35 * SR)
            tk = np.arange(n) / SR
            a = int((s + off) * SR)
            x[a:a + n] += np.sin(2 * np.pi * 46 * tk) * np.exp(-tk / 0.09) * g
    save("sub_pulse", x, -6)
    # --- keyboard, tablet, scroll
    times = np.cumsum(rng.uniform(0.08, 0.22, 30))
    save("keys_typing", clicks(times[times < 5.5], 6, f_modes=(1900, 3100, 4500), decay=0.008, level=0.6), -10)
    save("key_press_single", clicks([0.05], 0.4, f_modes=(1500, 2900), decay=0.012), -10)
    save("key_taps_two", clicks([0.05, 0.42], 0.8, f_modes=(1500, 2900), decay=0.012), -10)
    save("tablet_tap", fft_filter(clicks([0.02], 0.2, f_modes=(900, 1600), decay=0.004), 300, 4000), -14)
    save("scroll_ticks", clicks(np.arange(0.05, 2.4, 0.07), 2.5, f_modes=(3000,), decay=0.002, level=0.3), -18)
    # --- printer (stepper whine + rhythm)
    d = 12
    tt = t(d)
    step_f = np.repeat(rng.choice([380, 455, 510, 600], int(d * 6)), SR // 6)[: len(tt)]
    whine = np.sign(np.sin(2 * np.pi * np.cumsum(step_f) / SR)) * 0.15 + np.sin(2 * np.pi * np.cumsum(step_f * 2) / SR) * 0.1
    rhythm = clicks(np.arange(0.1, d, 0.333), d, f_modes=(1200, 2400), decay=0.006, level=0.25)
    save("printer_loop", fft_filter(whine, 150, 3000) + rhythm + fft_filter(noise(d), 80, 600) * 0.2, -14)
    # --- suit breathing
    save("suit_breathing_slow", fft_filter(breathing(14, 3.6), 120, 3000), -12)
    save("suit_breathing_fast", fft_filter(breathing(9, 2.2), 120, 3000), -10)
    # --- metal work
    save("metal_ratchet", clicks(np.arange(0.05, 1.6, 0.11), 2.0, f_modes=(2300, 3700, 5600), decay=0.02), -8)
    save("tether_clink", clicks([0.02, 0.19], 1.2, f_modes=(2950, 4610, 7020), decay=0.12), -10)
    gear = clicks([0.02], 1.0, f_modes=(1100, 2650, 3900), decay=0.15)
    gear += np.sin(2 * np.pi * 70 * t(1.0)) * np.exp(-t(1.0) / 0.08)
    save("gear_clunk", gear, -6)
    d = 7
    tt = t(d)
    f = 180 + 240 * np.clip(tt / 5, 0, 1)
    motor = (np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.2 + np.sin(2 * np.pi * np.cumsum(f * 2) / SR) * 0.2)
    motor *= 1 + 0.15 * np.sin(2 * np.pi * 9 * tt)
    save("dish_motor_whine", fft_filter(motor, 120, 2500) * env_adsr(len(tt), 0.6, 0.8), -10)
    save("helmet_clunk", fft_filter(clicks([0.02], 1.0, f_modes=(420, 980, 1700), decay=0.09), 60, 4000), -8)
    # --- small foley
    d = 1.2
    x = np.zeros(int(d * SR))
    for s, ln in ((0.05, .32), (0.45, .28), (0.8, .3)):
        n = int(ln * SR)
        x[int(s * SR): int(s * SR) + n] += fft_filter(rng.standard_normal(n), 2500, 7000) * np.sin(np.linspace(0, np.pi, n))
    save("pencil_scratch", x, -16)
    save("kettle_click", clicks([0.02], 0.3, f_modes=(1700, 3300), decay=0.006), -12)
    mug = clicks([0.02], 0.6, f_modes=(1650, 2800, 4400), decay=0.05) + np.sin(2 * np.pi * 120 * t(0.6)) * np.exp(-t(0.6) / 0.03)
    save("mug_down", mug, -12)
    chess = clicks([0.02], 0.4, f_modes=(950, 2100), decay=0.01) + np.sin(2 * np.pi * 180 * t(0.4)) * np.exp(-t(0.4) / 0.02)
    save("chess_piece", chess, -12)
    save("paper_rustle", fft_filter(noise(1.0), 1500, 8000) * (rng.random(int(SR)) ** 3) * env_adsr(SR, 0.1, 0.3), -20)
    d = 2.2
    ex = fft_filter(noise(d), 200, 1800) * np.sin(np.linspace(0, np.pi, int(d * SR))) ** 2
    save("exhale", ex, -16)
    print("SFX written to", os.path.abspath(OUT))


if __name__ == "__main__":
    main()
