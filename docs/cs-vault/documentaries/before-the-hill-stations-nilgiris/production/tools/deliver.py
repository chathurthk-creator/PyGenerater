#!/usr/bin/env python3
"""
Assemble the delivery folder and ZIP.
  python3 deliver.py hm_omega
Muxes render/picture_<voice>.mp4 + render/audio/MIX_<voice>.wav into the final MP4 (H.264 + AAC 320k, faststart),
writes captions (SRT) and a shot list (CSV) from the timeline, copies narration, mixes, stems, images, graphics,
project files and documents into delivery/package/, then zips it. Every copied file is checked to open.
"""
import csv, json, os, re, shutil, subprocess, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "..", "..", ".."))
NAME = "CS_VAULT_DARK_FILES_E01_REVIEW_CUT"


def mux(voice, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(ROOT, "render", f"picture_{voice}.mp4"),
                    "-i", os.path.join(ROOT, "render", "audio", f"MIX_{voice}.wav"),
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart",
                    "-metadata", "title=CS VAULT DARK FILES E01: The Land They Refused to Sell (review cut, not for publication)", out], check=True)


def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"


def srt(voice, out):
    """One caption per sentence group, timed within each narration block by character share."""
    tl = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    blocks = {f"{c['ch']}.{i:02d}": b for c in json.load(open(os.path.join(ROOT, "narration", "script_blocks.json")))
              for i, b in enumerate(c["blocks"])}
    cues = []
    for v in tl["vox"]:
        txt = re.sub(r"\s*\|\|\|?\s*", " ", blocks[v["block"]]).replace("*", "").strip()
        sents = re.findall(r"[^.!?]+[.!?]+[”\"’']?|[^.!?]+$", txt)
        chunks = []
        for s_ in (x.strip() for x in sents if x.strip()):
            while len(s_) > 84:                       # split long sentences at a comma or a space near the middle
                cut = s_.rfind(", ", 30, 84); cut = cut + 1 if cut > 0 else s_.rfind(" ", 30, 84)
                chunks.append(s_[:cut].strip()); s_ = s_[cut:].strip()
            chunks.append(s_)
        tot = sum(len(c) for c in chunks); t = v["t0"]; span = v["t1"] - v["t0"]
        for c in chunks:
            d = span * len(c) / tot
            words = c.split()
            if len(c) <= 42:
                text = c
            else:                                      # break at the word boundary nearest the middle of the line
                best = min(range(1, len(words)), key=lambda k: abs(len(" ".join(words[:k])) - len(c) / 2))
                text = " ".join(words[:best]) + "\n" + " ".join(words[best:])
            cues.append((t, t + d - 0.04, text)); t += d
    with open(out, "w") as f:
        for i, (a, b, x) in enumerate(cues, 1):
            f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{x}\n\n")
    return len(cues)


def shot_list(voice, out):
    tl = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    reg = {r["asset_id"]: r for r in json.load(open(os.path.join(ROOT, "assets", "images_register.json")))}
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["#", "start", "end", "duration_s", "block", "asset", "file", "move", "on_screen_label", "overlays"])
        for i, s in enumerate(tl["shots"], 1):
            r = reg.get(s["a"], {})
            ov = [k for k in ("tl", "att", "review", "over", "tint", "grade") if s.get(k)]
            w.writerow([i, ts(s["t0"]), ts(s["t1"]), round(s["t1"] - s["t0"], 2), s.get("block", ""), s["a"], r.get("file", "(drawn in code)"),
                        s.get("m", ""), r.get("on_screen_label", ""), " ".join(ov)])


def check(path):
    ext = path.lower().rsplit(".", 1)[-1]
    if ext in ("jpg", "jpeg", "png", "gif", "tif", "tiff"):
        from PIL import Image
        Image.open(path).load()
    elif ext in ("wav", "mp4"):
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True)
        assert r.returncode == 0 and float(r.stdout.strip()) > 0, path
    elif ext in ("json",):
        json.load(open(path))
    elif ext in ("csv", "md", "srt", "py", "txt"):
        assert os.path.getsize(path) > 0, path


def main():
    voice = sys.argv[1] if len(sys.argv) > 1 else "hm_omega"
    alt = "bm_fable" if voice == "hm_omega" else "hm_omega"
    P = os.path.join(ROOT, "delivery", "package")
    if os.path.isdir(P):
        shutil.rmtree(P)
    os.makedirs(P)
    vid = os.path.join(P, f"{NAME}_narrator04_1080p30.mp4")
    mux(voice, vid)
    n = srt(voice, os.path.join(P, f"{NAME}_narrator04_captions_en.srt"))
    os.makedirs(os.path.join(P, "project"), exist_ok=True)
    shot_list(voice, os.path.join(P, "project", "shot_list_narrator04.csv"))

    def cp(src, dst):
        d = os.path.join(P, dst); os.makedirs(os.path.dirname(d), exist_ok=True)
        if os.path.isdir(src):
            shutil.copytree(src, d)
        else:
            shutil.copy2(src, d)

    # narration (per chapter), mixes and stems
    for v, tag in ((voice, "narrator04_master"), (alt, "narrator03_alternative")):
        for f in sorted(os.listdir(os.path.join(ROOT, "narration", v))):
            cp(os.path.join(ROOT, "narration", v, f), f"narration/{tag}/{f}")
    A = os.path.join(ROOT, "render", "audio")
    cp(os.path.join(A, f"MIX_{voice}.wav"), "audio/MIX_narrator04_master_-14LUFS.wav")
    cp(os.path.join(A, f"MIX_{alt}.wav"), "audio/MIX_narrator03_alternative_-14LUFS.wav")
    for stem in ("VOICE", "MUSIC", "SFX", "DESIGN"):
        cp(os.path.join(A, f"{stem}_{voice}.wav"), f"audio/stems_narrator04/{stem}.wav")
    for f in (f"mix_report_{voice}.json", f"mix_report_{alt}.json", f"music_cues_{voice}.json"):
        if os.path.exists(os.path.join(A, f)):
            cp(os.path.join(A, f), f"audio/{f}")
    # visual assets
    cp(os.path.join(ROOT, "assets", "images"), "assets/images")
    for f in sorted(os.listdir(os.path.join(ROOT, "assets", "graphics"))):
        if f.endswith(".png"):
            cp(os.path.join(ROOT, "assets", "graphics", f), f"assets/graphics/{f}")
    cp(os.path.join(ROOT, "assets", "images_register.json"), "assets/images_register.json")
    cp(os.path.join(REPO, "docs/cs-vault/mystery-stories/nobody-answered-for-41-days/video/assets/branding/CS_Vault_logo_frame.png"),
       "assets/branding/CS_Vault_logo_frame.png")
    # project: timelines, edit decisions and the code that renders them
    for v in (voice, alt):
        cp(os.path.join(ROOT, "render", f"timeline_{v}.json"), f"project/timeline_{v}.json")
    cp(os.path.join(ROOT, "narration", "script_blocks.json"), "project/script_blocks.json")
    for f in sorted(os.listdir(HERE)):
        if f.endswith(".py"):
            cp(os.path.join(HERE, f), f"project/tools/{f}")
    # documents
    for f in ("00_PRODUCTION_CHECKLIST.md", "02_scene_plan.md", "LICENCE_REGISTER.csv", "CREDITS.md", "QC_REPORT.md"):
        cp(os.path.join(ROOT, f), f"docs/{f}")
    cp(os.path.join(ROOT, "..", "05_narration_script_draft2.md"), "docs/05_narration_script_draft2.md")
    cp(os.path.join(ROOT, "render", f"qc_{voice}.json"), f"docs/qc_{voice}.json")
    for f in ("qc_brand_hm_omega.json",):
        if os.path.exists(os.path.join(ROOT, "render", f)):
            cp(os.path.join(ROOT, "render", f), f"docs/{f}")
    if os.path.isdir(os.path.join(ROOT, "render", "qc_frames")):
        cp(os.path.join(ROOT, "render", "qc_frames"), "docs/qc_frames")
    for f in ("YOUTUBE_DESCRIPTION.md", "thumbnail_1280x720.jpg"):
        cp(os.path.join(ROOT, "delivery", f), f)
    open(os.path.join(P, "README.txt"), "w").write(README.format(n=n))

    # verify everything opens, then zip
    files = [os.path.join(dp, f) for dp, _, fs in os.walk(P) for f in fs]
    for f in files:
        check(f)
    z = os.path.join(ROOT, "delivery", f"{NAME}_delivery.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for f in sorted(files):
            zf.write(f, os.path.join(NAME, os.path.relpath(f, P)))
    with zipfile.ZipFile(z) as zf:
        bad = zf.testzip()
    print(f"{len(files)} files checked; zip {os.path.getsize(z)/1e9:.2f} GB; testzip={bad}")


README = """CS VAULT DARK FILES · EPISODE 01
The Land They Refused to Sell | The Forgotten Mystery of the Nilgiris
REVIEW CUT: NOT FOR PUBLICATION

The Kandelmund passage (chapter 4) is pending Toda community review and the script is not locked.
The "REVIEW CUT" mark and the chapter 4 review tag stay burned in until: the community review is
complete and its outcome applied, the script is locked, the Vasamalli quotation is cleared or removed,
and the narrator, title and thumbnail are confirmed. Then render.py --final removes the marks.

CS_VAULT_DARK_FILES_E01_REVIEW_CUT_narrator04_1080p30.mp4   the film (H.264 High, 1920x1080, 30 fps; AAC 320k, 48 kHz)
CS_VAULT_DARK_FILES_E01_REVIEW_CUT_narrator04_captions_en.srt   English captions from the approved script ({n} cues)
thumbnail_1280x720.jpg, YOUTUBE_DESCRIPTION.md   thumbnail and DRAFT description

Opening: 0:00 animated CS VAULT logo (4.6 s, built from the official logo frame, uniform scaling only)
         0:04.6 "For the best experience, wear headphones." (3.6 s)
         0:08.2 hook (black 1.0 s, narration from 0:09.2), 0:54 series card "CS VAULT DARK FILES / EPISODE 01"
Ending:  closing narration, 1.2 s pause, animated logo, "CS VAULT DARK FILES", "MORE FROM THE VAULT", subscribe line.

narration/   one WAV per chapter for narrator 04 (master) and 03 (alternative), plus timing.json and the whisper QC
audio/       finished mixes for both narrators (-14 LUFS, -1.5 dBTP) and the 04 stems (voice, music, SFX, design)
assets/      every image (with its register), the drawn maps, and the official CS VAULT logo frame (unchanged)
project/     the edit: timeline JSON (every shot, move, overlay and narration placement), a shot list CSV,
             and the Python tools that rebuild the film (brand.py draws the logo animation and title cards).
             There is no Premiere/Resolve project; the timeline JSON and shot list are the edit decision list.
docs/        production checklist, scene plan, licence register, credits, QC report (+ QC frames), the script used

Rebuild: python3 tools/timeline.py <voice>; tools/score.py <voice>; tools/mix.py <voice>; tools/render.py <voice>; tools/deliver.py <voice>
"""

if __name__ == "__main__":
    main()
