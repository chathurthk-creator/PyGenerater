#!/usr/bin/env python3
"""Transcribe each chapter WAV with faster-whisper and report word accuracy against script_blocks.json.
Usage: python3 narration_qc.py <voice>   -> narration/<voice>/qc_transcript.json"""
import json, os, re, subprocess, sys, difflib
import numpy as np
from faster_whisper import WhisperModel
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUM = {"1836":"eighteen thirty six","1837":"eighteen thirty seven","1602":"sixteen oh two","1117":"eleven seventeen"}
def norm(t):
    t = re.sub(r"[|*\"“”‘’'…,.;:!?()—-]", " ", t.lower())
    return t.split()
voice = sys.argv[1]
m = WhisperModel("small.en", device="cpu", compute_type="int8")
data = json.load(open(os.path.join(ROOT, "narration", "script_blocks.json")))
tim = json.load(open(os.path.join(ROOT, "narration", voice, "timing.json")))
out = {}
for ch in data:
    f = os.path.join(ROOT, "narration", voice, tim[str(ch["ch"])]["file"])
    raw = subprocess.run(["ffmpeg","-v","error","-i",f,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True).stdout
    segs, _ = m.transcribe(np.frombuffer(raw, np.float32), language="en", beam_size=5)
    hyp = " ".join(s.text.strip() for s in segs)
    ref = " ".join(ch["blocks"])
    r, h = norm(ref), norm(hyp)
    sm = difflib.SequenceMatcher(None, r, h, autojunk=False)
    diffs = [(" ".join(r[a:b]), " ".join(h[c:d])) for op,a,b,c,d in sm.get_opcodes() if op != "equal"]
    out[ch["ch"]] = dict(match=round(sm.ratio(),3), diffs=diffs, transcript=hyp)
    print(f"CH{ch['ch']}: similarity {sm.ratio():.3f}, {len(diffs)} differing spans", flush=True)
json.dump(out, open(os.path.join(ROOT, "narration", voice, "qc_transcript.json"), "w"), indent=1)
