"""
CS Vault · Inside the Quiet Mind — narration voice tool.

Measures a narration recording against the reference voice (Recording 1, psych/voice/voice_profile.json) and processes
it with the approved, deliberately gentle chain. Every processing step is conditional: if a recording doesn't need it,
it isn't applied.

    python psych/tools/voice.py analyze  <audio> [--script script.txt]   → metrics + comparison with the reference
    python psych/tools/voice.py process  <audio> <out.wav>               → cleaned narration (and a short report)
    python psych/tools/voice.py reference                                → re-measure Recording 1 (never changes the
                                                                            standard without approval: prints only)

Requires: ffmpeg, numpy, faster-whisper (word timings; model small.en, runs locally on CPU).
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
PROFILE = ROOT / "psych" / "voice" / "voice_profile.json"
SR = 48000


# ── basic audio ──────────────────────────────────────────────────────────────────────────────────────────────────
def decode(path: str | Path, sr: int = SR) -> np.ndarray:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def lufs(path: str | Path) -> dict:
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f",
                          "null", "-"], capture_output=True, text=True).stderr
    s = err[err.rfind("Summary"):]
    g = lambda k: float(re.search(rf"{k}:\s+(-?[\d.]+)", s).group(1))
    return {"integrated_lufs": g("I"), "lra_lu": g("LRA"), "true_peak_dbfs": g("Peak")}


def words(x: np.ndarray, sr: int = SR) -> list[dict]:
    from faster_whisper import WhisperModel
    import os
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
    a16 = x[:: sr // 16000].astype(np.float32) if sr % 16000 == 0 else x.astype(np.float32)
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(a16, word_timestamps=True, vad_filter=False)
    return [{"w": w.word.strip(), "s": w.start, "e": w.end, "p": w.probability} for s in segs for w in s.words]


def _frames_db(x: np.ndarray, hop: float = 0.02) -> np.ndarray:
    h = int(hop * SR)
    n = len(x) // h
    return 20 * np.log10(np.sqrt((x[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-12)


def _yin(fr: np.ndarray, fmin: float = 70, fmax: float = 300) -> float | None:
    N, tmax, tmin = len(fr), int(SR / fmin), int(SR / fmax)
    d = np.array([np.sum((fr[: N - tmax] - fr[t: N - tmax + t]) ** 2) for t in range(tmax + 1)])
    cm = np.concatenate([[1], d[1:] * np.arange(1, tmax + 1) / np.maximum(np.cumsum(d[1:]), 1e-12)])
    for t in range(tmin, tmax):
        if cm[t] < 0.15 and cm[t] < cm[t + 1]:
            return SR / t
    return None


BANDS = [(80, 300), (300, 1000), (1000, 3000), (3000, 6000), (6000, 10000)]


def tone(x: np.ndarray) -> np.ndarray:
    """The voice's tonal shape: median band levels (relative to 300-1000 Hz) over the louder, voiced 40% of frames,
    each frame normalised on its own. Unlike a whole-file spectrum, this doesn't move when dynamics are processed,
    so it measures the voice's character (and mic and distance), not the compression."""
    n, hop = 2048, 1024
    win, f = np.hanning(n), np.fft.rfftfreq(n, 1 / SR)
    frames = [x[i: i + n] for i in range(0, len(x) - n, hop)]
    e = np.array([np.sqrt(np.mean(fr ** 2)) for fr in frames])
    acc = []
    for fr in (fr for fr, ee in zip(frames, e) if ee >= np.percentile(e, 60)):
        X = np.abs(np.fft.rfft(fr * win)) ** 2
        ref = X[(f >= 300) & (f < 1000)].sum()
        acc.append([10 * np.log10(X[(f >= a) & (f < b)].sum() / ref) for a, b in BANDS])
    return np.median(np.array(acc), 0)


# ── measurement ──────────────────────────────────────────────────────────────────────────────────────────────────
_NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven",
        "8": "eight", "9": "nine", "10": "ten", "11": "eleven", "12": "twelve"}
_CONTR = {"here's": "here is", "it's": "it is", "that's": "that is", "what's": "what is", "there's": "there is",
          "don't": "do not", "can't": "cannot", "won't": "will not", "i'm": "i am", "you're": "you are",
          "we're": "we are", "they're": "they are", "isn't": "is not", "doesn't": "does not", "didn't": "did not",
          "let's": "let us", "i've": "i have", "you've": "you have", "i'll": "i will", "you'll": "you will"}


def _norm_words(t: str) -> list[str]:
    """Words for the script check: numbers spelled out and contractions expanded, so 'two' = '2' and
    "here's" = 'here is' (both are correct readings of the script)."""
    ws = re.findall(r"[a-z0-9']+", t.lower().replace("’", "'"))
    out = []
    for w in ws:
        w = _NUM.get(w, w)
        out += _CONTR.get(w, w).split()
    return out


def measure(path: str | Path, script: str | None = None) -> dict:
    x = decode(path)
    W = words(x)
    out: dict = {"file": str(path), "duration_s": round(len(x) / SR, 2), "words": len(W)}
    if not W:
        return out | {"error": "no speech recognised"}
    span = W[-1]["e"] - W[0]["s"]
    gaps = [W[i + 1]["s"] - W[i]["e"] for i in range(len(W) - 1)]
    sentence_p = [g for g in gaps if g >= 0.7]
    short_p = [g for g in gaps if 0.25 <= g < 0.7]
    out["pace"] = {"overall_wpm": round(len(W) / span * 60), "articulation_wpm":
                   round(len(W) / max(1e-6, span - sum(g for g in gaps if g >= 0.25)) * 60),
                   "sentence_pause_median_s": round(float(np.median(sentence_p)), 2) if sentence_p else None,
                   "short_pause_median_s": round(float(np.median(short_p)), 2) if short_p else None,
                   "longest_pause_s": round(max(gaps), 2) if gaps else 0}
    F = []
    for w in W:
        seg = x[int(w["s"] * SR): int(w["e"] * SR)]
        for i in range(0, max(0, len(seg) - 2048), 1200):
            fr = seg[i: i + 2048]
            if np.sqrt(np.mean(fr ** 2)) >= 0.005 and (v := _yin(fr)):
                F.append(v)
    F = np.array(F) if F else np.array([np.nan])
    out["pitch"] = {"median_hz": round(float(np.nanmedian(F))), "p10_hz": round(float(np.nanpercentile(F, 10))),
                    "p90_hz": round(float(np.nanpercentile(F, 90))),
                    "range_semitones": round(float(12 * np.log2(np.nanpercentile(F, 90) / np.nanpercentile(F, 10))), 1)}
    db = _frames_db(x)
    sp = np.zeros(len(db), bool)
    for w in W:
        sp[int(w["s"] / 0.02): int(w["e"] / 0.02) + 1] = True
    quiet = db[~sp]
    out["noise"] = {"pause_floor_median_dbfs": round(float(np.median(quiet)), 1) if len(quiet) else None,
                    "speech_median_dbfs": round(float(np.median(db[sp])), 1),
                    "snr_db": round(float(np.median(db[sp]) - np.median(quiet)), 1) if len(quiet) else None,
                    "peak_dbfs": round(float(20 * np.log10(np.abs(x).max() + 1e-12)), 1),
                    "clipped_samples": int((np.abs(x) > 0.999).sum())}
    out["timbre_db_vs_300_1000"] = dict(zip([f"{a}-{b}" for a, b in BANDS], [round(float(v), 1) for v in tone(x)]))
    out["loudness"] = lufs(path)
    out["low_confidence_words"] = [w["w"] for w in W if w["p"] < 0.5]
    out["transcript"] = " ".join(w["w"] for w in W)
    if script:
        a, b = _norm_words(script), _norm_words(out["transcript"])
        import difflib
        sm = difflib.SequenceMatcher(a=a, b=b)
        out["script_check"] = {"script_words": len(a), "match_ratio": round(sm.ratio(), 3),
                               "differences": [(" ".join(a[i1:i2]), " ".join(b[j1:j2]))
                                               for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]}
    return out


# ── comparison with the reference ───────────────────────────────────────────────────────────────────────────────
def compare(m: dict, prof: dict) -> list[tuple[str, str, str]]:
    """→ [(status, check, detail)]  status: OK / CHECK (listen) / FIX (re-record or process)."""
    r, t = prof["reference_measurements"], prof["tolerances"]
    rows = []

    def add(ok, name, detail, hard=False):
        rows.append(("OK" if ok else ("FIX" if hard else "CHECK"), name, detail))

    pm = m["pitch"]["median_hz"]
    d_st = 12 * np.log2(pm / r["pitch"]["median_hz"])
    add(abs(d_st) <= t["pitch_median_semitones"], "Voice pitch (identity/energy)",
        f"{pm} Hz vs {r['pitch']['median_hz']} Hz ({d_st:+.1f} semitones)")
    add(t["pitch_range_semitones"][0] <= m["pitch"]["range_semitones"] <= t["pitch_range_semitones"][1],
        "Expressiveness (pitch movement)", f"{m['pitch']['range_semitones']} st (reference {r['pitch']['range_semitones']})")
    ar = m["pace"]["articulation_wpm"]
    add(abs(ar / r["pace"]["articulation_wpm"] - 1) <= t["articulation_rate_pct"] / 100, "Speaking pace",
        f"{ar} wpm while speaking vs {r['pace']['articulation_wpm']}")
    sp = m["pace"]["sentence_pause_median_s"]
    lo, hi = t["sentence_pause_s"]
    add(sp is None or lo <= sp <= hi, "Pause length between sentences", f"{sp} s (reference {r['pace']['sentence_pause_median_s']} s)")
    dev = max(abs(m["timbre_db_vs_300_1000"][k] - r["timbre_db_vs_300_1000"][k]) for k in r["timbre_db_vs_300_1000"])
    add(dev <= t["timbre_band_db"], "Tone/timbre (same mic and distance)", f"largest band difference {dev:.1f} dB")
    add(m["noise"]["clipped_samples"] == 0 and m["noise"]["peak_dbfs"] <= -0.5, "No clipping",
        f"peak {m['noise']['peak_dbfs']} dBFS, {m['noise']['clipped_samples']} clipped samples", hard=True)
    fl = m["noise"]["pause_floor_median_dbfs"]
    add(fl is None or fl <= t["noise_floor_max_dbfs"], "Background noise in pauses",
        f"{fl} dBFS (limit {t['noise_floor_max_dbfs']}); light noise reduction will be applied if needed")
    add(m["loudness"]["integrated_lufs"] >= t["min_recorded_lufs"], "Recording level",
        f"{m['loudness']['integrated_lufs']} LUFS as recorded (too quiet below {t['min_recorded_lufs']})", hard=True)
    if "script_check" in m:
        sc = m["script_check"]
        add(sc["match_ratio"] >= 0.97, "Words match the approved script",
            f"{sc['match_ratio']:.0%} match; differences: {sc['differences'][:6]}", hard=sc["match_ratio"] < 0.9)
    return rows


# ── processing ──────────────────────────────────────────────────────────────────────────────────────────────────
def process(src: str | Path, dst: str | Path, prof: dict | None = None) -> dict:
    """The approved chain. Each stage runs only when the measurement says it is needed."""
    prof = prof or json.loads(PROFILE.read_text())
    c = prof["processing"]
    m = measure(src)
    chain, notes = [f"highpass=f={c['highpass_hz']}:poles=2"], []
    fl = m["noise"]["pause_floor_median_dbfs"]
    if fl is not None and fl > c["denoise_if_floor_above_dbfs"]:
        nr = min(c["denoise_max_db"], max(3, round(fl - c["denoise_target_floor_dbfs"])))
        chain.append(f"afftdn=nr={nr}:nf={max(-80, round(fl))}:tn=1")
        notes.append(f"noise reduction {nr} dB (pause floor was {fl} dBFS)")
    else:
        notes.append(f"no noise reduction needed (pause floor {fl} dBFS)")
    sib = m["timbre_db_vs_300_1000"]["6000-10000"] - prof["reference_measurements"]["timbre_db_vs_300_1000"]["6000-10000"]
    if sib > c["deess_if_sibilance_above_ref_db"]:
        chain.append("deesser=i=0.25:m=0.5:f=0.5:s=o")
        notes.append(f"light de-essing (sibilance +{sib:.1f} dB over reference)")
    k, L = c["compressor"], c["loudness"]
    base = ",".join(chain) + (f",acompressor=threshold={10 ** (k['threshold_dbfs'] / 20):.4f}:ratio={k['ratio']}:"
                              f"attack={k['attack_ms']}:release={k['release_ms']}:knee=6")
    x0 = decode(src)
    with tempfile.TemporaryDirectory() as td:
        mid = Path(td) / "mid.wav"
        best = None
        # lower the peak ceiling step by step until the target loudness fits under the true-peak limit,
        # but stop before loud moments are turned down more than the allowed median (never squash the voice)
        for lim in np.arange(-10.0, c["peak_ceiling_floor_dbfs"] - 0.01, -1.5):
            pre = base + f",alimiter=limit={10 ** (lim / 20):.4f}:attack=3:release=40:level=false"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-ar", str(SR), "-af", pre,
                            "-c:a", "pcm_f32le", str(mid)], check=True)
            Lm = lufs(mid)
            gain = min(L["integrated_lufs"] - Lm["integrated_lufs"], L["true_peak_dbtp"] - Lm["true_peak_dbfs"])
            y = decode(mid) * 10 ** (gain / 20)
            h = 960
            nn = min(len(x0), len(y)) // h
            dx = 20 * np.log10(np.sqrt((x0[: nn * h].reshape(nn, h) ** 2).mean(1)) + 1e-12)
            dy = 20 * np.log10(np.sqrt((y[: nn * h].reshape(nn, h) ** 2).mean(1)) + 1e-12)
            I = Lm["integrated_lufs"] + gain
            loud = dx > np.percentile(dx, 90)
            red = float(np.median((dx + (I - m["loudness"]["integrated_lufs"]) - dy)[loud]))
            if red > c["max_median_reduction_db"] and best is not None:
                notes.append(f"stopped before over-processing (loud moments would be turned down {red:.1f} dB)")
                break
            best = (pre, gain, I, red, lim)
            if I >= L["integrated_lufs"] - 0.2:
                break
        pre, gain, I, red, lim = best
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-ac", "1", "-ar", str(SR), "-af",
                        pre + f",volume={gain:.2f}dB", "-c:a", "pcm_s24le", str(dst)], check=True)
    notes.append(f"gentle levelling {k['ratio']}:1; peak ceiling {lim:.1f} dBFS (catches sentence-onset bursts); "
                 f"loud moments turned down by a median of {red:.1f} dB")
    notes.append(f"loudness {I:.1f} LUFS (target {L['integrated_lufs']}), true peak ≤ {L['true_peak_dbtp']} dBTP")
    tone_dev = float(np.abs(tone(decode(dst)) - tone(x0)).max())
    notes.append(f"voice character check: tonal shape changed by at most {tone_dev:.1f} dB "
                 f"({'OK' if tone_dev <= c['max_tone_change_db'] else 'TOO MUCH, review'})")
    return {"chain": pre + f",volume={gain:.2f}dB", "notes": notes, "out": lufs(dst)}


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("analyze"); a.add_argument("audio"); a.add_argument("--script")
    p = sub.add_parser("process"); p.add_argument("audio"); p.add_argument("out")
    sub.add_parser("reference")
    args = ap.parse_args()
    prof = json.loads(PROFILE.read_text())
    if args.cmd == "analyze":
        script = Path(args.script).read_text(encoding="utf-8") if args.script else None
        m = measure(args.audio, script)
        print(json.dumps(m, indent=1, ensure_ascii=False))
        print("\nCompared with the reference voice (Recording 1):")
        for s, n, d in compare(m, prof):
            print(f"  [{s:5s}] {n}: {d}")
    elif args.cmd == "process":
        print(json.dumps(process(args.audio, args.out, prof), indent=1))
    else:
        print(json.dumps(measure(ROOT / prof["reference"]["file"]), indent=1, ensure_ascii=False))


if __name__ == "__main__":
    sys.exit(main())
