#!/usr/bin/env python3
"""
Original score and synthesised sound design for "Before the Hill Stations".
Everything here is generated from scratch with numpy: no samples, no third-party recordings,
no licence or Content ID exposure. Written for CS VAULT; the channel owns it outright.

Design (follows the music intensity map in 01_research_and_direction.md):
  cold open  wind, a distant bell, a low D drone; drop out for the silence after "hereafter"
  ch1        warm, open D-dorian pads, soft wooden plucks (never imitating Toda music)
  ch2        a light pulse enters
  ch3        cooler bed, slow bass pulses; a low hit on "users"
  ch4        ostinato that builds to the refusal, near-silence after the 1837 card, low strings
  ch5        held tension, music cut on the silence before "Not their right", then one low hit
  ch6        rising progression into the 15 s map beat, then release
  ch7        felt piano and strings, a final held silence; end screen: a curious drone
Usage: python3 score.py <voice>  ->  render/audio/MUSIC_<voice>.wav, SFX_<voice>.wav (48 kHz stereo float)
"""
import json, os, sys
import numpy as np
import soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import brand as BR

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RNG = np.random.default_rng(1836)


def midi(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def band(x, lo, hi, slope=3):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR) + 1e-9
    h = 1 / np.sqrt(1 + (lo / f) ** (2 * slope)) / np.sqrt(1 + (f / hi) ** (2 * slope))
    return np.fft.irfft(X * h, len(x))


def env_adsr(n, a, r, sustain=1.0):
    e = np.full(n, sustain)
    na, nr = min(n, int(a * SR)), min(n, int(r * SR))
    if na: e[:na] = np.linspace(0, sustain, na) ** 1.5
    if nr: e[-nr:] *= np.linspace(1, 0, nr) ** 1.3
    return e


def make_ir(seconds, seed, tone=4200):
    r = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    ir = r.standard_normal(n) * np.exp(-6.9 * t / seconds)
    ir = band(ir, 150, tone, 2)
    ir[: int(0.02 * SR)] = 0
    return ir / np.sqrt(np.sum(ir ** 2))


IR_L, IR_R = make_ir(3.6, 1), make_ir(3.6, 2)


def reverb_st(x, wet=0.4):
    L = len(x) + len(IR_L)
    X = np.fft.rfft(x, L)
    yl = np.fft.irfft(X * np.fft.rfft(IR_L, L), L)[: len(x)]
    yr = np.fft.irfft(X * np.fft.rfft(IR_R, L), L)[: len(x)]
    return np.stack([x * (1 - wet) + yl * wet * 2.2, x * (1 - wet) + yr * wet * 2.2], 1)


def pad(freqs, dur, bright=1800, detune=0.004, attack=2.5, release=3.0, vib=0.0):
    """Warm analog-style pad: detuned additive saws, softened, slow movement."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for f0 in freqs:
        for d in (-detune, detune):
            f = f0 * (1 + d)
            ph = 2 * np.pi * f * t + RNG.uniform(0, 6.28)
            if vib:
                ph += vib * np.sin(2 * np.pi * 5.1 * t) * f / 400
            for k in range(1, 7):
                if f * k > bright * 2.0: break
                x += np.sin(ph * k) / k * np.exp(-(f * k) / bright)
    x *= (0.85 + 0.15 * np.sin(2 * np.pi * t / 7.3 + RNG.uniform(0, 6)))
    return x * env_adsr(n, attack, release) / (len(freqs) * 2)


def pluck(f, dur=2.2, vel=0.6):
    """Soft wooden mallet: inharmonic partials with a quick decay."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.9) + 0.35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / 0.18)
         + 0.12 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t / 0.05))
    x[: int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    return x * vel


def bass(f, dur=1.6, vel=0.8):
    n = int(dur * SR); t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t / 0.55)
    x[: int(0.01 * SR)] *= np.linspace(0, 1, int(0.01 * SR))
    return x * vel


def low_hit(strength=1.0):
    n = int(2.2 * SR); t = np.arange(n) / SR
    f = 36 + 30 * np.exp(-t / 0.07)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.6)
    knock = band(RNG.standard_normal(n), 50, 500, 2) * np.exp(-t / 0.02) * 0.2
    x = body + knock
    x[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    return x * strength


def riser(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    x = band(RNG.standard_normal(n), 300, 3500, 2) * (t / dur) ** 2.4
    x += np.sin(2 * np.pi * np.cumsum(40 + 30 * t / dur) / SR) * (t / dur) ** 2 * 0.5
    return x / (np.max(np.abs(x)) + 1e-9) * 0.6


def piano_note(freq, dur, vel=0.6):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 10):
        fk = freq * k * np.sqrt(1 + 0.0004 * k * k)
        if fk > 8000: break
        dec = 2.6 / (1 + 0.35 * (k - 1)) * (220 / freq) ** 0.3
        x += (1 / k ** 1.3) * vel ** (0.5 + 0.15 * k) * np.sin(2 * np.pi * fk * t + RNG.uniform(0, 6)) * np.exp(-t / dec)
    x += 0.3 * np.sin(2 * np.pi * freq * 1.0011 * t) * np.exp(-t / 2.4)
    x[: int(0.005 * SR)] *= np.linspace(0, 1, int(0.005 * SR))
    x[-int(0.3 * SR):] *= np.linspace(1, 0, int(0.3 * SR))
    return x


def wind(dur, seed=0):
    r = np.random.default_rng(seed)
    n = int(dur * SR); t = np.arange(n) / SR
    a = band(r.standard_normal(n), 120, 700, 2)
    b = band(r.standard_normal(n), 500, 2600, 2)
    ma = 0.6 + 0.4 * np.sin(2 * np.pi * t / 9.0 + 1) * np.sin(2 * np.pi * t / 3.7)
    mb = 0.3 + 0.3 * np.sin(2 * np.pi * t / 6.1) ** 2
    x = a / a.std() * ma + 0.35 * b / b.std() * mb
    return x / np.max(np.abs(x))


def bell(f=880.0, dur=4.0, vel=0.5):
    """A small, distant metal bell (inharmonic partials)."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for ratio, amp, d in ((1.0, 1.0, 1.4), (2.76, 0.5, 0.8), (5.40, 0.25, 0.4), (8.93, 0.12, 0.25)):
        x += amp * np.sin(2 * np.pi * f * ratio * t) * np.exp(-t / d)
    x[: int(0.002 * SR)] *= np.linspace(0, 1, int(0.002 * SR))
    return band(x, 300, 5000) * vel


class Track:
    def __init__(self, n):
        self.x = np.zeros(n)

    def add(self, sig, t0, gain=1.0):
        s = int(t0 * SR)
        if s >= len(self.x) or s + len(sig) <= 0: return
        if s < 0: sig = sig[-s:]; s = 0
        e = min(len(self.x), s + len(sig))
        self.x[s:e] += sig[: e - s] * gain


D = 50  # D3
CH = {  # chord tables (midi)
    "Dm9": [38, 50, 57, 60, 64, 65], "Gadd9/D": [38, 50, 55, 59, 62, 69], "Bbmaj7": [34, 46, 53, 57, 62],
    "F": [41, 48, 53, 57, 60], "C": [36, 48, 52, 55, 60], "Dm": [38, 50, 53, 57, 62], "Am": [45, 52, 57, 60, 64],
    "Eb/D": [38, 51, 55, 58, 63], "Gm/D": [38, 50, 55, 58, 62], "Bb": [34, 46, 50, 53, 58], "Dsus": [38, 50, 55, 57, 62],
}


def chord_bed(track, t0, t1, prog, seg=8.0, gain=1.0, bright=1600, vib=0.0):
    t = t0; i = 0
    while t < t1 - 0.5:
        d = min(seg + 3.0, t1 - t + 2.5)
        ch = CH[prog[i % len(prog)]]
        track.add(pad([midi(m) for m in ch], d, bright=bright, vib=vib, attack=2.2, release=3.0), t, gain)
        t += seg; i += 1


# ----------------------------------------------------------------------------- DARK FILES sound design
def whoosh(dur, rise=True, lo=200, hi=5000):
    """Noise through a band-pass whose centre sweeps up (rise) or down; state-variable filter, no block edges."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = RNG.standard_normal(n)
    u = t / dur if rise else 1 - t / dur
    fc = lo * (hi / lo) ** u
    f = 2 * np.sin(np.pi * np.minimum(fc, SR / 6) / SR)
    q = 0.7
    low = band_ = 0.0
    y = np.empty(n)
    for i in range(n):
        hp = x[i] - low - q * band_
        band_ += f[i] * hp
        low += f[i] * band_
        y[i] = band_
    env = (t / dur) ** 2.2 if rise else np.exp(-t / (dur / 4)) * np.minimum(1, t / 0.02)
    y = y * env
    y[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))
    return y / (np.max(np.abs(y)) + 1e-9)


def sub_boom(strength=1.0, dur=3.0):
    n = int(dur * SR); t = np.arange(n) / SR
    f = 30 + 34 * np.exp(-t / 0.12)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.9)
    x += band(RNG.standard_normal(n), 40, 260, 2) * np.exp(-t / 0.08) * 0.35
    x[: int(0.003 * SR)] *= np.linspace(0, 1, int(0.003 * SR))
    return x / np.max(np.abs(x)) * strength


def shimmer(dur=3.2, f0=1318.5):
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.zeros(n)
    for ratio, amp, d in ((1.0, 1.0, 1.8), (1.5, 0.6, 1.4), (2.0, 0.45, 1.1), (3.01, 0.25, 0.7), (4.2, 0.12, 0.5)):
        x += amp * np.sin(2 * np.pi * f0 * ratio * t + RNG.uniform(0, 6)) * np.exp(-t / d) * (1 + 0.15 * np.sin(2 * np.pi * 5.5 * t))
    x *= np.minimum(1, t / 0.04)
    return band(x, 600, 9000, 2) / (np.max(np.abs(x)) + 1e-9)


def click(seed):
    r = np.random.default_rng(seed)
    n = int(0.06 * SR); t = np.arange(n) / SR
    x = band(r.standard_normal(n), 1800, 7000, 2) * np.exp(-t / 0.004) * 0.8
    x += np.sin(2 * np.pi * (180 + r.uniform(-20, 20)) * t) * np.exp(-t / 0.012) * 0.5
    return x


def pan(x, p):
    """p: -1 left .. +1 right (scalar or array); equal-power."""
    a = (np.asarray(p) + 1) * np.pi / 4
    return np.stack([x * np.cos(a), x * np.sin(a)], -1)


def design_track(tl, N):
    out = np.zeros((N, 2))
    def put(sig2, t0, gain=1.0):
        s_ = int(t0 * SR); e = min(N, s_ + len(sig2))
        if s_ < N: out[s_:e] += sig2[: e - s_] * gain

    def logo_sound(t0):
        put(pan(whoosh(BR.T_IMPACT + 0.05, True, 150, 4000), 0.0), t0 + 0.0, 0.45)
        b = sub_boom(1.0); put(pan(b, 0.0), t0 + BR.T_IMPACT, 0.95)
        sh = shimmer(3.2); put(pan(sh, -0.25), t0 + BR.T_IMPACT + 0.02, 0.22); put(pan(shimmer(3.0, 1975.5), 0.3), t0 + BR.T_IMPACT + 0.05, 0.12)
        sw = whoosh(1.1, True, 2500, 9000); swp = np.linspace(-0.7, 0.7, len(sw))
        put(pan(sw, swp), t0 + BR.T_SWEEP0 + 0.15, 0.10)       # the light sweep, left to right
    shots = tl["shots"]
    for s_ in shots:
        a, t0, t1 = s_["a"], s_["t0"], s_["t1"]
        if a == "g:logo_intro":
            logo_sound(t0)
        elif a == "g:outro":
            logo_sound(t0)
        elif a == "g:headphones":
            # a soft two-note cue that travels from the left ear to the right: you hear why headphones help
            for k, (f, dt) in enumerate(((659.25, 0.35), (987.77, 0.75))):
                n = int(2.4 * SR); tt = np.arange(n) / SR
                x = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt)) * np.exp(-tt / 0.9) * np.minimum(1, tt / 0.01)
                put(pan(x, np.linspace(-0.8 + 1.2 * k, -0.2 + 1.0 * k, n)), t0 + dt, 0.10)
        elif a == "g:series":
            sw = whoosh(1.5, True, 100, 3000)
            put(pan(sw, 0.0), t0 + 0.05, 0.25)
            put(pan(sub_boom(0.8, 3.5), 0.0), t0 + 1.45, 0.7)
            put(pan(shimmer(3.0, 880.0), 0.0), t0 + 1.47, 0.08)
        elif a.startswith("g:chapter:"):
            c = int(a.split(":")[2])
            put(pan(whoosh(0.7, False, 4000, 300), 0.0), t0 - 0.15, 0.16)        # transition breath
            title = BR_TITLE(c)
            for k, ch in enumerate(title):
                if ch != " ":
                    put(pan(click(k + 31 * c), (k / max(1, len(title) - 1) - 0.5) * 0.5), t0 + BR.chapter_type(k), 0.22)
    # a little room for the design sounds
    L = reverb_st(out[:, 0], 0.25)[:, 0]; R = reverb_st(out[:, 1], 0.25)[:, 1]
    st = np.stack([L, R], -1)
    return st / (np.max(np.abs(st)) + 1e-9) * 0.9


def BR_TITLE(c):
    sys.path.insert(0, HERE)
    import edit_spec as E
    return E.CHAPTER_CARDS[c][0]


def main():
    voice = sys.argv[1] if len(sys.argv) > 1 else "hm_omega"
    tl = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    total = tl["total"]
    N = int((total + 4) * SR)
    vox = {v["block"]: v for v in tl["vox"]}
    chs = {c["ch"]: c for c in tl["chapters"]}
    bs = lambda b: vox[b]["t0"]          # block start
    be = lambda b: vox[b]["t1"]          # block end
    music, sfx = Track(N), Track(N)
    cues = []

    # ---------- cold open
    c0 = chs[0]
    h0 = c0["t0"]                         # start of the hook
    sfx.add(wind(c0["t1"] - h0 + 2, 1) * env_adsr(int((c0["t1"] - h0 + 2) * SR), 1.5, 3.0), h0 - 0.6, 0.30)
    for tb in (1.0, 9.5, 21.0):
        sfx.add(bell(1046.5, 4.0, 0.25), h0 + tb, 1.0)
    drone_end = be("0.02") + 0.3
    dr = pad([midi(26), midi(38), midi(45)], drone_end - h0 + 1.5, bright=500, attack=2.0, release=1.6)
    music.add(dr, h0, 1.0)
    # suspense under the hook: a slow, low double pulse (like a held breath), out before the 1837 silence
    t = bs("0.00") + 0.4
    while t < be("0.02") - 1.0:
        music.add(low_hit(0.55), t, 0.55); music.add(low_hit(0.35), t + 0.32, 0.45)
        t += 2.4
    # a thin high tension tone that rises under "refused the money"
    n = int((be("0.02") - bs("0.01")) * SR); tt0 = np.arange(n) / SR
    ten = (np.sin(2 * np.pi * midi(81) * tt0) + 0.6 * np.sin(2 * np.pi * midi(81) * 1.006 * tt0)) * (tt0 / tt0[-1]) ** 2 * 0.05
    ten[-int(0.25 * SR):] *= np.linspace(1, 0, int(0.25 * SR))
    music.add(ten, bs("0.01"), 1.0)
    # silence ~1.2 s after "hereafter" card starts, then the bed returns under "The land at the centre..."
    music.add(pad([midi(m) for m in CH["Dm9"]], be("0.04") - bs("0.03") + 2.5, bright=1200, attack=1.5, release=2.0), bs("0.03") - 0.6, 0.8)
    cues.append(("cold open drone, wind, bell", 0.0))

    # ---------- ch1 warm, open
    c = chs[1]
    chord_bed(music, c["t0"], c["t1"], ["Dm9", "Gadd9/D", "Bbmaj7", "F"], 9.0, 0.9, 1500)
    pent = [62, 64, 65, 69, 72, 74, 76]  # D dorian colours
    t = c["t0"] + 4.0
    while t < c["t1"] - 3:
        if not (bs("1.08") - 1 < t < be("1.09") + 0.5):  # thin out for "the record falls silent"
            music.add(pluck(midi(int(RNG.choice(pent))), 2.4, 0.18), t, 1.0)
        t += float(RNG.choice([1.5, 2.25, 3.0]))
    cues.append(("ch1 warm pads + wooden plucks", c["t0"]))

    # ---------- ch2 light pulse
    c = chs[2]
    chord_bed(music, c["t0"], c["t1"], ["Dm", "Bbmaj7", "F", "C"], 8.0, 0.75, 1700)
    beat = 60 / 84
    t = c["t0"] + 3.4
    k = 0
    while t < c["t1"] - 1:
        root = [38, 34, 41, 36][int((t - c["t0"]) // 8.0) % 4]
        music.add(bass(midi(root + 12), 0.9, 0.22 if k % 2 == 0 else 0.12), t, 1.0)
        if k % 4 == 2: music.add(pluck(midi(root + 24 + 7), 1.6, 0.1), t, 1.0)
        t += beat; k += 1
    cues.append(("ch2 pulse", c["t0"]))

    # ---------- ch3 cooler suspense, low hit on "users"
    c = chs[3]
    chord_bed(music, c["t0"], c["t1"], ["Am", "Dm", "Eb/D", "Dm"], 9.0, 0.7, 1100)
    t = c["t0"] + 3.4
    while t < c["t1"] - 1:
        music.add(bass(midi(26), 2.2, 0.32), t, 1.0)
        t += 60 / 50 * 2
    users_t = bs("3.02") + (be("3.02") - bs("3.02")) * 0.32
    music.add(low_hit(0.7), users_t, 1.0)
    cues.append(("ch3 cool bed + bass pulses; hit on 'users'", c["t0"]))

    # ---------- ch4 ostinato build to the refusal, near-silence, low strings
    c = chs[4]
    refusal = bs("4.07")
    chord_bed(music, c["t0"], refusal + 0.2, ["Dm", "Bb", "Gm/D", "Eb/D"], 8.0, 0.65, 1300)
    pattern = [62, 65, 69, 65, 62, 65, 70, 65]
    t = bs("4.03"); k = 0; step = 60 / 92 / 2
    while t < refusal - 0.1:
        prog_t = (t - bs("4.03")) / max(1.0, refusal - bs("4.03"))
        music.add(pluck(midi(pattern[k % 8]), 0.8, 0.07 + 0.12 * prog_t), t, 1.0)
        t += step; k += 1
    rz = riser(4.0)
    music.add(rz, refusal - 4.0, 0.55)
    music.add(low_hit(0.9), refusal, 1.0)
    # near-silence after the 1837 card (be 4.07 .. +1.4 s); low strings for the reported reasons
    strings_from = be("4.07") + 1.6
    chord_bed(music, strings_from, be("4.12") + 1.0, ["Dm", "Bb", "Gm/D", "Dsus"], 9.0, 0.75, 900, vib=0.5)
    cues.append(("ch4 ostinato + riser to the refusal; near-silence; low strings", c["t0"]))

    # ---------- ch5 tension held, cut on the silence before "Not their right", one low hit
    c = chs[5]
    cut_t = be("5.05") + 0.25
    chord_bed(music, c["t0"], cut_t + 0.3, ["Dm", "Eb/D", "Dm", "Gm/D"], 8.0, 0.7, 1000)
    music.x[int(cut_t * SR):int((bs("5.06") - 0.05) * SR)] *= 0.0
    music.add(low_hit(1.0), bs("5.06"), 1.0)
    chord_bed(music, bs("5.06") + 2.0, c["t1"], ["Dm", "Bbmaj7"], 9.0, 0.55, 900)
    cues.append(("ch5 held tension; music out on the silence; low hit", c["t0"]))

    # ---------- ch6 rising progression into the map beat, then release
    c = chs[6]
    beat_t0 = be("6.05")
    chord_bed(music, c["t0"], beat_t0, ["Dm", "Bb", "F", "C"], 8.0, 0.7, 1500)
    t = c["t0"] + 3.4; k = 0
    while t < beat_t0:
        prog_t = (t - c["t0"]) / max(1.0, beat_t0 - c["t0"])
        root = [38, 34, 41, 36][int((t - c["t0"]) // 8.0) % 4]
        music.add(bass(midi(root + 12), 0.9, 0.12 + 0.18 * prog_t), t, 1.0)
        t += 60 / 88; k += 1
    # the visual-only beat: big swell over 15 s
    tt = beat_t0
    for i, ch in enumerate(["Dm", "Bb", "F", "C"]):
        music.add(pad([midi(m) for m in CH[ch]] + [midi(CH[ch][-1] + 12)], 5.2, bright=2400 + 300 * i, attack=1.0, release=2.2),
                  tt + i * 3.75, 0.9 + 0.25 * i)
        music.add(bass(midi(CH[ch][0]), 3.0, 0.5), tt + i * 3.75, 1.0)
    music.add(riser(3.0), tt + 15.0 - 3.0, 0.4)
    music.add(low_hit(0.8), tt + 15.0, 1.0)
    chord_bed(music, tt + 15.0, c["t1"] + 1.0, ["F", "C", "Dm"], 9.0, 0.45, 1100)
    cues.append(("ch6 rising progression; 15 s map swell; release", c["t0"]))

    # ---------- ch7 piano and strings, final silence
    c = chs[7]
    end_sil = be("7.04")
    chord_bed(music, c["t0"], end_sil + 0.5, ["F", "C", "Dm", "Bbmaj7"], 10.0, 0.5, 1000, vib=0.4)
    melody = [(0, [53, 65], 3.0), (2.5, 69, 2.5), (5.0, [48, 64], 3.0), (7.5, 67, 2.5), (10.0, [50, 62], 3.0), (12.5, 65, 3.0),
              (15.0, [46, 58], 4.0), (17.5, 62, 4.0)]
    t = c["t0"] + 1.5
    while t < end_sil - 6:
        for dt, m, d in melody:
            if t + dt > end_sil - 2: break
            for mm in (m if isinstance(m, list) else [m]):
                music.add(piano_note(midi(mm), d + 1.5, 0.45), t + dt, 0.5)
        t += 20.0
    music.x[int((end_sil + 0.2) * SR):int((end_sil + 3.5) * SR)] *= np.linspace(1, 0, int(3.3 * SR)) ** 3
    cues.append(("ch7 felt piano + strings; held silence", c["t0"]))

    # ---------- end screen: curious drone
    end_t = tl["shots"][-1]["t0"] + BR.LOGO_SEC - 0.4
    n = int(7.5 * SR); tt_ = np.arange(n) / SR
    drn = (np.sin(2 * np.pi * midi(38) * tt_) + np.sin(2 * np.pi * midi(38) * 1.003 * tt_) + 0.5 * np.sin(2 * np.pi * midi(45) * tt_)
           + 0.25 * np.sin(2 * np.pi * midi(56) * tt_)) * env_adsr(n, 1.2, 2.0) * 0.18
    music.add(drn, end_t, 1.0)
    cues.append(("end screen drone", end_t))

    # ---------- DARK FILES sound design (stereo): logo, headphones cue, series card, chapter cards
    design = design_track(tl, N)

    # stereo + reverb + normalise per stem
    m = band(music.x, 35, 12000, 2)
    M = reverb_st(m, 0.38)
    M /= np.max(np.abs(M)) + 1e-9
    S_ = reverb_st(band(sfx.x, 60, 12000, 2), 0.3)
    S_ /= np.max(np.abs(S_)) + 1e-9
    od = os.path.join(ROOT, "render", "audio"); os.makedirs(od, exist_ok=True)
    sf.write(os.path.join(od, f"MUSIC_{voice}.wav"), (M * 0.89).astype(np.float32), SR, subtype="FLOAT")
    sf.write(os.path.join(od, f"SFX_{voice}.wav"), (S_ * 0.7).astype(np.float32), SR, subtype="FLOAT")
    sf.write(os.path.join(od, f"DESIGN_{voice}.wav"), design.astype(np.float32), SR, subtype="FLOAT")
    json.dump(cues, open(os.path.join(od, f"music_cues_{voice}.json"), "w"), indent=1)
    print("music + sfx written", round(total, 1), "s")


if __name__ == "__main__":
    main()
