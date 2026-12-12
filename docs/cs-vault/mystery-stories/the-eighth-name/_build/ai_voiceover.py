"""AI voice-over for THE EIGHTH NAME (owner-approved, replaces the human-recording plan).

Model: Chatterbox TTS (Resemble AI, MIT licence), run locally on CPU. Each character's voice
comes from an original reference clip designed with Parler-TTS Large (Apache 2.0); no real
person's voice is cloned. The script text is never changed: only spoken-form normalisation
for the model input (e.g. "2:17" -> "two seventeen").

Every take is generated, then checked automatically:
  * ASR (faster-whisper) word match against the script        -> wording / mispronunciation
  * speaker-embedding similarity to the character's reference  -> voice consistency
  * speaking rate, longest internal pause, clipping, tail noise -> pacing / artefacts
Failing takes are regenerated with a new seed (up to MAX_TRIES); the best try is kept.

Usage: python ai_voiceover.py VOICES_DIR OUT_DIR [TAKE ...]
"""
import csv, json, re, sys, time, pathlib
import numpy as np, torch, torchaudio
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel

HERE = pathlib.Path(__file__).resolve().parent
TAKES = HERE.parent / "05d_takes.csv"
MAX_TRIES = int(__import__("os").environ.get("VO_TRIES", 4))
SEED_OFFSET = int(__import__("os").environ.get("VO_SEED_OFFSET", 0))
SR_OUT = 48000

SPOKEN = {"2:17": "two seventeen"}               # model input only; script text is unchanged
# per-take model-input punctuation only (words unchanged): a breath where the model rushes
INPUT_TAKE = {"T097": "He poured two cups of tea, and said:"}

# delivery per take: (exaggeration, cfg_weight, temperature)
#  lower cfg = slower and more deliberate; higher exaggeration = more emotion
BASE = {"NARRATOR": (0.50, 0.30, 0.7), "KABIR": (0.50, 0.32, 0.7), "JOSEPH": (0.50, 0.22, 0.7),
        "MALIK": (0.50, 0.25, 0.7), "LEENA": (0.45, 0.25, 0.7)}
SLOW = re.compile(r"quiet|hushed|slow|let it land|final|closing|written|whisper|gentle|cold|weight|name only|recognition", re.I)
EMO = re.compile(r"unsettled|grief|wary|tired", re.I)


NAMES = ("Kabir Sen, Leena Varma, Joseph D'Costa, Inspector Dev Malik, Vikram Sethi, Meridian Global, "
         "Anika Roy, Maya Fernandes, Sara Thomas, Nisha Kapoor, Elena Varga, Rhea Dutta, Isabel Novak, "
         "Bengaluru, Kolkata, Prague, guesthouse, the eighth name.")
# spellings that sound the same: a recogniser spelling difference is not a pronunciation error
SAME_SOUND = {"sarah": "sara", "fernandez": "fernandes", "ria": "rhea", "riya": "rhea", "rea": "rhea",
              "anica": "anika", "annika": "anika", "kapur": "kapoor", "novac": "novak", "isabelle": "isabel",
              "verma": "varma"}
# name-only takes are spoken inside a short carrier sentence, which is cut off afterwards,
# so the name gets natural sentence pronunciation instead of an isolated-word reading
CARRIER = {"T079": "Her name was... ", "T086": "Her name was... ", "T093": "His name was... ", "T136": "His name was... ",
           **{f"T0{n}": "The next name was... " for n in range(17, 23)},
           "T118": "Then... ", "T142": "Then... "}


def to16(w, sr):
    return torchaudio.functional.resample(w, sr, 16000).squeeze().numpy().astype(np.float32)


def rubberband(w, sr, ratio):
    """Slow speech by `ratio` (>1) with Rubber Band R3, pitch unchanged."""
    import subprocess, tempfile, soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/i.wav", w.squeeze().numpy(), sr, subtype="FLOAT")
        subprocess.run(["rubberband", "-3", "-q", "-t", f"{ratio:.4f}", f"{d}/i.wav", f"{d}/o.wav"],
                       check=True, capture_output=True)
        y, _ = sf.read(f"{d}/o.wav", dtype="float32")
    return torch.from_numpy(y).unsqueeze(0)


def voice_of(speaker):
    return speaker.split(" (")[0]


def settings(row):
    v = voice_of(row["speaker"])
    e, c, t = BASE[v]
    d = row["direction"]
    if SLOW.search(d):
        e, c = e - 0.05, min(c, 0.22)
    if EMO.search(d):
        e, c = e + 0.10, min(c, 0.20)      # more feeling, but slower: exaggeration speeds speech up
    if "inscription" in row["speaker"] or "note" in row["speaker"]:
        e, c = 0.40, 0.25
    return round(e, 2), c, t


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def num_words(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else " " + ONES[n % 10])
    return str(n)


def norm_words(s):
    s = s.lower().replace("’", "'").replace("d'costa", "dcosta").replace("d costa", "dcosta")
    for a, b in SPOKEN.items():
        s = s.replace(a, b)
    s = re.sub(r"\b(\d{1,2})[.:](\d{2})\b", lambda m: num_words(m[1]) + " " + num_words(m[2]), s)
    s = re.sub(r"\b\d{1,2}\b", lambda m: num_words(m[0]), s)
    s = s.replace("guest house", "guesthouse").replace("-", " ")
    s = re.sub(r"(?<=[a-z])iz(e|ed|es|ing|ation)\b", r"is\1", s)          # US -> UK spelling
    s = re.sub(r"\b(travel|cancel|model|signal)(ed|ing)\b", r"\1l\2", s)
    s = re.sub(r"\b(colo|favo|neighbo|behavio)r", r"\1ur", s)
    return [SAME_SOUND.get(w, w) for w in re.findall(r"[a-z']+", s)]


def wer(ref, hyp):
    r, h = norm_words(ref), norm_words(hyp)
    d = np.arange(len(h) + 1)
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(1, len(r))


def trim(w, sr, thr_db=-45, pad=0.06):
    x = w.abs().squeeze().numpy()
    win = int(0.01 * sr)
    env = np.sqrt(np.convolve(x ** 2, np.ones(win) / win, "same"))
    on = np.where(20 * np.log10(env + 1e-9) > thr_db + 20 * np.log10(x.max() + 1e-9))[0]
    if not len(on):
        return w
    a, b = max(0, on[0] - int(pad * sr)), min(len(x), on[-1] + int(pad * sr))
    return w[:, a:b]


def longest_gap(w, sr, thr_db=-40):
    x = w.squeeze().numpy()
    win = int(0.02 * sr)
    env = np.sqrt(np.convolve(x ** 2, np.ones(win) / win, "same"))
    quiet = 20 * np.log10(env + 1e-9) < thr_db + 20 * np.log10(np.abs(x).max() + 1e-9)
    best = run = 0
    for q in quiet:
        run = run + 1 if q else 0
        best = max(best, run)
    return best / sr


def main(vdir, odir, only):
    vdir, odir = pathlib.Path(vdir), pathlib.Path(odir)
    odir.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(4)
    tts = ChatterboxTTS.from_pretrained(device="cpu")
    asr = WhisperModel("small.en", device="cpu", compute_type="int8")
    refs = {v: str(vdir / f"{v}.wav") for v in BASE}
    emb_ref = {}
    for v, p in refs.items():
        y, sr = torchaudio.load(p)
        emb_ref[v] = tts.ve.embeds_from_wavs([y.mean(0).numpy()], sample_rate=sr)
    rows = [r for r in csv.DictReader(open(TAKES)) if not only or r["take"] in only]
    report = []
    for r in rows:
        v = voice_of(r["speaker"])
        e, c, t = settings(r)
        text = r["text"]
        for a, b in SPOKEN.items():
            text = text.replace(a, b)
        tries = []
        carrier = CARRIER.get(r["take"], "")
        text = INPUT_TAKE.get(r["take"], text)
        for k in range(MAX_TRIES):
            torch.manual_seed(1000 * (k + SEED_OFFSET) + int(r["take"][1:]))   # retries use fresh seeds
            t0 = time.time()
            w = tts.generate(carrier + text, audio_prompt_path=refs[v], exaggeration=e, cfg_weight=c, temperature=t)
            w = trim(w, tts.sr)
            w_id = w                                      # voice check uses the whole utterance
            if carrier:                                   # cut the carrier words off, keep the name
                ws = [x for sg in asr.transcribe(to16(w, tts.sr), language="en", word_timestamps=True,
                                                 initial_prompt=NAMES)[0] for x in sg.words]
                first = norm_words(r["text"])[0]
                hits = [i for i, x in enumerate(ws) if norm_words(x.word)[:1] == [first]]
                guess = ws[hits[-1]].start if hits else w.shape[-1] / tts.sr * 0.5
                # cut inside the silence the "..." leaves before the line: the silent run ending nearest the guess
                x = w.squeeze().numpy(); hop = int(0.01 * tts.sr)
                env = np.sqrt(np.convolve(x ** 2, np.ones(2 * hop) / (2 * hop), "same"))[::hop]
                quiet = 20 * np.log10(env + 1e-9) < 20 * np.log10(env.max() + 1e-9) - 35
                runs, i = [], 0
                while i < len(quiet):
                    if quiet[i]:
                        j = i
                        while j < len(quiet) and quiet[j]:
                            j += 1
                        if j - i >= 8 and i > 0:
                            runs.append(j * 0.01)
                        i = j
                    else:
                        i += 1
                if runs:
                    end = min(runs, key=lambda t_: abs(t_ - guess))
                    cut = max(0, int((end - 0.03) * tts.sr))
                    w = w[:, cut:]
                    f = int(0.01 * tts.sr)
                    w[:, :f] *= torch.linspace(0, 1, f)
            words = len(norm_words(r["text"]))
            lo, hi = ((90 if words < 6 else 110), 165) if v == "NARRATOR" else (100, 175)
            stretch = 1.0
            wpm0 = words / (w.shape[-1] / tts.sr) * 60
            if words >= 4 and wpm0 > hi:                  # gentle high-quality slow-down, never more than 20 %
                stretch = min(1.20, wpm0 / (hi - 12))
                w = rubberband(w, tts.sr, stretch)
            pk = float(w.abs().max())
            if pk > 0.9:                                  # float output: lower the gain, nothing is clipped
                w = w * (0.85 / pk)
            dur = w.shape[-1] / tts.sr
            seg, _ = asr.transcribe(to16(w, tts.sr), language="en", beam_size=5, initial_prompt=NAMES)
            hyp = " ".join(sg.text for sg in seg).strip()
            er = wer(r["text"], hyp)
            emb = tts.ve.embeds_from_wavs([w_id.squeeze().numpy()], sample_rate=tts.sr)[0]
            cos = {u: float(np.dot(emb, ref[0]) / (np.linalg.norm(emb) * np.linalg.norm(ref[0]))) for u, ref in emb_ref.items()}
            sim = cos[v]
            rival = max(x for u, x in cos.items() if u != v)
            wpm = words / dur * 60
            gap = longest_gap(w, tts.sr)
            peak = float(w.abs().max())
            ok_rate = words < 4 or (lo <= wpm <= hi)
            ok = bool(er == 0) and sim >= 0.70 and sim - rival >= 0.03 and ok_rate and gap <= 1.0 and peak < 0.99
            score = (er * 10 + (0 if ok_rate else 1) + max(0, gap - 1.0) + max(0, 0.75 - sim) * 5
                     + max(0, rival + 0.03 - sim) * 5 + (stretch - 1.0))
            tries.append(dict(k=k, w=w, hyp=hyp, wer=round(er, 3), sim=round(sim, 3), rival=round(rival, 3), dur=round(dur, 2),
                              wpm=round(wpm), gap=round(gap, 2), peak=round(peak, 3), stretch=round(stretch, 3), ok=ok,
                              score=score, secs=round(time.time() - t0, 1)))
            print(f"{r['take']} {v:8s} try{k} ok={ok} wer={er:.2f} sim={sim:.2f}/{rival:.2f} wpm={wpm0:.0f}->{wpm:.0f} "
                  f"gap={gap:.2f} | {hyp[:70]}", flush=True)
            if ok:
                break
        best = min(tries, key=lambda x: x["score"])
        wav = torchaudio.functional.resample(best["w"], tts.sr, SR_OUT)
        torchaudio.save(str(odir / r["file_name"]), wav, SR_OUT, bits_per_sample=24, encoding="PCM_S")
        report.append(dict(take=r["take"], speaker=r["speaker"], text=r["text"], settings=[e, c, t],
                           tries=len(tries), **{k: (bool(best[k]) if k == "ok" else best[k]) for k in ("hyp", "wer", "sim", "rival", "dur", "wpm", "gap", "peak", "stretch", "ok")}))
        json.dump(report, open(odir / "qc_report.json", "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], set(sys.argv[3:]))
