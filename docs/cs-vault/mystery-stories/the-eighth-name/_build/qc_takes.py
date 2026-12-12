"""Final QC: re-measure every finished take WAV from scratch (no numbers carried over).

Checks per take: speech recognition vs script (word for word), speaker similarity to the
character's own voice and to the closest other character, pace, longest internal pause, peak.
Usage: python qc_takes.py VOICES_DIR TAKES_DIR OUT.json
"""
import csv, json, sys, pathlib
import numpy as np, librosa
from faster_whisper import WhisperModel
from chatterbox.tts import ChatterboxTTS

HERE = pathlib.Path(__file__).resolve().parent
src = open(HERE / "ai_voiceover.py").read()
ns = {}
exec("import re, numpy as np\n" + src[src.index("SPOKEN ="):src.index("# delivery")] + src[src.index("NAMES ="):src.index("# name-only")]
     + src[src.index("ONES ="):src.index("def trim")], ns)
wer, norm_words, NAMES = ns["wer"], ns["norm_words"], ns["NAMES"]

vdir, tdir, out = map(pathlib.Path, sys.argv[1:4])
tts = ChatterboxTTS.from_pretrained(device="cpu")
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
V = ["NARRATOR", "KABIR", "JOSEPH", "MALIK", "LEENA"]
ref = {}
for v in V:
    y, sr = librosa.load(vdir / f"{v}.wav", sr=None)
    e = tts.ve.embeds_from_wavs([y], sample_rate=sr)[0]; ref[v] = e / np.linalg.norm(e)
res = []
for r in csv.DictReader(open(HERE.parent / "05d_takes.csv")):
    v = r["speaker"].split(" (")[0]
    y, sr = librosa.load(tdir / r["file_name"], sr=None)
    y16 = librosa.resample(y, orig_sr=sr, target_sr=16000)
    hyp = " ".join(s.text for s in asr.transcribe(y16, language="en", beam_size=5, initial_prompt=NAMES)[0]).strip()
    e = tts.ve.embeds_from_wavs([y], sample_rate=sr)[0]; e = e / np.linalg.norm(e)
    cos = {u: float(e @ ref[u]) for u in V}
    rival = max((cos[u], u) for u in V if u != v)
    dur = len(y) / sr
    words = len(norm_words(r["text"]))
    env = librosa.feature.rms(y=y, frame_length=int(0.02 * sr), hop_length=int(0.01 * sr))[0]
    q = 20 * np.log10(env + 1e-9) < 20 * np.log10(env.max() + 1e-9) - 40
    run = best = 0
    for b in q:
        run = run + 1 if b else 0; best = max(best, run)
    res.append(dict(take=r["take"], speaker=r["speaker"], text=r["text"], heard=hyp, wer=round(wer(r["text"], hyp), 3),
                    sim=round(cos[v], 3), closest_other=rival[1], rival=round(rival[0], 3), dur=round(dur, 2),
                    wpm=round(words / dur * 60), longest_pause=round(best * 0.01, 2), peak=round(float(np.abs(y).max()), 3)))
    print(res[-1]["take"], res[-1]["wer"], res[-1]["sim"], res[-1]["wpm"], "|", hyp[:60], flush=True)
json.dump(res, open(out, "w"), indent=1)
