"""New original sounds for Part 2 (synthesised with numpy: no samples, no licence needed).
Part 1's synth layers (bed, bass_pulse, riser, swell, piano, card_air, haunt) are reused unchanged from
synth_music_p1.py (a byte copy of Part 1's video/synth_music.py)."""
import numpy as np
import synth_music_p1 as P1
SR = 48000
R = np.random.default_rng(4241)
band, norm, reverb = P1._fft_band, P1._norm, P1.reverb


def T(d): return np.arange(int(d * SR)) / SR


def env_ar(n, a, r):
    e = np.ones(n); A = max(1, int(a * SR)); Rr = max(1, int(r * SR))
    e[:A] = np.linspace(0, 1, A); e[-Rr:] *= np.linspace(1, 0, Rr); return e


# ------------------------------------------------------------------ beds and drones
def hum50(d):
    t = T(d); x = np.sin(2*np.pi*50*t) + .45*np.sin(2*np.pi*100*t) + .2*np.sin(2*np.pi*150*t)
    x *= .85 + .15*np.sin(2*np.pi*t/3.7)
    return norm(x, .5)


def fan(d):
    t = T(d); n = band(R.standard_normal(len(t)), 220, 1900, 3)
    n *= 1 + .12*np.sin(2*np.pi*29*t)
    motor = .25*np.sin(2*np.pi*118*t) + .1*np.sin(2*np.pi*236*t)
    return norm(n/np.std(n)*.4 + motor, .5)


def wind_ext(d):
    t = T(d); n = band(R.standard_normal(len(t)), 70, 420, 2)
    n *= .55 + .45*np.sin(2*np.pi*t/9.0 + 1.3)**2
    return norm(n, .5)


def sub_drone(d, f=38.89):
    t = T(d); x = np.sin(2*np.pi*f*t) + .55*np.sin(2*np.pi*2*f*1.003*t) + .2*np.sin(2*np.pi*3*f*t)
    x *= .8 + .2*np.sin(2*np.pi*t/6.0)
    return norm(x*env_ar(len(t), 2.0, 2.0), .8)


def _pad(freqs, d, lp=900, a=3.0, r=3.0, det=0.004):
    t = T(d); x = np.zeros(len(t))
    for f in freqs:
        for k, dd in enumerate((-det, 0, det)):
            ph = R.uniform(0, 6.28)
            saw = sum(np.sin(2*np.pi*f*(1+dd)*h*t + ph*h)/h for h in range(1, 7))
            x += saw * (1 if k == 1 else .7)
    x = band(x, 60, lp, 2)
    x *= 1 + .08*np.sin(2*np.pi*t/5.3)
    return norm(x*env_ar(len(t), a, r), .7)


def uneasy_pad(d):   # Eb + A tritone, dark
    return _pad([77.78, 110.0, 155.56], d, 800)


def warm_pad(d):     # Eb major, open voicing, very soft
    return _pad([77.78, 116.54, 196.0, 233.08], d, 1100, 4.0, 4.0)


def held_pad(d):     # P11: thinning, a single open fifth
    return _pad([77.78, 116.54], d, 700, 1.5, 2.5)


def cello_note(d, f=77.78):
    t = T(d); vib = 1 + .003*np.sin(2*np.pi*5.2*t)*np.clip(t/1.5, 0, 1)
    ph = 2*np.pi*np.cumsum(f*vib)/SR
    x = sum(np.sin(h*ph)/h**1.1 for h in range(1, 12))
    x = band(x, 50, 1300, 2) + band(R.standard_normal(len(t)), 300, 2500, 2)*.01
    return norm(x*env_ar(len(t), 1.6, 2.5), .7)


def horizon(d, pulse=True, beat=0.4, f=1100.0):
    """The horizon motif: a narrowband carrier beating slowly against a detuned copy (0.4 Hz), a faint
    2-per-second pulse inside it. No melody. Cold and patient."""
    t = T(d); x = np.sin(2*np.pi*f*t) + np.sin(2*np.pi*(f+beat)*t + 1.0)
    nb = band(R.standard_normal(len(t)), f*.97, f*1.03, 6); x = x*.5 + nb/np.std(nb)*.05
    if pulse:
        x *= .78 + .22*(np.sin(2*np.pi*2.0*t) > .6)
    x += .18*np.sin(2*np.pi*f/2*t)   # a faint sub-carrier so it is felt on small speakers
    return norm(x*env_ar(len(t), min(1.5, d/3), min(1.5, d/3)), .7)


def horizon_pulse():
    t = T(0.9); x = np.sin(2*np.pi*1100*t) + np.sin(2*np.pi*1100.4*t) + .2*np.sin(2*np.pi*550*t)
    e = np.exp(-((t-.25)/.12)**2); return norm(reverb(x*e, 2.2, .5, 4000)[:int(2.5*SR)], .7)


def logo_sting(d=4.5):
    t = T(d); sub = np.sin(2*np.pi*(36+6*t/d)*t) * np.clip(t/3.0, 0, 1)**2 * (t < 3.15)
    sh = band(R.standard_normal(len(t)), 3500, 9000, 3); sh = sh/np.std(sh)*.18*np.clip((t-1.0)/2.0, 0, 1)**2*(t < 3.2)
    sh += .05*sum(np.sin(2*np.pi*f*t) for f in (3135.96, 4186.0, 4698.6))*np.clip((t-1.2)/1.8, 0, 1)*(t < 3.2)
    x = sub*.6 + sh
    imp = np.zeros(len(t)); bp = P1.bass_pulse(.9); s = int(3.15*SR); imp[s:s+len(bp)] = bp[:len(t)-s]
    knock = band(R.standard_normal(len(t)), 80, 900, 2)*np.exp(-np.clip(t-3.15, 0, None)/.05)*(t >= 3.15)*.25
    x = x + imp*.8 + knock
    x = reverb(x, 2.8, .3, 3000)[:len(t)]
    return norm(x*np.clip((d-t)/0.8, 0, 1), .85)


# ------------------------------------------------------------------ one-shots
def click(dec=.006, lo=1500, hi=6000, d=.05):
    t = T(d); x = band(R.standard_normal(len(t)), lo, hi, 2)*np.exp(-t/dec); return norm(x, .8)


def key_release():
    return norm(click(.005, 1800, 6000) + .4*np.pad(click(.01, 400, 1500), (int(.012*SR), 0))[:int(.05*SR)], .6)


def warble():
    out = []
    for i, f in enumerate([620, 760, 900, 1050, 1220, 1400]):
        t = T(.26); x = np.sin(2*np.pi*f*t + 1.5*np.sin(2*np.pi*31*t))*np.sin(np.pi*t/.26)**2
        out.append(x*(.6+.08*i))
    return norm(reverb(band(np.concatenate(out), 300, 4000, 2), 1.2, .25, 5000), .6)


def pin_cork():
    t = T(.12); x = np.sin(2*np.pi*190*t)*np.exp(-t/.02) + band(R.standard_normal(len(t)), 300, 1600, 2)*np.exp(-t/.01)*.4
    return norm(x, .7)


def chirp():
    seg = []
    for f0, f1 in ((1800, 2400), (2000, 2600)):
        t = T(.08); f = f0 + (f1-f0)*t/.08; seg += [np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/.08), np.zeros(int(.05*SR))]
    return norm(reverb(np.concatenate(seg), 1.0, .3, 6000)[:int(1.2*SR)], .5)


def pipe_tick():
    t = T(.12); x = sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/dd) for f, a, dd in ((2130, 1, .02), (3710, .6, .014), (5890, .3, .009)))
    x += np.sin(2*np.pi*260*t)*np.exp(-t/.015)*.5; return norm(x, .6)


def whoosh(d=1.3):
    t = T(d); n = R.standard_normal(len(t)); fc = 300 + 2700*np.sin(np.pi*t/d)
    y = P1._onepole_lp(n, fc) - P1._onepole_lp(n, fc*.4); return norm(y*np.sin(np.pi*t/d)**2, .6)


def audio_msg_tone():
    x = []
    for f in (622.25, 932.33):
        t = T(.22); x += [(np.sin(2*np.pi*f*t) + .25*np.sin(4*np.pi*f*t))*env_ar(len(t), .02, .15), np.zeros(int(.06*SR))]
    return norm(reverb(np.concatenate(x), 1.4, .3, 5000)[:int(1.6*SR)], .55)


def newborn():
    """A newborn's faint murmur: a soft, wordless two-syllable formant burble. Very short and quiet."""
    out = []
    for d, f0, f1 in ((.32, 430, 470), (.45, 480, 410)):
        t = T(d); f = f0 + (f1-f0)*t/d + 6*np.sin(2*np.pi*5*t)
        g = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); g = band(g, 200, 5000, 2)
        v = band(g, 900, 1300, 3) + .6*band(g, 2500, 3000, 3) + .4*band(g, 350, 600, 2)
        out += [v*np.sin(np.pi*t/d)**1.5, np.zeros(int(.12*SR))]
    return norm(band(np.concatenate(out), 250, 4500, 2), .5)


def cable_click():
    x = np.zeros(int(.4*SR)); c = click(.004, 2000, 7000); x[:len(c)] += c; x[int(.018*SR):int(.018*SR)+len(c)] += c*.7
    t = T(.4); x += np.sin(2*np.pi*2870*t)*np.exp(-t/.04)*.15; return norm(x, .7)


def fan_spin(d=3.0):
    t = T(d); f = 90 + 700*(1-np.exp(-t/0.9)); x = np.sin(2*np.pi*np.cumsum(f)/SR)*.25
    n = band(R.standard_normal(len(t)), 400, 3000, 2); x += n/np.std(n)*.15*np.clip(t/1.2, 0, 1)
    return norm(x*env_ar(len(t), .4, .6), .5)


def data_ticks(d):
    x = np.zeros(int(d*SR)); c = click(.002, 2500, 8000, .02); pat = [1, .5, .7, .4, .9, .5, .6, .3]
    for i, s in enumerate(range(0, len(x)-len(c), int(SR/14))): x[s:s+len(c)] += c*pat[i % 8]
    return norm(x, .5)


def unlock_tone():
    x = []
    for f in (783.99, 1046.5, 1318.5):
        t = T(.09); x += [np.sin(2*np.pi*f*t)*env_ar(len(t), .005, .05), np.zeros(int(.03*SR))]
    return norm(reverb(np.concatenate(x), 1.0, .25, 6000)[:int(1.2*SR)], .5)


def _metal(modes, d, exc):
    t = T(d); y = np.zeros(len(t))
    for f, a, dec in modes:
        h = np.sin(2*np.pi*f*t)*np.exp(-t/dec)
        y += a*np.fft.irfft(np.fft.rfft(exc, 2*len(t))*np.fft.rfft(h, 2*len(t)), 2*len(t))[:len(t)]
    return y


def metal_scrape(d=1.3):
    t = T(d); fr = R.standard_normal(len(t))*(.5+.5*np.abs(np.sin(2*np.pi*13*t)))*np.sin(np.pi*t/d)**.7
    y = _metal(((910, 1, .05), (1430, .8, .04), (2210, .6, .03), (3170, .4, .02)), d, fr)
    return norm(band(y, 300, 7000, 2), .7)


def metal_creak(d=0.8):
    t = T(d); f = 32 - 14*t/d; ph = np.cumsum(f)/SR; imp = (np.diff(np.floor(ph), prepend=0) > 0).astype(float)
    y = _metal(((420, 1, .03), (880, .6, .02), (1530, .3, .015)), d, imp*np.sin(np.pi*t/d))
    return norm(y, .6)


def bar_ring(d=3.2):
    t = T(d); x = sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/dd) for f, a, dd in ((523, 1, 1.6), (1361, .6, 1.1), (2531, .4, .7), (3988, .25, .45), (5520, .12, .3)))
    x += band(R.standard_normal(len(t)), 1000, 8000, 2)*np.exp(-t/.004)*.5
    return norm(reverb(x, 2.0, .2, 6000)[:len(t)], .8)


def latch():
    x = np.zeros(int(.5*SR)); c = click(.005, 1200, 6000); x[:len(c)] += c
    t = T(.5); x += (np.sin(2*np.pi*1780*t)*.3 + np.sin(2*np.pi*2950*t)*.15)*np.exp(-t/.06); return norm(x, .7)


def upload_hum(d):
    t = T(d); x = np.sin(2*np.pi*120*t) + .4*np.sin(2*np.pi*240*t) + .15*np.sin(2*np.pi*1950*t)*(.5+.5*np.sin(2*np.pi*3*t))
    return norm(x*env_ar(len(t), .8, 1.0), .5)


def slow_chime(x, rate=0.78):
    """Part 1's HALO chime, slowed (pitch and time together, like a tape slowed down)."""
    n = int(len(x)/rate); return norm(np.interp(np.arange(n)*rate, np.arange(len(x)), x), .8)
