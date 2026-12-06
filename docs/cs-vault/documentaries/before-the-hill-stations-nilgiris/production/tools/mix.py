#!/usr/bin/env python3
"""
Soundtrack mix for "Before the Hill Stations".
  python3 mix.py <voice>
Inputs : render/timeline_<voice>.json, narration/<voice>/CH*.wav, render/audio/MUSIC_/SFX_<voice>.wav (score.py),
         render/audio/DESIGN_<voice>.wav (logo, headphones cue, series card, chapter-card typing).
Outputs: render/audio/VOICE_<voice>.wav, MIX_<voice>.wav (48 kHz stereo 24-bit, -14 LUFS integrated, TP <= -1.5 dBTP)
         render/audio/mix_report_<voice>.json  (levels, ducking margins, silences)
Music levels per chapter follow the intensity map in 01_research_and_direction.md (values are pre-ducking).
Ducking: two-band (speech band -12 dB, lows -6 dB), attack 80 ms, release 450 ms.
"""
import json, os, subprocess, sys
import numpy as np
import soundfile as sf

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "..", "..", ".."))

# target music level (dBFS RMS, unducked) per chapter, relative scale matching the intensity map
MUSIC_DB = {0: -24, 1: -26, 2: -25, 3: -24, 4: -23, 5: -23, 6: -23, 7: -26}
SFX_DB = -27
DESIGN_PEAK_DB = -4.0   # loudest design hit (the logo impact) before the master loudness normalisation


def db(x): return 10 ** (x / 20)


def load(path, ch=2):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    a = np.frombuffer(p.stdout, np.float32)
    return a.reshape(-1, ch).copy() if ch > 1 else a.copy()


def smooth(x, sec):
    """Centred moving average (cumulative sum; O(n))."""
    k = max(1, int(sec * SR))
    c = np.cumsum(np.pad(x, (k // 2, k - k // 2), mode="edge"), dtype=np.float64)
    return ((c[k:] - c[:-k]) / k)[: len(x)]


def rms_db(x):
    return 20 * np.log10(np.sqrt(np.mean(x.astype(np.float64) ** 2)) + 1e-12)


def env_follow(x, att=0.08, rel=0.45, win=0.02):
    """Smoothed amplitude envelope (one value per sample) of mono x."""
    hop = int(win * SR)
    n = len(x) // hop
    fr = np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1))
    out = np.zeros(n)
    a_a, a_r = np.exp(-win / att), np.exp(-win / rel)
    acc = 0.0
    for i, v in enumerate(fr):
        acc = a_a * acc + (1 - a_a) * v if v > acc else a_r * acc + (1 - a_r) * v
        out[i] = acc
    e = np.repeat(out, hop)
    return np.concatenate([e, np.full(len(x) - len(e), e[-1] if len(e) else 0)])


def split_bands(x, fc=250):
    """Low/high split without big FFTs: a two-pass box filter (first null at fc) per channel, float32."""
    k = int(SR / fc)
    low = np.empty_like(x, dtype=np.float32)
    for c in range(x.shape[1]):
        y = x[:, c].astype(np.float64)
        for _ in range(2):
            cs = np.cumsum(np.pad(y, (k // 2, k - k // 2)))
            y = (cs[k:] - cs[:-k])[: len(x)] / k
        low[:, c] = y
    return low, (x - low).astype(np.float32)


def loudnorm(inp, out, I=-14.0, TP=-1.5):
    m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", inp, "-af", f"loudnorm=I={I}:TP={TP}:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    js = json.loads(m[m.rindex("{"): m.rindex("}") + 1])
    af = (f"loudnorm=I={I}:TP={TP}:LRA=11:linear=true:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
          f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']},aresample={SR}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", inp, "-af", af, "-ar", str(SR), "-c:a", "pcm_s24le", out], check=True)
    m2 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", out, "-af", f"loudnorm=I={I}:TP={TP}:print_format=json",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    return json.loads(m2[m2.rindex("{"): m2.rindex("}") + 1])


def main():
    voice = sys.argv[1] if len(sys.argv) > 1 else "hm_omega"
    tl = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    N = int(tl["total"] * SR) + SR
    od = os.path.join(ROOT, "render", "audio")

    # ---- voice: each block placed at its timeline position
    V = np.zeros(N, np.float32)
    cache = {}
    for v in tl["vox"]:
        if v["file"] not in cache:
            cache[v["file"]] = load(os.path.join(ROOT, "narration", voice, v["file"]), 1)
        a = cache[v["file"]][int(v["src0"] * SR): int(v["src1"] * SR)]
        s = int(v["t0"] * SR)
        V[s: s + len(a)] += a[: N - s]
    V *= db(2.0)  # chapter files are -18 LUFS; voice sits at about -16 before the master
    sf.write(os.path.join(od, f"VOICE_{voice}.wav"), V.astype(np.float32), SR, subtype="PCM_24")

    # ---- music: per-chapter level, then two-band ducking under the voice
    M = load(os.path.join(od, f"MUSIC_{voice}.wav"))[:N]
    M = np.pad(M, ((0, N - len(M)), (0, 0)))
    gain = np.ones(N)
    for c in tl["chapters"]:
        s, e = int(c["t0"] * SR), int(c["t1"] * SR)
        seg = M[s:e]
        act = seg[np.abs(seg).max(axis=1) > 1e-4]
        cur = rms_db(act) if len(act) else -90
        g = db(MUSIC_DB[c["ch"]] - cur) if cur > -80 else 1.0
        gain[s:e] = g
    # smooth chapter-to-chapter level changes over 1.5 s
    gain = smooth(gain, 1.5)
    M *= gain[:, None]
    # map beat lift (+4 dB over the visual-only 15 s) and end-screen level
    beat = next(v for v in tl["vox"] if v["block"] == "6.05")["t1"]
    s0, s1 = int(beat * SR), int((beat + 15.0) * SR)
    lift = np.ones(N); lift[s0:s1] = db(4.0)
    lift = smooth(lift, 1.5)
    M *= lift[:, None]
    ve = env_follow(V)
    thr = db(-38)
    duck_amt = np.clip((20 * np.log10(ve + 1e-9) - 20 * np.log10(thr)) / 10, 0, 1)
    low, high = split_bands(M)
    M = low * db(-6 * duck_amt)[:, None] + high * db(-12 * duck_amt)[:, None]

    # ---- SFX (wind, bell) and the logo sting (its own audio)
    S_ = load(os.path.join(od, f"SFX_{voice}.wav"))[:N]
    S_ = np.pad(S_, ((0, N - len(S_)), (0, 0)))
    act = S_[np.abs(S_).max(axis=1) > 1e-4]
    S_ *= db(SFX_DB - rms_db(act)) if len(act) else 1
    S_ *= db(-6 * duck_amt)[:, None]
    # ---- DARK FILES sound design (logo, headphones cue, series card, chapter cards): fixed level, light duck
    D_ = load(os.path.join(od, f"DESIGN_{voice}.wav"))[:N]
    D_ = np.pad(D_, ((0, N - len(D_)), (0, 0)))
    D_ *= db(DESIGN_PEAK_DB) / (np.max(np.abs(D_)) + 1e-9)
    D_ *= db(-5 * duck_amt)[:, None]
    # music and ambience stay out of the logo intro and the headphones card: the story's sound starts with the hook
    hook = tl["chapters"][0]["t0"]
    win = np.ones(N); win[: int((hook - 0.8) * SR)] = 0.0
    win = smooth(win, 0.6)
    M *= win[:, None]; S_ *= win[:, None]
    STG = D_
    MIX = V[:, None] + M + S_ + STG
    pre = os.path.join(od, f"MIX_pre_{voice}.wav")
    sf.write(pre, MIX.astype(np.float32), SR, subtype="FLOAT")
    final = os.path.join(od, f"MIX_{voice}.wav")
    meas = loudnorm(pre, final)

    # ---- report: ducking margin (speech band voice vs music) while narration is active
    win_s = int(0.4 * SR)
    margins = []
    for v in tl["vox"]:
        s, e = int(v["t0"] * SR), int(v["t1"] * SR)
        for i in range(s, e - win_s, win_s):
            vv = V[i:i + win_s]; mm = high[i:i + win_s].mean(axis=1) * db(-12 * duck_amt[i:i + win_s])
            if np.sqrt(np.mean(vv ** 2)) > db(-40):
                margins.append(rms_db(vv) - rms_db(mm))
    rep = dict(voice=voice, total_s=tl["total"], integrated_lufs=float(meas["input_i"]), true_peak_dbtp=float(meas["input_tp"]),
               lra=float(meas["input_lra"]), duck_margin_db_p5=float(np.percentile(margins, 5)),
               duck_margin_db_median=float(np.median(margins)), music_targets_db=MUSIC_DB)
    json.dump(rep, open(os.path.join(od, f"mix_report_{voice}.json"), "w"), indent=1)
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
