"""Review mix of the AI voice-over: processed voice + licensed music bed ducked under it.

For listening review only. The final film mix is rebuilt at render time against the picture.
Music per chapter follows 03_soundtrack_cue_sheet.md (M5 has no licensed track yet, so it uses
a quiet section of T1; M7b, the closing piano cue, is still missing, so T2's outro is held).
Usage: python vo_review_mix.py VO.wav CUES.csv MUSIC_DIR OUT_PREFIX
"""
import csv, subprocess, sys, pathlib, numpy as np, soundfile as sf

vo, cues, mdir, out = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]), sys.argv[4]
SR = 48000
T = {"T1": "T1_penguinmusic-dark-cinematic-documentary-171710.mp3", "T2": "T2_rubyzephyr-dark-cinematic-suspense-463745.mp3",
     "T3": "T3_universfield-dark-suspense-crime-background-499584.mp3", "T4": "T4_delosound-suspense-tension-cinematic-331447.mp3"}
# chapter -> (track, source start s); cue sheet M1..M7
PLAN = [("T2", 0.0), ("T4", 0.0), ("T3", 0.0), ("T1", 13.0), ("T1", 60.0), ("T2", 62.0), ("T2", 173.0)]


def load(track):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mdir / T[track]), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).reshape(-1, 2)


rows = list(csv.DictReader(open(cues)))
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII"]
starts, chaps, seen = [], [], set()
for r in rows:
    if r["chapter"] not in seen:
        seen.add(r["chapter"]); chaps.append(ROMAN.index(r["chapter"].split(" ")[0]))
        starts.append(float(r["start_s"]) - (1.0 if starts else 0.0))
v, _ = sf.read(vo, dtype="float32")
total = len(v) / SR + 3.0
starts = [max(0.0, s) for s in starts] + [total]
bed = np.zeros((int(total * SR), 2), np.float32)
cache = {}
for k, ci in enumerate(chaps):
    trk, src0 = PLAN[ci]
    a, b = starts[k], starts[k + 1] + 1.5                       # 1.5 s overlap for the crossfade
    m = cache.setdefault(trk, load(trk))
    seg = m[int(src0 * SR): int(src0 * SR) + int((b - a) * SR)]
    if len(seg) < int((b - a) * SR):                            # loop if the section is shorter than the chapter
        seg = np.concatenate([seg] + [m[int(src0 * SR):]] * 4)[: int((b - a) * SR)]
    seg = seg.copy()
    f = int(1.5 * SR)
    seg[:f] *= np.linspace(0, 1, f)[:, None]; seg[-f:] *= np.linspace(1, 0, f)[:, None]
    i0 = int(a * SR)
    n = min(len(seg), len(bed) - i0)
    bed[i0:i0 + n] += seg[:n]
sf.write(out + "_music_bed.wav", bed, SR, subtype="FLOAT")
voice_chain = ("highpass=f=75,deesser=i=0.35,acompressor=threshold=-22dB:ratio=2:attack=8:release=160:makeup=1.5,"
               "loudnorm=I=-16:TP=-2:LRA=9")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vo, "-af", voice_chain, "-ar", str(SR), out + "_voice_processed.wav"], check=True)
graph = ("[1:a]loudnorm=I=-24:TP=-6:LRA=12,volume=-2dB[m];"
         "[0:a]asplit=2[vk][vs];"
         "[m][vs]sidechaincompress=threshold=0.02:ratio=4:attack=25:release=450:makeup=1[md];"
         "[vk][md]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.7:attack=4:release=60:level=false[mx]")
tmp = out + "_premaster.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + "_voice_processed.wav", "-i", out + "_music_bed.wav",
                "-filter_complex", graph, "-map", "[mx]", "-ar", str(SR), "-c:a", "pcm_f32le", tmp], check=True)
# two-pass loudness to -14 LUFS / -1 dBTP
import json, re
p = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
                   capture_output=True, text=True)
j = json.loads(re.findall(r"\{[^{}]+\}", p.stderr)[-1])
ln = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
      f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", ln, "-ar", str(SR), "-c:a", "pcm_s24le", out + "_review_mix.wav"], check=True)
pathlib.Path(tmp).unlink()
print("starts", [round(s, 1) for s in starts])
