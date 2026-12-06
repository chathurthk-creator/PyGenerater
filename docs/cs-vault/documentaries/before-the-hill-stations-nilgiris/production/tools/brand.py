#!/usr/bin/env python3
"""
CS VAULT DARK FILES identity, drawn into the film frame by frame (imported by render.py and score.py).

  logo_intro(t)      animated CS VAULT winged-shield logo, LOGO_SEC long
  headphones(t)      "For the best experience, wear headphones."  HEADPHONES_SEC long
  series_card(t)     CS VAULT DARK FILES · EPISODE 01 · title, after the cold open
  outro(t)           the logo animation again, then it settles above CS VAULT DARK FILES / MORE FROM THE VAULT / subscribe
  chapter_type(k)    time at which letter k of a chapter title is typed (shared with the sound design)

The logo is the official logo frame (CS_Vault_logo_frame.png), used as is: no redrawing, recolouring or
non-uniform scaling. All animation is light and camera: an exposure reveal (bright metal first), a horizontal
light streak, a specular sweep and bloom confined to the gold, the lettering and the wing feathers, a slow
uniform push-in, and drifting light motes in front for depth.
"""
import math, os
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
REPO = os.path.abspath(os.path.join(ROOT, "..", "..", "..", "..", ".."))
LOGO = os.path.join(REPO, "docs/cs-vault/mystery-stories/nobody-answered-for-41-days/video/assets/branding/CS_Vault_logo_frame.png")
W, H, FPS = 1920, 1080, 30

LOGO_SEC = 4.6          # intro logo animation
HEADPHONES_SEC = 3.6    # message readable for ~3 s between fades
SERIES_SEC = 6.0        # series title card after the hook
OUTRO_SEC = 12.0        # logo again, then the end screen

# logo animation landmarks (seconds into the animation; the sound design hits the same marks)
T_STREAK, T_IMPACT, T_SWEEP0, T_SWEEP1 = 0.55, 1.25, 2.0, 3.1

GOLD = (226, 178, 74)
ICE = (172, 206, 236)
PAPER = (233, 225, 207)
DIM = (150, 160, 170)

FONT = {
    "serif_b": "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf",
    "serif_i": "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf",
    "sans_l": "/usr/share/fonts/opentype/inter/Inter-Light.otf",
    "sans": "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
    "sans_m": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
    "sans_sb": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
}


@lru_cache(maxsize=64)
def font(name, size):
    return ImageFont.truetype(FONT[name], size)


def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3


def bump(t, t0, rise, fall):
    if t < t0 - rise or t > t0 + fall: return 0.0
    return ease((t - t0 + rise) / rise) if t < t0 else 1 - ease((t - t0) / fall)


# ----------------------------------------------------------------------------- logo layers (computed once)
@lru_cache(maxsize=1)
def layers():
    a = np.asarray(Image.open(LOGO).convert("RGB")).astype(np.float32) / 255.0
    assert a.shape == (H, W, 3), "logo frame must be 1920x1080"
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx = a.max(2)
    gold = (r > 0.45) & (g > 0.30) & (b < 0.6 * r)
    feathers = (b > 0.6) & (mx > 0.55) & (g > 0.45)
    y, x = np.mgrid[0:H, 0:W]
    win = np.exp(-(((x - W / 2) / (W * 0.36)) ** 2 + ((y - H * 0.47) / (H * 0.5)) ** 2) ** 2)
    m = Image.fromarray(((gold | feathers) * win * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3))
    mask = np.asarray(m).astype(np.float32) / 255.0
    lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    lum_s = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))).astype(np.float32) / 255.0
    hl = a * np.clip((lum - 0.5) / 0.4, 0, 1)[..., None] * mask[..., None]
    def blur(arr, rad):
        im = Image.fromarray((arr * 255).clip(0, 255).astype(np.uint8)).resize((W // 4, H // 4), Image.BILINEAR)
        im = im.filter(ImageFilter.GaussianBlur(rad / 4)).resize((W, H), Image.BILINEAR)
        return np.asarray(im).astype(np.float32) / 255.0
    bloom = blur(hl, 24) * 0.9 + blur(hl, 80) * 0.6
    return dict(a=a, mask=mask, lum=lum, lum_s=lum_s, bloom=bloom, y=y.astype(np.float32), x=x.astype(np.float32))


def logo_state(t, intensity=1.0):
    """The logo frame (logo space, float 0..1) at time t of the reveal animation."""
    L = layers()
    a = L["a"]
    # exposure reveal: the bright metal and feathers emerge first, the darker field after
    p = ease((t - 0.25) / 1.6)
    v = np.clip((L["lum_s"] + 1.45 * p - 1.0) / 0.35, 0, 1)[..., None]
    out = a * v * (0.12 + 0.88 * p)
    # bloom: a controlled flare at the impact, settling to a gentle glow that breathes slightly
    g = 0.22 + 0.55 * bump(t, T_IMPACT, 0.45, 1.3) + 0.04 * math.sin(t * 2.1)
    out = out + L["bloom"] * g * p * intensity
    # specular sweep across the metal, the lettering and the feathers
    if T_SWEEP0 - 0.2 < t < T_SWEEP1 + 0.4:
        u = (t - T_SWEEP0) / (T_SWEEP1 - T_SWEEP0)
        ang = math.radians(22)
        d = L["x"] * math.cos(ang) + L["y"] * math.sin(ang)
        pos = -300 + u * (W + 900)
        band = np.exp(-((d - pos) / 70.0) ** 2) + 0.35 * np.exp(-((d - pos + 140) / 26.0) ** 2)
        sh = band * L["mask"] * (0.35 + L["lum"]) * 0.6 * intensity
        out = out + sh[..., None] * np.array([1.0, 0.96, 0.86], np.float32)
    # horizontal anamorphic streak through the emblem as the light arrives
    k = bump(t, T_STREAK + 0.35, 0.5, 0.9) * intensity
    if k > 0.01:
        cy = H * 0.805                                         # the logo's own light line under the lettering
        sx = 120 + 1100 * ease((t - 0.1) / 1.0)
        prof = np.exp(-((L["y"][:, :1] - cy) / 3.0) ** 2) * 0.9 + np.exp(-((L["y"][:, :1] - cy) / 22.0) ** 2) * 0.25
        span = np.exp(-((L["x"][:1, :] - W / 2) / sx) ** 2)
        out = out + (prof * span * k)[..., None] * np.array([0.70, 0.88, 1.0], np.float32)
    return np.clip(out, 0, 1)


def camera(img, z, cy=0.5, cx=0.5):
    """Uniform zoom about a centre (never stretches: the crop box keeps 16:9)."""
    bw, bh = W / z, H / z
    x0 = min(max(cx * W - bw / 2, 0), W - bw); y0 = min(max(cy * H - bh / 2, 0), H - bh)
    return img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw, y0 + bh))


@lru_cache(maxsize=1)
def _motes():
    r = np.random.default_rng(42)
    n = 70
    return dict(x=r.uniform(0, W, n), y=r.uniform(0, H, n), z=r.uniform(0.25, 1.0, n), ph=r.uniform(0, 6.3, n),
                gold=r.uniform(0, 1, n) < 0.35)


def motes(img, t, k):
    """Small out-of-focus light motes drifting in front of the logo (nearer ones larger and faster: depth)."""
    if k <= 0.01: return img
    M = _motes()
    lay = Image.new("RGB", (W, H)); d = ImageDraw.Draw(lay)
    for x, y, z, ph, gd in zip(M["x"], M["y"], M["z"], M["ph"], M["gold"]):
        px = (x - 18 * z * t) % W; py = (y - 32 * z * t) % H
        s = 1.2 + 4.2 * z ** 2
        a = k * (0.25 + 0.75 * z) * (0.55 + 0.45 * math.sin(ph + t * 1.7)) * 0.55
        c = GOLD if gd else ICE
        d.ellipse((px - s, py - s, px + s, py + s), fill=tuple(int(ch * a) for ch in c))
    lay = lay.filter(ImageFilter.GaussianBlur(1.6))
    return Image.fromarray(np.clip(np.asarray(img).astype(np.int16) + np.asarray(lay), 0, 255).astype(np.uint8))


def logo_frame_at(t, intensity=1.0):
    a = logo_state(t, intensity)
    im = Image.fromarray((a * 255).astype(np.uint8))
    z = 1.075 - 0.075 * ease_out(t / LOGO_SEC)           # slow uniform push back to the full frame
    im = camera(im, z, cy=0.49 - 0.01 * ease_out(t / LOGO_SEC))
    return motes(im, t, ease((t - 0.6) / 1.2))


def logo_intro(t):
    im = logo_frame_at(t)
    k = 1 - ease((t - (LOGO_SEC - 0.55)) / 0.55)           # dip to black into the headphones card
    return Image.fromarray((np.asarray(im).astype(np.float32) * k).astype(np.uint8)) if k < 1 else im


# ----------------------------------------------------------------------------- cards
@lru_cache(maxsize=1)
def dark_bg():
    rng = np.random.default_rng(11)
    y, x = np.mgrid[0:H, 0:W]
    r = np.hypot((x - W / 2) / W, (y - H / 2) / H)
    base = 15 - 10 * r
    tex = rng.normal(0, 1.0, (H // 4, W // 4))
    tex = np.asarray(Image.fromarray(((tex + 4) * 30).clip(0, 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 30 - 4
    a = np.stack([base + tex, base + 1.5 + tex, base + 3 + tex], -1)        # faintly cool: the Dark Files palette
    return np.clip(a, 0, 255).astype(np.float32)


@lru_cache(maxsize=1)
def contours():
    """Faint 100 m contour lines of the real Nilgiri plateau (open elevation data) for the series card."""
    E = np.load(os.path.join(ROOT, "assets", "graphics", "elev_nilgiri_plateau.npy"))
    lv = np.floor(E / 100.0)
    edge = np.zeros_like(lv, bool)
    edge[1:, :] |= lv[1:, :] != lv[:-1, :]
    edge[:, 1:] |= lv[:, 1:] != lv[:, :-1]
    im = Image.fromarray((edge * 255).astype(np.uint8))
    h, w = edge.shape
    s = max(W / w, H / h) * 1.05
    im = im.resize((int(w * s), int(h * s)), Image.BILINEAR)
    x0, y0 = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(0.8))
    return np.asarray(im).astype(np.float32) / 255.0


def spaced(d, xy, text, fnt, fill, track, anchor="mm"):
    """Letter-spaced text centred on xy."""
    widths = [d.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + track * (len(text) - 1)
    x = xy[0] - total / 2 if anchor == "mm" else xy[0]
    for ch, wd in zip(text, widths):
        d.text((x, xy[1]), ch, font=fnt, fill=fill, anchor="lm")
        x += wd + track
    return total


def fade(c, k):
    return tuple(int(v * k) for v in c)


def headphones(t, dur=HEADPHONES_SEC):
    k = ease((t - 0.15) / 0.55) * (1 - ease((t - (dur - 0.6)) / 0.6))
    im = Image.fromarray(dark_bg().astype(np.uint8)); d = ImageDraw.Draw(im)
    # a simple line-drawn headphone mark
    cx, cy = W / 2, H / 2 - 95
    col = fade(ICE, 0.85 * k)
    d.arc((cx - 46, cy - 50, cx + 46, cy + 42), 200, 340, fill=col, width=4)
    for sx in (-1, 1):
        x = cx + sx * 44
        d.rounded_rectangle((x - 9, cy - 4, x + 9, cy + 34), radius=7, outline=col, width=4)
    rise = 8 * (1 - ease((t - 0.15) / 0.8))
    d.text((W / 2, H / 2 + 20 + rise), "For the best experience, wear headphones.", font=font("serif_i", 54), fill=fade(PAPER, k), anchor="mm")
    d.line((W / 2 - 60 * k, H / 2 + 78, W / 2 + 60 * k, H / 2 + 78), fill=fade(GOLD, 0.7 * k), width=2)
    return im


def series_card(t, dur=SERIES_SEC):
    """CS VAULT DARK FILES / EPISODE 01 / The Land They Refused to Sell / The Forgotten Mystery of the Nilgiris"""
    kin = ease(t / 0.6); kout = 1 - ease((t - (dur - 0.7)) / 0.7)
    bg = dark_bg() + contours()[..., None] * np.array([60, 80, 95], np.float32) * 0.32 * ease((t - 0.2) / 1.5)
    im = Image.fromarray(np.clip(bg * kin * kout, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    k1 = ease((t - 0.3) / 0.8) * kout
    tr = 22 - 10 * ease_out((t - 0.3) / 1.6)                 # the series name tightens as it appears
    spaced(d, (W / 2, H / 2 - 170), "CS VAULT DARK FILES", font("sans_sb", 30), fade(GOLD, k1), tr)
    k2 = ease((t - 0.9) / 0.6) * kout
    d.line((W / 2 - 150 * k2, H / 2 - 125, W / 2 + 150 * k2, H / 2 - 125), fill=fade(GOLD, 0.5 * k2), width=1)
    spaced(d, (W / 2, H / 2 - 92), "EPISODE 01", font("sans_m", 24), fade(ICE, k2), 8)
    k3 = ease((t - 1.45) / 0.9) * kout
    rise = 10 * (1 - ease((t - 1.45) / 1.2))
    d.text((W / 2, H / 2 + 10 + rise), "The Land They Refused to Sell", font=font("serif_b", 92), fill=fade(PAPER, k3), anchor="mm")
    k4 = ease((t - 2.2) / 0.8) * kout
    d.text((W / 2, H / 2 + 100), "The Forgotten Mystery of the Nilgiris", font=font("serif_i", 42), fill=fade(DIM, k4), anchor="mm")
    # a light sheen across the title once it has settled
    if 2.6 < t < 3.8:
        u = (t - 2.6) / 1.2
        a = np.asarray(im).astype(np.float32)
        x = np.arange(W, dtype=np.float32)[None, :]
        band = np.exp(-((x - (W * 0.2 + u * W * 0.6)) / 60.0) ** 2)[..., None]
        yy = np.zeros((H, 1, 1), np.float32); yy[H // 2 - 40:H // 2 + 60] = 1
        lum = a.mean(2, keepdims=True) / 255.0
        a = a + band * yy * np.clip(lum - 0.35, 0, 1) * 160 * np.array([1.0, 0.92, 0.75], np.float32)
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return im


def outro(t, dur=OUTRO_SEC):
    """Animated logo again; it settles upward and the end-screen lines appear below it."""
    st = ease((t - 4.4) / 1.4)                                # 0: full frame, 1: settled
    im = logo_frame_at(min(t, LOGO_SEC + 3.0), intensity=1.0)
    if st > 0:
        sc = 1.0 - 0.42 * st
        a = np.asarray(im).astype(np.float32)
        # feather the frame's edges into black as it shrinks, so no hard rectangle shows; the emblem itself is untouched
        y, x = np.mgrid[0:H, 0:W]
        fe = np.clip(np.minimum.reduce([x / (W * 0.16), (W - x) / (W * 0.16), y / (H * 0.10), (H - y) / (H * 0.10)]), 0, 1) ** 1.2
        a = a * (1 - st + st * fe[..., None])
        small = Image.fromarray(a.astype(np.uint8)).resize((int(W * sc), int(H * sc)), Image.LANCZOS)
        canvas = Image.new("RGB", (W, H))
        cy = H / 2 - (H * 0.15) * st
        canvas.paste(small, (int((W - small.width) / 2), int(cy - small.height / 2)))
        im = canvas
    d = ImageDraw.Draw(im)
    kout = 1 - ease((t - (dur - 1.0)) / 1.0)
    k1 = ease((t - 5.6) / 0.8) * kout
    if k1 > 0.01: spaced(d, (W / 2, H * 0.72), "CS VAULT DARK FILES", font("sans_sb", 34), fade(GOLD, k1), 12)
    k2 = ease((t - 6.3) / 0.8) * kout
    if k2 > 0.01: spaced(d, (W / 2, H * 0.80), "MORE FROM THE VAULT", font("sans_m", 28), fade(PAPER, k2), 6)
    k3 = ease((t - 6.9) / 0.8) * kout
    if k3 > 0.01: d.text((W / 2, H * 0.865), "Subscribe for the next file", font=font("sans_l", 26), fill=fade(DIM, k3), anchor="mm")
    if kout < 1:
        im = Image.fromarray((np.asarray(im).astype(np.float32) * kout).astype(np.uint8))
    return im


# ----------------------------------------------------------------------------- chapter cards: typed titles
TYPE_T0, TYPE_DT = 0.55, 0.075


def chapter_type(k):
    """Time (s into the chapter card) at which letter k of the title appears."""
    return TYPE_T0 + k * TYPE_DT
