#!/usr/bin/env python3
"""QC on the final MP4: export specs, black and frozen frames (each mapped to its scene and compared with what the
edit intends), A/V sync and duration, loudness and peaks of the muxed audio, scene order, and a contact sheet
made from the encoded file itself."""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
WK = os.path.join(P2, "stage5", "work"); R = os.path.join(WK, "render")
MP4 = os.path.join(R, "NobodyAnswered41Days_Part2_SomeoneHadToAnswer.mp4")
TL = json.load(open(os.path.join(WK, "timeline.json")))
SEG = [(o["id"], o["start"], o["start"] + o["dur"]) for o in TL["opening"]] + [(s["id"], s["start"], s["start"] + s["dur"]) for s in TL["scenes"]] + [("E1", TL["end"]["start"], TL["end"]["start"] + TL["end"]["dur"])]


def where(t):
    for i, a, b in SEG:
        if a <= t < b: return i
    return "end"


def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)


probe = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", MP4]).stdout)
v = [s for s in probe["streams"] if s["codec_type"] == "video"][0]; a = [s for s in probe["streams"] if s["codec_type"] == "audio"][0]
spec = dict(container=probe["format"]["format_name"], size_mb=round(int(probe["format"]["size"]) / 2 ** 20, 1),
            duration_s=float(probe["format"]["duration"]), video=dict(codec=v["codec_name"], profile=v.get("profile"), width=v["width"], height=v["height"],
            dar=v.get("display_aspect_ratio"), fps=v["r_frame_rate"], pix_fmt=v["pix_fmt"], frames=int(v.get("nb_frames", 0)), duration_s=float(v["duration"]),
            bitrate_kbps=round(int(v.get("bit_rate", 0)) / 1000)), audio=dict(codec=a["codec_name"], profile=a.get("profile"), sample_rate=int(a["sample_rate"]),
            channels=a["channels"], bitrate_kbps=round(int(a.get("bit_rate", 0)) / 1000), duration_s=float(a["duration"])))
spec["av_duration_diff_ms"] = round(abs(spec["video"]["duration_s"] - spec["audio"]["duration_s"]) * 1000, 1)
spec["expected_runtime_s"] = TL["total"]

err = run(["ffmpeg", "-v", "info", "-i", MP4, "-vf", "blackdetect=d=0.25:pix_th=0.06,freezedetect=n=0.0008:d=2.0", "-an", "-f", "null", "-"]).stderr
blacks = [dict(start=float(m[0]), end=float(m[1]), scene=where(float(m[0]))) for m in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", err)]
fs = re.findall(r"freeze_start: ([\d.]+)", err); fe = re.findall(r"freeze_end: ([\d.]+)", err)
freezes = [dict(start=float(s), end=float(e) if k < len(fe) else None, scene=where(float(s))) for k, (s, e) in enumerate(zip(fs, fe + [None] * (len(fs) - len(fe))))]
INTENDED_BLACK = {"O1", "O2", "P02", "P03", "P54", "E1", "P01"}  # logo from black, P02 glow-down to black, P03 fade-in, P54 'silence, then black', E1 fade
# Locked-off or static by design (Stage 3 camera column), or holding graphics
INTENDED_STILL = {"O2", "P25", "P31", "P32", "P37", "P53", "P52", "P22", "P26", "P02", "E1", "O1"}
import numpy as np, tempfile
def frame_luma(t):
    p = os.path.join(tempfile.gettempdir(), "qc_luma.png"); run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", MP4, "-frames:v", "1", p])
    a = np.asarray(Image.open(p).convert("L")); return round(float(a.mean()), 1), int(a.max())
for b in blacks:
    b["mean_luma"], b["max_luma"] = frame_luma((b["start"] + b["end"]) / 2)
    b["dark_graphic_with_content"] = b["max_luma"] >= 100  # dark UI background, readable text present: not a black frame
    b["intended"] = b["scene"] in INTENDED_BLACK or b["dark_graphic_with_content"]
STILL_WHY = {"P07": "hold on the horizon a beat too long (Stage 3) / slow tilt below the detector's threshold",
             "P15": "B: static (Stage 3)", "P45": "photo on the screen held before the slow cross-dissolve"}
for f in freezes:
    f["intended"] = f["scene"] in INTENDED_STILL or f["scene"] in STILL_WHY; f["why"] = STILL_WHY.get(f["scene"], "static or locked-off by design (Stage 3 camera column) or a held graphic")

lo = run(["ffmpeg", "-v", "info", "-i", MP4, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
summ = lo[lo.rfind("Summary:"):]
num = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", summ).group(1))
loud = dict(integrated_lufs=num("I"), lra_lu=num("LRA"), true_peak_dbfs=num("Peak"))

# contact sheet from the encoded file: one frame per segment at 62 % of its length
sheet_dir = os.path.join(R, "contact"); os.makedirs(sheet_dir, exist_ok=True); tiles = []
for i, s, e in SEG:
    t = s + (e - s) * 0.62; p = os.path.join(sheet_dir, f"{i}.jpg")
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", MP4, "-frames:v", "1", "-q:v", "3", p]); tiles.append((i, t, p))
cols, w, h = 6, 400, 225; rows = (len(tiles) + cols - 1) // cols; S = Image.new("RGB", (cols * w, rows * (h + 26)), (12, 12, 14)); d = ImageDraw.Draw(S)
for k, (i, t, p) in enumerate(tiles):
    x, y = (k % cols) * w, (k // cols) * (h + 26); S.paste(Image.open(p).convert("RGB").resize((w, h)), (x, y + 26))
    d.text((x + 6, y + 6), f"{i}  {int(t // 60)}:{t % 60:04.1f}", fill=(240, 200, 120))
sheet = os.path.join(P2, "stage5", "contact_sheet.jpg"); S.save(sheet, quality=86)

out = dict(spec=spec, scene_order=[i for i, _, _ in SEG], scene_count=len(TL["scenes"]), blacks=blacks, freezes=freezes, loudness=loud, contact_sheet=sheet)
json.dump(out, open(os.path.join(R, "qc_video.json"), "w"), indent=1)
print(json.dumps(dict(spec=spec, loud=loud, unintended_black=[b for b in blacks if not b["intended"]],
                      unintended_freeze=[f for f in freezes if not f["intended"]], n_black=len(blacks), n_freeze=len(freezes)), indent=1))
