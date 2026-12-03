"""
Image QC for "India's Delimitation Bill Explained" (CS Vault).

Checks the generated scene images against the approved scene list and writes:
  * IMAGE_CHECK_REPORT.md  - the S001..S128 (image scenes only) checklist (automatic + manual columns)
  * review/<chapter>.jpg   - one contact sheet per chapter, each thumbnail labelled
                             with its scene ID and narration, for checking against
                             the storyboard (labels exist only on these review sheets)
Optionally (--export-1080) writes 1920x1080 copies, centre-cropped to 16:9,
to <image dir>/1080p/ for the edit.

Usage:
  python check_images.py [IMAGE_DIR] [--chapter C3] [--export-1080]
Default IMAGE_DIR: <repo>/generated/images/cs-vault-delimitation
"""
import argparse
import hashlib
import os
import re
import sys
import textwrap

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402  (assigns scene ids and timings)
from scenes import CHAPTERS, SCENES  # noqa: E402

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), *[".."] * 4))
DEFAULT_DIR = os.path.join(REPO, "generated", "images", "cs-vault-delimitation")
TARGET = 16 / 9
MIN_W = 1536


def ahash(img, n=16):
    g = img.convert("L").resize((n, n), Image.LANCZOS)
    px = list(g.tobytes())
    avg = sum(px) / len(px)
    return sum(1 << i for i, p in enumerate(px) if p > avg)


def hamming(a, b):
    return bin(a ^ b).count("1")


def font(size):
    for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"):
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def classify_aspect(w, h):
    r = w / h
    if abs(r - TARGET) / TARGET < 0.01:
        return "16:9", True
    if abs(r - 1.5) < 0.01:
        return "3:2 (crop to 16:9 in edit / --export-1080)", True
    return f"{r:.3f}:1 (WRONG - regenerate or recompose)", False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image_dir", nargs="?", default=DEFAULT_DIR)
    ap.add_argument("--chapter", help="only check one chapter, e.g. C0, C1 ... C10")
    ap.add_argument("--export-1080", action="store_true")
    a = ap.parse_args()
    d = os.path.abspath(a.image_dir)
    if not os.path.isdir(d):
        sys.exit(f"Image folder not found: {d}")

    IMGK = ("IMG", "IMG+VEC", "FOOT")
    for s in SCENES:
        s["file"] = os.path.basename(s["file"])
    scenes = [s for s in SCENES if s["kind"] in IMGK and (not a.chapter or s["ch"] == a.chapter)]
    expected = {s["file"]: s for s in scenes}
    on_disk = sorted(f for f in os.listdir(d) if os.path.isfile(os.path.join(d, f)))
    scene_like = [f for f in on_disk if re.match(r"(?i)^(ch\d|ref_|s\d)", f)]
    unexpected = [f for f in scene_like if f not in {s["file"] for s in SCENES if s["kind"] in IMGK}]

    rows, hashes, md5s, problems = [], {}, {}, []
    for s in scenes:
        path = os.path.join(d, s["file"])
        r = dict(id=s["id"], file=s["file"], present=os.path.exists(path), size="—",
                 aspect="—", ok_fmt=False, dup="", note="")
        if r["present"]:
            try:
                img = Image.open(path)
                img.load()
                w, h = img.size
                r["size"] = f"{w}×{h}"
                r["aspect"], ok_aspect = classify_aspect(w, h)
                fmt_ok = img.format == "PNG"
                notes = []
                if not fmt_ok:
                    notes.append(f"file is {img.format}, not PNG")
                if not ok_aspect:
                    notes.append("wrong aspect ratio")
                if w < MIN_W:
                    notes.append(f"low resolution (<{MIN_W}px wide)")
                if img.mode == "RGBA" and img.getextrema()[3][0] < 255:
                    notes.append("has transparent pixels")
                r["ok_fmt"] = fmt_ok and ok_aspect and w >= MIN_W and not any("transparent" in n for n in notes)
                r["note"] = "; ".join(notes)
                md5 = hashlib.md5(open(path, "rb").read()).hexdigest()
                if md5 in md5s:
                    r["dup"] = f"IDENTICAL to {md5s[md5]}"
                md5s.setdefault(md5, s["id"])
                hashes[s["id"]] = ahash(img)
                if a.export_1080:
                    out = os.path.join(d, "1080p")
                    os.makedirs(out, exist_ok=True)
                    im = img.convert("RGB")
                    if w / h > TARGET:
                        nw = round(h * TARGET); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
                    else:
                        nh = round(w / TARGET); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
                    im.resize((1920, 1080), Image.LANCZOS).save(os.path.join(out, s["file"]))
            except Exception as e:  # unreadable / corrupt
                r["note"] = f"cannot open: {e}"
        rows.append(r)

    # near-duplicates (visually almost the same image under two scene numbers)
    ids = list(hashes)
    for i, x in enumerate(ids):
        for y in ids[i + 1:]:
            if hamming(hashes[x], hashes[y]) <= 12:
                for r in rows:
                    if r["id"] == y and not r["dup"]:
                        r["dup"] = f"very similar to {x} - check it is not a reuse"

    # contact sheets per chapter
    rev = os.path.join(d, "review")
    os.makedirs(rev, exist_ok=True)
    TW, TH, CAP, PAD, COLS = 480, 270, 92, 16, 4
    f_id, f_txt = font(22), font(15)
    for code, title, num in CHAPTERS:
        chs = [s for s in scenes if s["ch"] == code]
        if not chs:
            continue
        rows_n = (len(chs) + COLS - 1) // COLS
        sheet = Image.new("RGB", (COLS * (TW + PAD) + PAD, 70 + rows_n * (TH + CAP + PAD) + PAD), (20, 24, 28))
        dr = ImageDraw.Draw(sheet)
        dr.text((PAD, 20), f"{(num + ' — ') if num else ''}{title}  ·  {chs[0]['id']}–{chs[-1]['id']}  (review sheet, not for the edit)",
                font=font(26), fill=(235, 225, 210))
        for k, s in enumerate(chs):
            x = PAD + (k % COLS) * (TW + PAD)
            y = 70 + (k // COLS) * (TH + CAP + PAD)
            p = os.path.join(d, s["file"])
            if os.path.exists(p):
                try:
                    im = Image.open(p).convert("RGB")
                    im.thumbnail((TW, TH))
                    sheet.paste(im, (x + (TW - im.width) // 2, y + (TH - im.height) // 2))
                except Exception:
                    dr.rectangle([x, y, x + TW, y + TH], outline=(200, 60, 60), width=3)
            else:
                dr.rectangle([x, y, x + TW, y + TH], outline=(200, 60, 60), width=3)
                dr.text((x + 20, y + TH // 2 - 12), "MISSING", font=f_id, fill=(220, 80, 80))
            dr.text((x, y + TH + 6), s["id"], font=f_id, fill=(232, 160, 100))
            for j, line in enumerate(textwrap.wrap(s["text"], 58)[:3]):
                dr.text((x, y + TH + 34 + j * 18), line, font=f_txt, fill=(200, 200, 200))
        sheet.save(os.path.join(rev, f"{code}_{(num or 'Cold Open').replace(' ', '_')}.jpg"), quality=88)

    # report
    present = sum(r["present"] for r in rows)
    good = sum(r["present"] and r["ok_fmt"] and not r["dup"].startswith("IDENTICAL") for r in rows)
    L = ["# Image Check Report — India's Delimitation Bill Explained\n",
         f"Folder: `{d}`  ",
         f"Scope: {'all chapters' if not a.chapter else a.chapter} · expected **{len(rows)}** · present **{present}** · "
         f"passing automatic checks **{good}**\n",
         "**Automatic checks:** file present with exact name, PNG, 16:9 (3:2 accepted for cropping), ≥1536 px wide, no transparency, "
         "no identical or near-identical image reused under another number.  ",
         "**Manual checks** (tick after viewing the chapter review sheet in `review/`): matches the storyboard scene, "
         "character consistency (Visual Bible), and no text/logos/watermarks.\n"]
    if unexpected:
        L.append("**Unexpected or misnamed scene files:** " + ", ".join(f"`{u}`" for u in unexpected) + "\n")
    missing = [r["file"] for r in rows if not r["present"]]
    if missing:
        L.append("**Missing:** " + ", ".join(f"`{m}`" for m in missing) + "\n")
    for code, title, num in CHAPTERS:
        chr_ = [r for r, s in zip(rows, scenes) if s["ch"] == code]
        if not chr_:
            continue
        L.append(f"\n## {(num + ' — ') if num else ''}{title}\n")
        L.append("| Scene | File | Present | Size | Aspect | Auto checks | Duplicate check | Matches storyboard | Characters consistent | No text/logo |")
        L.append("|---|---|---|---|---|---|---|---|---|---|")
        for r in chr_:
            L.append(f"| {r['id']} | `{r['file']}` | {'✅' if r['present'] else '❌'} | {r['size']} | {r['aspect']} | "
                     f"{'✅' if r['ok_fmt'] else ('❌ ' + r['note'] if r['present'] else '—')} | {r['dup'] or ('✅' if r['present'] else '—')} | ☐ | ☐ | ☐ |")
    rp = os.path.join(d, "IMAGE_CHECK_REPORT.md")
    open(rp, "w").write("\n".join(L) + "\n")
    print(f"expected={len(rows)} present={present} passing_auto={good} unexpected={len(unexpected)}")
    print(f"report: {rp}\nreview sheets: {rev}")


if __name__ == "__main__":
    main()
