#!/usr/bin/env python3
"""v3 (proposed, 20 s branded opening): the v2 mix with MC0 (CS VAULT intro and headphone card, synth_v3.py) in place of
the 2 s logo sting. Otherwise unchanged from v2:
v2 (7-minute cut) score and mix: the approved plan's cues MC1-MC10 (stage5/03_seven_minute_cut_plan.md, section 8),
dynamic music automation (section 9), the v1 SFX palette, designed silences. Licensed music: Pixabay tracks A
(Dark Suspense Atmosphere) and C (Intersect) only; tracks B and D (Content ID registered) are not used.
Everything else is original synthesis. Writes stage5/v3/work/audio/."""
import os, sys, json, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import synth_v2 as S2  # noqa: E402  (also puts the v1 synth modules on the path)
import synth_v3 as S3  # noqa: E402
import synth_music_p1 as SM, synth_p2 as SY  # noqa: E402
SR = 48000
W = os.path.join(P2, "stage5", "v3", "work"); A = os.path.join(P2, "stage5", "assets")
TL = json.load(open(os.path.join(W, "timeline.json"))); TOTAL = TL["total"]; N = int((TOTAL + 1.0) * SR)
SC = {s["id"]: s for s in TL["scenes"]}
OUT = os.path.join(W, "audio"); os.makedirs(OUT, exist_ok=True)
TRACKS = {"A": ("A_universfield-dark-suspense-atmosphere-460220.mp3", -20.5), "C": ("C_fuzzydrawing-intersect-639976.mp3", -16.5)}


def db(x): return 10 ** (x / 20)
def S(i): return SC[i]["start"] if i in SC else TL["end"]["start"]
def E(i): return SC[i]["start"] + SC[i]["dur"] if i in SC else TL["end"]["start"] + TL["end"]["dur"]
def ev(i, kind, k=1):
    m = [e for e in SC[i]["events"] if e["kind"] == kind][k - 1]; return SC[i]["start"] + m["t"], SC[i]["start"] + m["t"] + m["dur"]
def vo(f):
    sid = f.split("_")[0]; e = next(e for e in SC[sid]["events"] if e.get("file") == f); return SC[sid]["start"] + e["t"], SC[sid]["start"] + e["t"] + e["dur"]


def load(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).reshape(-1, 2).copy()


def mono(path): return load(path).mean(1)
def ramp(n, a, b): return np.linspace(a, b, max(n, 1))


def place(track, clip, t0, g=0.0, fi=0.0, fo=0.0):
    c = np.asarray(clip, np.float32).copy() * db(g)
    if c.ndim == 1: c = np.stack([c, c], 1)
    fi, fo = int(fi * SR), int(fo * SR)
    if fi: c[:fi] *= ramp(min(fi, len(c)), 0, 1)[:, None][:len(c[:fi])]
    if fo: c[-fo:] *= ramp(min(fo, len(c)), 1, 0)[:, None][-len(c[-fo:]):]
    s = int(t0 * SR); e = min(N, s + len(c))
    if e > s: track[s:e] += c[:e - s]


def loop(src, d):
    n = int(d * SR); return np.tile(src, int(np.ceil(n / len(src))) + 1)[:n]


def lowpass(a, fc):
    f = np.fft.rfftfreq(len(a), 1 / SR); h = 1 / np.sqrt(1 + (f / fc) ** 8)
    return np.stack([np.fft.irfft(np.fft.rfft(a[:, c]) * h, len(a)) for c in range(a.shape[1])], 1).astype(np.float32)


def band_lp(x, fc):
    f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (f / fc) ** 8), len(x)).astype(np.float32)


def take(src, off, d, xf=2.0):
    n = int(d * SR); i0 = int(off * SR); out = src[i0:i0 + n].copy(); lf = int(min(off, len(src) / 3) * SR); k0 = int(xf * SR)
    while len(out) < n:
        nx = src[lf:].copy(); k = min(k0, len(out), len(nx))
        out[-k:] = out[-k:] * ramp(k, 1, 0)[:, None] + nx[:k] * ramp(k, 0, 1)[:, None]; out = np.concatenate([out, nx[k:]])
    return out[:n]


SFXC = {}
def sfx(name):
    if name not in SFXC: SFXC[name] = mono(os.path.join(A, "sfx", name + ".wav"))
    return SFXC[name]


def automate(x, t0, points):
    """Per-cue level automation: points [(time_abs, dB), ...], linear in dB, applied to clip x placed at t0."""
    tt = t0 + np.arange(len(x)) / SR; ts, gs = zip(*points); g = db(np.interp(tt, ts, gs))
    return x * (g[:, None] if x.ndim > 1 else g)


def build():
    mus = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32); cues = []; fxlog = []
    trk = {k: load(os.path.join(A, "music", f)) for k, (f, _) in TRACKS.items()}

    def track(cid, k, t0, t1, off, target, fi, fo, lp=None, auto=None, note=""):
        a = take(trk[k], off, t1 - t0); g = target - TRACKS[k][1]
        if lp: a = lowpass(a, lp); g += 5.0
        if auto: a = automate(a, t0, auto)
        place(mus, a, t0, g, fi, fo if fo else 0.04)
        cues.append(dict(cue=cid, src=TRACKS[k][0], film_in=round(t0, 2), film_out=round(t1, 2), file_offset=off, gain_db=round(g, 1), note=note))

    def syn(cid, x, t0, g, fi=0.0, fo=0.0, auto=None, note=""):
        if auto: x = automate(x, t0, auto)
        place(mus, x, t0, g, fi, fo); cues.append(dict(cue=cid, src="original synth", film_in=round(t0, 2), film_out=round(t0 + len(x) / SR, 2), gain_db=g, note=note))

    def one(x, t, g, name):
        place(fx, sfx(x) if isinstance(x, str) else x, t, g); fxlog.append(dict(sfx=name if not isinstance(x, str) else x, t=round(t, 2), gain_db=g))

    def bed(x, t0, t1, g, fi=1.0, fo=1.0, name=""):
        src = sfx(x) if isinstance(x, str) else x
        place(fx, loop(src, t1 - t0), t0, g, fi, fo); fxlog.append(dict(sfx=(x if isinstance(x, str) else name) + " (bed)", t=round(t0, 2), t_out=round(t1, 2), gain_db=g))

    # =============== MUSIC (approved plan, section 8)
    # MC1 hook: sub drone + one cold glass tone from the first frame; hard silence on "She thought she was lying."
    t2 = vo("P02_N_1")[0]
    syn("MC1", SY.sub_drone(t2 + 0.2), 0.0, -17, 0.4, 0.25, note="sub drone under the hook")
    syn("MC1", S2.glass(t2 + 0.6), 0.25, -24, 0.3, 0.5, note="one cold glassy tone under the first key press")
    syn("MC0", S3.intro_cue(E("O1") - S("O1")), S("O1"), -13, note="CS VAULT intro: build, impact as the shield locks, light sweep, chord, gold chimes on ORIGINALS")
    syn("MC0", S3.headphone_air(E("O2") - S("O2")), S("O2"), -19, note="headphone card: wide air swell over a warm low tone")
    syn("MC1", SM.swell(3.2), S("P03") - 0.3, -16, 0.2, 1.0, note="deep swell under the title")
    # MC2 isolation: Dark Suspense (A) deep ambient, evolving; heartbeat under Okafor's message, dead stop on its last words
    track("MC2", "A", S("P03") + 0.4, E("P06") + 0.8, 4.0, -24, 1.6, 2.2, lp=3200,
          auto=[(S("P03"), -2), (S("P05"), 0), (S("P06"), 1), (E("P06"), -3)], note="deep ambient, opening section, rising slowly")
    p8 = ev("P08", "SCREEN"); hb = S2.heartbeat(p8[1] - p8[0] - 0.1)
    syn("MC2", hb, p8[0], -15, 0.6, 0.0, auto=[(p8[0], -4), (p8[1], 1)], note="slow heartbeat pulse under Okafor; stops dead on 'We sent none of them.'")
    track("MC2", "C", S("P10") + 0.4, E("P11") + 0.6, 0.0, -25, 1.2, 1.6, note="Intersect, quiet opening: the rules, the keeper")
    syn("MC2", SY.held_pad(E("P11") - S("P11") + 0.6), S("P11"), -23, 1.0, 1.0, note="thin held pad under 'So could you.'")
    # MC3 emotional: Meera's felt-piano motif over a warm pad; everything out for "Her name is Ira"; one cello note under HALO
    meera = [(t * 1.35, [m + 12 for m in (n if isinstance(n, list) else [n])], d * 1.2, v * .8) for t, n, d, v in SM.ENDING_NOTES]
    span = ev("P16", "HOLD")[0] - S("P13")
    ph = SM.piano_phrase([x for x in meera if x[0] < span - 1.5], span + 3.0)[:int(span * SR)]
    syn("MC3", ph, S("P13"), -17, 0.4, 1.2, note="Meera's motif (Part 1 motif, octave up, slower)")
    syn("MC3", SY.warm_pad(span + 0.5), S("P13") + 0.5, -24, 2.0, 1.2, note="warm pad (Eb major)")
    syn("MC3", SY.cello_note(E("P18") - vo("P18_HALO_2")[0] + 2.0), vo("P18_HALO_2")[0] - 0.4, -20, 0.8, 1.6, note="single held cello note under 'Mine hadn't been afraid…'")
    # MC4 doubt: Dark Suspense darker middle; horizon plant under the 23:58 message; ticking pulse under the wait
    track("MC4", "A", S("P21"), E("P24") + 0.5, 30.0, -25, 2.0, 1.5,
          auto=[(S("P21"), -1), (S("P22"), 0), (S("P23"), -1), (E("P24"), 1)], note="darker middle section, evolving")
    syn("MC4", SY.horizon(3.0), ev("P22", "SCREEN")[0] + 0.3, -27, note="horizon signal PLANT under the inbox message")
    syn("MC4", S2.clock_pulse(E("P25") - S("P24") + 0.2, 1.5, 0.9), S("P24") + 0.6, -19, 0.8, 0.25, note="ticking low pulse, tightening, under the wait")
    m26 = vo("P26_MEERA_1")
    syn("MC4", SY.warm_pad(m26[1] - m26[0] + 1.0), m26[0] - 0.5, -28, 1.2, 0.8, note="bare pad under Meera's voice")
    pa = vo("P27_MEERA_1")[0] - 0.2
    syn("MC4", SM.piano_phrase([(0.0, 75, 3.0, .34), (1.8, 70, 3.2, .3), (4.2, 67, 4.0, .28)], 9.0)[:int((E("P27") - pa + 0.5) * SR)], pa, -21, 0.0, 1.4, note="soft piano answer after her voice")
    # MC5 mystery build: uneasy pad + accelerating pulse + riser; hard cut to silence on the "1", sub hit
    t0, tcut = S("P28") + 0.3, S("P31")
    syn("MC5", SY.uneasy_pad(tcut - t0), t0, -21, 2.0, 0.03, note="uneasy pad (Eb-A tritone)")
    syn("MC5", S2.accel_pulse(tcut - t0, 2.0, 0.65), t0, -16, 0.0, 0.03, note="low pulse accelerating 2.0 s to 0.65 s")
    syn("MC5", SM.riser(tcut - S("P30")), S("P30"), -16, 0.0, 0.0, note="riser into the number")
    mus[int(tcut * SR):int((tcut + 0.02) * SR)] *= np.linspace(1, 0, int(.02 * SR))[:, None]
    mus[int((tcut + .02) * SR):int(S("P32") * SR)] = 0
    syn("MC5", SM.bass_pulse(1.0), tcut, -8, note="sub hit on the cut to the '1'")
    # MC6 HALO revelation: darker, unsettling; thins to one low piano note under "You just couldn't tell the difference."
    syn("MC6", SY.sub_drone(E("P33") - S("P32")), S("P32"), -22, 1.5, 0.3, note="sub drone under the replay and the loopback")
    r0, r1 = S("P35"), E("P36")
    syn("MC6", SY.uneasy_pad(r1 - r0 + 1.5), r0, -22, 2.0, 1.5, auto=[(r0, -2), (vo("P35_HALO_2")[0], 0), (r1, 1)], note="detuned tritone pad")
    syn("MC6", SY.sub_drone(r1 - r0 + 1.0, 36.71), r0 + 0.5, -21, 2.0, 1.5, note="sub drone (D)")
    syn("MC6", S2.metal_tones(r1 - r0 + 1.0), r0 + 1.0, -26, 1.0, 1.5, note="sparse metallic overtones, far away")
    hn = vo("P38_HALO_1")
    syn("MC6", SM.piano_phrase([(0.0, [39, 51], 6.0, .42)], 7.0), hn[0] + 0.15, -18, note="one low piano note under 'I was here.'")
    # MC7 confession and choice: Intersect strings rise from HALO's report through the pry bar; sub drone releases on the bar
    c0, c1 = S("P39"), S("P45")
    track("MC7", "C", c0, c1 + 0.6, 30.0, -25, 2.0, 1.2,
          auto=[(c0, -4), (S("P41"), -3), (S("P42"), -2.5), (S("P43"), 0), (S("P44"), -1.5), (vo("P44_HALO_4")[0], -3.5), (c1, -2)], note="Intersect: build section, rising")
    tring = vo("P46_N_1")[1] + 0.15
    syn("MC7", SY.sub_drone(tring - S("P43") + 0.2), S("P43"), -15, 0.6, 0.15, note="sub drone under the climax, releases into silence on the bar")
    mus[int(tring * SR):int((tring + 0.6) * SR)] *= np.linspace(1, 0, int(.6 * SR))[:, None] ** 2
    t45 = S("P45") + 0.4
    syn("MC7", SM.piano_phrase([(0.0, 70, 3.0, .4), (2.6, 67, 3.0, .36), (5.2, 63, 4.0, .34)], E("P45") - t45), t45, -22, 0, 1.0, note="restrained piano: 'the true one'")
    m47 = S("P47")
    syn("MC7", SY.warm_pad(E("P47") - m47 + 0.5), m47 + 0.3, -27, 2.0, 1.5, note="quiet pad under her statement")
    syn("MC7", SM.piano_phrase([(2.0, 63, 4.0, .3), (9.0, 58, 4.0, .28), (14.5, 63, 4.5, .28)], E("P47") - m47), m47, -22, note="sparse piano under the statement")
    # MC8 final transmission: a slow pulse climbing over the send bar; warmth under the chess game
    syn("MC8", S2.clock_pulse(E("P48") - S("P48"), 1.3, 0.75), S("P48"), -18, 0.5, 0.6, note="pulse climbing over the send bar")
    syn("MC8", SM.riser(E("P48") - S("P48") - 0.5)[::1] * .6, S("P48") + 0.2, -22, 0.0, 0.6, note="small riser (anticipation)")
    track("MC8", "C", S("P49"), E("P49") + 0.4, 56.0, -27, 1.2, 1.5, note="Intersect: light section (warmth)")
    light = [(t * 0.95, [m + 12 for m in (n if isinstance(n, list) else [n])], d, v * .7) for t, n, d, v in SM.ENDING_NOTES[:5]]
    syn("MC8", SM.piano_phrase(light, E("P49") - S("P49") + 1.0)[:int((E("P49") - S("P49")) * SR)], S("P49") + 0.3, -21, 0.2, 1.5, note="lighter piano motif")
    # MC9 the 312th: music out for Okafor's reply; horizon returns faint and builds; the 312 sting; hard cut to silence
    h0 = vo("P51_N_1")[0]; card = ev("P52", "SCREEN", 3)[0]
    syn("MC9", SY.horizon(card - h0 + 0.2), h0, -24, 2.0, 0.05, auto=[(h0, -8), (S("P52"), -3), (card - 0.3, 2)], note="horizon signal returns faint and builds")
    syn("MC9", S2.sting_312(E("P52") - card + 0.05), card - 0.2, -9, note="THE 312th: carrier swell, reversed breath, sub drop")
    mus[int(E("P52") * SR):int((E("P52") + 0.02) * SR)] *= np.linspace(1, 0, int(.02 * SR))[:, None]
    mus[int((E("P52") + 0.02) * SR):int(S("P53") * SR)] = 0
    syn("MC9", SY.horizon(ev("P53", "HOLD")[0] - S("P53") - 0.2, pulse=False), S("P53") + 0.5, -35, 1.0, 0.3, note="held hum, barely there")
    # MC10 ending: held hum, one carrier pulse on the blink, two unresolved notes, silence, black; end card
    hs = ev("P54", "HOLD")[0]; tblink = S("P54") + 0.70 * (hs - S("P54"))
    syn("MC10", SY.horizon(hs - S("P54"), pulse=False), S("P54"), -34, 1.0, 0.6, note="held hum")
    syn("MC10", SY.horizon_pulse(), tblink - 0.25, -22, note="one carrier pulse on the blink")
    syn("MC10", SM.piano_phrase([(0.0, 70, 2.4, .36), (1.2, 67, 2.8, .34)], 4.0), vo("P54_N_2")[0] + 0.1, -23, 0, 0.8, note="first two notes of the motif, unresolved")
    syn("MC10", SM.haunt(TL["end"]["dur"]), S("E1"), -11, note="Part 1 haunt (end card)")
    syn("MC10", SY.horizon(TL["end"]["dur"] - 1.0, pulse=False), S("E1") + 0.5, -34, 1.0, 1.0, note="horizon carrier, faint")
    syn("MC10", SY.slow_chime(sfx("halo_chime_low"), .8), S("E1") + 1.0, -14, note="slowed HALO chime")

    # =============== SOUND EFFECTS (v1 palette, integrated with the cues)
    room = sfx("room_tone_loop")
    for a, b in (("P05", "P06"), ("P08", "P13"), ("P15", "P15"), ("P18", "P30"), ("P35", "P51"), ("P53", "P54")):
        bed(room, S(a), E(b), -25, 1.0, 1.0, "room_tone_loop")
    bed(room, S("P14"), S("P14") + 2.0, -25, 0.3, 1.8, "room_tone_loop (falls away)")
    bed(room, S("P16"), E("P16"), -34, 0.5, 0.5, "room_tone_loop (near silence)")
    bed(room, S("P31"), E("P33"), -30, 0.6, 0.3, "room_tone_loop (very low)")
    one("key_press_single", S("P01") + 0.05, -8, "key press (first frame)")
    hum = SY.hum50(S("P02") + 0.05 - (S("P01") + 0.3)); place(fx, hum, S("P01") + 0.3, -24, 1.2, 0.02); fxlog.append(dict(sfx="50 Hz console hum", t=round(S("P01") + .3, 2), gain_db=-24))
    one(SY.key_release(), S("P02") + 0.05, -12, "key release")
    bed(SY.wind_ext(10), S("P03"), E("P03"), -26, 0.6, 0.6, "airless exterior wind")
    bed("storm_ambience", S("P04"), E("P04") + 0.3, -19, 0.5, 0.6)
    for i, dt in enumerate((0.8, 1.7, 2.4, 3.6, 4.4)): one("msg_incoming_station", S("P05") + dt, -27 - 2 * (i % 3), "msg_incoming_station (memory run)")
    t6 = ev("P06", "SCREEN")[0]; one("key_press_single", t6 - 0.25, -12, "key press"); one("msg_outgoing", t6, -15, "outgoing tone")
    one("msg_incoming_station", ev("P08", "SCREEN")[0] - 0.2, -14, "incoming tone")
    bed(SY.fan(20), S("P08"), E("P11"), -33, 1.0, 1.0, "console fan")
    one("halo_chime", vo("P11_HALO_1")[0] - 0.5, -12, "HALO chime")
    one(SY.warble(), S("P13") + 0.2, -27, "image-receive warble")
    one(SY.pin_cork(), S("P18") + 0.35, -15, "pin into cork (P17 cutaway)")
    one("halo_chime", vo("P18_HALO_1")[0] - 0.45, -13, "HALO chime")
    for dt in (0.3, 2.6): one("scroll_ticks", S("P21") + dt, -19, "scroll ticks")
    one("halo_chime_soft", vo("P21_HALO_1")[0] - 0.5, -14, "HALO chime")
    bed("static_bed", S("P22"), E("P22"), -37, 1.0, 1.0)
    one(SY.chirp(), S("P23") + 0.3, -20, "automatic transmission chirp")
    th = [e for e in SC["P25"]["events"] if e["kind"] == "SCREEN"][0]; t0s = S("P25") + th["t"]; d25 = th["dur"]
    one(SY.whoosh(), t0s + d25 * .33 - .6, -19, "time-lapse whoosh 1"); one(SY.whoosh(), t0s + d25 * .66 - .6, -19, "time-lapse whoosh 2")
    one(SY.audio_msg_tone(), ev("P26", "SCREEN")[0] - 0.1, -16, "audio-message tone")
    one(SY.newborn(), vo("P26_MEERA_1")[1] - 0.2, -34, "newborn murmur (very faint)")
    tr = S("P28") + (E("P28") - S("P28")) * 0.45
    one(SY.cable_click(), tr + 0.4, -15, "cable click (recorder)"); one(SY.fan_spin(3.0), tr + 0.9, -27, "recorder fan spin-up")
    bed(SY.data_ticks(E("P30") - S("P30")), S("P30"), E("P30"), -28, 0.5, 0.3, "data ticks")
    s32 = ev("P32", "SCREEN"); txt = [e for e in SC["P32"]["events"] if e["kind"] == "SCREEN"][0]["text"]; t = s32[0] + 0.15; rr = np.random.default_rng(3)
    per = (s32[1] - s32[0] - 0.4) / len(txt)
    for ch in txt:
        if ch != " ": place(fx, sfx("key_press_single"), t, -24 + rr.uniform(-2, 1))
        t += per * (1.9 if ch in ".," else 1.0) * rr.uniform(.6, 1.3)
        if t > s32[1] - 0.1: break
    fxlog.append(dict(sfx="key_press_single (replay ticks)", t=round(s32[0], 2), t_out=round(s32[1], 2), gain_db=-24))
    one("halo_chime_soft", vo("P35_HALO_1")[0] - 0.6, -19, "HALO chime (softest)")
    one(SY.unlock_tone(), ev("P39", "SCREEN")[0] - 0.3, -18, "unlock tone")
    one("halo_chime", vo("P40_HALO_1")[0] - 0.5, -14, "HALO chime")
    one("msg_incoming_station", ev("P41", "SCREEN")[0] - 0.15, -14, "message tone")
    one(SY.metal_scrape(), S("P43") + 0.0, -21, "pry bar scraped off the rack")
    one(SY.metal_creak(), ev("P44", "HOLD")[0], -16, "metal creak under load")
    one(SY.metal_creak(), vo("P44_HALO_1")[1] + 0.1, -25, "metal creak (faint)")
    one(SY.bar_ring()[:int(1.1 * SR)] * np.r_[np.ones(int(0.4 * SR)), np.linspace(1, 0, int(0.7 * SR)) ** 1.5], tring, -13, "bar ring on the grating")
    one(SY.latch(), S("P47") - 0.25, -19, "connector latch"); bed(SY.upload_hum(E("P47") - S("P47")), S("P47") + 0.6, E("P47") + 0.3, -31, 1.0, 1.2, "upload hum")
    one("msg_outgoing", S("P48") + 0.3, -15, "outgoing tone")
    for dt in (0.8, 4.5, 9.0): one("chess_piece", S("P49") + dt, -15, "chess piece")
    one("msg_incoming_station", ev("P50", "SCREEN")[0] - 0.15, -14, "incoming tone")
    bed(SY.fan(20), S("P50"), E("P51"), -31, 0.8, 1.0, "console fan")
    _ch = SY.slow_chime(sfx("halo_chime"), .85)[:int(0.5 * SR)]; _ch = _ch * np.linspace(1, 0, len(_ch)) ** 1.5
    one(_ch, vo("P53_IRA_1")[1] + 0.03, -19, "HALO chime, slowed")

    # =============== VOICE
    v = np.zeros((N, 2), np.float32); vlog = []
    VG = {"N": 0.0, "HALO": 1.5, "IRA": 1.0, "IRA_REC": 1.0, "MEERA": 2.0}
    for s in TL["scenes"]:
        for e in s["events"]:
            if e["kind"] in VG:
                a, _ = sf.read(os.path.join(P2, "stage5", "v2", "work", "vo", e["file"] + ".wav"), dtype="float32")
                place(v, a, s["start"] + e["t"], VG[e["kind"]]); vlog.append(dict(file=e["file"], t=round(s["start"] + e["t"], 3), dur=e["dur"]))
    return mus, fx, v, cues, fxlog, vlog


# =============== dynamic automation (plan section 9)
DUCK_DB, DUCK_LOW_DB, ATT, REL = -9.0, -4.5, 0.08, 0.45   # under speech: audible, out of the way
SWELL_DB, LOOKAHEAD, HOLD_AFTER, SWELL_T = 4.5, 0.6, 0.25, 0.5   # in gaps and transitions: the score comes forward


def smooth(mask, att, rel, step=48):
    out = np.zeros_like(mask); acc = 0.0; aa, ar = np.exp(-1 / (att * SR)), np.exp(-1 / (rel * SR))
    for i in range(0, len(mask), step):
        c = aa ** step if mask[i] > acc else ar ** step; acc = c * acc + (1 - c) * mask[i]; out[i:i + step] = acc
    return out


def automation(music, vo_):
    env = np.convolve(np.abs(vo_[:, 0]), np.ones(int(.05 * SR)) / int(.05 * SR), mode="same")
    sp = (env > db(-42)).astype(np.float32)
    duck = smooth(sp, ATT, REL)
    # gap mask: no voice within LOOKAHEAD before / HOLD_AFTER after, so the swell recedes before the next line
    k1, k2 = int(LOOKAHEAD * SR), int(HOLD_AFTER * SR); c = np.concatenate([[0], np.cumsum(sp)])
    idx = np.arange(len(sp)); lo = np.clip(idx - k2, 0, len(sp)); hi = np.clip(idx + k1, 0, len(sp))
    near = (c[hi] - c[lo]) > 0
    gap = smooth((~near).astype(np.float32), SWELL_T, 0.25)
    f = np.fft.rfftfreq(len(music), 1 / SR); low = np.empty_like(music)
    for ch in range(2): low[:, ch] = np.fft.irfft(np.fft.rfft(music[:, ch]) / np.sqrt(1 + (f / 250.0) ** 8), len(music))
    g_sw = db(SWELL_DB * gap)
    return (low * (db(DUCK_LOW_DB) ** duck)[:, None] + (music - low) * (db(DUCK_DB) ** duck)[:, None]) * g_sw[:, None], duck, gap


def silences():
    out = []
    for s in TL["scenes"]:
        for e in s["events"]:
            if e["kind"] == "HOLD" and e["hold"] == "silent":
                true = s["id"] in ("P02", "P33", "P53", "P54")
                out.append((s["id"], s["start"] + e["t"], s["start"] + e["t"] + e["dur"], "true" if true else "faint room tone"))
    return out


def apply_silences(mus, fx):
    for sid, t0, t1, kind in silences():
        i0, i1, r = int(t0 * SR), int(t1 * SR), int(.12 * SR)
        if sid == "P54":   # the two piano notes decay into the silence, then nothing: silence, then black
            dd = int(0.6 * SR); mus[i0:i0 + dd] *= ramp(dd, 1, 0)[:, None] ** 2; mus[i0 + dd:i1] = 0
            fx[i0:i1] = 0; fx[i0 - r:i0] *= ramp(r, 1, 0)[:, None]; continue
        mus[i0:i1] = 0; mus[i0 - r:i0] *= ramp(r, 1, 0)[:, None]
        if kind == "true": fx[i0:i1] = 0; fx[i0 - r:i0] *= ramp(r, 1, 0)[:, None]
        else: fx[i0:i1] *= db(-10)
        mus[i1:i1 + r] *= ramp(r, 0, 1)[:, None]
        if kind == "true": fx[i1:i1 + r] *= ramp(r, 0, 1)[:, None]
    return mus, fx


def lufs(path):
    p = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    L = p.stderr.splitlines(); I = float([l for l in L if l.strip().startswith("I:")][-1].split()[1]); TP = float([l for l in L if l.strip().startswith("Peak:")][-1].split()[1])
    return I, TP


def main():
    mus, fx, v, cues, fxlog, vlog = build()
    mus, duck, gap = automation(mus, v); mus, fx = apply_silences(mus, fx)
    mix = v + mus + fx
    for name, x in (("VO", v), ("MUSIC", mus), ("SFX", fx)):
        sf.write(os.path.join(OUT, f"stem_{name}.wav"), x[:int(TOTAL * SR)], SR, subtype="PCM_24")
    raw = os.path.join(OUT, "_premaster.wav"); sf.write(raw, mix[:int(TOTAL * SR)], SR, subtype="FLOAT")
    I, _ = lufs(raw); g = -14.0 - I; m = os.path.join(OUT, "master.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"volume={g:.2f}dB,alimiter=limit=0.79:attack=3:release=60:level=disabled",
                    "-ar", str(SR), "-c:a", "pcm_s24le", m], check=True)
    I2, TP2 = lufs(m); os.remove(raw)
    json.dump(dict(total=TOTAL, gain_db=round(g, 2), lufs=I2, true_peak=TP2, licensed_tracks=[v_[0] for v_ in TRACKS.values()],
                   automation=dict(duck_speech_db=DUCK_DB, duck_low_db=DUCK_LOW_DB, gap_swell_db=SWELL_DB, swell_lookahead_s=LOOKAHEAD),
                   music_cues=cues, sfx=fxlog, voice=vlog,
                   silences=[dict(scene=a, start=round(b, 2), end=round(c, 2), kind=d) for a, b, c, d in silences()]),
              open(os.path.join(OUT, "mix_report.json"), "w"), indent=1)
    print(f"master: {I2:.1f} LUFS, true peak {TP2:.1f} dBTP, length {TOTAL:.1f} s")


if __name__ == "__main__":
    main()
