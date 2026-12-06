#!/usr/bin/env python3
"""
Picture renderer for "Before the Hill Stations" (1920x1080, 30 fps, H.264 + AAC).

  python3 render.py <voice> [--final] [--from S --to S] [--still T ...]
    --final   omit the burned-in "REVIEW CUT" mark (only once the script is locked and the review is done)
    --still   write single frames (PNG) at the given times for checking, instead of a video

Inputs: render/timeline_<voice>.json (timeline.py), assets/images_register.json (fetch_assets.py),
        assets/graphics/relief_*.png (dem.py), render/audio/MIX_<voice>.wav (mix.py), channel logo sting.
Everything on screen is either a real archival or present-day image (with its source line), or a
designed graphic labelled "Illustration" / "Schematic". Nothing is labelled "Recreation" because
no AI-generated scenes are used in this cut.
"""
import json, math, os, subprocess, sys
from functools import lru_cache
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "..", "..", ".."))
sys.path.insert(0, HERE)
import edit_spec as E
import brand as BR
from dem import to_px

W, H, FPS = 1920, 1080, 30
STING = os.path.join(REPO, "docs/cs-vault/channel/branding/CS_Vault_logo_sting_4s.mp4")
LOGO = os.path.join(REPO, "docs/cs-vault/mystery-stories/nobody-answered-for-41-days/video/assets/branding/CS_Vault_logo_frame.png")

F = {
    "serif_b": "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf",
    "serif": "/usr/share/fonts/truetype/crosextra/Caladea-Regular.ttf",
    "serif_i": "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf",
    "type": "/usr/share/fonts/truetype/freefont/FreeMonoBold.ttf",
    "type_r": "/usr/share/fonts/truetype/freefont/FreeMono.ttf",
    "sans": "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
    "sans_m": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
    "sans_sb": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
    "sans_i": "/usr/share/fonts/opentype/inter/Inter-Italic.otf",
    "dejavu": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
}
PAPER = (233, 225, 207)
DIM = (176, 166, 140)
AMBER = (201, 162, 74)
INK = (11, 13, 12)
GREEN = (120, 150, 104)
RUST = (170, 92, 62)


@lru_cache(maxsize=64)
def font(name, size):
    return ImageFont.truetype(F[name], size)


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


# ----------------------------------------------------------------------------- data
TL = None
REG = None
META = {}


def load_globals(voice):
    global TL, REG
    TL = json.load(open(os.path.join(ROOT, "render", f"timeline_{voice}.json")))
    REG = {r["asset_id"]: r for r in json.load(open(os.path.join(ROOT, "assets", "images_register.json")))}
    for n in ("south_india", "nilgiri_plateau"):
        META[n] = json.load(open(os.path.join(ROOT, "assets", "graphics", f"relief_{n}.json")))


# ----------------------------------------------------------------------------- grading
def grade_array(a, kind, cat):
    a = a.astype(np.float32) / 255.0
    gray = a.mean(axis=2, keepdims=True)
    mono = float(np.abs(a - gray).mean()) < 0.025
    if cat == "page":
        g = gray[..., 0]
        lo, hi = np.percentile(g, 3), np.percentile(g, 97)
        g = np.clip((g - lo) / max(1e-3, hi - lo), 0, 1) ** 1.15
        ink, paper = np.array([40, 32, 24]) / 255.0, np.array([214, 200, 170]) / 255.0
        a = ink + (paper - ink) * g[..., None]
    elif mono or cat == "archive":
        if mono:  # warm, gentle sepia toning for monochrome photographs
            g = gray[..., 0]
            lo, hi = np.percentile(g, 1), np.percentile(g, 99.5)
            g = np.clip((g - lo) / max(1e-3, hi - lo), 0, 1)
            a = np.stack([g * 0.96 + 0.035, g * 0.90 + 0.03, g * 0.80 + 0.025], -1)
        else:
            a = gray + (a - gray) * 0.9
            a = a * np.array([1.02, 1.0, 0.95])
    else:  # present day: slightly desaturated, soft contrast, warm highlights / cool shadows
        a = gray + (a - gray) * 0.82
        lum = a.mean(axis=2, keepdims=True)
        a = a + (lum - 0.5) * np.array([0.04, 0.0, -0.05])
        a = a + np.clip(0.45 - lum, 0, 1) * np.array([-0.025, 0.0, 0.035])   # cooler shadows
        a = 0.025 + a * 0.90
    if kind == "night":
        lum = a.mean(axis=2, keepdims=True)
        a = (lum * 0.55) * np.array([0.62, 0.78, 1.05]) + 0.01
    elif kind == "dusk":
        a = a * np.array([1.0, 0.86, 0.72]) * 0.72
    return np.clip(a * 255, 0, 255).astype(np.uint8)


# album pages where only the mounted print is shown (fractions of the scan: x0, y0, x1, y1)
CROP = {"rijks_toda_men": (0.245, 0.215, 0.735, 0.715), "rijks_toda_women": (0.205, 0.200, 0.740, 0.715)}


@lru_cache(maxsize=10)
def load_asset(key, mode, grade, fy=0.5):
    r = REG[key]
    path = os.path.join(ROOT, r["file"])
    im = Image.open(path)
    im.load()
    im = im.convert("RGB")
    if key in CROP:
        w, h = im.size; c = CROP[key]
        im = im.crop((int(c[0] * w), int(c[1] * h), int(c[2] * w), int(c[3] * h)))
    cat = "page" if mode == "page" else r["category"]
    if mode == "page":
        w, h = im.size
        mx = int(w * 0.07)
        bw = w - 2 * mx
        bh = int(bw * 9 / 16)
        cy = int(fy * h)
        y0 = max(0, min(h - bh, cy - bh // 2))
        pad = int(bh * 0.18)                      # extra room for the move
        y0p, y1p = max(0, y0 - pad), min(h, y0 + bh + pad)
        im = im.crop((mx, y0p, w - mx, y1p))
    # working resolution: cover 1920x1080 at up to 1.6x zoom, but never upscale beyond 1.0
    w, h = im.size
    s = max(W * 1.6 / w, H * 1.6 / h)
    if s < 1:
        im = im.resize((int(w * s), int(h * s)), Image.LANCZOS)
    arr = grade_array(np.asarray(im), grade, cat)
    return Image.fromarray(arr)


@lru_cache(maxsize=12)
def fit_background(key, grade):
    im = load_asset(key, "fill", grade)
    w, h = im.size
    s = max(W / w, H / h) * 1.15
    bg = im.resize((int(w * s), int(h * s)), Image.BILINEAR)
    x0, y0 = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(38))
    return Image.fromarray((np.asarray(bg).astype(np.float32) * 0.32).astype(np.uint8))


def motion(m, u, z=None, fx=0.5, fy=0.5):
    """Return zoom and centre (as fractions) for move m at progress u (0..1)."""
    e = ease(u) * 0.75 + u * 0.25
    if m == "in":
        z0, z1 = z or (1.06, 1.20); return z0 + (z1 - z0) * e, fx, fy
    if m == "out":
        z0, z1 = z or (1.22, 1.06); return z0 + (z1 - z0) * e, fx, fy
    if m in ("l", "r"):
        zz = (z or (1.18, 1.18))[0]; span = (1 - 1 / zz) / 2 * 0.9
        d = (-1 if m == "l" else 1) * (e - 0.5) * 2 * span
        return zz, 0.5 + d, fy
    if m in ("u", "d"):
        zz = (z or (1.18, 1.18))[0]; span = (1 - 1 / zz) / 2 * 0.9
        d = (-1 if m == "u" else 1) * (e - 0.5) * 2 * span
        return zz, fx, 0.5 + d
    if m == "drift":
        return 1.02 + 0.03 * e, 0.5 + 0.004 * math.sin(u * 3), 0.5
    return 1.0, 0.5, 0.5


def kb(im, z, cx, cy, out=(W, H)):
    """Subpixel Ken Burns crop with aspect = out."""
    w, h = im.size
    ow, oh = out
    base = min(w / ow, h / oh)
    bw, bh = ow * base / z, oh * base / z
    x0 = min(max(cx * w - bw / 2, 0), w - bw)
    y0 = min(max(cy * h - bh / 2, 0), h - bh)
    return im.resize(out, Image.LANCZOS, box=(x0, y0, x0 + bw, y0 + bh))


@lru_cache(maxsize=None)
def native_size(key):
    w, h = Image.open(os.path.join(ROOT, REG[key]["file"])).size
    if key in CROP:
        c = CROP[key]; w, h = int((c[2] - c[0]) * w), int((c[3] - c[1]) * h)
    return w, h


def native_cover(key):
    """Upscale needed for the original to fill 1920x1080."""
    w, h = native_size(key)
    return max(W / w, H / h)


def image_shot(s, u):
    key = s["a"]
    grade = s.get("grade", "")
    if s.get("page"):
        im = load_asset(key, "page", grade, round(s.get("fy", 0.5), 3))
        m = s["m"]; zz = 1.08
        if m in ("u", "d"):
            z, cx, cy = motion(m, u, (1.12, 1.12), 0.5, 0.5)
        else:
            z, cx, cy = motion(m, u, (1.05, 1.16), 0.5, 0.5)
        return kb(im, z, cx, cy)
    if s.get("fit") or (native_cover(key) > 1.6 and s.get("tint") != "ceded"):
        # small originals are framed over a blurred copy rather than blown up to fill the frame
        im = load_asset(key, "fill", grade)
        bg = fit_background(key, grade).copy()
        z, cx, cy = motion(s["m"], u, (1.0, 1.06), 0.5, 0.5)
        w, h = im.size
        nw, nh = native_size(key)
        sc = min((W * 0.86) / w, (H * 0.88) / h, 2.2 * nw / w) * z   # at most 2.2x the original
        fw, fh = int(w * sc), int(h * sc)
        fg = im.resize((fw, fh), Image.LANCZOS)
        ox = int((W - fw) / 2 + (cx - 0.5) * 40)
        oy = int((H - fh) / 2 - 10)
        sh = Image.new("L", (fw + 60, fh + 60), 0)
        ImageDraw.Draw(sh).rectangle((30, 30, fw + 30, fh + 30), fill=150)
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        bg.paste((0, 0, 0), (ox - 30 + 8, oy - 30 + 12), sh)
        bg.paste(fg, (ox, oy))
        return bg
    im = load_asset(key, "fill", grade)
    z, cx, cy = motion(s["m"], u, tuple(s["z"]) if s.get("z") else None, s.get("fx", 0.5), s.get("fy", 0.5))
    fr = kb(im, z, cx, cy)
    if s.get("tint") == "ceded":
        a = np.asarray(fr).astype(np.float32)
        k = ease((u - 0.15) / 0.5)
        a = a * (1 - 0.35 * k) + np.array(RUST) * 0.35 * k
        fr = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        d = ImageDraw.Draw(fr)
        if k > 0.05:
            txt = "CEDED, 1840"
            d.text((W // 2, H // 2), txt, font=font("sans_sb", 64), fill=PAPER + (int(255 * k),), anchor="mm")
    return fr


# ----------------------------------------------------------------------------- graphics
def bg_dark(seed=0):
    return _bg_dark()


@lru_cache(maxsize=1)
def _bg_dark():
    rng = np.random.default_rng(7)
    y, x = np.mgrid[0:H, 0:W]
    r = np.hypot((x - W / 2) / W, (y - H / 2) / H)
    base = 17 - 10 * r
    tex = rng.normal(0, 1.2, (H // 4, W // 4))
    tex = np.asarray(Image.fromarray(((tex + 4) * 30).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 30 - 4
    a = np.stack([base + 1 + tex, base + 2 + tex, base + 1.5 + tex], -1).clip(0, 255).astype(np.uint8)
    return Image.fromarray(a)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        if not para.strip():
            lines.append(""); continue
        cur = ""
        for w_ in para.split(" "):
            t = (cur + " " + w_).strip()
            if draw.textlength(t, font=fnt) <= width:
                cur = t
            else:
                lines.append(cur); cur = w_
        lines.append(cur)
    return lines


def quote_card(key, u, dur):
    text, src = E.Q[key]
    im = bg_dark().copy()
    d = ImageDraw.Draw(im)
    n = len(text)
    size = 54 if n < 90 else 46 if n < 170 else 40
    fnt = font("type", size)
    lines = wrap(d, text, fnt, 1380)
    lh = int(size * 1.38)
    total_h = lh * len(lines)
    y = (H - total_h) // 2 - 40
    reveal_t = min(dur * 0.45, 0.9 + n * 0.028)
    shown = int(n * ease((u * dur - 0.35) / reveal_t)) if u * dur > 0.35 else 0
    count = 0
    for ln in lines:
        vis = ln[: max(0, shown - count)]
        count += len(ln) + 1
        d.text((270, y), vis, font=fnt, fill=PAPER)
        y += lh
    a = ease((u * dur - reveal_t * 0.6) / 0.8)
    if a > 0:
        d.line((270, y + 30, 330, y + 30), fill=AMBER + (0,), width=2)
        im2 = im.copy(); d2 = ImageDraw.Draw(im2)
        d2.line((270, y + 30, 330, y + 30), fill=AMBER, width=2)
        for i, sl in enumerate(wrap(d2, src, font("sans", 25), 1380)):
            d2.text((270, y + 50 + i * 34), sl, font=font("sans", 25), fill=DIM)
        im = Image.blend(im, im2, a)
    return im


@lru_cache(maxsize=8)
def chapter_static(c):
    """Background, CHAPTER label and case-file corner marks (the title is typed in per frame)."""
    im = bg_dark().copy()
    d = ImageDraw.Draw(im)
    d.text((W / 2, H / 2 - 150), f"CHAPTER {c}", font=font("sans_sb", 22), fill=AMBER, anchor="mm")
    return im


def chapter_layout(c):
    title, sub = E.CHAPTER_CARDS[c]
    f1 = font("serif_b", 104); sp = 10
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    xs, x = [], 0.0
    for ch in title:
        xs.append(x); x += d.textlength(ch, font=f1) + sp
    tw = x - sp
    return title, sub, f1, [(W - tw) / 2 + v for v in xs], (W - tw) / 2 + tw


def chapter_card(c, u, dur):
    t = u * dur
    im = chapter_static(c).copy()
    d = ImageDraw.Draw(im)
    title, sub, f1, xs, x_end = chapter_layout(c)
    # case-file corner marks draw in
    kb_ = ease((t - 0.05) / 0.6)
    bx0, by0, bx1, by1 = W / 2 - 560, H / 2 - 215, W / 2 + 560, H / 2 + 120
    L = 46 * kb_
    col = tuple(int(v * 0.55) for v in AMBER)
    for (x, y, sx, sy) in ((bx0, by0, 1, 1), (bx1, by0, -1, 1), (bx0, by1, 1, -1), (bx1, by1, -1, -1)):
        if L > 1:
            d.line((x, y, x + sx * L, y), fill=col, width=2); d.line((x, y, x, y + sy * L), fill=col, width=2)
    # typed title (letter times shared with the sound design: brand.chapter_type)
    n = sum(1 for k in range(len(title)) if BR.chapter_type(k) <= t)
    for k in range(n):
        d.text((xs[k], H / 2 - 40), title[k], font=f1, fill=PAPER, anchor="ls")
    typing_done = BR.chapter_type(len(title) - 1)
    if t < typing_done + 0.7 and int(t * 3.2) % 2 == 0:
        cx = xs[n] if n < len(title) else x_end + 10
        d.rectangle((cx + 2, H / 2 - 112, cx + 8, H / 2 - 32), fill=AMBER)
    ks = ease((t - typing_done - 0.15) / 0.6)
    if ks > 0.01:
        d.text((W / 2, H / 2 + 52), sub, font=font("sans_m", 32), fill=tuple(int(v * ks) for v in DIM), anchor="mm")
        d.line((W / 2 - 160 * ks, H / 2 + 6, W / 2 + 160 * ks, H / 2 + 6), fill=AMBER, width=2)
    return kb(im, 1.0 + 0.02 * u, 0.5, 0.5)


@lru_cache(maxsize=4)
def relief(name, bright=1.0):
    im = Image.open(os.path.join(ROOT, "assets", "graphics", f"relief_{name}.png")).convert("RGB")
    a = np.asarray(im).astype(np.float32) / 255
    a = np.clip(a * bright, 0, 1) ** 0.85
    return Image.fromarray((a * 255).astype(np.uint8))


@lru_cache(maxsize=4)
def highland_mask(name, thr, box):
    E_ = np.load(os.path.join(ROOT, "assets", "graphics", f"elev_{name}.npy"))
    m = (E_ > thr).astype(np.float32)
    if box:
        meta = META[name]
        x0, y0 = to_px(meta, box[0], box[3]); x1, y1 = to_px(meta, box[2], box[1])
        mm = np.zeros_like(m); mm[int(y0):int(y1), int(x0):int(x1)] = 1; m *= mm
    return Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))


def map_view(name, cx, cy, z, bright=1.6):
    """Crop the relief around lon/lat-derived pixel centre (cx, cy) at zoom z, output 1920x1080."""
    im = relief(name, bright)
    w, h = im.size
    bw = w / z
    bh = bw * 9 / 16
    if bh > h:
        bh = h / 1.0; bw = bh * 16 / 9
    x0 = min(max(cx - bw / 2, 0), max(0, w - bw)); y0 = min(max(cy - bh / 2, 0), max(0, h - bh))
    fr = im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw, y0 + bh))
    tf = lambda px, py: ((px - x0) / bw * W, (py - y0) / bh * H)
    return fr, tf, (x0, y0, bw, bh)


def overlay_mask(fr, mask_full, view, color, alpha):
    x0, y0, bw, bh = view
    m = mask_full.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + bw, y0 + bh))
    col = Image.new("RGB", (W, H), color)
    return Image.composite(col, fr, m.point(lambda v: int(v * alpha)))


def pin(d, x, y, label, k=1.0, side="r", col=PAPER, size=28):
    if k <= 0: return
    r = 7
    d.ellipse((x - r, y - r, x + r, y + r), outline=col, width=3)
    d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=col)
    f = font("sans_sb", size)
    kw = dict(font=f, fill=col, stroke_width=3, stroke_fill=(10, 12, 10))
    if side == "r":
        d.text((x + 16, y), label, anchor="lm", **kw)
    else:
        d.text((x - 16, y), label, anchor="rm", **kw)


TOWNS = {"Calicut": (75.78, 11.25), "Coimbatore": (76.96, 11.02), "Mysore": (76.64, 12.30), "Madras": (80.27, 13.08)}


def map_india(stage, u, dur):
    meta = META["south_india"]
    nil = to_px(meta, 76.70, 11.40)
    full = (meta["w"] / 2, meta["h"] / 2)
    if stage == "lift":
        k = ease(u / 0.8)
        cx = full[0] + (nil[0] - full[0]) * k * 0.85; cy = full[1] + (nil[1] - full[1]) * k * 0.85
        z = 1.0 + 1.6 * k
    elif stage == "calicut":
        mid = to_px(meta, 76.25, 11.35)
        cx, cy, z = mid[0], mid[1], 3.2 + 0.3 * u
    else:  # 1799
        cx, cy, z = full[0], full[1] + 40, 1.0 + 0.08 * u
    fr, tf, view = map_view("south_india", cx, cy, z)
    hk = ease((u * dur - 0.6) / 1.6) if stage == "lift" else 1.0
    fr = overlay_mask(fr, highland_mask("south_india", 1500.0, (76.2, 11.0, 77.2, 11.75)), view, AMBER, 0.55 * hk)
    d = ImageDraw.Draw(fr)
    nx, ny = tf(*nil)
    if stage == "lift":
        pin(d, nx, ny, "NILGIRI PLATEAU", ease((u * dur - 1.5) / 0.8), col=PAPER, size=34)
        for t_, (lo, la) in TOWNS.items():
            px, py = tf(*to_px(meta, lo, la))
            if 0 < px < W and 0 < py < H and z < 2.0:
                pin(d, px, py, t_, 1 - k * 1.5, col=DIM, size=24)
        if z < 1.6:
            d.text(tf(*to_px(meta, 73.6, 12.6)), "Arabian Sea", font=font("serif_i", 30), fill=(90, 110, 130))
            d.text(tf(*to_px(meta, 80.6, 11.0)), "Bay of\nBengal", font=font("serif_i", 30), fill=(90, 110, 130))
    elif stage == "calicut":
        cxp, cyp = tf(*to_px(meta, *TOWNS["Calicut"]))
        pin(d, cxp, cyp, "Calicut", 1.0, side="l", col=PAPER, size=30)
        pin(d, nx, ny, "Nilgiri plateau", 1.0, col=PAPER, size=30)
        k = ease((u * dur - 0.5) / (dur * 0.6))
        x1 = cxp + (nx - cxp) * k; y1 = cyp + (ny - cyp) * k
        steps = 40
        for i in range(int(steps * k)):
            a0 = i / steps; a1 = (i + 0.5) / steps
            d.line((cxp + (nx - cxp) * a0, cyp + (ny - cyp) * a0, cxp + (nx - cxp) * a1, cyp + (ny - cyp) * a1), fill=AMBER, width=4)
        d.text((W - 60, 70), "1602", font=font("serif_b", 64), fill=PAPER, anchor="ra")
        d.text((W - 60, 145), "direction of travel only, not the route", font=font("sans", 22), fill=DIM, anchor="ra")
    else:
        mx, my = tf(*to_px(meta, *TOWNS["Mysore"]))
        pin(d, mx, my, "Mysore", 1.0, col=DIM, size=26)
        pin(d, nx, ny, "Nilgiris", 1.0, side="l", col=PAPER, size=30)
        k = ease((u * dur - 0.4) / 1.0)
        if k > 0:
            ov = fr.copy(); d2 = ImageDraw.Draw(ov)
            d2.text((120, 120), "1799", font=font("serif_b", 120), fill=PAPER)
            d2.text((124, 270), "After the defeat of Tipu Sultan,", font=font("sans_m", 34), fill=PAPER)
            d2.text((124, 318), "the Nilgiris pass to the East India Company.", font=font("sans_m", 34), fill=PAPER)
            fr = Image.blend(fr, ov, k)
    return fr


PLATEAU_PLACES = {"Ootacamund (Ooty)": (76.695, 11.410), "Coonoor": (76.795, 11.353), "Kotagiri": (76.862, 11.421),
                  "Doddabetta": (76.737, 11.402)}


def map_plateau(stage, u, dur):
    meta = META["nilgiri_plateau"]
    ooty = to_px(meta, 76.695, 11.41)
    mid = (meta["w"] / 2, meta["h"] / 2)
    if stage == "ooty":
        k = ease(u)
        cx = mid[0] + (ooty[0] - mid[0]) * k; cy = mid[1] + (ooty[1] - mid[1]) * k
        z = 1.0 + 1.3 * k
    elif stage == "survey":
        cx, cy, z = mid[0] + (u - 0.5) * 300, mid[1], 1.15 + 0.12 * u
    elif stage == "trace":
        cx, cy, z = mid[0], mid[1], 1.05 + 0.05 * u
    else:
        cx, cy, z = mid[0] - (u - 0.5) * 200, mid[1], 1.1 + 0.06 * u
    fr, tf, view = map_view("nilgiri_plateau", cx, cy, z, bright=1.25)
    d = ImageDraw.Draw(fr)
    if stage == "survey":
        k = ease(u / 0.7)
        step = 120
        for i in range(0, W + step, step):
            yk = int(H * k)
            d.line((i, 0, i, yk), fill=(201, 162, 74, 60), width=1)
        for j in range(0, int(H * k), step):
            d.line((0, j, W, j), fill=(201, 162, 74), width=1)
        fr = Image.blend(map_view("nilgiri_plateau", cx, cy, z, 1.25)[0], fr, 0.35)
        d = ImageDraw.Draw(fr)
        d.text((W - 60, 70), "1847–48", font=font("serif_b", 64), fill=PAPER, anchor="ra")
        d.text((W - 60, 145), "the plateau surveyed “hill by hill”", font=font("sans", 24), fill=DIM, anchor="ra")
    if stage == "trace":
        mask = highland_mask("nilgiri_plateau", 1800.0, None)
        edge = mask.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 40 else 0)
        k = ease(u / 0.8)
        x0, y0, bw, bh = view
        e_ = edge.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + bw, y0 + bh))
        reveal = Image.new("L", (W, H), 0); ImageDraw.Draw(reveal).rectangle((0, 0, int(W * k), H), fill=255)
        e_ = Image.composite(e_, Image.new("L", (W, H), 0), reveal)
        fr = Image.composite(Image.new("RGB", (W, H), AMBER), fr, e_)
        d = ImageDraw.Draw(fr)
        d.text((W - 60, 70), "2025", font=font("serif_b", 64), fill=PAPER, anchor="ra")
        d.text((W - 60, 145), "the old map traced by hand", font=font("sans", 24), fill=DIM, anchor="ra")
    for name, (lo, la) in PLATEAU_PLACES.items():
        px, py = tf(*to_px(meta, lo, la))
        main_ = name.startswith("Ootacamund")
        if stage == "ooty" and not main_:
            continue
        if 0 < px < W and 0 < py < H:
            pin(d, px, py, name, 1.0, col=PAPER if main_ else (205, 196, 172), size=32 if main_ else 26)
    return fr


def counter(u, dur, end=False):
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    k = 1.0 if end else ease((u * dur - 0.3) / max(1.0, dur * 0.7))
    yr = int(1602 + 210 * k)
    d.text((W / 2, H / 2 - 60), str(yr), font=font("serif_b", 200), fill=PAPER, anchor="mm")
    x0, x1, y = 460, 1460, H / 2 + 110
    d.line((x0, y, x1, y), fill=(70, 70, 64), width=3)
    d.line((x0, y, x0 + (x1 - x0) * k, y), fill=AMBER, width=3)
    d.text((x0, y + 30), "1602", font=font("sans_m", 26), fill=DIM, anchor="lm")
    d.text((x1, y + 30), "1812", font=font("sans_m", 26), fill=DIM, anchor="rm")
    if end or k > 0.98:
        d.text((W / 2, y + 110), "210 years", font=font("sans_sb", 40), fill=AMBER, anchor="mm")
    d.text((W / 2, y + 190), "“From 1602 to 1812 we have… no record of the Todas.”  W. H. R. Rivers, The Todas (1906)",
           font=font("sans_i", 24), fill=DIM, anchor="mm")
    return im


def owners_users(u, dur):
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    f = font("serif_b", 150)
    t = u * dur
    k1 = ease((t - 0.3) / 0.8)
    k2 = ease((t - dur * 0.35) / 0.9)
    k3 = ease((t - dur * 0.42) / 1.0)
    c1 = tuple(int(PAPER[i] * (1 - 0.6 * k2) * k1 + INK[i] * (1 - k1)) for i in range(3))
    d.text((W / 2, H / 2 - 90), "OWNERS", font=f, fill=c1, anchor="mm")
    if k2 > 0:
        tw = d.textlength("OWNERS", font=f)
        d.line((W / 2 - tw / 2 - 20, H / 2 - 90, W / 2 - tw / 2 - 20 + (tw + 40) * k2, H / 2 - 90), fill=RUST, width=8)
    if k3 > 0:
        c3 = tuple(int(AMBER[i] * k3 + INK[i] * (1 - k3)) for i in range(3))
        d.text((W / 2, H / 2 + 110), "USERS", font=f, fill=c3, anchor="mm")
    d.text((W / 2, H - 150), "Madras resolution, 1828 (Cederlöf 2002)", font=font("sans", 25), fill=DIM, anchor="mm")
    return im


def stat_card(spec, u, dur):
    big, line, src = spec.split("|")
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    k = ease((u * dur - 0.2) / 0.8)
    d.text((W / 2, H / 2 - 70), big, font=font("serif_b", 170), fill=tuple(int(c * k) for c in PAPER), anchor="mm")
    for i, ln in enumerate(wrap(d, line, font("sans_m", 34), 1200)):
        d.text((W / 2, H / 2 + 70 + i * 46), ln, font=font("sans_m", 34), fill=PAPER, anchor="mm")
    d.text((W / 2, H - 150), src, font=font("sans", 25), fill=DIM, anchor="mm")
    return im


def text_card(spec, u, dur):
    parts = spec.split("|")
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    d.text((270, 330), parts[0], font=font("serif_b", 96), fill=PAPER)
    d.line((272, 460, 380, 460), fill=AMBER, width=3)
    y = 500
    for i, p in enumerate(parts[1:-1]):
        k = ease((u * dur - 0.6 - i * 1.2) / 0.8)
        d.text((272, y), p, font=font("sans_m", 38), fill=tuple(int(c * k) for c in PAPER)); y += 62
    d.text((272, y + 40), parts[-1], font=font("sans", 25), fill=DIM)
    return im


def marks(u, dur):
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    k = ease((u * dur - 0.3) / max(1.0, dur * 0.65))
    n = int(26 * k + 1e-6)
    rng = np.random.default_rng(26)
    cols, x0, y0, dx, dy = 13, 330, 360, 100, 150
    for i in range(n):
        cx = x0 + (i % cols) * dx + rng.uniform(-8, 8)
        cy = y0 + (i // cols) * dy + rng.uniform(-8, 8)
        a = rng.uniform(-0.5, 0.5)
        L = 32
        d.line((cx - L * math.cos(a + 0.8), cy - L * math.sin(a + 0.8), cx + L * math.cos(a + 0.8), cy + L * math.sin(a + 0.8)), fill=PAPER, width=5)
        d.line((cx - L * math.cos(a - 0.8), cy - L * math.sin(a - 0.8), cx + L * math.cos(a - 0.8), cy + L * math.sin(a - 0.8)), fill=PAPER, width=5)
    d.text((W / 2, 200), str(n), font=font("serif_b", 120), fill=AMBER, anchor="mm")
    d.text((W / 2, 720), "26 Todas signed, 1836", font=font("sans_m", 36), fill=PAPER, anchor="mm")
    d.text((W / 2, 770), "Cederlöf (2002), from the India Office Records", font=font("sans", 25), fill=DIM, anchor="mm")
    return im


def privilege(u, dur):
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    t = u * dur
    f_r = font("serif_i", 90); f_p = font("serif_b", 150)
    k_r = ease((t - 0.2) / 0.6) * (1 - ease((t - 1.6) / 0.6))
    if k_r > 0:
        d.text((W / 2, H / 2 - 120), "right", font=f_r, fill=tuple(int(c * k_r) for c in DIM), anchor="mm")
    typed = "privilege"
    n = int(len(typed) * ease((t - 1.3) / 0.9))
    d.text((W / 2 - d.textlength(typed, font=f_p) / 2, H / 2 - 30), typed[:n], font=f_p, fill=PAPER, anchor="lm")
    k_u = ease((t - 2.6) / 0.7)
    if k_u > 0:
        tw = d.textlength(typed, font=f_p)
        d.line((W / 2 - tw / 2, H / 2 + 60, W / 2 - tw / 2 + tw * k_u, H / 2 + 60), fill=AMBER, width=7)
    note = "“and without paying anything for that privilege.”"
    nn = int(len(note) * ease((t - 4.2) / 2.2))
    d.text((W / 2, H / 2 + 170), note[:nn], font=font("serif_i", 50), fill=AMBER, anchor="mm")
    k_s = ease((t - 6.2) / 0.8)
    if k_s > 0:
        d.text((W / 2, H - 140), "Madras copy of the 1843 despatch, quoted in Cederlöf (2002)", font=font("sans", 25),
               fill=tuple(int(c * k_s) for c in DIM), anchor="mm")
    return im


def sheets(u, dur):
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    cols, rows = 4, 3
    sw, sh, gx, gy = 300, 200, 40, 40
    x0 = (W - (cols * sw + (cols - 1) * gx)) / 2; y0 = 250
    kinds = ["L"] * 7 + ["C"] * 4 + ["M"]
    for i, kd in enumerate(kinds):
        k = ease((u * dur - 0.3 - i * 0.25) / 0.6)
        if k <= 0: continue
        x = x0 + (i % cols) * (sw + gx); y = y0 + (i // cols) * (sh + gy)
        col = {"L": AMBER, "C": GREEN, "M": (110, 110, 100)}[kd]
        col = tuple(int(c * k) for c in col)
        if kd == "M":
            for j in range(0, sw, 24):
                d.line((x + j, y, x + min(sw, j + 12), y), fill=col, width=3); d.line((x + j, y + sh, x + min(sw, j + 12), y + sh), fill=col, width=3)
            for j in range(0, sh, 24):
                d.line((x, y + j, x, y + min(sh, j + 12)), fill=col, width=3); d.line((x + sw, y + j, x + sw, y + min(sh, j + 12)), fill=col, width=3)
            d.text((x + sw / 2, y + sh / 2), "missing", font=font("sans_i", 28), fill=col, anchor="mm")
        else:
            d.rectangle((x, y, x + sw, y + sh), outline=col, width=3)
    d.text((W / 2, 140), "Ouchterlony’s map: 12 sheets", font=font("serif_b", 56), fill=PAPER, anchor="mm")
    ly = y0 + rows * (sh + gy) + 30
    d.rectangle((560, ly, 590, ly + 22), outline=AMBER, width=3); d.text((604, ly + 11), "7 · London", font=font("sans_m", 28), fill=PAPER, anchor="lm")
    d.rectangle((860, ly, 890, ly + 22), outline=GREEN, width=3); d.text((904, ly + 11), "4 · Chennai", font=font("sans_m", 28), fill=PAPER, anchor="lm")
    d.text((1180, ly + 11), "1 · missing", font=font("sans_m", 28), fill=DIM, anchor="lm")
    return im


def area(u, dur, end=False):
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    t = u * dur
    side1 = 560.0
    k = 1.0 if end else ease((t - 3.0) / max(1.0, dur - 6.0))
    a_now = 1000 - 800 * k
    yr = int(1848 + (2018 - 1848) * k)
    s_now = side1 * math.sqrt(a_now / 1000)
    cx, cy = 700, H / 2 + 30
    d.rectangle((cx - side1 / 2, cy - side1 / 2, cx + side1 / 2, cy + side1 / 2), outline=(80, 96, 70), width=2)
    g = (int(GREEN[0] * 0.75), int(GREEN[1] * 0.75), int(GREEN[2] * 0.75))
    d.rectangle((cx - s_now / 2, cy + side1 / 2 - s_now, cx + s_now / 2, cy + side1 / 2), fill=g)
    d.text((1180, cy - 150), str(yr), font=font("serif_b", 120), fill=PAPER, anchor="lm")
    d.text((1180, cy - 10), f"≈ {int(round(a_now, -1)):,} km²", font=font("sans_sb", 64), fill=AMBER, anchor="lm")
    d.text((1180, cy + 60), "of grassland", font=font("sans_m", 34), fill=PAPER, anchor="lm")
    if end or k > 0.98:
        d.text((1180, cy + 140), "about 80% lost", font=font("sans_sb", 40), fill=RUST, anchor="lm")
    d.text((W / 2, H - 70), "Areas drawn to scale · not a map · data: Ramesh et al., Global Change Biology (2025)",
           font=font("sans", 23), fill=DIM, anchor="mm")
    return im


def census(u, dur):
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    t = u * dur
    k1 = ease((t - 0.2) / 0.7); k2 = ease((t - 2.0) / 0.7)
    d.text((620, 420), "1871", font=font("sans_m", 44), fill=tuple(int(c * k1) for c in DIM), anchor="mm")
    d.text((620, 540), "693", font=font("serif_b", 150), fill=tuple(int(c * k1) for c in PAPER), anchor="mm")
    d.text((1300, 420), "2011", font=font("sans_m", 44), fill=tuple(int(c * k2) for c in DIM), anchor="mm")
    d.text((1300, 540), "2,002", font=font("serif_b", 150), fill=tuple(int(c * k2) for c in PAPER), anchor="mm")
    d.text((W / 2, 700), "Toda population counted in the census", font=font("sans_m", 34), fill=PAPER, anchor="mm")
    d.text((W / 2, H - 150), "Census of India 1871 (via Emeneau 1984); Census of India 2011", font=font("sans", 25), fill=DIM, anchor="mm")
    return im


TL_YEARS = ["1836", "1837", "1840", "1843"]
TL_NOTES = {"1836": "26 signatures", "1837": "written refusal", "1840": "land ceded · Rs 150 a year", "1843": "“privilege” of pasture"}


def timeline_full(u, dur):
    im = bg_dark().copy(); d = ImageDraw.Draw(im)
    x0, x1, y = 260, 1660, H / 2
    d.line((x0, y, x1, y), fill=(70, 70, 64), width=3)
    for i, yr in enumerate(TL_YEARS):
        k = ease((u * dur - 0.4 - i * 0.9) / 0.6)
        x = x0 + (x1 - x0) * i / 3
        col = tuple(int(AMBER[j] * k + 70 * (1 - k)) for j in range(3))
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=col)
        d.text((x, y - 60), yr, font=font("serif_b", 64), fill=tuple(int(PAPER[j] * max(k, 0.3)) for j in range(3)), anchor="mm")
        if k > 0:
            for li, ln in enumerate(TL_NOTES[yr].split(" · ")):
                d.text((x, y + 55 + li * 40), ln, font=font("sans_m", 30), fill=tuple(int(PAPER[j] * k) for j in range(3)), anchor="mm")
    return im


@lru_cache(maxsize=1)
def logo_frame():
    return Image.open(LOGO).convert("RGB")


def end_card(u, dur):
    """End screen: the existing CS VAULT logo frame (unchanged, scaled down) and a quiet next-video line below it."""
    lf = logo_frame()
    k = ease(u * dur / 1.0) * (1 - ease((u * dur - dur + 0.8) / 0.8))
    sc = 0.80
    logo = lf.resize((int(W * sc), int(H * sc)), Image.LANCZOS)
    im = Image.new("RGB", (W, H))
    im.paste(logo, ((W - logo.width) // 2, 0))
    im = Image.fromarray((np.asarray(im).astype(np.float32) * k).astype(np.uint8))
    d = ImageDraw.Draw(im)
    kk = ease((u * dur - 1.0) / 0.8) * (1 - ease((u * dur - dur + 0.8) / 0.8))
    d.text((W / 2, H - 150), "More from the Vault", font=font("sans_sb", 44), fill=tuple(int(c * kk) for c in PAPER), anchor="mm")
    d.text((W / 2, H - 95), "Subscribe for the next story", font=font("sans", 28), fill=tuple(int(c * kk) for c in DIM), anchor="mm")
    return im


STING_FRAMES = None


def sting_frame(t_local):
    global STING_FRAMES
    if STING_FRAMES is None:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", STING, "-vf", f"scale={W}:{H},fps={FPS}", "-f", "rawvideo",
                              "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        STING_FRAMES = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    i = min(len(STING_FRAMES) - 1, int(t_local * FPS))
    if t_local * FPS >= len(STING_FRAMES):
        return Image.new("RGB", (W, H))
    return Image.fromarray(STING_FRAMES[i])


GFX_LABEL = {
    "map_india": "Illustration · relief from open elevation data (AWS Terrain Tiles / SRTM)",
    "map_plateau": "Illustration · Nilgiri plateau relief, modern elevation data · not Ouchterlony’s map",
    "marks": "Illustration · not the 1836 document",
    "privilege": "Illustration · not the 1843 document",
    "sheets": "Schematic · not the map sheets",
}


def graphic(s, u, dur):
    parts = s["a"].split(":", 2)
    g = parts[1]
    arg = parts[2] if len(parts) > 2 else ""
    if g == "black": return Image.new("RGB", (W, H))
    if g == "chapter": return chapter_card(int(arg), u, dur)
    if g == "quote": return quote_card(arg, u, dur)
    if g == "map_india": return map_india(arg, u, dur)
    if g == "map_plateau": return map_plateau(arg, u, dur)
    if g == "counter": return counter(u, dur)
    if g == "counter_end": return counter(u, dur, end=True)
    if g == "owners_users": return owners_users(u, dur)
    if g == "stat": return stat_card(arg, u, dur)
    if g == "text": return text_card(arg, u, dur)
    if g == "marks": return marks(u, dur)
    if g == "privilege": return privilege(u, dur)
    if g == "sheets": return sheets(u, dur)
    if g == "area": return area(u, dur)
    if g == "area_end": return area(u, dur, end=True)
    if g == "census": return census(u, dur)
    if g == "timeline_full": return timeline_full(u, dur)
    if g == "end": return end_card(u, dur)
    if g == "sting": return sting_frame(u * dur)
    if g == "logo_intro": return BR.logo_intro(u * dur)
    if g == "headphones": return BR.headphones(u * dur, dur)
    if g == "series": return BR.series_card(u * dur, dur)
    if g == "outro": return BR.outro(u * dur, dur)
    raise ValueError(g)


# ----------------------------------------------------------------------------- overlays
def label_for(s):
    a = s["a"]
    if a.startswith("g:"):
        g = a.split(":")[1]
        return GFX_LABEL.get(g)
    return REG[a]["on_screen_label"]


def draw_label(fr, text, k, narrow=False):
    """Source label, bottom-left. Wraps to two lines (at a ' · ' break) when it would reach the timeline bar."""
    if not text or k <= 0: return fr
    ov = fr.copy(); d = ImageDraw.Draw(ov)
    f = font("sans_m", 22)
    maxw = 1150 if narrow else 1800
    lines = [text]
    if d.textlength(text, font=f) > maxw:
        parts = text.split(" · ")
        best = None
        for i in range(1, len(parts)):
            a, b = " · ".join(parts[:i]), " · ".join(parts[i:])
            m = max(d.textlength(a, font=f), d.textlength(b, font=f))
            if best is None or m < best[0]: best = (m, [a, b])
        if best: lines = best[1]
        while max(d.textlength(x, font=f) for x in lines) > maxw and f.size > 16:
            f = font("sans_m", f.size - 1)
    tw = max(d.textlength(x, font=f) for x in lines)
    lh = f.size + 10
    top = H - 40 - 38 - lh * (len(lines) - 1)
    d.rounded_rectangle((44, top, 44 + tw + 28, H - 40), radius=6, fill=(8, 9, 8))
    for i, x in enumerate(lines):
        d.text((58, top + 19 + i * lh), x, font=f, fill=(222, 214, 196), anchor="lm")
    return Image.blend(fr, ov, 0.88 * k)


def draw_timeline(fr, lit, k):
    if lit is None or k <= 0: return fr
    ov = fr.copy(); d = ImageDraw.Draw(ov)
    x0, x1, y = 1290, 1850, H - 52
    d.rounded_rectangle((x0 - 30, y - 30, x1 + 30, y + 22), radius=8, fill=(8, 9, 8))
    d.line((x0, y, x1, y), fill=(95, 92, 82), width=2)
    for i, yr in enumerate(TL_YEARS):
        x = x0 + (x1 - x0) * i / 3
        on = (yr == lit)
        d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=AMBER if on else (95, 92, 82))
        d.text((x, y - 18), yr, font=font("sans_sb" if on else "sans", 20), fill=AMBER if on else (150, 144, 128), anchor="mm")
    return Image.blend(fr, ov, 0.92 * k)


def draw_att(fr, k):
    if k <= 0: return fr
    ov = fr.copy(); d = ImageDraw.Draw(ov)
    f = font("sans_i", 27)
    lines = wrap(d, E.ATT_CH4, f, 1300)
    h = 40 * len(lines) + 30
    y0 = H - 130 - h
    d.rounded_rectangle((W / 2 - 700, y0, W / 2 + 700, y0 + h), radius=8, fill=(8, 9, 8))
    for i, ln in enumerate(lines):
        d.text((W / 2, y0 + 35 + i * 40), ln, font=f, fill=PAPER, anchor="mm")
    return Image.blend(fr, ov, 0.9 * k)


def draw_review(fr, k):
    if k <= 0: return fr
    ov = fr.copy(); d = ImageDraw.Draw(ov)
    txt = "⚑ Passage pending community review"
    f = font("dejavu", 22)
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle((W - 60 - tw - 24, 40, W - 60, 80), radius=6, fill=(8, 9, 8))
    d.text((W - 72, 60), txt, font=f, fill=AMBER, anchor="rm")
    return Image.blend(fr, ov, 0.9 * k)


def draw_over(fr, text, k):
    if not text or k <= 0: return fr
    ov = fr.copy(); d = ImageDraw.Draw(ov)
    f = font("serif_i", 40)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle((W / 2 - tw / 2 - 30, 80, W / 2 + tw / 2 + 30, 150), radius=8, fill=(8, 9, 8))
    d.text((W / 2, 115), text, font=f, fill=PAPER, anchor="mm")
    return Image.blend(fr, ov, 0.9 * k)


def review_mark(fr):
    ov = fr.copy(); d = ImageDraw.Draw(ov)
    f = font("sans_m", 18); txt = "REVIEW CUT · not for publication"
    tw = d.textlength(txt, font=f)
    d.rounded_rectangle((38, 36, 38 + tw + 20, 68), radius=5, fill=(8, 9, 8))
    d.text((48, 52), txt, font=f, fill=(170, 164, 148), anchor="lm")
    return Image.blend(fr, ov, 0.75)


# ----------------------------------------------------------------------------- frame assembly
@lru_cache(maxsize=1)
def vignette():
    y, x = np.mgrid[0:H, 0:W]
    r = np.hypot((x - W / 2) / (W / 2), (y - H / 2) / (H / 2))
    return (1 - 0.34 * np.clip(r - 0.32, 0, 1) ** 1.6)[..., None].astype(np.float32)


GRAIN = None


def finish(fr, fi):
    global GRAIN
    if GRAIN is None:
        rng = np.random.default_rng(3)
        GRAIN = [rng.normal(0, 3.2, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    a = np.asarray(fr).astype(np.float32)
    g = GRAIN[fi % 6].repeat(2, 0).repeat(2, 1)[..., None]
    a = a * vignette() + g
    return np.clip(a, 0, 255).astype(np.uint8)


def shot_image(s, t):
    dur = s["t1"] - s["t0"]
    u = min(1.0, max(0.0, (t - s["t0"]) / dur))
    fr = graphic(s, u, dur) if s["a"].startswith("g:") else image_shot(s, u)
    # per-shot overlays
    lt = t - s["t0"]
    k_in = ease((lt - 0.35) / 0.5) * (1 - ease((lt - dur + 0.4) / 0.4))
    if s["a"] not in ("g:sting", "g:end", "g:black", "g:logo_intro", "g:headphones", "g:series", "g:outro") and not s["a"].startswith(("g:chapter", "g:quote", "g:counter", "g:owners", "g:stat", "g:text", "g:census", "g:timeline_full", "g:area")):
        fr = draw_label(fr, label_for(s), k_in, narrow="tl" in s)
    if s.get("over"):
        fr = draw_over(fr, s["over"], ease((lt - 1.0) / 0.6))
    return fr


def frame_at(fi, final=False):
    t = fi / FPS
    shots = TL["shots"]
    # binary search would be faster; the list is short
    i = next((k for k, s in enumerate(shots) if s["t0"] <= t < s["t1"]), len(shots) - 1)
    s = shots[i]
    xf = TL["xf"]
    fr = shot_image(s, t)
    # crossfade with the previous shot (or dip through black at chapter boundaries)
    if i > 0:
        p = shots[i - 1]
        lt = t - s["t0"]
        cut = s.get("cut") or ("hard" if p["a"] == "g:sting" else None)
        if cut == "dip" or p.get("cut") == "dip" and p["a"] != "g:black":
            k = ease(lt / 0.6)
            if lt < 0.6:
                fr = Image.blend(Image.new("RGB", (W, H)), fr, k)
        elif cut != "hard" and lt < xf and p["a"] != "g:sting":
            pf = shot_image(p, t)
            fr = Image.blend(pf, fr, ease(lt / xf))
    if i + 1 < len(shots) and shots[i + 1].get("cut") == "dip" and s["a"] not in ("g:black", "g:sting"):
        rem = s["t1"] - t
        if rem < 0.6:
            fr = Image.blend(Image.new("RGB", (W, H)), fr, ease(rem / 0.6))
    if s.get("fade_out"):
        rem = s["t1"] - t
        if rem < s["fade_out"]:
            fr = Image.blend(Image.new("RGB", (W, H)), fr, ease(rem / s["fade_out"]))
    # timeline bar / attribution / review tag
    if "tl" in s:
        lit = s["tl"] if s["tl"] else ""
        k = 1.0
        if i > 0 and "tl" not in shots[i - 1]:
            k = ease((t - s["t0"]) / 0.6)
        if i + 1 < len(shots) and "tl" not in shots[i + 1]:
            k = min(k, ease((s["t1"] - t) / 0.6))
        fr = draw_timeline(fr, lit, k)
    if s.get("att"):
        k = 1.0
        if i > 0 and not shots[i - 1].get("att"): k = ease((t - s["t0"] - 0.3) / 0.6)
        if i + 1 < len(shots) and not shots[i + 1].get("att"): k = min(k, ease((s["t1"] - t) / 0.5))
        fr = draw_att(fr, k)
    if s.get("review"):
        k = 1.0
        if i > 0 and not shots[i - 1].get("review"): k = ease((t - s["t0"]) / 0.6)
        if i + 1 < len(shots) and not shots[i + 1].get("review"): k = min(k, ease((s["t1"] - t) / 0.5))
        fr = draw_review(fr, k)
    if s["a"] == "g:sting":
        return np.asarray(fr)
    if not final and s["a"] not in ("g:black",):
        fr = review_mark(fr)
    if s["a"] in ("g:logo_intro", "g:outro"):
        return np.asarray(fr)          # the logo keeps its exact colours: no grain or vignette over it
    return finish(fr, fi)


ARGS = {}


def _init(voice, final):
    load_globals(voice)
    ARGS["final"] = final


def _render(fi):
    return frame_at(fi, ARGS["final"]).tobytes()


def main():
    voice = sys.argv[1]
    final = "--final" in sys.argv
    load_globals(voice)
    if "--still" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--still") + 1:] if not x.startswith("--")]
        od = os.path.join(ROOT, "render", "stills"); os.makedirs(od, exist_ok=True)
        for t in ts:
            Image.fromarray(frame_at(int(t * FPS), final)).save(os.path.join(od, f"still_{t:07.2f}.png"))
        print("stills in", od); return
    t_from = float(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else 0.0
    t_to = float(sys.argv[sys.argv.index("--to") + 1]) if "--to" in sys.argv else TL["total"]
    n0, n1 = int(t_from * FPS), int(t_to * FPS)
    tag = "" if (t_from == 0 and t_to == TL["total"]) else f"_{int(t_from)}-{int(t_to)}"
    vid = os.path.join(ROOT, "render", f"picture_{voice}{tag}.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-tune", "film",
                            "-pix_fmt", "yuv420p", "-r", str(FPS), vid], stdin=subprocess.PIPE)
    with Pool(4, initializer=_init, initargs=(voice, final)) as pool:
        # bounded batches: at most BATCH frames (6.2 MB each) wait for the encoder at any time
        BATCH = 96
        for b0 in range(n0, n1, BATCH):
            for b in pool.map(_render, range(b0, min(n1, b0 + BATCH)), chunksize=8):
                enc.stdin.write(b)
            if (b0 - n0) % 960 == 0:
                print(f"  frame {b0}/{n1}", flush=True)
    enc.stdin.close(); enc.wait()
    print("picture:", vid)


if __name__ == "__main__":
    main()
