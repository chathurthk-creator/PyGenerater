#!/usr/bin/env python3
"""Stage 5 v2 (7-minute cut) voice recording for Part 2: v1 vo.py, unchanged voices, chains, pacing rules and
lexicon, reading the approved cut (cut.py). Kokoro is deterministic, so kept lines render identically to v1.

Original notes:

Voices (approved 12 Dec 2026):
  NARRATOR  Kokoro am_michael, speed 0.96 x scene speed, Part 1 chain        (as Part 1)
  HALO      Kokoro af_heart,   speed 0.90 x scene speed, Part 1 station chain (as Part 1)
  IRA       Kokoro af_nicole,  speed 0.97 x scene speed, Part 1 chain        (as Part 1)
  IRA_REC   Kokoro af_nicole,  speed 0.95, closer/drier, 120 Hz-9 kHz         (Stage 3 plan)
  MEERA     Chatterbox, cloned from the Kokoro hf_alpha reference, exaggeration 0.6, cfg 0.35,
            temperature 0.75, seed 7: the approved audition Meera_7_Chatterbox_hf_alpha. Her two lines
            ARE the audition's samples 5 and 6 (same text), so those approved takes are used unchanged.

Natural delivery (approved direction): one sentence per Kokoro call; speed and pause set per sentence
from its length, punctuation and position (deterministic rules, no randomness); Part 1 lexicon plus
phoneme fixes. Words are never changed: the script check compares every rendered line to story.py.
"""
import os, re, sys, json, subprocess, tempfile
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE)); sys.path.insert(0, HERE); import cut as story
KOK = os.environ.get("KOKORO_DIR", "/tmp/claude-0/s/422331066858/scratchpad/kokoro")
OUT = os.environ.get("VO_OUT", os.path.join(P2, "stage5", "v2", "work", "vo"))
V1VO = os.path.join(P2, "stage5", "work", "vo")
SR = 48000
VOICES = {"N": ("am_michael", 0.96), "HALO": ("af_heart", 0.90), "IRA": ("af_nicole", 0.97), "IRA_REC": ("af_nicole", 0.95)}
FX = {  # Part 1 chains (generate_tts.py), unchanged
    "N": "highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=10:release=200",
    "IRA": "highpass=f=90,aecho=0.9:0.85:18|29:0.06|0.04",
    "HALO": "highpass=f=180,lowpass=f=7500,chorus=0.85:0.9:25:0.25:0.3:1.5,aecho=0.9:0.8:35:0.12",
    "HALO_LIGHT": "highpass=f=150,lowpass=f=9000,aecho=0.9:0.8:35:0.06",
    "HALO_CONFESS_LIGHT": ("highpass=f=170,lowpass=f=7400,asplit[a][b];"
                           "[b]rubberband=pitch=0.5:formant=preserved,lowpass=f=1400,volume=0.16[b2];"
                           "[a]chorus=0.85:0.9:25:0.25:0.3:1.5,aecho=0.9:0.85:50|100:0.12|0.06[a2];"
                           "[a2][b2]amix=inputs=2:normalize=0"),
    "IRA_REC": "highpass=f=120,lowpass=f=9000",
    "MEERA": "highpass=f=150,lowpass=f=7000",   # subtle deep-space band-limit (approved: keep it subtle)
}
TARGET_RMS_DB = {"N": -20.0, "IRA": -21.5, "IRA_REC": -21.0, "HALO": -21.0, "MEERA": -20.5}
LEX = [("HALO", "Halo"), ("Okafor", "Oh-kah-for"), ("Priya", "Preeya"), ("Haddad", "Ha-dahd")]
MEERA_TAKES = {"P26": "std_meera-hf_alpha_M5.wav", "P27": "std_meera-hf_alpha_M6.wav"}
MEERA_DIR = os.environ.get("MEERA_DIR", "/tmp/claude-0/s/422331066858/scratchpad/aud2")


def db(x): return 10 ** (x / 20)


def split_sentences(t):
    t = t.replace("Dr. ", "Dr ")
    parts = re.findall(r".+?(?:[.?!](?=\s|$)|$)", t)
    return [p.strip().replace("Dr ", "Dr. ") for p in parts if p.strip()]


PACE = {"N": (0.95, 1.15), "HALO": (0.90, 1.90), "IRA": (1.0, 1.0), "IRA_REC": (1.0, 1.0)}
# (speed factor, sentence-pause scale) calibrated so each voice matches Part 1's measured pace (story.RATE).
HALO_CLAUSE_PAUSE = 0.20   # Part 1 rendered HALO phrase by phrase; keep that unhurried phrasing at its commas


def plan(text, kind):
    """(sentence, speed factor, pause after) per sentence: rhythm follows meaning and length."""
    ss = split_sentences(text); out = []
    if kind == "HALO":   # phrase-level, as Part 1
        ss2 = []
        for s in ss:
            cl = [c.strip() for c in re.split(r"(?<=,)\s+", s) if c.strip()]
            ss2 += [(c, j < len(cl) - 1) for j, c in enumerate(cl)]
    else:
        ss2 = [(s, False) for s in ss]
    sf_, ps = PACE[kind]
    ss = [s for s, _ in ss2]
    for i, s in enumerate(ss):
        w = len(s.split()); last = i == len(ss) - 1
        f = 1.0
        if w <= 3: f = 0.94            # short, weighted fragments ("Her sister.", "Not her.")
        elif w >= 16: f = 1.02         # long explanatory sentences move along
        if last and len(ss) > 1: f -= 0.02   # settle on the final sentence
        if s.endswith("?"): f += 0.01
        f *= sf_
        if last: p = 0.0
        elif ss2[i][1]: p = HALO_CLAUSE_PAUSE
        else:
            nxt = ss[i + 1]; nw = len(nxt.split())
            p = 0.34
            if s.endswith("?"): p = 0.48
            if w >= 14: p += 0.08
            if nw <= 3: p += 0.10          # breath before a short line that must land
            if w <= 3 and nw <= 3: p -= 0.06   # lists of fragments keep moving
            p *= ps
        out.append((s, round(f, 3), round(p, 2)))
    return out


def ffmpeg_fx(a, sr_in, chain):
    with tempfile.TemporaryDirectory() as td:
        i, o = os.path.join(td, "i.wav"), os.path.join(td, "o.wav")
        sf.write(i, a, sr_in, subtype="FLOAT")
        flt = (chain + "," if chain else "") + f"aresample={SR}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-af", flt, "-ac", "1", "-c:a", "pcm_f32le", o], check=True)
        b, _ = sf.read(o, dtype="float32")
    return b


def normalise(a, role):
    v = a[np.abs(a) > 0.005]; rms = np.sqrt(np.mean(v ** 2)) if len(v) else 1e-9
    a = a * (db(TARGET_RMS_DB[role]) / rms); pk = np.abs(a).max()
    if pk > db(-2.0): a *= db(-2.0) / pk
    return a.astype(np.float32)


def trim(a, sr, thr=0.008, pre=0.02, post=0.06):
    i = np.where(np.abs(a) > thr)[0]
    return a[max(0, i[0] - int(pre * sr)): i[-1] + int(post * sr)] if len(i) else a


class Kok:
    def __init__(self):
        from kokoro_onnx import Kokoro
        from kokoro_onnx.tokenizer import Tokenizer
        self.k = Kokoro(os.path.join(KOK, "kokoro-v1.0.onnx"), os.path.join(KOK, "voices-v1.0.bin")); self.tok = Tokenizer()

    def say(self, role, s, speed):
        t = s
        for a, b in LEX: t = re.sub(rf"\b{a}\b", b, t)
        ph = self.tok.phonemize(t, "en-us")
        a, sr = self.k.create(ph, voice=VOICES[role][0], speed=speed, is_phonemes=True)
        return trim(np.asarray(a, np.float32), sr), sr


def fx_for(sid, role, text, direction):
    if role == "HALO":
        d = direction.lower()
        if "half" in d: return "HALO_LIGHT"
        if "confession processing" in d: return "HALO_CONFESS_LIGHT"
    return role


def main():
    os.makedirs(OUT, exist_ok=True); K = Kok(); report = []
    for sc in story.SCENES:
        n = {}
        for ev in sc["events"]:
            role = ev[0]
            if role not in ("N", "HALO", "IRA", "IRA_REC", "MEERA"): continue
            n[role] = n.get(role, 0) + 1; name = f"{sc['id']}_{role}_{n[role]}"
            text, direction = ev[1], ev[2]
            if role == "MEERA":
                # v2: the approved, already-processed v1 Meera files, unchanged; P27 cut in her own pause
                a, _ = sf.read(os.path.join(V1VO, f"{sc['id']}_MEERA_1.wav"), dtype="float32")
                if sc["id"] in story.MEERA_TRIM:
                    c = int(story.MEERA_TRIM[sc["id"]] * SR); f = int(0.04 * SR)
                    a = a[:c].copy(); a[-f:] *= np.linspace(1, 0, f) ** 2
                out = a.astype(np.float32); segs = [dict(text=text, engine="chatterbox approved take (v1 file)" + (" trimmed" if sc["id"] in story.MEERA_TRIM else ""))]
            else:
                base = VOICES[role][1] * (sc["speed"] if role != "IRA_REC" else 1.0)
                parts, segs = [], []
                for s, f, p in plan(text, role):
                    # Kokoro adds a false onset syllable ("and now" for "No.") below about 0.86x, worst on
                    # short utterances (tested 12 Dec 2026): floor the speed, keep the slowness in the pauses.
                    sp = max(base * f, 0.90 if len(s.split()) <= 3 else 0.86)
                    a, sr = K.say(role, s, round(sp, 3))
                    f = sp / base
                    parts += [a, np.zeros(int(p * sr), np.float32)]
                    segs.append(dict(text=s, speed=round(base * f, 3), pause_after=p))
                a = np.concatenate(parts)
                chain = FX[fx_for(sc["id"], role, text, direction)]
                out = normalise(ffmpeg_fx(a, sr, chain), role if role in TARGET_RMS_DB else "N")
            sf.write(os.path.join(OUT, name + ".wav"), out, SR, subtype="PCM_24")
            report.append(dict(file=name, scene=sc["id"], role=role, text=text, dur=round(len(out) / SR, 3),
                               fx=fx_for(sc["id"], role, text, direction) if role == "HALO" else role, segments=segs))
            print(name, round(len(out) / SR, 2), flush=True)
    json.dump(report, open(os.path.join(OUT, "vo_report.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
