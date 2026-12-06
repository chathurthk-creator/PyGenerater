#!/usr/bin/env python3
"""
Dark Files branding QC on the rendered film:  python3 qc_brand.py <film.mp4> <voice>  ->  render/qc_brand_<voice>.json
Measured on frames decoded from the delivered MP4 (not on the renderer's own images):
  1. the logo animation is really in the video (frame-to-frame change and a brightness build over 0-4.6 s),
  2. the logo is not stretched (best-fit x and y scale against the official logo frame, searched independently),
  3. the headphones card is readable (WCAG contrast of the text against its background),
  4. the hook starts right after the intro (timeline + narration stem),
  5. the "REVIEW CUT" mark and the chapter 4 review tag are present where they should be,
  6. segment loudness (logo, headphones, hook, series card, outro) against the narration,
and writes contact sheets to render/qc_frames/.
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "..", "..", ".."))
sys.path.insert(0, HERE)
import brand as BR                                   # noqa: E402
import render as R                                   # noqa: E402
W, H = 1920, 1080
LOGO = os.path.join(REPO, "docs/cs-vault/mystery-stories/nobody-answered-for-41-days/video/assets/branding/CS_Vault_logo_frame.png")
OUT = os.path.join(ROOT, "render", "qc_frames")


def grab(vid, t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", vid, "-frames:v", "1", "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W, 3)


def lum(a):
    return a.astype(np.float32) @ np.array([0.2126, 0.7152, 0.0722], np.float32)


def sheet(frames, labels, path, cols=4):
    th = [Image.fromarray(f).resize((480, 270)) for f in frames]
    rows = (len(th) + cols - 1) // cols
    S = Image.new("RGB", (cols * 480, rows * 300), (0, 0, 0)); d = ImageDraw.Draw(S)
    for i, (im, lb) in enumerate(zip(th, labels)):
        x, y = (i % cols) * 480, (i // cols) * 300
        S.paste(im, (x, y)); d.text((x + 6, y + 274), lb, fill=(220, 220, 220))
    S.save(path, quality=88)


def scale_fit(frame, ref, cy=0.49):
    """Search x-scale and y-scale independently; a stretched logo would fit best with sx != sy."""
    P = 80
    f = lum(frame)[::2, ::2]; r0 = np.pad(lum(ref), P, mode="edge")      # padded so a scale below 1 stays inside the image
    mask = np.ones_like(f, bool); mask[:45, :420] = False             # exclude the burned-in review mark
    best = (-2, 1, 1)
    for sx in np.arange(0.97, 1.0301, 0.005):
        for sy in np.arange(0.97, 1.0301, 0.005):
            bw, bh = W / sx, H / sy
            x0 = W / 2 - bw / 2; y0 = cy * H - bh / 2
            y0 = min(max(y0, 0), H - bh) if bh <= H else y0
            x0 = min(max(x0, 0), W - bw) if bw <= W else x0
            g = np.asarray(Image.fromarray(r0).resize((W // 2, H // 2), Image.BILINEAR, box=(x0 + P, y0 + P, x0 + P + bw, y0 + P + bh)))
            a, b = f[mask], g[mask].astype(np.float32)
            c = float(np.corrcoef(a, b)[0, 1])
            if c > best[0]: best = (c, round(float(sx), 3), round(float(sy), 3))
    return best


def contrast(text_l, bg_l):
    def rl(v):
        v = v / 255.0
        return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)
    a, b = rl(text_l), rl(bg_l)
    return float((max(a, b) + 0.05) / (min(a, b) + 0.05))


def mark_score(frame, kind):
    """Mean brightness of the mark's letter pixels minus its backing box: > 0 means the lettering is there."""
    m = Image.new("L", (W, H)); d = ImageDraw.Draw(m); b = Image.new("L", (W, H)); db = ImageDraw.Draw(b)
    if kind == "review":
        f = R.font("sans_m", 18); txt = "REVIEW CUT · not for publication"; tw = d.textlength(txt, font=f)
        db.rounded_rectangle((38, 36, 38 + tw + 20, 68), radius=5, fill=255)
        d.text((48, 52), txt, font=f, fill=255, anchor="lm")
    else:
        f = R.font("dejavu", 22); txt = "⚑ Passage pending community review"; tw = d.textlength(txt, font=f)
        db.rounded_rectangle((W - 60 - tw - 24, 40, W - 60, 80), radius=6, fill=255)
        d.text((W - 72, 60), txt, font=f, fill=255, anchor="rm")
    m = np.asarray(m) > 160
    from PIL import ImageFilter
    near = np.asarray(Image.fromarray(m.astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(5))) > 0
    box = (np.asarray(b) > 0) & ~near
    L = lum(frame)
    return float(L[m].mean() - L[box].mean())


def seg_lufs(vid, t0, t1):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-ss", f"{t0}", "-t", f"{t1 - t0}", "-i", vid, "-vn",
                        "-filter_complex", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.search(r"I:\s+(-?[\d.]+) LUFS", e[e.rindex("Summary:"):]).group(1))


def main():
    vid, voice = sys.argv[1], sys.argv[2]
    os.makedirs(OUT, exist_ok=True)
    tl = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    sh = tl["shots"]
    find = lambda a: next(s for s in sh if s["a"] == a)
    rep = {}

    # 1. logo animation present
    li = find("g:logo_intro")
    ts = np.arange(li["t0"], li["t1"] - 0.02, 0.1)
    fr = [grab(vid, t) for t in ts]
    L = [float(lum(f).mean()) for f in fr]
    dif = [float(np.abs(fr[i + 1].astype(np.int16) - fr[i]).mean()) for i in range(len(fr) - 1)]
    first = next(i for i, x in enumerate(L) if x > 0.5)                  # the intro starts from darkness on purpose
    live = dif[first:]
    rep["logo_intro"] = dict(t0=li["t0"], t1=li["t1"], frames_sampled=len(fr), dark_lead_in_s=round(float(ts[first] - li["t0"]), 1),
                             mean_luma_first=round(L[0], 1), mean_luma_peak=round(max(L), 1), t_of_peak=round(float(ts[int(np.argmax(L))]), 2),
                             mean_frame_change=round(float(np.mean(live)), 2), min_frame_change_after_lead_in=round(float(min(live)), 2),
                             static_pairs_after_lead_in=int(sum(d < 0.2 for d in live)),
                             animated=bool(max(L) - L[0] > 20 and np.mean(live) > 0.5 and sum(d < 0.2 for d in live) == 0))
    pick = [0.0, 0.4, 0.7, 1.0, 1.3, 2.0, 2.6, 3.2, 3.8, 4.1, 4.35, 4.55]
    sheet([grab(vid, li["t0"] + t) for t in pick], [f"{t:.2f} s" for t in pick], os.path.join(OUT, "logo_intro_sheet.jpg"))

    # 2. logo proportions (frame at 4.0 s: push-in finished to within 0.1 %, before the fade)
    ref = np.asarray(Image.open(LOGO).convert("RGB"))
    t_chk = li["t0"] + 4.0
    c, sx, sy = scale_fit(grab(vid, t_chk), ref)
    rep["logo_geometry"] = dict(t=t_chk, best_corr=round(c, 4), best_sx=sx, best_sy=sy,
                                anisotropy_pct=round(abs(sx - sy) / sx * 100, 2), not_stretched=bool(abs(sx - sy) <= 0.005 and c > 0.9))

    # 3. headphones card readable
    hp = find("g:headphones")
    f = grab(vid, hp["t0"] + 2.0)
    Image.fromarray(f).save(os.path.join(OUT, "headphones.jpg"), quality=90)
    band = lum(f)[int(H * 0.50):int(H * 0.72), int(W * 0.15):int(W * 0.85)]
    txt_l = float(np.percentile(band, 99.7)); bg_l = float(np.median(band))
    rep["headphones"] = dict(t0=hp["t0"], t1=hp["t1"], dur=round(hp["t1"] - hp["t0"], 2), text_luma=round(txt_l, 1), bg_luma=round(bg_l, 1),
                             contrast_ratio=round(contrast(txt_l, bg_l), 1), readable=bool(contrast(txt_l, bg_l) >= 7))

    # 4. hook placement
    v0 = min(v["t0"] for v in tl["vox"])
    gap = v0 - hp["t1"]
    import soundfile as sf
    vo, sr = sf.read(os.path.join(ROOT, "render", "audio", f"VOICE_{voice}.wav"), always_2d=True)
    vo = vo.mean(1)
    db = lambda a, b: float(20 * np.log10(np.sqrt(np.mean(vo[int(a * sr):int(b * sr)] ** 2)) + 1e-9))
    rep["hook"] = dict(first_narration_t=round(v0, 2), first_block=sorted(tl["vox"], key=lambda v: v["t0"])[0]["block"],
                       gap_after_headphones_s=round(gap, 2), first_shot_after_intro=sh[3]["a"],
                       voice_db_before=round(db(0, v0 - 0.05), 1), voice_db_first_2s=round(db(v0, v0 + 2), 1),
                       starts_immediately=bool(0 < gap <= 1.5 and db(0, v0 - 0.05) < -60))
    sheet([grab(vid, t) for t in (hp["t1"] - 0.3, hp["t1"] + 0.3, v0, v0 + 3)],
          ["end of headphones", "dip", "hook: first word", "hook +3 s"], os.path.join(OUT, "hook_transition.jpg"))

    # 5. review marks
    samp = list(np.arange(2.0, tl["total"] - 1, 45.0)) + [li["t0"] + 3.5, find("g:outro")["t0"] + 8]
    rv = [(round(float(t), 1), round(mark_score(grab(vid, t), "review"), 1)) for t in samp]
    ch4 = [s for s in sh if s.get("review")]
    tg = [(round((s["t0"] + s["t1"]) / 2, 1), round(mark_score(grab(vid, (s["t0"] + s["t1"]) / 2), "tag"), 1)) for s in ch4]
    rep["review_marks"] = dict(review_cut_samples=rv, review_cut_all_present=bool(min(x[1] for x in rv) > 20),
                               ch4_tag_shots=len(ch4), ch4_tag_span=[round(ch4[0]["t0"], 1), round(ch4[-1]["t1"], 1)] if ch4 else None,
                               ch4_tag_samples=tg, ch4_tag_all_present=bool(ch4 and min(x[1] for x in tg) > 20))
    Image.fromarray(grab(vid, tg[len(tg) // 2][0])).save(os.path.join(OUT, "ch4_review_tag.jpg"), quality=90)

    # series card and outro frames
    se = find("g:series"); ou = find("g:outro")
    sheet([grab(vid, se["t0"] + t) for t in (0.8, 2.0, 3.2, 5.0)], [f"series +{t}" for t in (0.8, 2.0, 3.2, 5.0)],
          os.path.join(OUT, "series_card.jpg"))
    sheet([grab(vid, ou["t0"] + t) for t in (0.5, 1.3, 2.6, 4.0, 5.5, 7.0, 9.0, 11.5)],
          [f"outro +{t}" for t in (0.5, 1.3, 2.6, 4.0, 5.5, 7.0, 9.0, 11.5)], os.path.join(OUT, "outro_sheet.jpg"))

    # 6. segment loudness
    c1 = next(c for c in tl["chapters"] if c["ch"] == 1)
    segs = dict(logo=(li["t0"], li["t1"]), headphones=(hp["t0"], hp["t1"]), hook=(v0, se["t0"]), series=(se["t0"], se["t1"]),
                chapter1=(c1["t0"], c1["t0"] + 60), outro=(ou["t0"], ou["t1"]))
    rep["segment_lufs"] = {k: round(seg_lufs(vid, a, b), 1) for k, (a, b) in segs.items()}
    rep["series_card"] = dict(t0=round(se["t0"], 2), t1=round(se["t1"], 2), occurrences=sum(1 for s in sh if s["a"] == "g:series"))
    rep["logo_occurrences"] = dict(intro=sum(1 for s in sh if s["a"] == "g:logo_intro"), outro=sum(1 for s in sh if s["a"] == "g:outro"),
                                   other=sum(1 for s in sh if s["a"] in ("g:sting", "g:logo")))
    json.dump(rep, open(os.path.join(ROOT, "render", f"qc_brand_{voice}.json"), "w"), indent=1)
    print(json.dumps(rep, indent=1))


if __name__ == "__main__":
    main()
