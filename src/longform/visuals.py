"""Noir motion-graphic plates for each shot (pure PIL — no image API, no faces).

Each `draw_<kind>(v, state, ctx)` returns an RGB PIL image of the oversized
canvas (CW×CH) — the renderer moves a virtual camera across it.  `state` is a
small integer for progressive reveals (names written, fields typed, ...), so
plates are cached per state rather than redrawn per frame.

People appear only as faceless silhouettes; all names, companies and places in
documents are fictional set dressing.
"""
from __future__ import annotations

import math
import random
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

CW, CH = 2112, 1188
FONT_DIR = Path(__file__).resolve().parents[2] / "assets" / "fonts"

INK = (28, 32, 52)
RED = (170, 32, 38)
AMBER = (222, 166, 72)
PAPER = (226, 214, 188)
BONE = (236, 228, 210)
NIGHT = (8, 10, 15)

NAMES = ["Anika Roy", "Maya Fernandes", "Sara Thomas", "Nisha Kapoor",
         "Elena Varga", "Rhea Dutta", "Isabel Novak"]
CITIES = ["Bengaluru", "Bengaluru", "Bengaluru", "Kolkata", "Kolkata", "Prague", "Prague"]
DATES = ["04 Mar", "19 Jun", "02 Oct", "27 Jan", "11 May", "08 Aug", "23 Nov"]
ROOMS = ["12", "7", "21", "4", "4", "305", "211"]


# ── fonts & text helpers ────────────────────────────────────────────────────
@lru_cache(maxsize=128)
def font(name: str, size: int, var: str | None = None):
    files = {"serif": "PlayfairDisplay.ttf", "cond": "Oswald.ttf", "sans": "Inter.ttf",
             "type": "SpecialElite-Regular.ttf", "mono": "CourierPrime-Regular.ttf",
             "monob": "CourierPrime-Bold.ttf", "hand": "Cedarville-Cursive.ttf",
             "hand2": "HomemadeApple-Regular.ttf", "hand3": "Caveat.ttf",
             "hand4": "LaBelleAurore.ttf"}
    path = FONT_DIR / files[name]
    try:
        f = ImageFont.truetype(str(path), size)
        if var:
            try:
                f.set_variation_by_name(var)
            except Exception:
                pass
        return f
    except OSError:
        fallback = {"serif": "DejaVuSerif-Bold.ttf", "mono": "DejaVuSansMono.ttf"}.get(name, "DejaVuSans.ttf")
        return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{fallback}", size)


def tsize(d: ImageDraw.ImageDraw, text: str, f) -> tuple[int, int]:
    b = d.textbbox((0, 0), text, font=f)
    return b[2] - b[0], b[3] - b[1]


def spaced(d, xy, text, f, fill, spacing=0, anchor="la"):
    """Draw letter-spaced text. anchor 'ma' centres horizontally."""
    widths = [d.textlength(ch, font=f) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x, y = xy
    if anchor == "ma":
        x -= total / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=f, fill=fill)
        x += w + spacing
    return total


def _fit(d, text, name, size, max_w, var=None):
    while size > 14 and d.textlength(text, font=font(name, size, var)) > max_w:
        size -= 2
    return font(name, size, var)


def balanced_wrap(d, text, f, max_w):
    """Wrap into the same number of lines as a greedy wrap, but with even line lengths."""
    lines = wrap(d, text, f, max_w)
    lo, hi = 200, max_w
    while hi - lo > 8:
        mid = (lo + hi) / 2
        if len(wrap(d, text, f, mid)) <= len(lines):
            hi = mid
        else:
            lo = mid
    return wrap(d, text, f, hi)


def wrap(d, text, f, max_w):
    lines, cur = [], ""
    for para in text.split("\n"):
        for w in para.split():
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=f) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
        cur = ""
    return [l for l in lines if l is not None]


# ── textures ────────────────────────────────────────────────────────────────
def _noise(w, h, seed, scale=1, blur=0):
    rng = np.random.default_rng(seed)
    a = rng.random((max(h // scale, 1), max(w // scale, 1))) * 255
    im = Image.fromarray(a.astype(np.uint8)).resize((w, h), Image.BICUBIC)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    return im


@lru_cache(maxsize=16)
def dark_bg(seed=0, tint=(14, 17, 24), glow=(40, 34, 28), gx=0.5, gy=0.42):
    """Deep noir backdrop: tinted base + soft pool of light + fine texture."""
    w, h = CW, CH
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - gx * w) / w) ** 2 + ((yy - gy * h) / h) ** 2)
    pool = np.clip(1 - r * 1.6, 0, 1) ** 2
    base = np.array(tint, np.float32)[None, None] + np.array(glow, np.float32)[None, None] * pool[..., None]
    tex = np.asarray(_noise(w, h, seed, 6, 2), np.float32)[..., None] / 255 - 0.5
    fine = np.asarray(_noise(w, h, seed + 1, 1), np.float32)[..., None] / 255 - 0.5
    out = base * (1 + tex * 0.35) + fine * 6
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def paper(w, h, seed=0, base=PAPER, age=1.0):
    rng = np.random.default_rng(seed)
    arr = np.ones((h, w, 3), np.float32) * np.array(base, np.float32)
    tex = (np.asarray(_noise(w, h, seed, 3, 1), np.float32) / 255 - 0.5)[..., None]
    fib = (np.asarray(_noise(w, h, seed + 2, 1), np.float32) / 255 - 0.5)[..., None]
    arr *= 1 + tex * 0.10 * age + fib * 0.05
    # stains
    st = Image.new("L", (w, h), 0)
    sd = ImageDraw.Draw(st)
    for _ in range(int(6 * age)):
        cx, cy, rr = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(30, 160)
        sd.ellipse([cx - rr, cy - rr * 0.8, cx + rr, cy + rr * 0.8], fill=int(rng.uniform(15, 45)))
    st = np.asarray(st.filter(ImageFilter.GaussianBlur(25)), np.float32)[..., None] / 255
    arr *= 1 - st * np.array([0.25, 0.32, 0.45], np.float32)
    # edge darkening
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.minimum.reduce([xx, yy, w - xx, h - yy]) / (0.12 * min(w, h))
    arr *= (0.72 + 0.28 * np.clip(edge, 0, 1) ** 0.6)[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def wood(w, h, seed=0, tone=(48, 32, 22)):
    rng = np.random.default_rng(seed)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    n = np.asarray(_noise(w, h, seed, 40, 8), np.float32) / 255
    grain = np.sin((yy / h * 60 + n * 18) * 2 * np.pi / 6) * 0.5 + 0.5
    fine = np.asarray(_noise(w, h, seed + 3, 1), np.float32) / 255
    v = 0.75 + 0.18 * grain + 0.07 * fine
    arr = np.array(tone, np.float32)[None, None] * v[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def light_pool(img: Image.Image, cx, cy, radius, strength=0.9, warm=(255, 214, 160)):
    """Multiply-light an image as if under a desk lamp."""
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / radius
    m = np.clip(1 - r, 0, 1) ** 1.6
    lit = 0.18 + strength * m
    arr = np.asarray(img, np.float32) * lit[..., None] * (np.array(warm, np.float32) / 255)[None, None] * 1.25
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def shadowed_paste(dst: Image.Image, src: Image.Image, xy, angle=0.0, shadow=28, offset=(18, 26)):
    s = src.convert("RGBA")
    if angle:
        s = s.rotate(angle, resample=Image.BICUBIC, expand=True)
    alpha = s.split()[3]
    sh = Image.new("RGBA", s.size, (0, 0, 0, 0))
    sh.putalpha(alpha.point(lambda a: int(a * 0.75)))
    pad = shadow * 2
    shl = Image.new("RGBA", (s.size[0] + pad * 2, s.size[1] + pad * 2), (0, 0, 0, 0))
    shl.paste(sh, (pad, pad))
    shl = shl.filter(ImageFilter.GaussianBlur(shadow))
    dst.alpha_composite(shl, (int(xy[0] - pad + offset[0]), int(xy[1] - pad + offset[1]))) if dst.mode == "RGBA" else None
    if dst.mode != "RGBA":
        tmp = dst.convert("RGBA")
        tmp.alpha_composite(shl, (int(xy[0] - pad + offset[0]), int(xy[1] - pad + offset[1])))
        tmp.alpha_composite(s, (int(xy[0]), int(xy[1])))
        dst.paste(tmp.convert(dst.mode))
    else:
        dst.alpha_composite(s, (int(xy[0]), int(xy[1])))


def stamp(text, size=110, color=RED, angle=-14, seed=0):
    f = font("cond", size, "Bold")
    tmp = Image.new("L", (10, 10))
    tw, th = tsize(ImageDraw.Draw(tmp), text, f)
    w, h = tw + 80, th + 90
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([8, 8, w - 8, h - 8], radius=14, outline=255, width=10)
    d.text((w / 2, h / 2), text, font=f, fill=255, anchor="mm")
    worn = _noise(w, h, seed + 40, 2).point(lambda v: 255 if v > 70 else 60)
    m = ImageChops.multiply(m, worn)
    im = Image.new("RGBA", (w, h), color + (0,))
    im.putalpha(m.point(lambda v: int(v * 0.85)))
    return im.rotate(angle, resample=Image.BICUBIC, expand=True)


def silhouette(d: ImageDraw.ImageDraw, x, base_y, height, fill, kind="woman", hair=0, holding=False, lean=0.0):
    """Faceless standing figure, feet at (x, base_y)."""
    h = height
    head_r = h * 0.068
    hy = base_y - h + head_r
    hx = x + lean * h * 0.05
    sh_y = hy + head_r * 1.55
    sw = h * (0.13 if kind == "woman" else 0.15)
    # hair
    if kind == "woman":
        if hair == 0:   # long hair
            d.polygon([(hx - head_r * 1.15, hy - head_r * 0.2), (hx + head_r * 1.15, hy - head_r * 0.2),
                       (hx + head_r * 1.35, sh_y + h * 0.07), (hx - head_r * 1.35, sh_y + h * 0.07)], fill=fill)
        elif hair == 1:  # bun
            d.ellipse([hx - head_r * 0.6, hy - head_r * 1.75, hx + head_r * 0.6, hy - head_r * 0.6], fill=fill)
        elif hair == 2:  # bob
            d.rounded_rectangle([hx - head_r * 1.25, hy - head_r * 1.1, hx + head_r * 1.25, hy + head_r * 1.25],
                                radius=int(head_r), fill=fill)
    d.ellipse([hx - head_r, hy - head_r, hx + head_r, hy + head_r * 1.12], fill=fill)
    d.rectangle([hx - head_r * 0.42, hy + head_r * 0.8, hx + head_r * 0.42, sh_y + 4], fill=fill)
    if kind == "woman":
        waist = sh_y + h * 0.30
        hem = base_y - h * 0.18
        d.polygon([(x - sw, sh_y + h * 0.02), (x + sw, sh_y + h * 0.02), (x + sw * 0.62, waist),
                   (x + sw * 1.15, hem), (x - sw * 1.15, hem), (x - sw * 0.62, waist)], fill=fill)
        d.ellipse([x - sw, sh_y - h * 0.01, x + sw, sh_y + h * 0.07], fill=fill)
        for s in (-1, 1):
            d.polygon([(x + s * sw * 0.42, hem - 2), (x + s * sw * 0.18, hem - 2),
                       (x + s * sw * 0.2, base_y), (x + s * sw * 0.4, base_y)], fill=fill)
        for s in (-1, 1):   # arms
            d.polygon([(x + s * sw * 0.9, sh_y + h * 0.03), (x + s * sw * 1.15, sh_y + h * 0.05),
                       (x + s * sw * 1.05, sh_y + h * 0.36), (x + s * sw * 0.82, sh_y + h * 0.36)], fill=fill)
    else:  # man in long coat
        hem = base_y - h * 0.12
        d.polygon([(x - sw, sh_y + h * 0.02), (x + sw, sh_y + h * 0.02), (x + sw * 0.95, hem),
                   (x - sw * 0.95, hem)], fill=fill)
        d.ellipse([x - sw * 1.05, sh_y - h * 0.015, x + sw * 1.05, sh_y + h * 0.08], fill=fill)
        for s in (-1, 1):
            d.rectangle([x + s * sw * 0.55 - sw * 0.2, hem - 2, x + s * sw * 0.55 + sw * 0.2, base_y], fill=fill)
        d.polygon([(x - sw * 1.05, sh_y + h * 0.03), (x - sw * 1.3, sh_y + h * 0.42),
                   (x - sw * 1.05, sh_y + h * 0.43), (x - sw * 0.85, sh_y + h * 0.05)], fill=fill)
    if holding:
        bw, bh = sw * 1.25, sw * 0.95
        d.rectangle([x - bw * 0.3, sh_y + h * 0.2, x + bw * 0.7, sh_y + h * 0.2 + bh], fill=fill)


def rgba(w, h):
    return Image.new("RGBA", (w, h), (0, 0, 0, 0))


# ── plates ──────────────────────────────────────────────────────────────────
def draw_package(v, state, ctx):
    img = light_pool(wood(CW, CH, 11), CW * 0.47, CH * 0.5, CW * 0.55).convert("RGBA")
    # parcel
    pw, ph = 980, 640
    p = paper(pw, ph, 5, base=(150, 112, 74), age=1.4).convert("RGBA")
    d = ImageDraw.Draw(p)
    for x in (pw * 0.5,):
        d.rectangle([x - 9, 0, x + 9, ph], fill=(196, 172, 128))
    d.rectangle([0, ph * 0.5 - 9, pw, ph * 0.5 + 9], fill=(196, 172, 128))
    lab = paper(360, 170, 7, base=(230, 222, 200)).convert("RGBA")
    ld = ImageDraw.Draw(lab)
    ld.text((22, 18), "TO:  DET. K. SEN", font=font("type", 34), fill=INK)
    ld.text((22, 70), "CRIME BRANCH", font=font("type", 30), fill=INK)
    ld.text((22, 118), "RETURN ADDRESS: —", font=font("type", 24), fill=(110, 40, 40))
    p.alpha_composite(lab, (int(pw * 0.58), int(ph * 0.62)))
    shadowed_paste(img, p, (CW * 0.5 - pw / 2 - 60, CH * 0.5 - ph / 2), angle=-4)
    # clock
    clk = rgba(520, 200)
    cd = ImageDraw.Draw(clk)
    cd.rounded_rectangle([0, 0, 519, 199], radius=18, fill=(12, 12, 14, 255))
    cd.text((260, 100), v.get("clock", "2:17 AM"), font=font("cond", 120, "Medium"), fill=(220, 40, 36), anchor="mm")
    glow = clk.filter(ImageFilter.GaussianBlur(14))
    img.alpha_composite(glow, (1460, 120))
    shadowed_paste(img, clk, (1460, 120), shadow=14)
    return img.convert("RGB")


def _ledger_page(seed, w, h):
    pg = paper(w, h, seed, base=(222, 208, 176), age=1.3)
    d = ImageDraw.Draw(pg)
    return pg, d


def draw_register(v, state, ctx):
    reveal = v.get("reveal", "all")
    if reveal == "none" or v.get("closed"):
        img = light_pool(wood(CW, CH, 21), CW * 0.5, CH * 0.45, CW * 0.5).convert("RGBA")
        bw, bh = 900, 1040
        book = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        bd = ImageDraw.Draw(book)
        leather = np.asarray(_noise(bw, bh, 31, 2, 1), np.float32) / 255
        arr = np.array([74, 36, 26], np.float32)[None, None] * (0.75 + 0.35 * leather[..., None])
        book = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
        mask = Image.new("L", (bw, bh), 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, bw - 1, bh - 1], radius=26, fill=255)
        book.putalpha(mask)
        bd = ImageDraw.Draw(book)
        bd.rounded_rectangle([40, 40, bw - 40, bh - 40], radius=14, outline=(168, 126, 64, 200), width=4)
        bd.rectangle([0, 0, 70, bh], fill=(52, 24, 18, 255))
        f = font("serif", 70, "Bold")
        bd.text((bw / 2 + 30, bh * 0.36), "GUEST", font=f, fill=(190, 146, 74), anchor="mm")
        bd.text((bw / 2 + 30, bh * 0.36 + 90), "REGISTER", font=f, fill=(190, 146, 74), anchor="mm")
        bd.line([(bw / 2 - 150, bh * 0.36 + 170), (bw / 2 + 210, bh * 0.36 + 170)], fill=(168, 126, 64), width=3)
        bd.text((bw / 2 + 30, bh * 0.36 + 220), v.get("hotel", "HOTEL ASTORIA").split("·")[0].strip(),
                font=font("serif", 38), fill=(168, 126, 64), anchor="mm")
        shadowed_paste(img, book, (CW / 2 - bw / 2, CH / 2 - bh / 2 + 10), angle=3, shadow=40)
        return img.convert("RGB")

    light = v.get("light")
    img = wood(CW, CH, 22).convert("RGBA")
    pw, ph = 960, 1120
    gutter = 20
    x0 = CW / 2 - pw - gutter / 2
    y0 = CH / 2 - ph / 2
    left, ld = _ledger_page(41, pw, ph)
    right, rd = _ledger_page(42, pw, ph)
    # printed header
    hf = font("serif", 30, "Bold")
    ld.text((pw / 2, 52), "GUEST REGISTER", font=font("serif", 44, "Bold"), fill=(70, 50, 40), anchor="mm")
    cols = [(60, "DATE"), (240, "NAME"), (560, "ROOM"), (660, "ARRIVING FROM")]
    rcols = [(40, "SIGNATURE"), (420, "REMARKS")]
    top, rowh = 150, 104
    for x, t in cols:
        ld.text((x, top - 46), t, font=font("cond", 24, "Medium"), fill=(110, 70, 60))
    for x, t in rcols:
        rd.text((x, top - 46), t, font=font("cond", 24, "Medium"), fill=(110, 70, 60))
    for k in range(10):
        y = top + k * rowh
        for dd, w in ((ld, pw), (rd, pw)):
            dd.line([(30, y), (w - 30, y)], fill=(150, 120, 110), width=2)
    for x, _ in cols[1:]:
        ld.line([(x - 18, top - 56), (x - 18, top + 9 * rowh)], fill=(180, 100, 100), width=2)
    rd.line([(400, top - 56), (400, top + 9 * rowh)], fill=(180, 100, 100), width=2)

    n_names = 7
    if reveal == "progressive":
        n_names = min(state, 7)
    hand = font("hand", 50)
    sig_font = font("hand4", 44)
    ink = (24, 30, 64)
    rng = random.Random(5)
    for i in range(n_names):
        y = top + i * rowh + 20
        ld.text((54, y + 6), DATES[i], font=font("hand", 40), fill=ink)
        ld.text((232, y), NAMES[i], font=hand, fill=ink)
        ld.text((566, y + 6), ROOMS[i], font=font("hand", 40), fill=ink)
        ld.text((656, y), CITIES[i], font=hand, fill=ink)
        # identical signature on every row
        rd.text((46, y - 2), "L. V.", font=sig_font, fill=ink)
        rd.line([(52, y + 58), (300, y + 50)], fill=ink, width=3)
        rd.line([(240, y + 30), (300, y + 22)], fill=ink, width=3)

    focus = v.get("focus")
    if focus == "handwriting" and n_names == 7:
        for i in (0, 2, 4):
            y = top + i * rowh + 20
            ld.ellipse([214, y - 14, 520, y + 84], outline=(176, 40, 40), width=4)
        ld.text((600, top + 7.2 * rowh), "same slant ·\nsame pressure ·\nsame crossed T",
                font=font("hand3", 40, "Bold"), fill=(176, 40, 40))
    if focus == "signature" and n_names == 7:
        rd.rectangle([30, top + 4, 360, top + 7 * rowh - 4], outline=(176, 40, 40), width=5)
        rd.text((40, top + 7.25 * rowh), "× 7 — identical", font=font("hand3", 46, "Bold"), fill=(176, 40, 40))

    note = v.get("note")
    if note and n_names == 7:
        y = top + 6 * rowh + 6
        lines = ["If you find the eighth,", "do not let her leave."]
        for k, l in enumerate(lines):
            rd.text((418, y - 4 + k * 46), l, font=font("hand", 38), fill=(120, 20, 24))
        rd.line([(410, y + 92), (900, y + 88)], fill=(120, 20, 24), width=2)

    eighth = v.get("eighth")
    if light == "angled":
        # indentation of the 8th entry: embossed, visible under raking light
        y = top + 7 * rowh + 20
        emb = Image.new("L", (pw, rowh + 20), 0)
        ed = ImageDraw.Draw(emb)
        ed.text((232, 0), eighth or "Leena Varma", font=hand, fill=255)
        ed.text((54, 6), "15 Dec", font=font("hand", 40), fill=255)
        hi = np.asarray(emb, np.float32) / 255
        sh = np.roll(hi, (-3, -3), axis=(0, 1))
        region = np.asarray(left.crop((0, int(y), pw, int(y) + rowh + 20)), np.float32)
        vis = 0.5 if not eighth else 0.25
        region = region * (1 - 0.22 * vis * hi[..., None]) + 60 * vis * sh[..., None]
        left.paste(Image.fromarray(np.clip(region, 0, 255).astype(np.uint8)), (0, int(y)))
    if eighth:
        y = top + 7 * rowh + 20
        malik = eighth != "Leena Varma"
        col = (150, 20, 26) if malik else (40, 44, 60)
        alpha = min(1.0, (state + 1) / 6) if ctx.get("animate_eighth", True) else 1.0
        layer = rgba(pw, ph)
        ldl = ImageDraw.Draw(layer)
        ldl.text((232, y), eighth, font=hand, fill=col + (int(255 * alpha),))
        if v.get("eighth_date") or malik:
            ldl.text((54, y + 6), "15 Dec", font=font("hand", 40), fill=col + (int(255 * alpha),))
        if malik:
            ldl.ellipse([206, y - 22, 560, y + 92], outline=(176, 30, 34, int(255 * alpha)), width=5)
        if v.get("eighth_date"):
            ldl.ellipse([34, y - 14, 206, y + 82], outline=(176, 30, 34, 255), width=5)
            ldl.text((60, y + 86), "in 3 days", font=font("hand3", 36, "Bold"), fill=(176, 30, 34, 255))
        left = left.convert("RGBA")
        left.alpha_composite(layer)
        left = left.convert("RGB")

    spread = Image.new("RGBA", (pw * 2 + gutter, ph), (0, 0, 0, 0))
    spread.paste(left, (0, 0))
    spread.paste(right, (pw + gutter, 0))
    # gutter shading
    g = np.asarray(spread, np.float32)
    xs = np.arange(spread.size[0], dtype=np.float32)
    shade = 1 - 0.45 * np.exp(-((xs - (pw + gutter / 2)) / 70) ** 2)
    g[..., :3] *= shade[None, :, None]
    spread = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8), "RGBA")
    shadowed_paste(img, spread, (x0, y0), shadow=36)
    if light == "angled":
        img = Image.fromarray(np.asarray(img.convert("RGB")))
        arr = np.asarray(img, np.float32)
        ramp = np.linspace(1.25, 0.35, CW, dtype=np.float32)[None, :, None]
        arr = arr * ramp * np.array([1.0, 0.97, 0.9], np.float32)
        return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return light_pool(img.convert("RGB"), CW * 0.45, CH * 0.45, CW * 0.75, 1.0)


def draw_namelist(v, state, ctx):
    img = dark_bg(3, (10, 12, 18), (36, 30, 24)).copy()
    d = ImageDraw.Draw(img)
    shown = max(0, min(state - 1, 7))
    f = font("hand", 86)
    y0 = 120
    for i in range(7):
        y = y0 + i * 136
        col = (90, 84, 76)
        if i < shown:
            col = BONE if i == shown - 1 else (150, 140, 124)
            d.text((560, y + 20), f"{i + 1:02d}", font=font("cond", 46, "Light"), fill=AMBER if i == shown - 1 else (110, 90, 60))
            d.text((680, y), NAMES[i], font=f, fill=col)
            d.line([(680, y + 118), (680 + 40 + 24 * len(NAMES[i]), y + 118)], fill=(70, 60, 50), width=2)
        else:
            d.text((560, y + 20), f"{i + 1:02d}", font=font("cond", 46, "Light"), fill=(40, 40, 44))
    d.text((1560, 1020), "ONE HANDWRITING", font=font("cond", 34, "Light"), fill=(120, 110, 96))
    return img


def draw_dossier(v, state, ctx):
    img = light_pool(wood(CW, CH, 31, (40, 30, 24)), CW * 0.5, CH * 0.48, CW * 0.6).convert("RGBA")
    # manila folder behind
    fw, fh = 1500, 1060
    folder = paper(fw, fh, 61, base=(196, 160, 98), age=0.8).convert("RGBA")
    shadowed_paste(img, folder, (CW / 2 - fw / 2 + 40, CH / 2 - fh / 2 + 30), angle=2.5, shadow=30)
    sw, sh = 1280, 1000
    sheet = paper(sw, sh, 62, base=(232, 226, 210), age=0.7)
    d = ImageDraw.Draw(sheet)
    d.text((70, 60), "CONFIDENTIAL · FILE COPY", font=font("cond", 28, "Medium"), fill=(150, 40, 40))
    d.text((sw - 70, 60), "REF. CB/0817", font=font("mono", 28), fill=(90, 90, 90), anchor="ra")
    d.text((70, 120), v.get("title", ""), font=font("type", 84), fill=(20, 20, 24))
    d.text((74, 222), v.get("subtitle", ""), font=font("type", 34), fill=(70, 70, 76))
    d.line([(70, 286), (sw - 70, 286)], fill=(40, 40, 40), width=3)
    fields = v.get("fields", [])
    n = len(fields)
    shown = n if ctx.get("final") else min(n, state)
    fy = 330
    step = min(96, int(600 / max(n, 1)))
    for i, (k, val) in enumerate(fields[:shown]):
        y = fy + i * step
        fl = _fit(d, k.upper(), "mono", 34, 520)
        fv = _fit(d, val, "monob", 38, sw - 80 - 620)
        d.text((80, y), k.upper(), font=fl, fill=(90, 90, 96))
        red = any(w in val.upper() for w in ("NONE", "DELETED", "MISSING", "NO TRACE", "CLEARED", "—"))
        d.text((620, y - 2), val, font=fv, fill=(150, 30, 34) if red else (20, 20, 26))
        d.line([(80, y + step - 22), (sw - 80, y + step - 22)], fill=(200, 192, 176), width=1)
    sheet = sheet.convert("RGBA")
    if v.get("stamp") and state >= 100:
        st = stamp(v["stamp"], 104, seed=len(v["stamp"]))
        sheet.alpha_composite(st, (int(sw - st.size[0] - 50), int(sh - st.size[1] - 20)))
    # paperclip
    cd = ImageDraw.Draw(sheet)
    cd.rounded_rectangle([150, -30, 210, 120], radius=28, outline=(150, 150, 156), width=7)
    shadowed_paste(img, sheet, (CW / 2 - sw / 2, CH / 2 - sh / 2 + 10), angle=-1.2, shadow=26)
    return img.convert("RGB")


CITY_POS = {"Prague": (0.24, 0.30), "Kolkata": (0.72, 0.50), "Bengaluru": (0.58, 0.76)}
CITY_COORD = {"Prague": "50.08°N 14.43°E", "Kolkata": "22.57°N 88.36°E", "Bengaluru": "12.97°N 77.59°E"}


def draw_map(v, state, ctx):
    img = dark_bg(7, (9, 12, 18), (20, 30, 40), 0.55, 0.5).copy()
    d = ImageDraw.Draw(img)
    for k in range(0, CW, 96):
        d.line([(k, 0), (k, CH)], fill=(22, 30, 40), width=1)
    for k in range(0, CH, 96):
        d.line([(0, k), (CW, k)], fill=(22, 30, 40), width=1)
    pts = {c: (p[0] * CW, p[1] * CH) for c, p in CITY_POS.items()}
    dim = v.get("dim")
    lc = (120, 90, 50) if dim else (200, 150, 70)
    order = ["Bengaluru", "Kolkata", "Prague"]
    for a, b in zip(order, order[1:]):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        mx, my = (x1 + x2) / 2, min(y1, y2) - 160
        prev = None
        for s in np.linspace(0, 1, 70):
            x = (1 - s) ** 2 * x1 + 2 * (1 - s) * s * mx + s * s * x2
            y = (1 - s) ** 2 * y1 + 2 * (1 - s) * s * my + s * s * y2
            if prev and int(s * 70) % 2 == 0:
                d.line([prev, (x, y)], fill=lc, width=3)
            prev = (x, y)
    counts = v.get("counts", {})
    for c, (x, y) in pts.items():
        glow = rgba(240, 240)
        ImageDraw.Draw(glow).ellipse([60, 60, 180, 180], fill=(255, 170, 60, 150 if not dim else 70))
        glow = glow.filter(ImageFilter.GaussianBlur(26))
        img.paste(glow, (int(x - 120), int(y - 120)), glow)
        d = ImageDraw.Draw(img)
        d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(255, 196, 110) if not dim else (160, 120, 70))
        d.ellipse([x - 34, y - 34, x + 34, y + 34], outline=lc, width=2)
        d.text((x + 56, y - 56), c.upper(), font=font("cond", 66, "Medium"), fill=BONE if not dim else (130, 124, 112))
        d.text((x + 58, y + 22), CITY_COORD[c], font=font("mono", 28), fill=(130, 140, 150))
        if c in counts:
            d.text((x + 58, y + 62), f"{counts[c]} REGISTER ENTRIES", font=font("cond", 30, "Light"), fill=AMBER)
    return img


def draw_timeline(v, state, ctx):
    img = dark_bg(8, (10, 11, 16), (30, 26, 22)).copy()
    d = ImageDraw.Draw(img)
    y = CH * 0.52
    x0, x1 = 160, CW - 160
    d.line([(x0, y), (x1, y)], fill=(110, 100, 90), width=3)
    d.text((x0, 150), "CHECK-INS  vs.  DISAPPEARANCES", font=font("cond", 76, "Medium"), fill=BONE)
    d.text((x0, 252), "each within 48 hours", font=font("type", 48), fill=(170, 150, 120))
    pts = np.linspace(x0 + 80, x1 - 80, 7)
    gone = {1: "BANKER", 3: "ACCOUNTANT", 5: "CONSULTANT"}
    shown = min(state, 7)
    for i in range(shown):
        x = pts[i]
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=AMBER)
        d.text((x, y - 70), DATES[i], font=font("cond", 44, "Light"), fill=(200, 190, 170), anchor="mm")
        d.text((x, y - 130), NAMES[i].split()[0].upper(), font=font("cond", 42, "Medium"), fill=(150, 140, 125), anchor="mm")
        if i in gone:
            gx = x + 90
            d.line([(x, y + 26), (x, y + 60), (gx, y + 60), (gx, y + 26)], fill=(120, 110, 100), width=2)
            d.text(((x + gx) / 2, y + 90), "≤48h", font=font("mono", 34), fill=(150, 140, 125), anchor="mm")
            d.rectangle([gx - 11, y - 11, gx + 11, y + 11], fill=(190, 36, 40))
            d.text((gx, y + 170), gone[i], font=font("cond", 56, "Bold"), fill=(210, 60, 60), anchor="mm")
            d.text((gx, y + 236), "GONE", font=font("type", 44), fill=(170, 60, 60), anchor="mm")
    return img


def _index_card(text, w=520, h=300, seed=0, red=False):
    c = paper(w, h, seed, base=(232, 226, 206), age=0.6)
    d = ImageDraw.Draw(c)
    d.line([(24, 70), (w - 24, 70)], fill=(200, 90, 90), width=2)
    for k in range(1, 5):
        d.line([(24, 70 + k * 46), (w - 24, 70 + k * 46)], fill=(170, 190, 210), width=1)
    lines = text.split("\n")
    d.text((w / 2, 40), lines[0], font=font("cond", 44, "Bold"), fill=(150, 26, 30) if red else (24, 24, 30), anchor="mm")
    for k, l in enumerate(lines[1:]):
        d.text((w / 2, 130 + k * 50), l, font=font("type", 38), fill=(40, 40, 50), anchor="mm")
    return c


def draw_board(v, state, ctx):
    # cork board
    n = np.asarray(_noise(CW, CH, 91, 2, 0.8), np.float32) / 255
    arr = np.array([86, 62, 40], np.float32)[None, None] * (0.7 + 0.5 * n[..., None])
    img = light_pool(Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)), CW / 2, CH / 2, CW * 0.65, 0.95).convert("RGBA")
    cards = v.get("cards", [])
    pos = [(CW * 0.2, CH * 0.26), (CW * 0.8, CH * 0.26), (CW * 0.5, CH * 0.8)]
    center = (CW * 0.5, CH * 0.42)
    shown = state if not ctx.get("final") else 99
    pins = []
    d = ImageDraw.Draw(img)
    if shown > len(cards):
        for k in range(len(cards)):
            d.line([pos[k], center], fill=(170, 24, 28), width=5)
    for k, text in enumerate(cards[:shown]):
        c = _index_card(text, seed=k + 3)
        x, y = pos[k]
        shadowed_paste(img, c, (x - 260, y - 150), angle=[-4, 3, -2][k % 3], shadow=16, offset=(10, 14))
        pins.append((x, y - 120))
    if shown > len(cards):
        c = _index_card(v.get("center", ""), 640, 330, seed=17, red=True)
        shadowed_paste(img, c, (center[0] - 320, center[1] - 165), angle=1.5, shadow=18)
        pins.append((center[0], center[1] - 130))
    d = ImageDraw.Draw(img)
    for x, y in pins:
        d.ellipse([x - 15, y - 15, x + 15, y + 15], fill=(190, 30, 30))
        d.ellipse([x - 6, y - 9, x + 2, y - 2], fill=(255, 140, 140))
    return img.convert("RGB")


def draw_quote(v, state, ctx):
    img = dark_bg(12, (8, 9, 13), (26, 22, 20)).copy()
    d = ImageDraw.Draw(img)
    text = v["text"]
    final = v.get("final")
    f = font("serif", 96 if not final else 84, "Regular")
    lines = balanced_wrap(d, text, f, CW * 0.66)
    words_total = len(text.split())
    shown_words = words_total if ctx.get("final_state") else min(state, words_total)
    lh = int(f.size * 1.35)
    y = CH / 2 - lh * len(lines) / 2 - (40 if final else 0)
    count = 0
    for line in lines:
        ws = line.split()
        lw = d.textlength(line, font=f)
        x = CW / 2 - lw / 2
        for w in ws:
            col = BONE if count < shown_words else (34, 34, 38)
            d.text((x, y), w, font=f, fill=col)
            x += d.textlength(w + " ", font=f)
            count += 1
        y += lh
    if final and shown_words >= words_total:
        d.line([(CW / 2 - 120, y + 50), (CW / 2 + 120, y + 50)], fill=AMBER, width=2)
        spaced(d, (CW / 2, y + 86), "THE EIGHTH NAME", font("cond", 40, "Light"), AMBER, 14, "ma")
    return img


def _skyline(w, h, seed, lit=0.06):
    rng = np.random.default_rng(seed)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 0
    while x < w:
        bw = rng.integers(70, 220)
        bh = rng.integers(int(h * 0.25), int(h * 0.85))
        top = h - bh
        d.rectangle([x, top, x + bw, h], fill=(10, 12, 18, 255))
        for wy in range(top + 20, h - 10, 34):
            for wx in range(x + 12, x + bw - 16, 28):
                if rng.random() < lit:
                    c = (230, 180, 100) if rng.random() < 0.8 else (170, 200, 230)
                    d.rectangle([wx, wy, wx + 12, wy + 16], fill=c + (int(rng.uniform(120, 230)),))
        x += bw + rng.integers(0, 14)
    return im


def draw_location(v, state, ctx):
    img = dark_bg(14, (10, 14, 22), (30, 36, 46), 0.5, 0.7).copy().convert("RGBA")
    sky = _skyline(CW, int(CH * 0.62), 3 + len(v.get("city", "")), 0.07)
    img.alpha_composite(sky, (0, CH - sky.size[1]))
    fog = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    yy = np.linspace(0, 1, CH, dtype=np.float32)[:, None]
    fa = (np.clip((yy - 0.55) / 0.45, 0, 1) * 120).astype(np.uint8)
    fog_arr = np.zeros((CH, CW, 4), np.uint8)
    fog_arr[..., :3] = (40, 46, 58)
    fog_arr[..., 3] = np.repeat(fa, CW, axis=1)
    img.alpha_composite(Image.fromarray(fog_arr, "RGBA"))
    d = ImageDraw.Draw(img)
    city = v.get("city", "")
    spaced(d, (CW / 2, CH * 0.24), city, font("cond", 190, "Bold"), BONE, 34, "ma")
    d.line([(CW / 2 - 260, CH * 0.24 + 250), (CW / 2 + 260, CH * 0.24 + 250)], fill=AMBER, width=3)
    spaced(d, (CW / 2, CH * 0.24 + 280), v.get("sub", ""), font("cond", 42, "Light"), (200, 190, 170), 10, "ma")
    d.text((CW / 2, CH * 0.24 + 350), v.get("coords", ""), font=font("mono", 32), fill=(140, 150, 160), anchor="ma")
    return img.convert("RGB")


def draw_interior(v, state, ctx):
    variant = v.get("variant", "apartment")
    img = dark_bg(17, (12, 13, 18), (22, 20, 18), 0.5, 0.5).copy().convert("RGBA")
    d = ImageDraw.Draw(img)
    floor_y = int(CH * 0.78)
    d.rectangle([0, floor_y, CW, CH], fill=(16, 14, 13, 255))
    if variant == "storage":
        for k, x in enumerate(range(80, CW, 420)):
            d.rectangle([x, 160, x + 22, floor_y], fill=(30, 30, 34, 255))
            d.rectangle([x + 300, 160, x + 322, floor_y], fill=(30, 30, 34, 255))
            for sy in range(260, floor_y, 210):
                d.rectangle([x, sy, x + 322, sy + 14], fill=(36, 36, 40, 255))
                rng = random.Random(k * 31 + sy)
                bx = x + 30
                while bx < x + 290:
                    bw = rng.randint(70, 130)
                    bh = rng.randint(70, 160)
                    d.rectangle([bx, sy - bh, bx + bw, sy], fill=(rng.randint(70, 95), rng.randint(52, 66), 40, 255))
                    bx += bw + 8
        bulb = rgba(900, 900)
        ImageDraw.Draw(bulb).ellipse([300, 300, 600, 600], fill=(255, 200, 120, 160))
        bulb = bulb.filter(ImageFilter.GaussianBlur(120))
        img.alpha_composite(bulb, (CW // 2 - 450, -120))
        d = ImageDraw.Draw(img)
        d.line([(CW // 2, 0), (CW // 2, 300)], fill=(20, 20, 20, 255), width=4)
        d.ellipse([CW // 2 - 22, 296, CW // 2 + 22, 344], fill=(255, 226, 170, 255))
    else:
        # window
        wx, wy, ww, wh = (int(CW * 0.56), 150, 700, 720) if variant != "malik" else (int(CW * 0.62), 130, 600, 600)
        outside = Image.new("RGBA", (ww, wh), (24, 30, 44, 255))
        sky = _skyline(ww, int(wh * 0.7), 9, 0.10)
        outside.alpha_composite(sky, (0, wh - sky.size[1]))
        street = rgba(ww, wh)
        ImageDraw.Draw(street).ellipse([ww * 0.1, wh * 0.4, ww * 0.9, wh * 1.3], fill=(255, 150, 60, 90))
        outside.alpha_composite(street.filter(ImageFilter.GaussianBlur(80)))
        img.alpha_composite(outside, (wx, wy))
        d = ImageDraw.Draw(img)
        d.rectangle([wx - 20, wy - 20, wx + ww + 20, wy + wh + 20], outline=(26, 24, 22, 255), width=34)
        d.line([(wx + ww // 2, wy), (wx + ww // 2, wy + wh)], fill=(26, 24, 22, 255), width=18)
        d.line([(wx, wy + wh // 2), (wx + ww, wy + wh // 2)], fill=(26, 24, 22, 255), width=18)
        if variant == "malik":
            for by in range(wy, wy + wh, 38):
                d.rectangle([wx, by, wx + ww, by + 18], fill=(20, 18, 16, 235))
        # light spill on floor
        spill = rgba(CW, CH)
        ImageDraw.Draw(spill).polygon([(wx, floor_y), (wx + ww, floor_y), (wx + ww + 300, CH), (wx - 400, CH)],
                                      fill=(120, 110, 120, 50))
        img.alpha_composite(spill.filter(ImageFilter.GaussianBlur(30)))
        d = ImageDraw.Draw(img)
        if variant == "guesthouse":
            d.rectangle([140, floor_y - 260, 900, floor_y], fill=(26, 22, 22, 255))       # bed
            d.rectangle([140, floor_y - 300, 300, floor_y - 200], fill=(40, 36, 34, 255))
            d.rectangle([1000, 220, 1240, 560], outline=(80, 74, 66, 255), width=10)      # mirror
            d.rectangle([1010, 230, 1230, 550], fill=(32, 36, 44, 255))
        if variant in ("apartment", "malik"):
            tx = int(CW * 0.18)
            d.rectangle([tx, floor_y - 300, tx + 720, floor_y - 270], fill=(40, 30, 24, 255))    # table
            for lx in (tx + 30, tx + 670):
                d.rectangle([lx, floor_y - 270, lx + 20, floor_y + 40], fill=(30, 22, 18, 255))
            if variant == "apartment":
                cx = tx + 820
                d.rectangle([cx, floor_y - 210, cx + 140, floor_y - 190], fill=(34, 26, 20, 255))  # chair
                d.rectangle([cx + 120, floor_y - 420, cx + 140, floor_y + 40], fill=(34, 26, 20, 255))
                d.rectangle([cx + 6, floor_y - 190, cx + 22, floor_y + 40], fill=(34, 26, 20, 255))
            lamp_x = tx + 120
            d.line([(lamp_x, floor_y - 300), (lamp_x + 40, floor_y - 470), (lamp_x + 120, floor_y - 520)],
                   fill=(50, 46, 40, 255), width=8)
            d.polygon([(lamp_x + 80, floor_y - 560), (lamp_x + 190, floor_y - 500), (lamp_x + 150, floor_y - 460),
                       (lamp_x + 60, floor_y - 510)], fill=(60, 54, 44, 255))
            glow = rgba(1000, 800)
            ImageDraw.Draw(glow).ellipse([250, 250, 750, 600], fill=(255, 196, 120, 120))
            img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90)), (lamp_x - 380, floor_y - 820))
            d = ImageDraw.Draw(img)
            if v.get("tea"):
                for k, cx2 in enumerate((tx + 300, tx + 470)):
                    d.ellipse([cx2 - 60, floor_y - 312, cx2 + 60, floor_y - 288], fill=(200, 194, 180, 255))
                    d.rounded_rectangle([cx2 - 46, floor_y - 380, cx2 + 46, floor_y - 300], radius=12, fill=(220, 214, 200, 255))
                    d.ellipse([cx2 - 46, floor_y - 392, cx2 + 46, floor_y - 368], fill=(120, 70, 40, 255))
                    d.arc([cx2 + 30, floor_y - 370, cx2 + 76, floor_y - 320], -90, 90, fill=(220, 214, 200, 255), width=8)
        fig = v.get("figure")
        if fig:
            fl = rgba(CW, CH)
            fd = ImageDraw.Draw(fl)
            fx = wx + ww * (0.22 if fig == "window" else 0.3)
            silhouette(fd, fx, floor_y + 40, 760, (6, 6, 8, 255), "woman", hair=2, lean=0.2 if fig == "turned" else 0)
            rim = fl.filter(ImageFilter.GaussianBlur(5))
            rim_arr = np.asarray(rim).copy()
            rim_arr[..., :3] = (150, 160, 190)
            rim_arr[..., 3] = (rim_arr[..., 3] * 0.35).astype(np.uint8)
            img.alpha_composite(Image.fromarray(rim_arr), (6, -4))
            img.alpha_composite(fl)
    d = ImageDraw.Draw(img)
    label = v.get("label")
    if label:
        d.rectangle([90, CH - 190, 110 + d.textlength(label, font=font("mono", 34)) + 20, CH - 130], fill=(0, 0, 0, 150))
        d.text((110, CH - 180), label, font=font("mono", 34), fill=(210, 200, 180))
    return img.convert("RGB")


def draw_envelope(v, state, ctx):
    img = light_pool(wood(CW, CH, 51, (44, 30, 22)), CW * 0.5, CH * 0.5, CW * 0.55).convert("RGBA")
    ew, eh = 1100, 680
    env = paper(ew, eh, 71, base=(206, 186, 146), age=1.6).convert("RGBA")
    d = ImageDraw.Draw(env)
    d.line([(0, 0), (ew / 2, eh * 0.55), (ew, 0)], fill=(150, 128, 94), width=4)
    d.line([(0, eh), (ew * 0.42, eh * 0.5)], fill=(170, 150, 112), width=3)
    d.line([(ew, eh), (ew * 0.58, eh * 0.5)], fill=(170, 150, 112), width=3)
    d.text((ew * 0.5, eh * 0.78), "Room 4", font=font("hand", 64), fill=INK, anchor="mm")
    photo = paper(560, 380, 72, base=(214, 206, 186)).convert("RGBA")
    shadowed_paste(img, photo, (CW / 2 - 120, CH / 2 - 380), angle=6, shadow=14)
    shadowed_paste(img, env, (CW / 2 - ew / 2, CH / 2 - eh / 2 + 60), angle=-3, shadow=30)
    return img.convert("RGB")


def _station_photo(w, h, seed=0, focus_apart=False, label=None):
    """Backlit vintage photo: 7 faceless silhouettes outside a station."""
    ph = Image.new("RGB", (w, h), (200, 186, 160))
    d = ImageDraw.Draw(ph)
    # sky gradient
    for y in range(h):
        k = y / h
        d.line([(0, y), (w, y)], fill=(int(226 - 40 * k), int(214 - 44 * k), int(188 - 50 * k)))
    # station facade
    fy = int(h * 0.22)
    d.rectangle([w * 0.06, fy, w * 0.94, h * 0.86], fill=(150, 132, 108))
    for k in range(5):
        ax = w * (0.14 + k * 0.17)
        d.rectangle([ax, h * 0.42, ax + w * 0.1, h * 0.86], fill=(96, 84, 70))
        d.ellipse([ax, h * 0.36, ax + w * 0.1, h * 0.48], fill=(96, 84, 70))
    d.rectangle([w * 0.4, fy - h * 0.12, w * 0.6, fy], fill=(140, 122, 100))
    d.ellipse([w * 0.47, fy - h * 0.1, w * 0.53, fy - h * 0.02], fill=(220, 210, 186), outline=(80, 70, 60), width=3)
    d.text((w * 0.5, fy + h * 0.06), "CENTRAL STATION", font=font("serif", int(h * 0.045), "Bold"), fill=(70, 60, 50), anchor="mm")
    d.rectangle([0, h * 0.86, w, h], fill=(120, 108, 92))
    # people
    base = h * 0.96
    xs = [0.16, 0.26, 0.355, 0.45, 0.545, 0.64, 0.86]
    hs = [0.62, 0.58, 0.64, 0.56, 0.6, 0.59, 0.6]
    hair = [0, 1, 2, 0, 1, 0, 2]
    for i, (x, hh) in enumerate(zip(xs, hs)):
        silhouette(d, x * w, base, hh * h, (34, 28, 24), "woman", hair=hair[i], holding=(i == 6))
    arr = np.asarray(ph, np.float32)
    # sepia + fade + scratches
    gray = arr.mean(axis=2, keepdims=True)
    arr = gray * np.array([1.08, 0.96, 0.78], np.float32)[None, None] * 0.92 + 18
    n = np.asarray(_noise(w, h, seed + 90, 1), np.float32)[..., None] / 255 - 0.5
    arr += n * 26
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = 1 - 0.5 * (((xx - w / 2) / w) ** 2 + ((yy - h / 2) / h) ** 2) * 2.2
    arr *= v[..., None]
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(out)
    rng = random.Random(seed)
    for _ in range(14):
        x = rng.uniform(0, w)
        d.line([(x, rng.uniform(0, h * 0.3)), (x + rng.uniform(-20, 20), rng.uniform(h * 0.5, h))], fill=(236, 226, 206), width=1)
    if focus_apart:
        cx, cy = 0.86 * w, base - 0.36 * h
        d.ellipse([cx - w * 0.07, cy - h * 0.38, cx + w * 0.07, cy + h * 0.38], outline=(176, 30, 34), width=6)
        if label:
            d.text((cx - w * 0.07, cy + h * 0.38 - 8), label, font=font("hand3", int(h * 0.07), "Bold"), fill=(176, 30, 34), anchor="ra")
    return out


def _two_men_photo(w, h, seed=0):
    ph = Image.new("RGB", (w, h), (200, 190, 170))
    d = ImageDraw.Draw(ph)
    for y in range(h):
        k = y / h
        d.line([(0, y), (w, y)], fill=(int(220 - 50 * k), int(210 - 52 * k), int(190 - 56 * k)))
    d.rectangle([w * 0.04, h * 0.18, w * 0.96, h * 0.88], fill=(140, 128, 110))
    for k in range(6):
        cx = w * (0.1 + k * 0.16)
        d.rectangle([cx, h * 0.24, cx + w * 0.05, h * 0.88], fill=(170, 158, 138))
    d.rectangle([0, h * 0.88, w, h], fill=(110, 100, 88))
    silhouette(d, w * 0.4, h * 0.97, h * 0.7, (30, 26, 24), "man")
    silhouette(d, w * 0.6, h * 0.97, h * 0.72, (30, 26, 24), "man")
    d.line([(w * 0.44, h * 0.6), (w * 0.56, h * 0.6)], fill=(30, 26, 24), width=int(h * 0.03))
    arr = np.asarray(ph, np.float32)
    gray = arr.mean(axis=2, keepdims=True)
    arr = gray * np.array([1.06, 0.97, 0.82], np.float32)[None, None] + 10
    arr += (np.asarray(_noise(w, h, seed + 7, 1), np.float32)[..., None] / 255 - 0.5) * 24
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def _photo_on_table(inner: Image.Image, back_text=None, seed=0, dim=False):
    img = light_pool(wood(CW, CH, 61 + seed, (38, 28, 22)), CW * 0.5, CH * 0.5, CW * 0.6,
                     0.7 if dim else 0.95).convert("RGBA")
    pw, ph = 1360, 940
    frame = paper(pw, ph, 81 + seed, base=(232, 226, 210), age=0.9)
    if back_text is None:
        frame.paste(inner.resize((pw - 80, ph - 80)), (40, 40))
    else:
        d = ImageDraw.Draw(frame)
        f = font("hand", 76)
        lines = back_text.split("\n")
        y = ph / 2 - len(lines) * 60
        for l in lines:
            d.text((pw / 2, y), l, font=f, fill=INK, anchor="ma")
            y += 120
    shadowed_paste(img, frame, (CW / 2 - pw / 2, CH / 2 - ph / 2), angle=-2.5 if back_text is None else 2.0, shadow=30)
    return img.convert("RGB")


def draw_photo(v, state, ctx):
    if v.get("side") == "back":
        return _photo_on_table(None, v.get("text", ""), seed=1)
    inner = _station_photo(1280, 860, 4, focus_apart=v.get("focus") == "apart", label=v.get("label"))
    return _photo_on_table(inner, dim=v.get("dim", False))


def draw_photo2(v, state, ctx):
    if v.get("side") == "back":
        return _photo_on_table(None, v.get("text", ""), seed=2)
    return _photo_on_table(_two_men_photo(1280, 860, 9), seed=2)


def draw_accesslog(v, state, ctx):
    img = dark_bg(19, (9, 11, 14), (20, 26, 24)).copy()
    sw, sh = 1500, 1000
    sheet = paper(sw, sh, 91, base=(228, 226, 218), age=0.5)
    d = ImageDraw.Draw(sheet)
    d.text((70, 60), "SECURE-STORE · ACCESS LOG", font=font("monob", 52), fill=(30, 30, 34))
    d.text((70, 130), "UNIT 117    PERIOD: LAST 30 DAYS", font=font("mono", 34), fill=(80, 80, 86))
    d.line([(70, 190), (sw - 70, 190)], fill=(30, 30, 30), width=3)
    rows = [("02 Nov", "21:14", "KEYPAD"), ("06 Nov", "22:40", "KEYPAD"), ("11 Nov", "20:05", "KEYPAD"),
            ("17 Nov", "23:31", "KEYPAD"), ("24 Nov", "21:58", "KEYPAD"), ("30 Nov", "22:12", "KEYPAD"),
            ("06 Dec", "01:47", "KEYPAD")]
    reveal = state >= 4
    for i, (dt, tm, mth) in enumerate(rows):
        y = 230 + i * 100
        d.text((80, y), dt, font=font("mono", 40), fill=(30, 30, 34))
        d.text((330, y), tm, font=font("mono", 40), fill=(30, 30, 34))
        d.text((540, y), mth, font=font("mono", 40), fill=(30, 30, 34))
        if reveal:
            d.text((860, y), "MALIK, D. (RETD.)", font=font("monob", 40), fill=(170, 30, 34))
        else:
            d.rectangle([860, y + 4, 1300, y + 44], fill=(20, 20, 22))
    if reveal:
        d.rectangle([840, 216, sw - 70, 230 + 7 * 100 - 20], outline=(170, 30, 34), width=5)
    sheet = sheet.convert("RGBA")
    out = img.convert("RGBA")
    shadowed_paste(out, sheet, (CW / 2 - sw / 2, CH / 2 - sh / 2), angle=-1, shadow=26)
    return out.convert("RGB")


def draw_memory(v, state, ctx):
    img = dark_bg(23, (8, 10, 14), (18, 22, 30)).copy().convert("RGBA")
    # micro-SD card
    cw, ch = 440, 600
    card = rgba(cw, ch)
    cd = ImageDraw.Draw(card)
    cd.polygon([(0, 0), (cw * 0.62, 0), (cw * 0.68, 60), (cw, 60), (cw, ch), (0, ch)], fill=(26, 26, 30, 255))
    for k in range(8):
        x = 30 + k * 34
        cd.rounded_rectangle([x, 20, x + 22, 120], radius=4, fill=(206, 166, 80, 255))
    cd.text((cw / 2, ch * 0.6), "64GB", font=font("cond", 96, "Bold"), fill=(220, 220, 226, 255), anchor="mm")
    cd.text((cw / 2, ch * 0.78), "EVIDENCE", font=font("cond", 40, "Light"), fill=(150, 150, 160, 255), anchor="mm")
    glow = rgba(1000, 1100)
    ImageDraw.Draw(glow).ellipse([250, 250, 750, 850], fill=(80, 130, 200, 110))
    img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(110)), (20, 60))
    shadowed_paste(img, card, (300, 300), angle=-10, shadow=24)
    d = ImageDraw.Draw(img)
    x, y = 1000, 300
    d.text((x, y - 90), "/EVIDENCE", font=font("monob", 48), fill=(180, 210, 190))
    items = ["MERIDIAN_RECORDS/", "PAYMENT_TRAILS/", "RECORDINGS/", "  malik_sethi_2014.wav",
             "  closure_meeting.wav", "WITNESS_LEDGER.pdf"]
    for i, it in enumerate(items[: max(state, 1) * 2]):
        d.text((x, y + i * 80), it, font=font("mono", 44), fill=(150, 190, 165))
    return img.convert("RGB")


def draw_headlines(v, state, ctx):
    img = dark_bg(29, (12, 12, 14), (30, 28, 24)).copy().convert("RGBA")
    pw, ph = 1600, 1080
    pg = paper(pw, ph, 101, base=(226, 222, 210), age=0.6)
    d = ImageDraw.Draw(pg)
    d.text((pw / 2, 70), "THE MORNING LEDGER", font=font("serif", 92, "Black"), fill=(20, 20, 22), anchor="ma")
    d.line([(60, 190), (pw - 60, 190)], fill=(20, 20, 20), width=4)
    d.text((pw / 2, 204), "BENGALURU EDITION  ·  A WORK OF FICTION", font=font("cond", 30, "Medium"), fill=(60, 60, 60), anchor="ma")
    d.line([(60, 250), (pw - 60, 250)], fill=(20, 20, 20), width=2)
    items = v.get("items", [])
    shown = len(items) if ctx.get("final") else min(state, len(items))
    y = 290
    for i, h in enumerate(items[:shown]):
        f = font("serif", 76 if i == 0 else 54, "Bold")
        for line in wrap(d, h, f, pw - 160):
            d.text((80, y), line, font=f, fill=(18, 18, 20))
            y += int(f.size * 1.15)
        y += 20
        for k in range(3 if i == 0 else 2):
            d.rectangle([80, y + k * 26, pw - 80 - (k * 140) % 400, y + k * 26 + 10], fill=(150, 148, 140))
        y += 110
    pg = pg.convert("RGBA")
    shadowed_paste(img, pg, (CW / 2 - pw / 2, CH / 2 - ph / 2 + 10), angle=1.5, shadow=30)
    return img.convert("RGB")


DRAWERS = {k[5:]: v for k, v in globals().items() if k.startswith("draw_")}


def reveal_steps(v: dict) -> tuple[str, int]:
    """How a plate animates: ('time', n) evenly over its shot or ('lines', n) per line."""
    k = v["kind"]
    if k == "register":
        if v.get("reveal") == "progressive":
            return "time", 8
        if v.get("eighth"):
            return "time", 6
        return "none", 1
    return {"namelist": ("lines", 8), "dossier": ("time", 10), "timeline": ("time", 8),
            "board": ("lines", 5), "quote": ("words", 99), "headlines": ("time", 4),
            "accesslog": ("lines", 4), "memory": ("lines", 4)}.get(k, ("none", 1))


def render_plate(v: dict, state: int, ctx: dict | None = None) -> np.ndarray:
    img = DRAWERS[v["kind"]](v, state, ctx or {})
    if img.size != (CW, CH):
        img = img.resize((CW, CH))
    return np.asarray(img.convert("RGB"))
