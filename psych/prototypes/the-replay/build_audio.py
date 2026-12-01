"""
Prototype "The Replay": audio and timing build.

Uses the processed reference narration (Recording 1), aligns it word by word (local Whisper), builds an original
music bed and sound effects on those word times, mixes to the series standard (−14 LUFS, true peak ≤ −1 dBTP,
music at least 12 dB under the voice) and writes:

    psych/remotion/public/the-replay/mix.wav        the final mix used by the animation
    psych/remotion/public/the-replay/timeline.json  words, sentences and every animation beat (seconds)
    psych/prototypes/the-replay/build/               stems + subtitles.srt

    python psych/prototypes/the-replay/build_audio.py
"""

import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "psych" / "tools"))
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import voice  # noqa: E402
from src.audio import synth  # noqa: E402

SR = 48000
HERE = Path(__file__).parent
BUILD = HERE / "build"
PUB = ROOT / "psych" / "remotion" / "public" / "the-replay"
VOICE = ROOT / "psych" / "voice" / "reference" / "recording1_processed.wav"
SCRIPT = ["It's almost two in the morning.", "The evening went well.", "But one sentence keeps coming back.",
          "The same few seconds…", "Again, and again.", "Here is the strange part.",
          "The other person is probably not replaying it at all."]
LEAD = 0.7          # seconds of room before the first word
TAIL = 5.2          # Kabir's kitchen beat after the last word


def mono(x):
    return x.mean(1) if x.ndim > 1 else x


def place(bus, clip, at, db):
    clip = mono(clip) * 10 ** (db / 20)
    i = int(at * SR)
    if i >= len(bus):
        return
    n = min(len(clip), len(bus) - i)
    bus[i:i + n] += clip[:n]


def rewind(dur=0.55):
    """Tape-style rewind: a fast downward-to-upward chirp with a soft noise smear (original)."""
    t = np.arange(int(dur * SR)) / SR
    f = 300 + 2600 * (t / dur) ** 2
    chirp = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    smear = synth.shaped_noise(dur, 800, 6000, 7) * 0.25
    env = np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.08)
    return (chirp + smear) * env


def projector(dur):
    t = np.arange(int(dur * SR)) / SR
    whir = synth.shaped_noise(dur, 250, 1800, 11) * 0.5
    flutter = 0.75 + 0.25 * np.sin(2 * np.pi * 24 * t)
    return whir * flutter * np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.6)


def cafe_murmur(dur):
    t = np.arange(int(dur * SR)) / SR
    talk = synth.shaped_noise(dur, 250, 1500, 21) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 1.7 * t)))
    clink = np.zeros_like(t)
    for c in (0.6, 1.9):
        tt = t - c
        m = tt >= 0
        clink[m] += np.sin(2 * np.pi * 3400 * tt[m]) * np.exp(-tt[m] * 60) * 0.5
    return (talk * 0.6 + clink) * np.minimum(1, t / 0.2) * np.minimum(1, (dur - t) / 0.2)


def tap(dur=2.2):
    t = np.arange(int(dur * SR)) / SR
    water = synth.shaped_noise(dur, 600, 7000, 31) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t))
    return water * np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.4) * 0.5


def message_pop():
    t = np.arange(int(0.25 * SR)) / SR
    return (np.sin(2 * np.pi * 880 * t) + 0.5 * np.sin(2 * np.pi * 1320 * t)) * np.exp(-t * 28) * 0.4


def theme(dur, cold_from, cold_to, silent_from, silent_to):
    """'Quiet Mind' bed: a warm, slow piano-like figure over a soft pad (original). It cools during the replay and
    drops out completely for the signal moment."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    pad = np.zeros(n)
    chords = [[0, 4, 7, 11], [-3, 0, 4, 7], [5, 9, 12, 16], [2, 5, 9, 12]]
    for k, start in enumerate(np.arange(0, dur, 4.0)):
        a, b = int(start * SR), min(n, int((start + 5.0) * SR))
        tt = t[a:b] - start
        seg = sum(np.sin(2 * np.pi * 196 * 2 ** (s / 12) * tt) * (0.6 if s > 9 else 1) for s in chords[k % 4])
        pad[a:b] += seg * np.minimum(1, tt / 1.2) * np.minimum(1, np.maximum(0, (5.0 - tt)) / 1.2) / 4
    notes = [(0.4, 523.3), (1.2, 587.3), (2.0, 659.3), (4.4, 523.3), (5.2, 493.9), (6.0, 440.0),
             (20.4, 523.3), (21.2, 587.3), (22.0, 659.3), (23.6, 784.0)]
    keys = np.zeros(n)
    for at, f in notes:
        a = int(at * SR)
        if a >= n:
            continue
        tt = t[a:] - at
        keys[a:] += (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 1.6) * 0.35
    x = pad * 0.5 + keys
    cold = ((t >= cold_from) & (t < cold_to)).astype(float)
    k = np.ones(int(0.6 * SR)) / int(0.6 * SR)
    cold = np.convolve(cold, k, "same")
    lp = np.convolve(x, np.ones(24) / 24, "same")              # darker, duller while the memory turns cold
    x = x * (1 - cold) + lp * cold * 0.8
    mute = 1 - np.convolve(((t >= silent_from) & (t < silent_to)).astype(float), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    return x * mute / (np.abs(x).max() + 1e-9)


def main():
    BUILD.mkdir(parents=True, exist_ok=True)
    PUB.mkdir(parents=True, exist_ok=True)
    x = voice.decode(VOICE)
    W = voice.words(x)
    t0 = W[0]["s"] - LEAD
    x = x[int(t0 * SR): int((W[-1]["e"] + 0.6) * SR)]
    words = [{"w": w["w"], "s": round(w["s"] - t0, 3), "e": round(w["e"] - t0, 3)} for w in W]
    # sentences: map the script's sentences onto the recognised words in order
    sents, i = [], 0
    for s in SCRIPT:
        k = len(s.replace("…", " ").split())
        ws = words[i: i + k] if s != SCRIPT[-1] else words[i:]
        sents.append({"text": s, "s": ws[0]["s"], "e": ws[-1]["e"]})
        i += k
    S = sents
    total = round(S[-1]["e"] + TAIL, 2)
    wt = lambda token: next(w for w in words if w["w"].lower().strip(".,?!…").startswith(token))
    beats = {
        "cinema_in": S[2]["s"] - 0.35,                    # "But one sentence keeps coming back."
        "clip1": S[2]["s"] + 0.35,
        "rewind1": S[3]["s"] - 0.55, "clip2": S[3]["s"],  # "The same few seconds…"
        "rewind2": S[4]["s"] - 0.5, "clip3_cold": S[4]["s"],   # "again, and again."
        "freeze": S[5]["s"] - 0.15, "signal_draw": S[5]["s"] + 0.1,   # "Here's the strange part."
        "bars": S[6]["s"] - 0.1,                          # "The other person is probably…"
        "kitchen": wt("not")["s"] - 0.1,                  # "…not replaying it at all."
        "message": S[6]["e"] + 1.1,
        "end_fade": total - 0.9,
        "total": total,
    }
    beats = {k: round(v, 3) for k, v in beats.items()}

    n = int(total * SR)
    v = np.zeros(n)
    v[: len(x)] = x
    mus = theme(total, beats["clip3_cold"] - 0.3, beats["freeze"], beats["freeze"], beats["bars"] + 0.2)
    sfx = np.zeros(n)
    place(sfx, synth.clock_tick(0, beats["cinema_in"] + 0.2), 0.0, -36)
    place(sfx, projector(beats["freeze"] - beats["cinema_in"]), beats["cinema_in"], -38)
    for c in ("clip1", "clip2", "clip3_cold"):
        place(sfx, cafe_murmur(2.2), beats[c], -36 if c != "clip3_cold" else -40)
    place(sfx, rewind(), beats["rewind1"], -24)
    place(sfx, rewind(0.5), beats["rewind2"], -23)
    place(sfx, synth.sfx("shimmer"), beats["signal_draw"], -27)
    place(sfx, synth.sfx("soft_whoosh"), beats["bars"], -32)
    place(sfx, tap(2.0), beats["kitchen"] + 0.2, -36)
    place(sfx, message_pop(), beats["message"], -26)

    # ducking: music sits under the voice (≥ 12 dB in the speech band, by construction and checked below)
    env = np.convolve(np.abs(v), np.ones(int(0.08 * SR)) / int(0.08 * SR), "same")
    duck = 1 - 0.55 * np.clip(env / (np.percentile(env[env > 1e-4], 70) + 1e-9), 0, 1)
    duck = np.convolve(duck, np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    mus = mus * 10 ** (-27 / 20) * duck

    mix = v + mus + sfx
    for name, bus in (("voice", v), ("music", mus), ("sfx", sfx), ("mix_pre", mix)):
        out = BUILD / f"{name}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-c:a", "pcm_s24le", str(out)], input=bus.astype(np.float32).tobytes(), check=True)
    L = voice.lufs(BUILD / "mix_pre.wav")
    gain = min(-14 - L["integrated_lufs"], -1.0 - L["true_peak_dbfs"])
    final = PUB / "mix.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(BUILD / "mix_pre.wav"), "-af",
                    f"volume={gain:.2f}dB", "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", str(final)], check=True)
    Lf = voice.lufs(final)
    for _ in range(2):                                   # converge exactly on the target (stereo conversion etc.)
        fix = min(-14 - Lf["integrated_lufs"], -1.0 - Lf["true_peak_dbfs"])
        if abs(fix) < 0.1:
            break
        gain += fix
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(BUILD / "mix_pre.wav"), "-af",
                        f"volume={gain:.2f}dB", "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", str(final)], check=True)
        Lf = voice.lufs(final)

    # music under the voice, measured in the speech band while the narrator speaks
    def band(sig):
        X = np.fft.rfft(sig)
        f = np.fft.rfftfreq(len(sig), 1 / SR)
        X[(f < 300) | (f > 3400)] = 0
        return np.fft.irfft(X, len(sig))
    hop = int(0.05 * SR)
    m_ = len(v) // hop
    vb = np.sqrt((band(v[: m_ * hop]).reshape(m_, hop) ** 2).mean(1))
    mb = np.sqrt((band((mus + sfx)[: m_ * hop]).reshape(m_, hop) ** 2).mean(1))
    talk = vb > np.percentile(vb, 75) * 0.25
    r = 20 * np.log10((mb[talk] + 1e-9) / (vb[talk] + 1e-9))

    tl = {"fps": 30, "duration": total, "words": words, "sentences": sents, "beats": beats,
          "mix": {"integrated_lufs": Lf["integrated_lufs"], "true_peak_dbfs": Lf["true_peak_dbfs"],
                  "music_sfx_vs_voice_db_median": round(float(np.median(r)), 1),
                  "music_sfx_vs_voice_db_loudest1pct": round(float(np.percentile(r, 99)), 1)}}
    (PUB / "timeline.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False))

    def ts(s):
        ms = int(round(s * 1000))
        return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"
    (BUILD / "subtitles.srt").write_text("\n".join(f"{i}\n{ts(s['s'])} --> {ts(s['e'] + 0.25)}\n{s['text']}\n"
                                                    for i, s in enumerate(sents, 1)), encoding="utf-8")
    print(json.dumps({"duration": total, "beats": beats, "mix": tl["mix"]}, indent=1))
    for s in sents:
        print(f"  {s['s']:6.2f}–{s['e']:6.2f}  {s['text']}")


if __name__ == "__main__":
    main()
