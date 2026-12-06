#!/usr/bin/env python3
"""
Build the two downloadable source ZIPs for the review cut (each under the ~400 MiB transfer limit):
  part1  docs, project (timelines, shot list, tools), captions, thumbnail, description, images, graphics,
         the official logo frame, QC frames, and the per-chapter narration for both narrators (FLAC)
  part2  finished mixes for both narrators and the narrator-04 stems (FLAC, lossless)
The 1080p master is delivered separately (split into parts; see delivery/send_e01/).
  python3 package_send.py
Every file is checked to open before zipping; each ZIP is tested after writing.
"""
import os, subprocess, sys, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "..", "..", ".."))
sys.path.insert(0, HERE)
import deliver as D                                   # noqa: E402
NAME = "CS_VAULT_DARK_FILES_E01_REVIEW_CUT"
OUT = os.path.join(ROOT, "delivery", "send_e01")
TMP = os.environ.get("PKG_TMP", os.path.join(ROOT, "delivery", "flac_e01"))
V, ALT = "hm_omega", "bm_fable"


def flac(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:a", "flac", "-compression_level", "8", dst], check=True)
    return dst


def check(p):
    if p.endswith(".flac"):
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
        assert r.returncode == 0 and float(r.stdout.strip()) > 0, p
    else:
        D.check(p)


def write_zip(path, items):
    for src, _ in items:
        check(src)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for src, arc in items:
            z.write(src, f"{NAME}/{arc}")
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None, path
    print(f"{os.path.basename(path)}: {len(items)} files, {os.path.getsize(path) / 2**20:.0f} MiB, testzip ok")


def main():
    os.makedirs(OUT, exist_ok=True)
    P = os.path.join(ROOT, "delivery")
    p1 = []
    add = lambda src, arc: p1.append((src, arc))
    srt = os.path.join(P, f"{NAME}_narrator04_captions_en.srt")
    n = D.srt(V, srt)
    readme = os.path.join(TMP, "README.txt"); os.makedirs(TMP, exist_ok=True)
    txt = D.README.format(n=n).replace(
        "CS_VAULT_DARK_FILES_E01_REVIEW_CUT_narrator04_1080p30.mp4   the film",
        "The 1080p master is delivered separately in 9 parts (see HOW_TO_REJOIN_THE_MASTER.txt):\n"
        "CS_VAULT_DARK_FILES_E01_REVIEW_CUT_narrator04_1080p30.mp4   the film")
    txt += ("\nThis download is in two ZIPs. Audio is FLAC (lossless; any editor opens it, or convert to WAV with\n"
            "ffmpeg -i in.flac out.wav).\n  part1: everything except the finished mixes and stems\n  part2: audio/ (mixes for both narrators, narrator-04 stems)\n")
    open(readme, "w").write(txt)
    add(readme, "README.txt")
    add(srt, os.path.basename(srt))
    for f in ("thumbnail_1280x720.jpg", "YOUTUBE_DESCRIPTION.md"):
        add(os.path.join(P, f), f)
    for f in ("00_PRODUCTION_CHECKLIST.md", "02_scene_plan.md", "LICENCE_REGISTER.csv", "CREDITS.md", "QC_REPORT.md"):
        add(os.path.join(ROOT, f), f"docs/{f}")
    add(os.path.join(ROOT, "..", "05_narration_script_draft2.md"), "docs/05_narration_script_draft2.md")
    for f in (f"qc_{V}.json", f"qc_brand_{V}.json"):
        add(os.path.join(ROOT, "render", f), f"docs/{f}")
    for f in sorted(os.listdir(os.path.join(ROOT, "render", "qc_frames"))):
        add(os.path.join(ROOT, "render", "qc_frames", f), f"docs/qc_frames/{f}")
    for v in (V, ALT):
        add(os.path.join(ROOT, "render", f"timeline_{v}.json"), f"project/timeline_{v}.json")
    add(os.path.join(ROOT, "narration", "script_blocks.json"), "project/script_blocks.json")
    add(os.path.join(P, "CS_VAULT_DARK_FILES_E01_shot_list_narrator04.csv"), "project/shot_list_narrator04.csv")
    for f in sorted(os.listdir(HERE)):
        if f.endswith(".py"):
            add(os.path.join(HERE, f), f"project/tools/{f}")
    for dp, _, fs in os.walk(os.path.join(ROOT, "assets", "images")):
        for f in sorted(fs):
            add(os.path.join(dp, f), "assets/images/" + os.path.relpath(os.path.join(dp, f), os.path.join(ROOT, "assets", "images")))
    for f in sorted(os.listdir(os.path.join(ROOT, "assets", "graphics"))):
        if f.endswith(".png"):
            add(os.path.join(ROOT, "assets", "graphics", f), f"assets/graphics/{f}")
    add(os.path.join(ROOT, "assets", "images_register.json"), "assets/images_register.json")
    add(os.path.join(REPO, "docs/cs-vault/mystery-stories/nobody-answered-for-41-days/video/assets/branding/CS_Vault_logo_frame.png"),
        "assets/branding/CS_Vault_logo_frame.png")
    for v, tag in ((V, "narrator04_master"), (ALT, "narrator03_alternative")):
        d = os.path.join(ROOT, "narration", v)
        for f in sorted(os.listdir(d)):
            src = os.path.join(d, f)
            if f.endswith(".wav"):
                add(flac(src, os.path.join(TMP, "narration", v, f[:-4] + ".flac")), f"narration/{tag}/{f[:-4]}.flac")
            elif f.endswith(".json"):
                add(src, f"narration/{tag}/{f}")
    write_zip(os.path.join(OUT, f"{NAME}_part1_docs_project_images_narration.zip"), p1)

    A = os.path.join(ROOT, "render", "audio")
    p2 = [(flac(os.path.join(A, f"MIX_{V}.wav"), os.path.join(TMP, "MIX_04.flac")), "audio/MIX_narrator04_master_-14LUFS.flac"),
          (flac(os.path.join(A, f"MIX_{ALT}.wav"), os.path.join(TMP, "MIX_03.flac")), "audio/MIX_narrator03_alternative_-14LUFS.flac")]
    for stem in ("VOICE", "MUSIC", "SFX", "DESIGN"):
        p2.append((flac(os.path.join(A, f"{stem}_{V}.wav"), os.path.join(TMP, f"{stem}_04.flac")), f"audio/stems_narrator04/{stem}.flac"))
    for f in (f"mix_report_{V}.json", f"mix_report_{ALT}.json", f"music_cues_{V}.json", f"music_cues_{ALT}.json"):
        p2.append((os.path.join(A, f), f"audio/{f}"))
    write_zip(os.path.join(OUT, f"{NAME}_part2_mixes_and_stems_FLAC.zip"), p2)


if __name__ == "__main__":
    main()
