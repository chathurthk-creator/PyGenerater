#!/usr/bin/env python3
"""Stage 5 soundtrack and mix for Part 2, following 05_sound_design.md (cue sheet M0-M14, SFX, silences, mix
targets) on the measured timeline (stage5/work/timeline.json). Writes stems and the master to stage5/work/audio/."""
import os, sys, json, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import synth_music_p1 as SM, synth_p2 as SY
SR = 48000
W = os.path.join(P2, "stage5", "work"); A = os.path.join(P2, "stage5", "assets")
TL = json.load(open(os.path.join(W, "timeline.json"))); TOTAL = TL["total"]; N = int((TOTAL + 1.0) * SR)
SC = {s["id"]: s for s in TL["scenes"]}
OUT = os.path.join(W, "audio"); os.makedirs(OUT, exist_ok=True)
TRACKS = {"A": ("A_universfield-dark-suspense-atmosphere-460220.mp3", -20.5), "B": ("B_alexgrohl-cold-orbit-dark-mystery-atmosphere-465797.mp3", -19.8),
          "C": ("C_fuzzydrawing-intersect-639976.mp3", -16.5), "D": ("D_arctsound-cinematic-suspence-209667.mp3", -13.5)}  # Part 1 measured LUFS


def db(x): return 10 ** (x / 20)
def S(i): return SC[i]["start"] if i in SC else (TL["end"]["start"] if i == "E1" else next(o["start"] for o in TL["opening"] if o["id"] == i))
def E(i): return SC[i]["start"] + SC[i]["dur"] if i in SC else S(i) + (TL["end"]["dur"] if i == "E1" else next(o["dur"] for o in TL["opening"] if o["id"] == i))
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


def build():
    mus = np.zeros((N, 2), np.float32); fx = np.zeros((N, 2), np.float32); cues = []; fxlog = []
    trk = {k: load(os.path.join(A, "music", f)) for k, (f, _) in TRACKS.items()}

    def track(cid, k, t0, t1, off, target, fi, fo, lp=None, note=""):
        a = take(trk[k], off, t1 - t0); g = target - TRACKS[k][1]
        if lp: a = lowpass(a, lp); g += 5.0
        place(mus, a, t0, g, fi, fo if fo else 0.04)
        cues.append(dict(cue=cid, src=TRACKS[k][0], film_in=round(t0, 2), film_out=round(t1, 2), file_offset=off, gain_db=round(g, 1), note=note))

    def syn(cid, x, t0, g, fi=0.0, fo=0.0, note=""):
        place(mus, x, t0, g, fi, fo); cues.append(dict(cue=cid, src="synth", film_in=round(t0, 2), film_out=round(t0 + len(x) / SR, 2), gain_db=g, note=note))

    def one(x, t, g, name):
        place(fx, sfx(x) if isinstance(x, str) else x, t, g); fxlog.append(dict(sfx=name if not isinstance(x, str) else x, t=round(t, 2), gain_db=g))

    def bed(x, t0, t1, g, fi=1.0, fo=1.0, name=""):
        src = sfx(x) if isinstance(x, str) else x
        place(fx, loop(src, t1 - t0), t0, g, fi, fo); fxlog.append(dict(sfx=(x if isinstance(x, str) else name) + " (bed)", t=round(t0, 2), t_out=round(t1, 2), gain_db=g))

    # ---------------- M0 opening: logo sting, then the headphone card air (Part 1), near-silence before the hook
    syn("M0", SY.logo_sting(4.5), 0.0, -6, 0.0, 0.6, "logo sting: sub swell, shimmer, soft impact as the logo locks")
    syn("M0", SM.card_air(3.0), S("O2"), -15, 0.3, 0.6, "Part 1 card_air")
    # ---------------- M1 hook: no music in P01-P02; P03 slowed chime then the station bed
    syn("M1", SY.slow_chime(sfx("halo_chime"), .78), S("P03") + 0.2, -12, note="HALO chime slowed, distant")
    bed_end = ev("P54", "HOLD")[0]
    syn("BED", SM.bed(bed_end - S("P03") - 0.8), S("P03") + 0.8, -19, 3.0, 1.2, "Part 1 station bed, under the whole story")
    # ---------------- M2 recap: Intersect pads, archive-filtered
    track("M2", "C", S("P04"), E("P06"), 0.0, -24, 1.5, 2.5, lp=2500, note="memory: Intersect's quiet opening, low-passed")
    # ---------------- M3 day 42: bed; low single note under the restrictions (P10), thinning to a held pad (P11)
    syn("M3", SY.horizon(2.0, False), vo("P07_N_2")[1] - 1.8, -32, note="horizon motif PLANT under 'staring at the horizon'")
    syn("M3", SY.cello_note(E("P10") - S("P10") + 1.5), S("P10") + 0.3, -19, 0, 1.5, "low single cello-like note (Eb)")
    syn("M3", SY.held_pad(E("P11") - S("P11") + 0.5), S("P11"), -21, 0, 1.0, "held pad, thinning")
    # ---------------- M4 Meera: Part 1's felt-piano motif an octave up, slower
    meera = [(t * 1.35, [m + 12 for m in (n if isinstance(n, list) else [n])], d * 1.2, v * .8) for t, n, d, v in SM.ENDING_NOTES]
    span = S("P16") + 0.8 - S("P13")
    ph = SM.piano_phrase([x for x in meera if x[0] < span - 1.0], span + 3.0)[:int(span * SR)]
    syn("M4", ph, S("P13"), -19, 0.5, 1.6, "Meera's motif (Part 1 motif, octave up, slower); drops out under her message (P16)")
    t18 = vo("P18_HALO_2")[1] + 0.3
    syn("M4", SM.piano_phrase([(0.0, 79, 2.6, .4), (1.1, 75, 3.2, .38)], 5.0), t18, -18, 0, 1.5, "last two notes after HALO's line")
    # ---------------- M5 doubt: Dark Suspense pulse, gradually faster; horizon plant in P22
    track("M5", "A", S("P19"), E("P23"), 8.0, -23, 2.0, 1.5, note="Dark Suspense pulse")
    t, step, bp = S("P19") + 2.0, 2.6, SM.bass_pulse(.8)
    while t < E("P23") - 1.0:
        place(mus, bp, t, -17 + 4 * (t - S("P19")) / (E("P23") - S("P19"))); t += step; step = max(1.35, step * .965)
    cues.append(dict(cue="M5", src="synth", film_in=round(S("P19") + 2, 2), film_out=round(E("P23") - 1, 2), gain_db=-17, note="bass pulses accelerating 2.6 s to 1.35 s"))
    syn("M5", SY.horizon(3.0), ev("P22", "SCREEN")[0] + 0.3, -28, note="horizon motif PLANT, 3 s, while the message is on screen")
    # ---------------- M6 waiting: music out (above fades at end of P23); Meera unaccompanied
    # ---------------- M7 build to the midpoint: uneasy pad, then a slow riser, hard cut on the "1"
    tp = vo("P27_N_2")[0] - 0.5; tcut = S("P31")  # riser stops dead on the picture cut into P31
    syn("M7", SY.uneasy_pad(tcut - tp), tp, -20, 2.5, 0.03, "uneasy pad under P27's last sentence")
    track("M7", "D", S("P28"), tcut, 15.0, -27, 4.0, 0.0, lp=1400, note="Cinematic Suspence textures, low-passed, building")
    syn("M7", SM.riser(tcut - S("P28")), S("P28"), -17, 0.0, 0.0, "slow riser (riser 1)")
    mus[int(tcut * SR):int((tcut + 0.02) * SR)] *= np.linspace(1, 0, int(.02 * SR))[:, None]
    mus[int((tcut + .02) * SR):int(S("P32") * SR)] = 0   # hard cut to silence on the number
    # ---------------- M8 revelation: unaccompanied (no music), key ticks only (SFX)
    # ---------------- M9 grief: piano from P36, resolving in P37; warm pad under P38's last exchange
    ira = [(t * 1.25, n, d * 1.15, v * .9) for t, n, d, v in SM.ENDING_NOTES]
    p0 = S("P36") + 0.6; p1 = ev("P37", "HOLD")[0]
    ph = SM.piano_phrase(ira, max(p1 - p0, 6) + 4.0)[:int((p1 - p0) * SR)]
    syn("M9", ph, p0, -19, 0.3, 2.0, "Ira-HALO motif (Part 1 ending motif, slower), resolving into P37's silence")
    tw = vo("P38_IRA_3")[0] - 1.0
    syn("M9", SY.warm_pad(E("P38") - tw + 1.0), tw, -22, 3.0, 2.0, "very low warm pad (Eb major)")
    # ---------------- M10 dilemma: low uncertain strings, then a bass pulse that slowly accelerates
    track("M10", "C", S("P39"), E("P40"), 56.0, -28, 2.5, 2.5, lp=1200, note="low uncertain strings (Intersect, low-passed)")
    track("M10", "D", S("P41"), E("P43"), 15.0, -27, 3.0, 0.3, lp=1800, note="Cinematic Suspence ostinato, building")
    t, step = S("P41") + 1.0, 2.4
    while t < E("P43") - 0.4:
        place(mus, bp, t, -18 + 5 * (t - S("P41")) / (E("P43") - S("P41"))); t += step; step = max(.85, step * .94)
    cues.append(dict(cue="M10-M11", src="synth", film_in=round(S("P41") + 1, 2), film_out=round(E("P43"), 2), gain_db=-16, note="bass pulse accelerating 2.4 s to 0.85 s, peaking at the pry bar"))
    # ---------------- M11 climax: sub drone under the dialogue, piano single notes (P45), release on the ring (P46)
    tring = vo("P46_N_1")[1] + 0.15
    syn("M11", SY.sub_drone(tring - S("P44") + 1.6), S("P44"), -14, 0.8, 1.6, "sub drone under the dialogue, releases on the bar's ring")
    t45 = S("P45") + 0.5
    syn("M11", SM.piano_phrase([(0.0, 70, 3.0, .4), (2.6, 67, 3.0, .36), (5.4, 63, 4.0, .34)], E("P45") - t45 + 2.0), t45, -23, 0, 1.5, "piano: single notes")
    # ---------------- M12 relief: Cold Orbit warmth + the lighter piano motif under the chess game
    track("M12", "B", S("P48") + 0.8, E("P49"), 0.0, -26, 3.0, 2.5, note="Cold Orbit warmth")
    light = [(t * 0.95, [m + 12 for m in (n if isinstance(n, list) else [n])], d, v * .7) for t, n, d, v in SM.ENDING_NOTES[:5]]
    syn("M12", SM.piano_phrase(light, E("P49") - S("P49") + 2.0)[:int((E("P49") - S("P49")) * SR)], S("P49") + 0.4, -21, 0.2, 2.0, "lighter piano motif")
    # ---------------- M13 cliffhanger: music out for Okafor's reply; horizon motif grows; P54 blink pulse; two piano notes
    syn("M13", SY.horizon(E("P51") - S("P51") + 1.0), S("P51") + 1.0, -32, 3.0, 0.0, "horizon motif begins, very faint")
    syn("M13", SY.horizon(E("P52") - S("P52")), S("P52"), -24, 2.0, 1.5, "horizon motif full (below the on-screen reading, no voice here)")
    syn("M13", SY.horizon(E("P53") - S("P53"), pulse=False), S("P53"), -33, 1.0, 1.5, "held hum")
    tblink = S("P54") + 0.70 * (ev("P54", "HOLD")[0] - S("P54"))
    syn("M13", SY.horizon_pulse(), tblink - 0.25, -24, note="one carrier pulse on the blink")
    t2 = vo("P54_N_3")[1] + 0.2
    syn("M13", SM.piano_phrase([(0.0, 70, 2.4, .36), (1.2, 67, 2.8, .34)], 4.0)[:int(min(4.0, ev("P54", "HOLD")[1] - t2 + 2.5) * SR)], t2, -17, 0, 1.2, "first two notes, unresolved")
    # ---------------- M14 end card: haunt drone + slowed chime, with the horizon carrier woven in
    syn("M14", SM.haunt(TL["end"]["dur"]), S("E1"), -9, note="Part 1 haunt")
    syn("M14", SY.horizon(TL["end"]["dur"] - 1.0, pulse=False), S("E1") + 0.5, -34, 1.5, 1.5, "horizon carrier, faint")
    syn("M14", SY.slow_chime(sfx("halo_chime_low"), .8), S("E1") + 1.4, -13, note="slowed HALO chime")

    # ================= SOUND EFFECTS
    room = sfx("room_tone_loop")
    # room tone: every interior scene (exteriors P03, P04, P07 and graphics-only P31/P32/P52 differ)
    interiors = [("P05", "P06"), ("P08", "P13"), ("P15", "P15"), ("P17", "P30"), ("P34", "P51"), ("P53", "P54")]
    for a, b in interiors:
        bed(room, S(a), E(b), -24, 1.5, 1.5, "room_tone_loop")
    bed(room, S("P14"), S("P14") + 2.0, -24, 0.3, 1.8, "room_tone_loop (falls away)")
    bed(room, S("P16"), E("P16"), -34, 0.5, 0.5, "room_tone_loop (near silence)")
    bed(room, S("P31"), E("P33"), -30, 1.0, 0.3, "room_tone_loop (very low)")
    # P01-P02: key press, console hum, key release, hum cuts
    one("key_press_single", S("P01") + 0.35, -8, "key press")
    hum = SY.hum50(S("P02") + 0.05 - (S("P01") + 0.6)); place(fx, hum, S("P01") + 0.6, -24, 2.0, 0.02); fxlog.append(dict(sfx="50 Hz console hum", t=round(S("P01") + .6, 2), gain_db=-24))
    one(SY.key_release(), S("P02") + 0.05, -12, "key release")
    # P03-P04 exteriors / storm recap
    bed(SY.wind_ext(30), S("P03"), E("P03"), -26, 1.0, 1.0, "airless exterior wind")
    bed("storm_ambience", S("P04"), E("P04") + 0.4, -18, 0.6, 0.6)
    # P05 a faint run of message tones, overlapping, like a memory
    for i, dt in enumerate((0.6, 1.5, 2.1, 3.3, 4.0, 5.4)):
        one("msg_incoming_station", S("P05") + dt, -26 - 2 * (i % 3), "msg_incoming_station (memory run)")
    # P06 key press + Part 1's long outgoing tone
    t6 = ev("P06", "SCREEN")[0]; one("key_press_single", t6 - 0.25, -12, "key press"); one("msg_outgoing", t6, -14, "outgoing tone")
    # P07 exterior: airless wind, the dish motor's faint settle
    bed(SY.wind_ext(30), S("P07"), E("P07"), -24, 1.5, 1.5, "airless exterior wind")
    one("dish_motor_whine", S("P07") + 0.6, -26, "dish motor settle")
    # P08 incoming tone + console fan
    one("msg_incoming_station", ev("P08", "SCREEN")[0] - 0.2, -14, "incoming tone")
    bed(SY.fan(20), S("P08"), E("P12"), -33, 1.5, 1.5, "console fan")
    # P11 HALO chime precedes its line
    one("halo_chime", vo("P11_HALO_1")[0] - 0.5, -12, "HALO chime")
    # P12 message tone; the smallest exhale of a laugh
    one("msg_incoming_station", ev("P12", "SCREEN")[0] - 0.15, -14, "message tone")
    one("exhale", vo("P12_N_1")[0] - 0.9, -22, "Ira: small exhale of a laugh")
    # P13 slow-scan receive warble
    one(SY.warble(), S("P13") + 0.2, -22, "image-receive warble")
    # P17 pin into cork; a small breath
    one(SY.pin_cork(), S("P17") + 0.6, -14, "pin into cork")
    # P18 HALO chime
    one("halo_chime", vo("P18_HALO_1")[0] - 0.5, -13, "HALO chime")
    # P19 message tone
    one("msg_incoming_station", ev("P19", "SCREEN")[0] - 0.15, -14, "message tone")
    # P20 scroll ticks, faint radio texture
    for dt in (0.4, 3.2, 6.6): one("scroll_ticks", S("P20") + dt, -18, "scroll ticks")
    bed("static_bed", S("P20"), E("P20"), -36, 1.5, 1.5)
    # P21 scrolling stops: a single soft UI tick; then HALO's chime
    one("tablet_tap", S("P21") + 0.3, -18, "UI tick")
    one("halo_chime_soft", vo("P21_HALO_1")[0] - 0.5, -14, "HALO chime")
    # P23 midnight: automatic transmission chirp
    one(SY.chirp(), S("P23") + 0.4, -20, "automatic transmission chirp")
    # P24-P25 pipe tick, whooshes
    pt = SY.pipe_tick(); t = S("P24") + 0.8; i = 0
    while t < E("P25") - 0.3:
        place(fx, pt, t, -26 - (i % 3) * 2); t += (1.35, 1.6, 1.45)[i % 3]; i += 1
    fxlog.append(dict(sfx="pipe tick (pattern)", t=round(S("P24") + .8, 2), t_out=round(E("P25"), 2), gain_db=-26))
    th = ev("P25", "SCREEN"); one(SY.whoosh(), th[0] + (th[1] - th[0]) * .33 - .6, -18, "time-lapse whoosh 1"); one(SY.whoosh(), th[0] + (th[1] - th[0]) * .66 - .6, -18, "time-lapse whoosh 2")
    # P26 audio-message tone (warmer, two notes); Meera; newborn murmur at the end; no music
    one(SY.audio_msg_tone(), ev("P26", "SCREEN")[0] - 0.1, -16, "audio-message tone")
    one(SY.newborn(), vo("P26_MEERA_1")[1] - 0.2, -34, "newborn murmur (very faint)")
    # P29 cable click into the port; the unit's fan spins up
    one(SY.cable_click(), S("P29") + 0.8, -14, "cable click"); one(SY.fan_spin(3.5), S("P29") + 1.3, -26, "recorder fan spin-up")
    # P30 data ticks
    bed(SY.data_ticks(4.0), S("P30"), E("P30"), -28, 0.8, 0.8, "data ticks")
    # P32 the day-3 replay: each character a soft key tick (the hook's key sound), uneven, tired rhythm
    s32 = ev("P32", "SCREEN"); txt = SC["P32"]["events"][0]["text"]; t = s32[0] + 0.15; rr = np.random.default_rng(3)
    span32 = s32[1] - s32[0] - 0.4; per = span32 / len(txt)
    for ch in txt:
        if ch != " ": place(fx, sfx("key_press_single"), t, -24 + rr.uniform(-2, 1))
        t += per * (1.9 if ch in ".," else 1.0) * rr.uniform(.6, 1.3)
        if t > s32[1] - 0.1: break
    fxlog.append(dict(sfx="key_press_single (replay ticks, per character)", t=round(s32[0], 2), t_out=round(s32[1], 2), gain_db=-24))
    # P34 vigil memory: room tone filtered as memory, faint key ticks from another room
    bed(band_lp(room, 600), S("P34"), E("P34"), -22, 1.5, 1.5, "room tone, low-passed (memory)")
    for dt in (1.2, 1.5, 3.9, 4.1, 4.4, 6.8): place(fx, band_lp(sfx("key_press_single"), 900), S("P34") + dt, -30)
    # P35 HALO chime, softer than ever
    one("halo_chime_soft", vo("P35_HALO_1")[0] - 0.6, -19, "HALO chime (softest)")
    # P39 unlock tone; P40 HALO chime; P41 message tone
    one(SY.unlock_tone(), S("P39") + 0.4, -18, "unlock tone")
    one("halo_chime", vo("P40_HALO_1")[0] - 0.5, -14, "HALO chime")
    one("msg_incoming_station", ev("P41", "SCREEN")[0] - 0.15, -14, "message tone")
    # P43 metal scrape off the rack; one breath
    one(SY.metal_scrape(), S("P43") + 0.0, -19, "pry bar scraped off the rack")
    one("exhale", S("P43") + 2.4, -22, "one breath")
    # P44 metal creak as she leans (the held beat)
    one(SY.metal_creak(), ev("P44", "HOLD")[0], -16, "metal creak under load")
    one(SY.metal_creak(), S("P44") + 1.0, -24, "metal creak (faint)")
    # P46 the bar on the grating: one clean ring, decaying
    one(SY.bar_ring()[:int(1.1 * SR)] * np.r_[np.ones(int(0.4 * SR)), np.linspace(1, 0, int(0.7 * SR)) ** 1.5], tring, -13, "bar ring on the grating")
    # P47 connector latch, upload hum
    one(SY.latch(), S("P47") - 0.25, -19, "connector latch"); bed(SY.upload_hum(E("P47") - S("P47")), S("P47") + 0.6, E("P47") + 0.4, -30, 1.0, 1.5, "upload hum")
    # P48 Part 1's long outgoing tone, fading into distance
    one("msg_outgoing", S("P48") + 0.3, -14, "outgoing tone")
    # P49 chess pieces
    for dt in (1.2, 6.0, 11.5): one("chess_piece", S("P49") + dt, -14, "chess piece")
    # P50 incoming tone; P51 console fan only
    one("msg_incoming_station", ev("P50", "SCREEN")[0] - 0.15, -14, "incoming tone")
    bed(SY.fan(20), S("P50"), E("P51"), -31, 1.0, 1.5, "console fan")
    # P53 HALO chime before its answers, slower than ever
    _ch = SY.slow_chime(sfx("halo_chime"), .85)[:int(0.5 * SR)]; _ch = _ch * np.linspace(1, 0, len(_ch))[:, None] ** 1.5 if _ch.ndim > 1 else _ch * np.linspace(1, 0, len(_ch)) ** 1.5
    one(_ch, vo("P53_IRA_1")[1] + 0.03, -19, "HALO chime, slowed, ends before No.")

    # ================= VOICE
    v = np.zeros((N, 2), np.float32); vlog = []
    VG = {"N": 0.0, "HALO": 1.5, "IRA": 1.0, "IRA_REC": 1.0, "MEERA": 2.0}   # Part 1 lifts; Meera 1 dB over Ira
    for s in TL["scenes"]:
        for e in s["events"]:
            if e["kind"] in VG:
                a, _ = sf.read(os.path.join(W, "vo", e["file"] + ".wav"), dtype="float32")
                place(v, a, s["start"] + e["t"], VG[e["kind"]]); vlog.append(dict(file=e["file"], t=round(s["start"] + e["t"], 3), dur=e["dur"]))
    return mus, fx, v, cues, fxlog, vlog


def band_lp(x, fc):
    f = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(np.fft.rfft(x) / np.sqrt(1 + (f / fc) ** 8), len(x)).astype(np.float32)


DUCK_DB, DUCK_LOW_DB, ATT, REL = -12.0, -6.0, 0.08, 0.45   # Part 1 two-band ducking


def duck(music, vo):
    env = np.convolve(np.abs(vo[:, 0]), np.ones(int(.05 * SR)) / int(.05 * SR), mode="same")
    sp = (env > db(-42)).astype(np.float32); out = np.zeros_like(sp); acc = 0.0; step = 48
    aa, ar = np.exp(-1 / (ATT * SR)), np.exp(-1 / (REL * SR))
    for i in range(0, len(sp), step):
        c = aa ** step if sp[i] > acc else ar ** step; acc = c * acc + (1 - c) * sp[i]; out[i:i + step] = acc
    f = np.fft.rfftfreq(len(music), 1 / SR); low = np.empty_like(music)
    for c in range(2): low[:, c] = np.fft.irfft(np.fft.rfft(music[:, c]) / np.sqrt(1 + (f / 250.0) ** 8), len(music))
    return low * (db(DUCK_LOW_DB) ** out)[:, None] + (music - low) * (db(DUCK_DB) ** out)[:, None]


def silences():
    """Designed silences (05_sound_design.md section 4). 'true': nothing at all. 'silent': no voice, no music,
    only the faintest room tone. Held moments keep their sound."""
    out = []
    for s in TL["scenes"]:
        for e in s["events"]:
            if e["kind"] == "HOLD" and e["hold"] == "silent":
                true = s["id"] in ("P02", "P33", "P54")
                out.append((s["id"], s["start"] + e["t"], s["start"] + e["t"] + e["dur"], "true" if true else "faint room tone"))
    return out


def apply_silences(mus, fx):
    for sid, t0, t1, kind in silences():
        i0, i1, r = int(t0 * SR), int(t1 * SR), int(.12 * SR)
        g = np.zeros(i1 - i0); 
        mus[i0:i1] *= g[:, None]; mus[i0 - r:i0] *= ramp(r, 1, 0)[:, None]
        if kind == "true":
            fx[i0:i1] = 0; fx[i0 - r:i0] *= ramp(r, 1, 0)[:, None]
        else:
            fx[i0:i1] *= db(-10)
        if sid != "P54":   # sound returns gently after the silence (P54 goes to black)
            mus[i1:i1 + r] *= ramp(r, 0, 1)[:, None]
            if kind == "true": fx[i1:i1 + r] *= ramp(r, 0, 1)[:, None]
    # P54: the final silence runs to black; the end card's own sound starts at E1
    return mus, fx


def lufs(path):
    p = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    L = p.stderr.splitlines(); I = float([l for l in L if l.strip().startswith("I:")][-1].split()[1]); TP = float([l for l in L if l.strip().startswith("Peak:")][-1].split()[1])
    return I, TP


def main():
    mus, fx, v, cues, fxlog, vlog = build()
    mus = duck(mus, v); mus, fx = apply_silences(mus, fx)
    mix = v + mus + fx
    for name, x in (("VO", v), ("MUSIC", mus), ("SFX", fx)):
        sf.write(os.path.join(OUT, f"stem_{name}.wav"), x[:int(TOTAL * SR)], SR, subtype="PCM_24")
    raw = os.path.join(OUT, "_premaster.wav"); sf.write(raw, mix[:int(TOTAL * SR)], SR, subtype="FLOAT")
    I, _ = lufs(raw); g = -14.0 - I
    m = os.path.join(OUT, "master.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", f"volume={g:.2f}dB,alimiter=limit=0.79:attack=3:release=60:level=disabled",
                    "-ar", str(SR), "-c:a", "pcm_s24le", m], check=True)
    I2, TP2 = lufs(m); os.remove(raw)
    json.dump(dict(total=TOTAL, gain_db=round(g, 2), lufs=I2, true_peak=TP2, music_cues=cues, sfx=fxlog, voice=vlog,
                   silences=[dict(scene=a, start=round(b, 2), end=round(c, 2), kind=d) for a, b, c, d in silences()]),
              open(os.path.join(OUT, "mix_report.json"), "w"), indent=1)
    print(f"master: {I2:.1f} LUFS, true peak {TP2:.1f} dBTP, length {TOTAL:.1f} s")


if __name__ == "__main__":
    main()
