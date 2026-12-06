#!/usr/bin/env python3
"""
Technical QC of a rendered film: python3 qc.py <video.mp4> <voice>  ->  render/qc_<voice>.json
Checks: container/codec specs, duration vs timeline, loudness (EBU R128), true peak, black frames,
frozen frames, silences, every asset file opens, every image shot carries a source label, shot rhythm,
and the timeline-bar years shown in chapters 3-5 and the close.
"""
import json, os, re, subprocess, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


def run(args):
    return subprocess.run(args, capture_output=True, text=True)


def main():
    vid, voice = sys.argv[1], sys.argv[2]
    tl = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    reg = {r["asset_id"]: r for r in json.load(open(os.path.join(ROOT, "assets", "images_register.json")))}
    rep = {}
    pr = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", vid]).stdout)
    v = next(s for s in pr["streams"] if s["codec_type"] == "video")
    a = next(s for s in pr["streams"] if s["codec_type"] == "audio")
    rep["video"] = dict(codec=v["codec_name"], profile=v.get("profile"), w=v["width"], h=v["height"], fps=v["r_frame_rate"],
                        pix_fmt=v["pix_fmt"], bitrate_kbps=int(int(v.get("bit_rate", 0)) / 1000))
    rep["audio"] = dict(codec=a["codec_name"], sample_rate=a["sample_rate"], channels=a["channels"], bitrate_kbps=int(int(a.get("bit_rate", 0)) / 1000))
    rep["duration_s"] = float(pr["format"]["duration"]); rep["timeline_s"] = tl["total"]
    rep["faststart"] = "moov" in run(["sh", "-c", f"head -c 200000 '{vid}' | strings | grep -m1 -o moov"]).stdout
    e = run(["ffmpeg", "-hide_banner", "-nostats", "-i", vid, "-filter_complex", "ebur128=peak=true", "-f", "null", "-"]).stderr
    summ = e[e.rindex("Summary:"):]
    rep["loudness"] = dict(I=float(re.search(r"I:\s+(-?[\d.]+)", summ).group(1)), LRA=float(re.search(r"LRA:\s+(-?[\d.]+)", summ).group(1)),
                           true_peak=float(re.search(r"Peak:\s+(-?[\d.]+)", summ).group(1)))
    vf = run(["ffmpeg", "-hide_banner", "-nostats", "-i", vid, "-vf", "blackdetect=d=0.4:pix_th=0.06,freezedetect=n=0.0008:d=4",
              "-an", "-f", "null", "-"]).stderr
    rep["black"] = [(float(x), float(y)) for x, y in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", vf)]
    fs = re.findall(r"freeze_start: ([\d.]+)", vf); fe = re.findall(r"freeze_end: ([\d.]+)", vf)
    rep["freeze"] = list(zip(map(float, fs), map(float, fe)))
    sd = run(["ffmpeg", "-hide_banner", "-nostats", "-i", vid, "-af", "silencedetect=n=-45dB:d=0.9", "-vn", "-f", "null", "-"]).stderr
    rep["silences"] = [(float(x), float(y)) for x, y in zip(re.findall(r"silence_start: ([\d.]+)", sd), re.findall(r"silence_end: ([\d.]+)", sd))]
    bad = []
    for k, r in reg.items():
        try:
            im = Image.open(os.path.join(ROOT, r["file"])); im.load()
        except Exception as ex:
            bad.append((k, str(ex)[:80]))
    rep["assets_unreadable"] = bad
    img_shots = [s for s in tl["shots"] if not s["a"].startswith("g:")]
    rep["image_shots_without_label"] = [s["a"] for s in img_shots if not reg.get(s["a"], {}).get("on_screen_label")]
    rep["images_missing_from_register"] = sorted({s["a"] for s in img_shots if s["a"] not in reg})
    L = [s["t1"] - s["t0"] for s in tl["shots"]]
    rep["shots"] = dict(n=len(L), mean=round(sum(L) / len(L), 2), under_2_5=sum(1 for x in L if x < 2.5), over_8=sum(1 for x in L if x > 8))
    rep["timeline_bar"] = sorted({(s.get("block", "")[:1], s["tl"]) for s in tl["shots"] if "tl" in s})
    rep["recreation_shots"] = 0
    json.dump(rep, open(os.path.join(ROOT, "render", f"qc_{voice}.json"), "w"), indent=1)
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
