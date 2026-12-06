#!/usr/bin/env python3
"""
Narration for "Before the Hill Stations" (Kokoro-82M, Apache-2.0, offline).

Source of truth: ../narration/script_blocks.json, extracted verbatim from 05_narration_script_draft2.md.
The narration text is never rewritten. Pronunciation respellings (RESPELL) are applied only to the
string sent to the TTS engine, so that names such as Ootacamund or Ouchterlony are spoken correctly.

Pauses follow the script markup: `||` = 0.32 s, `|||` = 0.60 s, and 0.45 s between paragraphs (blocks).
Output (per voice):
  narration/<voice>/CH0_cold_open.wav ... CH7_close.wav   (48 kHz mono, processed, about -18 LUFS)
  narration/<voice>/timing.json                           (start/end of every block inside its chapter)
Usage: python narration.py <voice> [chapter ...]        voice = bm_fable (audition 03) | hm_omega (audition 04)
"""
import json, os, re, subprocess, sys, tempfile
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCRATCH_MODELS = os.environ.get("KOKORO_DIR", "/tmp/claude-0/-home-user-PyGenerater/cfae498d-2281-5e2b-a37f-dadd33523509/scratchpad")
SR = 48000
P_SHORT, P_LONG, P_BLOCK = 0.32, 0.60, 0.45
VOICES = {"bm_fable": dict(lang="en-gb", speed=0.97), "hm_omega": dict(lang="en-gb", speed=0.96)}
SLUG = ["cold_open", "todamala", "surveyors_and_smugglers", "users_not_owners", "kandelmund",
        "the_word_privilege", "the_map", "close"]

# TTS-only respellings (word-boundary, case-sensitive). The script text itself is unchanged.
RESPELL = [
    (r"Ootacamund", "Ootakamund"), (r"Kandelmund", "Kandel-mund"), (r"Manjakalmund", "Manjakal-mund"),
    (r"Goondoogul", "Goondoo-gul"), (r"Ouchterlony", "Ookter-lonee"), (r"Thothavurs", "Thota-vurs"),
    (r"Todamala", "Toda-mala"), (r"Hoysala", "Hoysaala"), (r"Kurtozen", "Kur-toe-zen"),
    (r"Vasamalli", "Vasa-malli"), (r"Coimbatore", "Coimba-tore"), (r"Nilgiris", "Nil-giris"),
    (r"Nilgiri\b", "Nil-giri"), (r"Badagas", "Badugas"), (r"Badaga\b", "Baduga"), (r"munds", "moonds"),
    (r"\bmund\b", "moond"), (r"W\. H\. R\. Rivers", "W H R Rivers"), (r"Todas'", "Todas"),
    (r"\bOoty\b", "Ootee"), (r"eighteen-fifties", "eighteen fifties"), (r"twenty-six", "twenty six"),
]


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def two(n):
    if n < 20: return ONES[n]
    return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")


def say_year(m):
    """1840 -> eighteen forty, 1602 -> sixteen oh two, 1900 -> nineteen hundred, 2011 -> twenty eleven."""
    y = int(m.group(0)); hi, lo = divmod(y, 100)
    if lo == 0: return two(hi) + " hundred"
    return two(hi) + " " + ("oh " + ONES[lo] if lo < 10 else two(lo))


def tts_text(t):
    t = t.replace("*", "").replace("…", ",").replace("—", ",")
    t = re.sub(r"\b(1[0-9]{3}|20[0-9]{2})\b", say_year, t)   # years spoken as years, never "one thousand…"
    for a, b in RESPELL:
        t = re.sub(a, b, t)
    return re.sub(r"\s+", " ", t).strip()


def chunks(block):
    """Split a block on || and ||| into (text, pause_after) pieces."""
    out = []
    for piece in re.split(r"(\|\|\|?)", block):
        if piece == "||":
            if out: out[-1][1] = max(out[-1][1], P_SHORT)
        elif piece == "|||":
            if out: out[-1][1] = max(out[-1][1], P_LONG)
        elif piece.strip():
            out.append([piece.strip(), 0.0])
    return out


def trim(a, sr, thr=0.008, pad=0.035):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    p = int(pad * sr)
    return a[max(0, idx[0] - p): min(len(a), idx[-1] + p)]


def process(a, sr):
    with tempfile.TemporaryDirectory() as td:
        i, o = os.path.join(td, "i.wav"), os.path.join(td, "o.wav")
        sf.write(i, a, sr, subtype="FLOAT")
        # resample FIRST: a low-pass at 12 kHz on 24 kHz audio sits on the Nyquist limit and goes unstable
        chain = (f"aresample={SR}:resampler=soxr,highpass=f=70,lowpass=f=11000,"
                 "equalizer=f=3200:t=q:w=1.2:g=1.5,equalizer=f=220:t=q:w=1:g=1.2,"
                 "acompressor=threshold=-21dB:ratio=2.2:attack=8:release=180:makeup=1")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-af", chain, "-ac", "1", "-c:a", "pcm_f32le", o], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b


def loudnorm(a, target=-18.0):
    with tempfile.TemporaryDirectory() as td:
        i, o = os.path.join(td, "i.wav"), os.path.join(td, "o.wav")
        sf.write(i, a, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-af",
                        f"loudnorm=I={target}:TP=-2:LRA=7:linear=true,aresample={SR}", "-ac", "1", "-c:a", "pcm_f32le", o], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b


def main():
    voice = sys.argv[1]
    only = [int(x) for x in sys.argv[2:]]
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(SCRATCH_MODELS, "kokoro-v1.0.onnx"), os.path.join(SCRATCH_MODELS, "voices-v1.0.bin"))
    cfg = VOICES[voice]
    data = json.load(open(os.path.join(ROOT, "narration", "script_blocks.json")))
    od = os.path.join(ROOT, "narration", voice)
    os.makedirs(od, exist_ok=True)
    tpath = os.path.join(od, "timing.json")
    timing = json.load(open(tpath)) if os.path.exists(tpath) else {}
    for ch in data:
        if only and ch["ch"] not in only:
            continue
        parts, pos, blocks = [], 0, []
        for bi, b in enumerate(ch["blocks"]):
            b0 = pos
            for text, pause in chunks(b):
                a, sr = k.create(tts_text(text), voice=voice, speed=cfg["speed"], lang=cfg["lang"])
                a = trim(np.asarray(a, np.float32), sr)
                parts.append(a); pos += len(a)
                if pause:
                    z = np.zeros(int(pause * sr), np.float32); parts.append(z); pos += len(z)
            blocks.append(dict(i=bi, start=b0 / 24000, end=pos / 24000, text=b))
            if bi < len(ch["blocks"]) - 1:
                z = np.zeros(int(P_BLOCK * 24000), np.float32); parts.append(z); pos += len(z)
        a = np.concatenate(parts)
        a = loudnorm(process(a, 24000))
        fn = f"CH{ch['ch']}_{SLUG[ch['ch']]}.wav"
        sf.write(os.path.join(od, fn), a, SR, subtype="PCM_24")
        words = sum(len(re.sub(r"[|*]", "", b).split()) for b in ch["blocks"])
        timing[str(ch["ch"])] = dict(file=fn, dur=len(a) / SR, words=words, blocks=blocks)
        print(f"CH{ch['ch']}: {len(a)/SR:6.1f} s, {words} words, {words/(len(a)/SR)*60:5.1f} wpm overall", flush=True)
        json.dump(timing, open(tpath, "w"), indent=1)


if __name__ == "__main__":
    main()
