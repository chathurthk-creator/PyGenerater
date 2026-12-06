#!/usr/bin/env python3
"""Per-block transcription check: python3 block_qc.py <voice> [ch.block ...] (default: all blocks)."""
import json, os, re, sys, difflib
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
voice = sys.argv[1]; want = sys.argv[2:]
m = WhisperModel("small.en", device="cpu", compute_type="int8")
tim = json.load(open(os.path.join(ROOT, "narration", voice, "timing.json")))
W2N = {"26":"twenty six","400":"four hundred","693":"six hundred and ninety three","150":"a hundred and fifty"}
def norm(t):
    t = t.lower().replace("-", " ")
    for k, v in W2N.items(): t = re.sub(rf"\b{k}\b", v, t)
    return re.sub(r"[^a-z0-9 ]", " ", t).split()
res = []
for c in sorted(tim, key=int):
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(ROOT, "narration", voice, tim[c]["file"]),
                          "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    a, sr = np.frombuffer(raw, np.float32), 16000   # ffmpeg resampler (anti-aliased)
    for b in tim[c]["blocks"]:
        bid = f"{c}.{b['i']:02d}"
        if want and bid not in want: continue
        seg = a[int(b["start"]*sr): int(b["end"]*sr)]
        seg16 = np.concatenate([np.zeros(4000, np.float32), seg, np.zeros(4000, np.float32)])
        segs, _ = m.transcribe(seg16, language="en", beam_size=5, condition_on_previous_text=False)
        hyp = " ".join(s.text.strip() for s in segs)
        r, h = norm(b["text"]), norm(hyp)
        sm = difflib.SequenceMatcher(None, r, h, autojunk=False)
        missing = [" ".join(r[i1:i2]) for op,i1,i2,j1,j2 in sm.get_opcodes() if op in ("delete","replace") and i2-i1 >= 3]
        res.append(dict(block=bid, ratio=round(sm.ratio(),3), missing=missing, hyp=hyp))
        flag = "  <-- CHECK" if sm.ratio() < 0.85 or missing else ""
        print(f"{bid} {sm.ratio():.3f}{flag}", ("| " + " / ".join(missing)) if missing else "", flush=True)
json.dump(res, open(os.path.join(ROOT, "narration", voice, "qc_blocks.json"), "w"), indent=1)
