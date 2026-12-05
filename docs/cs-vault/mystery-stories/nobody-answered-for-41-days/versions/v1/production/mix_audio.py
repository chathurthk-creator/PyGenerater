#!/usr/bin/env python3
"""
Builds the full soundtrack for "Nobody Answered for 41 Days":
  voice stems (tts/out/stems) + music cues (assets/music) + SFX (assets/sfx) + room tone
  -> render/audio/MUSIC.wav, SFX.wav, VOICE.wav, MIX_premaster.wav, MIX_master.wav (48 kHz stereo, 24-bit)
All cue times are anchored to the locked scene starts and to the measured voice timings in
tts/out/render_report.json, so the mix stays in sync with the picture.
Run with the same Python as generate_tts.py (numpy + soundfile), ffmpeg on PATH.
"""
import json
import os
import subprocess
import sys

import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "_build"))
from audio_direction import MUSIC, TRACKS  # noqa: E402

SR = 48000
CFG = json.load(open(os.path.join(ROOT, "tts", "tts_lines.json")))
REP = json.load(open(os.path.join(ROOT, "tts", "out", "render_report.json")))
TOTAL = CFG["total"]
N = int(TOTAL * SR) + SR * 2
START = {s["id"]: s["start"] for s in CFG["scenes"]}
END = {s["id"]: s["start"] + s["dur"] for s in CFG["scenes"]}
INTRO = (CFG["intro"]["start"], CFG["intro"]["start"] + CFG["intro"]["dur"])
INTRO_CLIP = os.path.join(ROOT, "video", "assets", "intro", "CS_Vault_intro.mp4")
VOX = {x["file"]: x for x in REP if x.get("file")}
READS = [x for x in REP if x["role"] == "TEXT"]
OUT = os.path.join(HERE, "render", "audio")
MUSIC_DIR = os.path.join(HERE, "assets", "music")
SFX_DIR = os.path.join(HERE, "assets", "sfx")


def db(x):
    return 10 ** (x / 20)


def read_t(sid, k=0):
    return [x for x in READS if x["scene"] == sid][k]["film_in"]


def load(path, stereo=True):
    """Decode any audio file to float32 48 kHz via ffmpeg."""
    ch = 2 if stereo else 1
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    a = np.frombuffer(p.stdout, dtype=np.float32)
    return a.reshape(-1, ch) if stereo else a


def ramp(n, a, b):
    return np.linspace(a, b, max(n, 1))


def place(track, clip, t0, gain_db=0.0, fade_in=0.0, fade_out=0.0):
    clip = clip.copy() * db(gain_db)
    if clip.ndim == 1:
        clip = np.stack([clip, clip], axis=1)
    fi, fo = int(fade_in * SR), int(fade_out * SR)
    if fi:
        clip[:fi] *= ramp(fi, 0, 1)[:, None]
    if fo:
        clip[-fo:] *= ramp(fo, 1, 0)[:, None]
    s = int(t0 * SR)
    e = min(N, s + len(clip))
    track[s:e] += clip[: e - s]


SFX_CACHE = {}


def sfx(name):
    if name not in SFX_CACHE:
        SFX_CACHE[name] = load(os.path.join(SFX_DIR, name + ".wav"), stereo=False)
    return SFX_CACHE[name]


def segment(name, t0, t1, gain, fi=0.5, fo=0.5):
    """Loop an SFX bed between t0 and t1."""
    src = sfx(name)
    n = int((t1 - t0) * SR)
    reps = int(np.ceil(n / len(src)))
    return dict(clip=np.tile(src, reps)[:n], t0=t0, gain=gain, fi=fi, fo=fo)


def anchor(a):
    sid, what = a
    if isinstance(what, (int, float)):
        return START[sid] + what
    if what == "end":
        return END[sid]
    if what == "noise":
        return VOX["S21_NAR"]["film_out"]
    if what == "line":
        return VOX["S24_IRA_1"]["film_in"] - 0.3
    if what == "line3":
        return VOX["S25_HALO_3"]["film_in"]
    if what == "silence":
        return VOX["S26_NAR"]["film_out"]
    raise ValueError(a)


def build_music():
    mus = np.zeros((N, 2), dtype=np.float32)
    files = {k: os.path.join(MUSIC_DIR, f"{k}_{v['file']}") for k, v in TRACKS.items()}
    cache = {}
    cue_log = []
    for c in MUSIC:
        k = c["track"]
        if k not in cache:
            cache[k] = load(files[k])
        t0, t1 = anchor(c["start"]), anchor(c["end"])
        if c["id"] == "M10":
            t1 = VOX["S35_NAR"]["film_out"] + 1.5
        a = cache[k][int(c["off"] * SR): int((c["off"] + t1 - t0) * SR)].copy()
        if c["id"] == "M7":  # sub pulse only: steep low-pass at 200 Hz
            for ch in range(2):
                X = np.fft.rfft(a[:, ch])
                f = np.fft.rfftfreq(len(a), 1 / SR)
                a[:, ch] = np.fft.irfft(X / (1 + (f / 200.0) ** 8), len(a))
            gain = c["gain"] - 2
        else:
            gain = c["gain"]
        if c["id"] == "M3":  # 1.5 s dropout on 'already waiting' (S15)
            ch = VOX["S15_NAR"]["chunks"][1]
            d0 = ch["film_in"] + 0.55 * (ch["film_out"] - ch["film_in"]) - t0
            env = np.ones(len(a))
            i0, i1, r = int(d0 * SR), int((d0 + 1.5) * SR), int(0.15 * SR)
            env[i0:i1] = 0
            env[i0 - r:i0] = ramp(r, 1, 0)
            env[i1:i1 + r] = ramp(r, 0, 1)
            a *= env[:, None]
        if c["id"] == "M9":  # -6 dB under S32 narration
            env = np.ones(len(a))
            i0 = int((START["S32"] - t0) * SR)
            r = int(1.0 * SR)
            env[i0:] = db(-6)
            env[i0 - r:i0] = ramp(r, 1, db(-6))
            a *= env[:, None]
        fo = c["fade_out"] if c["fade_out"] else 0.04  # hard stops still get a 40 ms de-click
        if c["id"] == "M10":
            fo = 3.0
        place(mus, a, t0, gain, c["fade_in"], fo)
        cue_log.append(dict(id=c["id"], track=k, film_in=round(t0, 2), film_out=round(t1, 2), file_offset=c["off"],
                            gain_db=gain, fade_in=c["fade_in"], fade_out=fo))
    return mus, cue_log


def build_sfx():
    fx = np.zeros((N, 2), dtype=np.float32)
    ev = []  # (name or bed dict, time, gain)

    def one(name, t, g):
        ev.append(("one", name, t, g))

    # ---- room tone (interior only), with deliberate silences
    room = [("S01", 0.0, "S02", None, -2), ("S05", 0.0, "S05", None, 0), ("S07", 0.4, "S11", None, 0),
            ("S13", 0.0, "S19", None, 0), ("S23", 0.0, "S23", None, 0), ("S24", 0.0, "S24", None, -4),
            ("S27", 0.0, "S34", None, -3)]
    for a, ao, b, _, g in room:
        ev.append(("bed", segment("room_tone_loop", START[a] + ao, END[b], -24 + g, 1.0, 1.0)))
    # S25: room tone fades out across the confession
    seg = segment("room_tone_loop", START["S25"], VOX["S25_HALO_3"]["film_in"], -24 - 4, 0.2, 3.0)
    ev.append(("bed", seg))
    # S26: digital silence after 'never received', then room tone returns very low
    ev.append(("bed", segment("room_tone_loop", START["S26"], VOX["S26_NAR"]["film_out"], -34, 1.5, 0.05)))
    ev.append(("bed", segment("room_tone_loop", VOX["S26_NAR"]["film_out"] + 1.6, END["S26"], -30, 2.0, 0.5)))
    # ---- exterior beds
    ev.append(("bed", segment("storm_ambience", START["S03"], END["S04"], -20, 1.5, 1.5)))
    ev.append(("bed", segment("storm_ambience", START["S06"], END["S06"] + 0.6, -15, 1.5, 0.8)))
    ev.append(("bed", segment("storm_ambience", START["S35"], VOX["S35_NAR"]["film_out"] + 1.0, -22, 2.0, 2.0)))
    # ---- S01-S02
    one("static_burst", START["S01"] + 0.6, -4)
    one("earth_incoming_distorted", START["S01"] + 1.2, -14)
    one("pencil_scratch", START["S02"] + 0.4, -6)
    # ---- Act 1
    one("msg_incoming_station", START["S04"] + 1.0, -14)
    for f in ("S05_HALO_1", "S05_HALO_2", "S07_HALO_1", "S11", "S19_HALO_1", "S28_HALO_1"):
        if f == "S11":
            one("halo_chime", START["S11"] + 0.2, -14)
        else:
            one("halo_chime" if not f.startswith("S19") else "halo_chime_soft", VOX[f]["film_in"] - 0.4, -10)
    n6 = VOX["S06_NAR"]["chunks"]
    one("electrical_flicker", n6[1]["film_in"], -10)
    one("power_down", n6[2]["film_out"] - 0.2, -4)
    one("electrical_flicker", START["S07"] + 0.0, -13)
    ev.append(("bed", segment("tick_loop", START["S08"], END["S08"], -10, 1.0, 1.0)))
    one("msg_incoming_station", read_t("S09") - 0.1, -8)
    one("exhale", VOX["S09_NAR"]["chunks"][1]["film_in"] - 1.0, -12)
    # ---- Act 2
    one("keys_typing", START["S10"] + 0.4, -16)
    one("mug_down", START["S10"] + 3.2, -12)
    one("msg_incoming_station", START["S10"] + 6.8, -18)
    one("tablet_tap", START["S11"] + 0.8, -10)
    ev.append(("bed", segment("suit_breathing_slow", START["S12"], END["S12"], -12, 1.0, 1.0)))
    one("tether_clink", START["S12"] + 3.0, -12)
    one("tether_clink", START["S12"] + 6.2, -14)
    ev.append(("bed", segment("printer_loop", START["S13"], END["S13"] + 0.6, -12, 1.0, 1.0)))
    ev.append(("bed", segment("sub_pulse", START["S14"], END["S14"], -18, 2.0, 2.0)))
    c15 = VOX["S15_NAR"]["chunks"]
    one("kettle_click", c15[0]["film_out"] - 0.1, -10)
    one("msg_incoming_station", c15[0]["film_out"] + 0.25, -10)  # the impossibly fast reply
    one("pencil_scratch", START["S16"] + 0.4, -8)
    one("msg_incoming_station", read_t("S16") - 0.2, -12)
    t17 = read_t("S17", 0)
    one("keys_typing", t17, -14)
    one("msg_incoming_station", read_t("S17", 1) - 0.1, -12)
    one("chess_piece", START["S18"] + 2.0, -10)
    one("chess_piece", START["S18"] + 8.6, -12)
    # ---- Act 3
    ev.append(("bed", segment("suit_breathing_fast", START["S20"], VOX["S22_NAR"]["film_out"], -12, 1.0, 1.5)))
    one("metal_ratchet", START["S20"] + 1.2, -10)
    one("gear_clunk", START["S20"] + 5.2, -8)
    one("dish_motor_whine", START["S21"] + 0.1, -18)
    one("static_burst", VOX["S21_NAR"]["film_out"], -5)
    ev.append(("bed", segment("static_bed", VOX["S21_NAR"]["film_out"] + 0.8, VOX["S22_NAR"]["film_out"] + 0.3, -13, 0.3, 0.05)))
    one("helmet_clunk", START["S23"] + 0.1, -8)
    one("scroll_ticks", START["S23"] + 1.0, -12)
    one("scroll_ticks", START["S23"] + 4.0, -14)
    one("halo_chime_low", VOX["S25_HALO_1"]["film_in"] - 1.1, -8)
    ev.append(("bed", segment("printer_loop", START["S27"] + 0.5, END["S27"], -26, 2.0, 2.0)))
    one("paper_rustle", START["S28"] + 0.2, -8)
    t29 = read_t("S29")
    one("key_press_single", t29 - 0.3, -10)
    one("msg_outgoing", t29 + 0.1, -10)
    ev.append(("bed", segment("tick_loop", START["S30"], END["S30"], -12, 1.5, 1.0)))
    one("earth_incoming_distorted", START["S31"], -6)
    one("key_taps_two", START["S33"] + 0.05, -10)
    one("msg_outgoing", START["S33"] + 0.85, -14)
    one("halo_chime_soft", VOX["S34_HALO_1"]["film_in"] - 0.5, -12)
    log = []
    for e in ev:
        if e[0] == "one":
            _, name, t, g = e
            place(fx, sfx(name), t, g)
            log.append(dict(sfx=name, film_in=round(t, 2), gain_db=g))
        else:
            b = e[1]
            place(fx, b["clip"], b["t0"], b["gain"], b["fi"], b["fo"])
            log.append(dict(sfx="bed", film_in=round(b["t0"], 2), film_out=round(b["t0"] + len(b["clip"]) / SR, 2),
                            gain_db=b["gain"]))
    # hard digital silence windows (nothing at all)
    for t0, t1 in ((VOX["S26_NAR"]["film_out"], VOX["S26_NAR"]["film_out"] + 1.6),):
        fx[int(t0 * SR): int(t1 * SR)] = 0
    return fx, log


def voice():
    v = np.zeros((N, 2), dtype=np.float32)
    for r in ("NARRATOR", "HALO", "IRA"):
        a, _ = sf.read(os.path.join(ROOT, "tts", "out", "stems", f"VO_{r}.wav"), dtype="float32")
        n = min(N, len(a))
        v[:n] += a[:n, None]
    return v


def duck(music, vo):
    """Sidechain-style ducking: music down up to 4 dB while any voice is speaking."""
    env = np.abs(vo[:, 0])
    w = int(0.05 * SR)
    env = np.convolve(env, np.ones(w) / w, mode="same")
    speaking = (env > db(-42)).astype(np.float32)
    # smooth: 250 ms attack / 700 ms release
    out = np.zeros_like(speaking)
    a_att, a_rel = np.exp(-1 / (0.25 * SR)), np.exp(-1 / (0.7 * SR))
    acc = 0.0
    step = 48  # 1 ms resolution for speed
    for i in range(0, len(speaking), step):
        x = speaking[i]
        coef = a_att ** step if x > acc else a_rel ** step
        acc = coef * acc + (1 - coef) * x
        out[i:i + step] = acc
    g = db(-4) ** out
    return music * g[:, None]


def lufs(path):
    p = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    lines = p.stderr.splitlines()
    i = [l for l in lines if l.strip().startswith("I:")][-1]
    tp = [l for l in lines if l.strip().startswith("Peak:")][-1]
    return float(i.split()[1]), float(tp.split()[1])


def main():
    os.makedirs(OUT, exist_ok=True)
    vo = voice()
    mus, cues = build_music()
    mus = duck(mus, vo)
    fx, fxlog = build_sfx()
    n = int(TOTAL * SR)
    pre = vo + mus + fx
    paths = {}
    for name, a in (("VOICE", vo), ("MUSIC", mus), ("SFX", fx), ("MIX_premaster", pre)):
        p = os.path.join(OUT, f"{name}.wav")
        sf.write(p, np.clip(a[:n], -1, 1), SR, subtype="PCM_24")
        paths[name] = p
    i_lufs, tp = lufs(paths["MIX_premaster"])
    gain = -14.0 - i_lufs
    master = os.path.join(OUT, "MIX_master.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", paths["MIX_premaster"], "-af",
                    f"volume={gain:.2f}dB,alimiter=limit=0.79:attack=5:release=80:level=false",
                    "-c:a", "pcm_s24le", "-ar", str(SR), master], check=True)
    # The CS Vault intro arrives already mastered (about -14 LUFS), so it is dropped into the master untouched,
    # in the gap left for it after S02 (nothing else plays there).
    m, _ = sf.read(master, dtype="float32")
    clip = load(INTRO_CLIP)
    s0 = int(INTRO[0] * SR)
    clip = clip[: min(len(clip), len(m) - s0, int((INTRO[1] - INTRO[0]) * SR))]
    m[s0:s0 + len(clip)] += clip
    sf.write(master, np.clip(m, -1, 1), SR, subtype="PCM_24")
    mi, mtp = lufs(master)
    json.dump(dict(premaster_lufs=i_lufs, premaster_peak=tp, master_gain_db=round(gain, 2), master_lufs=mi,
                   master_true_peak_dbfs=mtp, music_cues=cues, sfx_events=fxlog),
              open(os.path.join(OUT, "mix_report.json"), "w"), indent=1)
    for name in ("VOICE", "MUSIC", "SFX"):
        print(name, "LUFS %.1f peak %.1f" % lufs(paths[name]))
    print(f"premaster {i_lufs:.1f} LUFS -> master {mi:.1f} LUFS, true peak {mtp:.1f} dBFS (gain {gain:+.1f} dB)")


if __name__ == "__main__":
    main()
