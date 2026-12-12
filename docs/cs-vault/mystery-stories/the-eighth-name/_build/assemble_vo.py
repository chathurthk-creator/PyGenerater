"""Join the per-take WAVs into one continuous voice-over for listening and review.

Pauses follow the planned edit: the gap the timing guide left before each take
(planned start minus the previous take's planned end), clamped to a natural range;
longer breaths before reveals and between chapters. Writes the WAV and a cue list.
Usage: python assemble_vo.py TAKES_DIR OUT.wav
"""
import csv, sys, pathlib, numpy as np, soundfile as sf

HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE.parent / "05d_takes.csv")))
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
if "--partial" in sys.argv:            # test runs: only the takes that exist so far
    rows = [r for r in rows if (src / r["file_name"]).exists()]
else:
    missing = [r["file_name"] for r in rows if not (src / r["file_name"]).exists()]
    assert not missing, f"missing takes: {missing}"
SR = 48000
WPS = 143.1 / 60          # timing-guide pace, words per second


def secs(t):
    m, s = t.split(":")
    return int(m) * 60 + float(s)


audio, cues, t = [], [], 0.0
room = np.zeros(1, dtype=np.float32)
for i, r in enumerate(rows):
    y, sr = sf.read(src / r["file_name"], dtype="float32")
    assert sr == SR, (r["file_name"], sr)
    if i:
        p = rows[i - 1]
        planned_end = secs(p["approx_video_time"]) + len(p["text"].split()) / WPS
        gap = secs(r["approx_video_time"]) - planned_end
        same_line = p["shot"] == r["shot"] and not p["text"].rstrip().endswith((".", "?", "!", "…", '"'))
        gap = 0.2 if same_line else min(max(gap * 0.72, 0.34), 1.8)
        if p["chapter"] != r["chapter"]:
            gap = max(gap, 1.7)
        if any(k in r["direction"].lower() for k in ("let it land", "silence", "reveal", "hushed")):
            gap = max(gap, 1.1)
        audio.append(np.zeros(int(gap * SR), dtype=np.float32))
        t += gap
    # 8 ms fades so joins never click
    f = int(0.008 * SR)
    y = y.copy(); y[:f] *= np.linspace(0, 1, f); y[-f:] *= np.linspace(1, 0, f)
    cues.append((r["take"], round(t, 2), round(t + len(y) / SR, 2), r["chapter"], r["speaker"], r["text"]))
    audio.append(y)
    t += len(y) / SR
x = np.concatenate(audio)
sf.write(out, x, SR, subtype="PCM_24")
with open(out.with_suffix(".cues.csv"), "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["take", "start_s", "end_s", "chapter", "speaker", "text"]); w.writerows(cues)
print(f"{len(rows)} takes, {t:.1f} s ({int(t//60)}:{t%60:04.1f})")
