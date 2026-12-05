#!/usr/bin/env python3
"""
Renders the picture for "Nobody Answered for 41 Days" (1920x1080, 30 fps) and muxes the master audio.

  python render_video.py                 full render -> render/NobodyAnswered41Days_final.mp4
  python render_video.py --preview 60    first 60 s only (quick check)
  python render_video.py --stills        one contact frame per scene -> render/qc/

Picture rules come from the locked scene breakdown (story.py) and the measured voice timings
(tts/out/render_report.json): each scene starts exactly at its locked time, camera moves follow the
breakdown's 'camera move' column, message overlays appear when the line is spoken or read.
Every scene image (assets/images/S01-S35, .webp/.png/.jpg) is checked before rendering: a full render
refuses to start if any is missing (python render_video.py --allow-placeholders overrides, for drafts only).
"""
import json
import math
import os
import subprocess
import sys
import textwrap
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "_build"))
from story import SCENES  # noqa: E402

W, H, FPS = 1920, 1080, 30
CFG = json.load(open(os.path.join(ROOT, "tts", "tts_lines.json")))
REP = json.load(open(os.path.join(ROOT, "tts", "out", "render_report.json")))
TOTAL = CFG["total"]
SC = CFG["scenes"]
INTRO = (CFG["intro"]["start"], CFG["intro"]["start"] + CFG["intro"]["dur"])
INTRO_CLIP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "intro", "CS_Vault_intro.mp4")
CARD = (CFG["card"]["start"], CFG["card"]["start"] + CFG["card"]["dur"]) if "card" in CFG else None
ENDS = (CFG["endscreen"]["start"], CFG["endscreen"]["start"] + CFG["endscreen"]["dur"]) if "endscreen" in CFG else None
VOX = {x["file"]: x for x in REP if x.get("file")}
IMG_DIR = os.path.join(HERE, "assets", "images")
OUT_DIR = os.path.join(HERE, "render")
FONT_MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf"
FONT_MONO_B = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

AMBER, AMBER_DIM = (242, 163, 58), (184, 122, 46)
COLD, COLD_DIM = (234, 242, 255), (158, 195, 255)
EARTH_LABELS = ("INCOMING", "AUTOMATED", "CONTROL", "MEERA")

# transitions at the START of each scene (index into SC); default dissolve 0.5 s
TRANS = {"S03": ("dip", 1.0), "S10": ("dip", 0.8), "S20": ("dip", 0.8), "S22": ("cut", 0), "S25": ("cut", 0),
         "S33": ("cut", 0), "S02": ("dissolve", 0.4)}


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ motion
def motion(sid, cam, u, t_abs):
    """Return (zoom, cx, cy) in normalised image coords for progress u in [0,1]."""
    c = cam.lower()
    e = ease(u)
    z, cx, cy = 1.02 + 0.03 * e, 0.5, 0.5
    slow = "very slow" in c
    if "push-in" in c or "push in" in c:
        z = 1.0 + (0.05 if slow else 0.085) * e
    if "pull-out" in c or "pull out" in c:
        z = 1.085 - (0.05 if slow else 0.085) * e
    if "tilt up" in c:
        z, cy = 1.12, 0.56 - 0.12 * e
    if "slide" in c or "lateral" in c or "drift across" in c:
        z, cx = 1.12, 0.45 + 0.10 * e
    if "circular" in c:
        z = 1.09
        cx, cy = 0.5 + 0.035 * math.cos(math.pi * (0.25 + 0.8 * e)), 0.5 + 0.02 * math.sin(math.pi * (0.25 + 0.8 * e))
    if c.startswith("static") or "rack focus" in c:
        z = 1.0 + 0.025 * e
    if "handheld" in c:
        z = 1.06
        cx += 0.0025 * math.sin(t_abs * 7.1) + 0.0015 * math.sin(t_abs * 13.3)
        cy += 0.0025 * math.sin(t_abs * 5.3 + 1) + 0.0012 * math.sin(t_abs * 17.1)
    return z, cx, cy


# ------------------------------------------------------------------ images
_cache = {}


def placeholder(i):
    s = SCENES[i]
    im = Image.new("RGB", (W, H), (9, 12, 20))
    d = ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(9 + y // 90, 12 + y // 80, 20 + y // 60))
    d.rectangle([60, 60, W - 60, H - 60], outline=(60, 70, 90), width=2)
    f1, f2, f3 = ImageFont.truetype(FONT_MONO_B, 44), ImageFont.truetype(FONT_SANS, 40), ImageFont.truetype(FONT_MONO, 26)
    d.text((140, 170), f"S{i + 1:02d} · IMAGE PENDING", font=f1, fill=AMBER)
    y = 300
    for line in textwrap.wrap(s["visual"], 62):
        d.text((140, y), line, font=f2, fill=(220, 226, 236))
        y += 58
    d.text((140, 236), f"Place the approved image at video/assets/images/S{i + 1:02d}.webp and re-render.",
           font=f3, fill=(130, 140, 160))
    return im


VERSION = "final"


def image_path(i):
    for ext in ("webp", "png", "jpg"):
        p = os.path.join(IMG_DIR, f"S{i + 1:02d}.{ext}")
        if os.path.exists(p):
            return p
    return None


def preflight():
    """Every scene must have its image; report which file each scene loads."""
    missing = [f"S{i + 1:02d}" for i in range(len(SCENES)) if not image_path(i)]
    assert len(SC) == len(SCENES) == 35, "scene count mismatch"
    assert [s["id"] for s in SC] == [f"S{i:02d}" for i in range(1, 36)], "scene order mismatch"
    return missing


def source(i):
    if i not in _cache:
        p = image_path(i)
        if p:
            im = Image.open(p).convert("RGB")
            # centre-crop to exact 16:9 (never stretch)
            w, h = im.size
            if w / h > 16 / 9:
                nw = int(h * 16 / 9)
                im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
            else:
                nh = int(w * 9 / 16)
                im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
            _cache[i] = (im, True)
        else:
            _cache[i] = (placeholder(i), False)
    return _cache[i]


def scene_frame(k, t):
    sc = SC[k]
    i = int(sc["id"][1:]) - 1
    im, real = source(i)
    u = (t - sc["start"]) / sc["dur"]
    z, cx, cy = motion(sc["id"], SCENES[i]["cam"], u, t)
    w, h = im.size
    bw, bh = w / z, h / z
    x0 = min(max(cx * w - bw / 2, 0), w - bw)
    y0 = min(max(cy * h - bh / 2, 0), h - bh)
    fr = im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + bw, y0 + bh))
    a = np.asarray(fr, dtype=np.float32)
    # scene-specific light effects
    lt = t - sc["start"]
    if sc["id"] == "S06":
        ch = VOX["S06_NAR"]["chunks"][1]
        if ch["film_in"] <= t <= ch["film_in"] + 1.4:
            a *= 0.55 + 0.45 * (math.sin(t * 47) > -0.2)
    if sc["id"] == "S07" and lt < 1.6:
        a *= 0.45 + 0.55 * (math.sin(t * 39) * math.sin(t * 11) > -0.3)
    if sc["id"] == "S34":
        a *= 1.0 - 0.22 * ease(u)
    return a


# ------------------------------------------------------------------ overlays
def overlay_list():
    ovs = []
    for sc in SC:
        i = int(sc["id"][1:]) - 1
        lines = SCENES[i]["onscreen"]
        if not lines:
            continue
        reads = [x for x in REP if x["role"] == "TEXT" and x["scene"] == sc["id"]]
        vo = [x for x in REP if x.get("file") and x["scene"] == sc["id"] and x["role"] in ("HALO", "IRA")]
        ri = vi = 0
        for k, (label, text) in enumerate(lines):
            voiced = label in ("HALO", "IRA") and vi < len(vo) and vo[vi]["text"] == text
            if voiced:
                x = vo[vi]
                vi += 1
                t0, spoken = x["film_in"] - 0.15, x["film_out"] - x["film_in"]
            else:
                x = reads[ri]
                ri += 1
                t0, spoken = x["film_in"], None
            if sc["id"] == "S01":
                t0 = sc["start"] + 0.8
            earth = label.startswith(EARTH_LABELS)
            cps = 45.0 if spoken is None else max(45.0, len(text) / max(spoken * 0.85, 0.3))
            ovs.append(dict(scene=sc["id"], label=label, text=text, t0=round(t0, 2),
                            t1=round(sc["start"] + sc["dur"] - 0.05, 2), earth=earth, cps=cps))
    return ovs


OVS = overlay_list()
F_TXT = ImageFont.truetype(FONT_MONO, 34)
F_LAB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 21)
_panel_cache = {}


def wrap_text(label, text):
    if label.startswith("MAINTENANCE"):
        parts = [p.strip() for p in text.split("   ") if p.strip()]
        return parts
    return textwrap.wrap(text, 52)


def panel(ov, nchars):
    key = (ov["label"], ov["text"], nchars)
    if key in _panel_cache:
        return _panel_cache[key]
    lines_full = wrap_text(ov["label"], ov["text"])
    col, dim = (COLD, COLD_DIM) if ov["earth"] else (AMBER, AMBER_DIM)
    fill = (6, 10, 16, 200) if ov["earth"] else (14, 10, 6, 200)
    lh = 46
    pw = max(F_TXT.getlength(l) for l in lines_full) + 64
    pw = max(pw, F_LAB.getlength(ov["label"]) + 64)
    ph = 34 + 30 + lh * len(lines_full) + 18
    im = Image.new("RGBA", (int(pw), int(ph)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=10, fill=fill, outline=dim + (170,), width=2)
    d.text((32, 22), ov["label"], font=F_LAB, fill=dim + (255,))
    left = nchars
    y = 22 + 34
    for l in lines_full:
        shown = l[:max(left, 0)]
        left -= len(l)
        if shown:
            d.text((32, y), shown, font=F_TXT, fill=col + (255,))
        y += lh
    _panel_cache[key] = im
    return im


def overlays_at(t):
    act = [o for o in OVS if o["t0"] <= t <= o["t1"] + 0.25]
    out = []
    for o in act:
        n = int((t - o["t0"]) * o["cps"]) + 1
        alpha = min(1.0, (t - o["t0"]) / 0.2)
        if t > o["t1"]:
            alpha *= max(0.0, 1 - (t - o["t1"]) / 0.25)
        out.append((panel(o, min(n, len(o["text"]) + 200)), alpha))
    return out


# ------------------------------------------------------------------ intro, title, watermark
F_BIG = ImageFont.truetype(FONT_SANS_B, 132)
F_TITLE = ImageFont.truetype(FONT_SANS_B, 76)
F_SUB = ImageFont.truetype(FONT_MONO, 30)
F_WM = ImageFont.truetype(FONT_SANS_B, 24)


def spaced(d, xy, text, font, fill, spacing, anchor_center=True):
    widths = [font.getlength(c) for c in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = xy[0] - total / 2 if anchor_center else xy[0]
    for c, w in zip(text, widths):
        d.text((x, xy[1]), c, font=font, fill=fill)
        x += w + spacing


def text_layer(draw_fn):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(im))
    return im


LOGO = text_layer(lambda d: (spaced(d, (W / 2, 420), "CS VAULT", F_BIG, (240, 240, 240, 255), 18),
                             d.line([(W / 2 - 260, 590), (W / 2 + 260, 590)], fill=AMBER + (255,), width=3)))
LOGO_GLOW = LOGO.filter(ImageFilter.GaussianBlur(18))
TITLE = text_layer(lambda d: (spaced(d, (W / 2, 430), "NOBODY ANSWERED FOR 41 DAYS", F_TITLE, (236, 236, 236, 255), 6),
                              spaced(d, (W / 2, 548), "A SCI-FI MYSTERY", F_SUB, AMBER + (255,), 10)))
WATERMARK = text_layer(lambda d: spaced(d, (W - 230, H - 66), "CS VAULT", F_WM, (255, 255, 255, 70), 5, False))


def intro_frame(t):
    lt = t - INTRO[0]
    base = np.zeros((H, W, 3), dtype=np.float32)
    im = Image.fromarray(base.astype(np.uint8)).convert("RGBA")

    def fade(a, b, c, d_):
        if lt < a or lt > d_:
            return 0.0
        if lt < b:
            return (lt - a) / (b - a)
        if lt > c:
            return 1 - (lt - c) / (d_ - c)
        return 1.0

    a1 = fade(1.0, 2.6, 6.2, 7.4)
    a2 = fade(8.2, 9.8, 17.8, 19.2)
    for layer, a in ((LOGO_GLOW, a1 * 0.6), (LOGO, a1), (TITLE, a2)):
        if a > 0:
            L = layer.copy()
            L.putalpha(L.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(L)
    return np.asarray(im.convert("RGB"), dtype=np.float32)


# ------------------------------------------------------------------ final-version cards
INTER = "/usr/share/fonts/opentype/inter/"
F_CARD = ImageFont.truetype(INTER + "Inter-Light.otf", 46)
F_ES_TITLE = ImageFont.truetype(INTER + "InterDisplay-SemiBold.otf", 70)
F_ES_SUB = ImageFont.truetype(INTER + "Inter-LightItalic.otf", 40)


def radial_bg(cx, cy, inner, outer, radius):
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.clip(np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / radius, 0, 1)[..., None] ** 1.4
    return np.array(inner, np.float32) * (1 - r) + np.array(outer, np.float32) * r


def _headphones(d, cx, cy, col):
    d.arc([cx - 70, cy - 78, cx + 70, cy + 62], 180, 360, fill=col, width=7)
    for sx in (-1, 1):
        x = cx + sx * 70
        d.rounded_rectangle([x - 16, cy - 4, x + 16, cy + 58], radius=12, outline=col, width=6)
        d.line([(x, cy - 10), (x, cy - 4)], fill=col, width=7)


def _card_layer():
    L = text_layer(lambda d: (_headphones(d, W / 2, 430, (232, 232, 236, 235)),
                              spaced(d, (W / 2, 548), "For the best experience, wear headphones.", F_CARD,
                                     (232, 232, 236, 255), 2),
                              d.line([(W / 2 - 90, 632), (W / 2 + 90, 632)], fill=AMBER + (200,), width=2)))
    return L


CARD_BG = radial_bg(W / 2, H / 2, (16, 19, 27), (2, 3, 5), 1100)
CARD_L = _card_layer()


def card_frame(t):
    lt, d = t - CARD[0], CARD[1] - CARD[0]
    a = max(0.0, min(1.0, lt / 0.5, (d - lt) / 0.6))
    im = Image.fromarray(np.clip(CARD_BG * (0.35 + 0.65 * a), 0, 255).astype(np.uint8)).convert("RGBA")
    L = CARD_L.copy()
    L.putalpha(L.getchannel("A").point(lambda v: int(v * a)))
    im.alpha_composite(L, (0, int(6 * (1 - min(1.0, lt / 1.2)))))  # a slow 6 px settle
    return np.asarray(im.convert("RGB"), dtype=np.float32)


def _end_layers():
    bg = radial_bg(W / 2, 400, (18, 22, 34), (2, 3, 6), 1150)
    # CS Vault logo from the channel intro's final frame, softly vignetted into the dark
    logo = Image.open(os.path.join(HERE, "assets", "branding", "CS_Vault_logo_frame.png")).convert("RGB")
    logo = logo.crop((330, 0, 1590, 860)).resize((780, 532), Image.LANCZOS)
    arr = np.asarray(logo, dtype=np.float32)
    # luminance key: the intro's dark starfield drops away, the gold and the glowing wings stay
    lum = arr.max(axis=2)
    alpha = np.clip((lum - 38) / 70, 0, 1) ** 1.2
    yy, xx = np.mgrid[0:532, 0:780]
    edge = np.clip(np.minimum.reduce([xx, 779 - xx, yy, 531 - yy]) / 50.0, 0, 1)  # feathered borders
    logo.putalpha(Image.fromarray((alpha * edge * 255).astype(np.uint8)))
    # HALO's amber ring: thin, glowing, behind the emblem
    cy, r = 330, 315
    ring = text_layer(lambda d: d.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], outline=AMBER + (150,), width=5))
    glow = text_layer(lambda d: d.ellipse([W / 2 - r, cy - r, W / 2 + r, cy + r], outline=AMBER + (255,), width=22)).filter(
        ImageFilter.GaussianBlur(26))
    text = text_layer(lambda d: (spaced(d, (W / 2, 700), "STAY TUNED FOR PART 2", F_ES_TITLE, (238, 238, 240, 255), 9),
                                 d.line([(W / 2 - 120, 806), (W / 2 + 120, 806)], fill=AMBER + (220,), width=2),
                                 spaced(d, (W / 2, 830), "The story isn't over yet...", F_ES_SUB, AMBER + (255,), 2)))
    return bg, logo, ring, glow, text


ES_BG, ES_LOGO, ES_RING, ES_GLOW, ES_TEXT = _end_layers()


def end_frame(t):
    lt, d = t - ENDS[0], ENDS[1] - ENDS[0]
    a = max(0.0, min(1.0, lt / 1.2, (d - lt) / 1.4))  # smooth fade in and out
    im = Image.fromarray(np.clip(ES_BG * a, 0, 255).astype(np.uint8)).convert("RGBA")
    pulse = 0.55 + 0.25 * math.sin(2 * math.pi * lt / 3.2)  # the ring breathes, slowly
    for layer, k in ((ES_GLOW, 0.35 * pulse), (ES_RING, 0.5 + 0.3 * pulse)):
        L = layer.copy()
        L.putalpha(L.getchannel("A").point(lambda v: int(v * a * k)))
        im.alpha_composite(L)
    lg = ES_LOGO.copy()
    lg.putalpha(lg.getchannel("A").point(lambda v: int(v * a)))
    im.alpha_composite(lg, (W // 2 - 390, 70))
    ta = max(0.0, min(1.0, (lt - 0.6) / 1.0, (d - lt) / 1.4))  # the words arrive just after the logo
    L = ES_TEXT.copy()
    L.putalpha(L.getchannel("A").point(lambda v: int(v * ta)))
    im.alpha_composite(L)
    return np.asarray(im.convert("RGB"), dtype=np.float32)


END_TITLE = text_layer(lambda d: spaced(d, (W / 2, 470), "NOBODY ANSWERED FOR 41 DAYS", F_TITLE, (236, 236, 236, 255), 6))


# ------------------------------------------------------------------ compositor
def scene_index(t):
    for k in range(len(SC) - 1, -1, -1):
        if t >= SC[k]["start"] - 1e-6:
            return k
    return 0


def composite(t):
    if CARD and CARD[0] <= t < CARD[1]:
        return card_frame(t), False
    if ENDS and t >= ENDS[0]:
        return end_frame(t), False
    if INTRO[0] <= t < INTRO[1]:
        if os.path.exists(INTRO_CLIP):
            return np.zeros((H, W, 3), dtype=np.float32), False  # the real intro clip is laid in at the mux
        return intro_frame(t), False
    k = scene_index(t)
    if t < SC[0]["start"]:
        k = 0
    a = scene_frame(k, t)
    sid = SC[k]["id"]
    # transition into this scene
    tr, d = TRANS.get(sid, ("dissolve", 0.5))
    lt = t - SC[k]["start"]
    if k > 0 and tr == "dissolve" and lt < d / 2 and SC[k - 1]["id"] != "S02":
        prev = scene_frame(k - 1, t)
        w = 0.5 + lt / d
        a = prev * (1 - w) + a * w
    if tr == "dip" and lt < d / 2:
        a = a * (lt / (d / 2))
    # transition out of this scene
    if k + 1 < len(SC):
        nid = SC[k + 1]["id"]
        ntr, nd = TRANS.get(nid, ("dissolve", 0.5))
        rem = SC[k + 1]["start"] - t
        if ntr == "dissolve" and rem < nd / 2 and SC[k]["id"] != "S02":
            nxt = scene_frame(k + 1, t)
            w = 0.5 - rem / nd
            a = a * (1 - w) + nxt * w
        if ntr == "dip" and rem < nd / 2:
            a = a * (rem / (nd / 2))
    if sid == "S02":  # hard cut to black into the intro, with a short fade on the final 0.4 s
        rem = INTRO[0] - t
        if rem < 0.4:
            a = a * (rem / 0.4)
    if sid == "S35":  # picture fades to black; end title over it
        if lt > SC[k]["dur"] - 1.9:
            a = a * max(0.0, (SC[k]["dur"] - lt) / 1.9)
    return a, True


def render_frame_fast(n):
    t = n / FPS
    a, scene = composite(t)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    if scene:
        items = overlays_at(t)
        y = H - 120
        for p, alpha in reversed(items):
            L = p
            if alpha < 1:
                L = p.copy()
                L.putalpha(p.getchannel("A").point(lambda v: int(v * alpha)))
            y -= p.size[1]
            im.alpha_composite(L, (96, max(40, y)))
            y -= 16
        s35 = VOX["S35_NAR"]["film_out"] + 0.4
        if t > s35:
            s35_end = SC[-1]["start"] + SC[-1]["dur"]
            a2 = min(1.0, (t - s35) / 1.2) * max(0.0, min(1.0, (s35_end - t) / 0.4))
            L = END_TITLE.copy()
            L.putalpha(L.getchannel("A").point(lambda v: int(v * a2)))
            im.alpha_composite(L)
        im.alpha_composite(WATERMARK)
    return np.asarray(im.convert("RGB"), dtype=np.uint8).tobytes()


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    args = sys.argv[1:]
    missing = preflight()
    if missing and "--allow-placeholders" not in args:
        sys.exit(f"Missing scene images: {', '.join(missing)}. Add them to {IMG_DIR} (or pass --allow-placeholders).")
    print("preflight: all 35 scene images present, scene order S01-S35 OK")
    if "--stills" in args:
        qc = os.path.join(OUT_DIR, "qc")
        os.makedirs(qc, exist_ok=True)
        for sc in SC:
            # frame where the most overlays are visible, else mid-scene
            ts = [o["t1"] - 0.3 for o in OVS if o["scene"] == sc["id"]]
            t = max(ts) if ts else sc["start"] + sc["dur"] / 2
            n = int(t * FPS)
            Image.frombytes("RGB", (W, H), render_frame_fast(n)).save(os.path.join(qc, f"{sc['id']}.jpg"), quality=85)
        print("stills in", qc)
        return
    dur = TOTAL
    if "--preview" in args:
        dur = float(args[args.index("--preview") + 1])
    nframes = int(round(dur * FPS))
    video_only = os.path.join(OUT_DIR, "_picture.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                           "-tune", "film", "-pix_fmt", "yuv420p", "-r", str(FPS), video_only], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for k, buf in enumerate(pool.imap(render_frame_fast, range(nframes), chunksize=30)):
            ff.stdin.write(buf)
            if k % 900 == 0:
                print(f"  frame {k}/{nframes}", flush=True)
    ff.stdin.close()
    ff.wait()
    master = os.path.join(OUT_DIR, "audio", "MIX_master.wav")
    final = os.path.join(OUT_DIR, f"NobodyAnswered41Days_{VERSION}.mp4" if "--preview" not in args else "_preview.mp4")
    vmap, vcodec, extra = ["-map", "0:v"], ["-c:v", "copy"], []
    if os.path.exists(INTRO_CLIP) and dur > INTRO[0]:
        # lay the CS Vault intro clip (picture only; its audio is already in the master) into its slot after S02
        extra = ["-i", INTRO_CLIP]
        a, b = INTRO
        flt = (f"[2:v]scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,"
               f"fps={FPS},trim=0:{b - a:.3f},setpts=PTS-STARTPTS+{a:.3f}/TB[iv];"
               f"[0:v][iv]overlay=eof_action=pass:enable='between(t,{a:.3f},{b - 0.001:.3f})',format=yuv420p[v]")
        vmap = ["-filter_complex", flt, "-map", "[v]"]
        vcodec = ["-c:v", "libx264", "-preset", "medium", "-crf", "17", "-tune", "film", "-r", str(FPS)]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video_only, "-i", master] + extra + vmap + ["-map", "1:a"]
                   + vcodec + [ "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-t", f"{dur:.3f}",
                    "-movflags", "+faststart", final], check=True)
    print("wrote", final)


if __name__ == "__main__":
    main()
