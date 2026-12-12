#!/usr/bin/env python3
"""v3 (proposed): v2 with the 20 s branded opening (15 s CS VAULT intro + 5 s headphone card, after the hook).

v2 (approved 7-minute cut): renders the picture (1920x1080, 30 fps) and muxes the v2 master.
Adapted from _build/stage5/render.py (v1, unchanged). Scene list, texts and holds: cut.py (stage5/03_seven_minute_cut_plan.md);
timings: stage5/v2/work/timeline.json. Approved images only, no new or replaced images, no watermark.

  python render.py                  full render -> stage5/v2/work/render/NobodyAnswered41Days_Part2_7min.mp4
  python render.py --stills         QC stills -> stage5/v2/work/render/stills/
  python render.py --range A B      render seconds A..B only (preview)

v2 picture changes (plan section 10): hook first, then a 2.0 s logo sting (no headphone card); P18 opens on the
approved P17 image as a cutaway; P21 opens on the approved P20 shot, then the outbox; P28 dissolves to P29 mid-line;
P52's 312th message gets its own full-frame card with a slow push; dissolves 0.3-0.4 s.
"""
import json, math, os, subprocess, sys, textwrap
from multiprocessing import Pool
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE); import synth_v3 as S3; import cut as story  # noqa  (v2 scene list; kept lines come from story.py by reference)
W, H, FPS = 1920, 1080, 30
WK = os.path.join(P2, "stage5", "v3", "work"); WK1 = os.path.join(P2, "stage5", "work"); OUT = os.path.join(WK, "render")
TL = json.load(open(os.path.join(WK, "timeline.json")))
SC = TL["scenes"]; SCN = {s["id"]: s for s in SC}; ST = {s["id"]: s for s in story.SCENES}
TOTAL = TL["total"]; E1 = TL["end"]
SCENES_DIR = os.path.join(P2, "stage4", "scenes"); P1SRC = os.path.join(P2, "stage4", "part1_sources")
P1IMG = os.path.join(P2, "stage5", "assets", "part1_images")
MEERA_PHOTO = os.path.join(P2, "stage4", "references", "REF_MEERA_PHOTO_v2_thread_patch.webp")
LOGO_PNG = os.path.join(P2, "stage5", "assets", "branding", "CS_Vault_logo_frame.png")

AMBER, AMBER_DIM = (242, 163, 58), (184, 122, 46)
COLD, COLD_DIM = (234, 242, 255), (158, 195, 255)
BLUE312 = (150, 205, 255)
JB = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-"; INTER = "/usr/share/fonts/opentype/inter/"
F_TXT = ImageFont.truetype(JB + "Regular.ttf", 34); F_LAB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 21)
F_UI = ImageFont.truetype(JB + "Regular.ttf", 30); F_UIS = ImageFont.truetype(JB + "Regular.ttf", 24)
F_UIB = ImageFont.truetype(JB + "SemiBold.ttf", 30)
F_TITLE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 76); F_SUB = ImageFont.truetype(JB + "Regular.ttf", 30)


def ease(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


def clamp(x, a=0.0, b=1.0): return min(max(x, a), b)


def S(sid): return SCN[sid]["start"]


def ev(sid, kind, k=0):
    e = [e for e in SCN[sid]["events"] if e["kind"] == kind][k]; return e["t"], e["t"] + e["dur"]


# ------------------------------------------------------------------ sources
_src = {}


def load(name):
    """name -> uint8 RGB array at 1920x1080 (16:9 centre crop, never stretched)."""
    if name in _src: return _src[name]
    if name == "MEERA": p = MEERA_PHOTO
    elif name.startswith("S"):
        p = os.path.join(P1IMG, name + ".webp")
        if not os.path.exists(p): p = os.path.join(P1SRC, name + ".webp")
    elif name in ("P13_PHOTO",): return build_p13_photo()
    else: p = os.path.join(SCENES_DIR, name + ".webp")
    im = Image.open(p).convert("RGB"); w, h = im.size
    if abs(w / h - 16 / 9) > 1e-3:
        if w / h > 16 / 9: nw = int(round(h * 16 / 9)); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else: nh = int(round(w * 9 / 16)); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    if im.size != (W, H): im = im.resize((W, H), Image.LANCZOS)
    _src[name] = np.ascontiguousarray(np.asarray(im)); return _src[name]


def cam(a, z=1.0, cx=0.5, cy=0.5, dx=0.0, dy=0.0):
    """Virtual camera: zoom z about (cx, cy) in normalised image coords, clamped inside the image."""
    h, w = a.shape[:2]; bw, bh = w / z, h / z
    x0 = min(max(cx * w - bw / 2, 0), w - bw) + dx; y0 = min(max(cy * h - bh / 2, 0), h - bh) + dy
    s = W / bw
    if abs(s - 1) < 1e-4 and abs(x0) < 1e-3 and abs(y0) < 1e-3: return a.astype(np.float32)
    M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
    return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)


def gray(a): return (a @ np.float32([0.299, 0.587, 0.114]))[..., None]


_vig = None


def vignette():
    global _vig
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.414
        _vig = (1 - 0.45 * np.clip(r, 0, 1) ** 2)[..., None]
    return _vig


def archive(a, k):
    """Part 1 recap look: slightly desaturated, soft vignette."""
    if k <= 0: return a
    a = a + (gray(a) - a) * 0.42 * k
    return a * (1 - k + k * vignette())


def cold(a):
    a = a + (gray(a) - a) * 0.25
    return a * np.float32([0.86, 0.95, 1.08])


# ------------------------------------------------------------------ perspective composite: the photo on the P13 screen
QUAD = np.float32([[800, 133], [1597, 100], [1587, 640], [780, 607]])


def build_p13_photo():
    base = load("P13").astype(np.float32); ph = load("MEERA")
    src = np.float32([[0, 0], [W, 0], [W, H], [0, H]]); M = cv2.getPerspectiveTransform(src, QUAD)
    warped = cv2.warpPerspective(ph, M, (W, H), flags=cv2.INTER_AREA).astype(np.float32)
    vmap = cv2.warpPerspective(np.tile(np.linspace(0, 1, H, dtype=np.float32)[:, None], (1, W)), M, (W, H), flags=cv2.INTER_LINEAR)
    mask = cv2.warpPerspective(np.ones((H, W), np.float32), M, (W, H), flags=cv2.INTER_LINEAR)
    mask = cv2.GaussianBlur(mask, (5, 5), 1.2)[..., None]
    scan = (1 - 0.06 * (np.arange(H) % 3 == 0))[:, None, None].astype(np.float32)
    shown = warped * 0.88 * scan + base * 0.12
    _src["P13_PHOTO_parts"] = (base, shown, mask, vmap[..., None])
    full = base * (1 - mask) + shown * mask
    _src["P13_PHOTO"] = np.clip(full, 0, 255).astype(np.uint8); return _src["P13_PHOTO"]


def p13_reveal(r):
    load("P13_PHOTO"); base, shown, mask, vmap = _src["P13_PHOTO_parts"]
    edge = np.clip((r - vmap) / 0.012, 0, 1)  # line-by-line, top to bottom, slightly soft leading edge
    m = mask * edge
    return np.clip(base * (1 - m) + shown * m, 0, 255).astype(np.uint8)


# ------------------------------------------------------------------ P02: fingertip release + glow-down (edit notes, Option 3)
FTIP, KNUCKLE = np.float32([1087, 733]), np.float32([1667, 373])
_warp = None


def p02_frame(lt):
    global _warp
    if _warp is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); ax = KNUCKLE - FTIP; L = np.linalg.norm(ax); u = ax / L
        s = ((xx - FTIP[0]) * u[0] + (yy - FTIP[1]) * u[1]) / L; perp = np.abs((xx - FTIP[0]) * u[1] - (yy - FTIP[1]) * u[0])
        along = np.where(s < 0, np.exp(-(s * L / 45) ** 2), np.clip(1 - s, 0, 1) ** 1.5)  # 1 at the tip, 0 at the knuckle
        wgt = along * np.exp(-(perp / 95) ** 2) * np.clip((805 - yy) / 28, 0, 1)  # the key (below y~800) never moves
        xn = np.linspace(0, 1, W, dtype=np.float32)[None, :, None]
        _warp = (xx, yy, wgt.astype(np.float32), xn)
    xx, yy, wgt, xn = _warp
    lift = 4.5 * ease((lt - 0.05) / 0.45)  # a few pixels, eased in/out; bracelet, sleeve and key stay
    src = load("P01")
    a = cv2.remap(src, xx, yy + lift * wgt, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32) if lift > 0.01 else src.astype(np.float32)
    a = cam_from(a, 1.015)
    g = ease((lt - 0.2) / 1.6)  # glow down to the P02 grade (about -2.3 stops, blue reduced, left side almost black)
    x = a / 255; lin = np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4) * 2 ** (-2.3 * g)
    lin = lin * np.float32([1.0, 1 - 0.15 * g, 1 - 0.35 * g])
    lin = lin * (1 - g + g * np.clip(0.35 + (xn - 0.35) / 0.35, 0.35, 1.0))
    out = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * np.maximum(lin, 0) ** (1 / 2.4) - 0.055) * 255
    tail = 1 - 0.95 * ease((lt - 1.8) / 0.9)  # ends almost fully black during the true-silence hold
    return out * tail


def cam_from(a, z):
    return cam(a, z) if z != 1 else a


# ------------------------------------------------------------------ text panels (Part 1 design)
EARTH = ("CONTROL", "MEERA", "DR.", "EFFECTIVE")


def wrap_lines(label, text):
    if label == "EFFECTIVE IMMEDIATELY":
        out = []
        for p in [p.strip() for p in text.split("   ") if p.strip()]:
            ls = textwrap.wrap(p, 50); out += [ls[0]] + ["   " + x for x in ls[1:]]
        return out
    return textwrap.wrap(text, 52)


def panel(label, text, nchars, earth, extra_h=0):
    lines = wrap_lines(label, text); col, dim = (COLD, COLD_DIM) if earth else (AMBER, AMBER_DIM)
    fill = (6, 10, 16, 205) if earth else (14, 10, 6, 205); lh = 46
    pw = max([F_TXT.getlength(l) for l in lines] + [F_LAB.getlength(label), 560 if extra_h else 0]) + 64
    ph = 34 + 30 + lh * len(lines) + 18 + extra_h
    im = Image.new("RGBA", (int(pw), int(ph)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], radius=10, fill=fill, outline=dim + (170,), width=2)
    d.text((32, 22), label, font=F_LAB, fill=dim + (255,)); left = nchars; y = 56
    for l in lines:
        sh = l[:max(left, 0)]; left -= len(l)
        if sh: d.text((32, y), sh, font=F_TXT, fill=col + (255,))
        y += lh
    return im, y


def comp(a, im, x, y, alpha=1.0):
    """Alpha-composite a PIL RGBA image onto float frame a at (x, y)."""
    o = np.asarray(im, dtype=np.float32); h, w = o.shape[:2]
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return a
    o = o[y0 - y:y1 - y, x0 - x:x1 - x]; al = o[..., 3:4] / 255 * alpha
    a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - al) + o[..., :3] * al; return a


GRAPHIC_TEXT = {"P01", "P03", "P21", "P22", "P25", "P26", "P31", "P32", "P48", "P52"}  # drawn by the scene itself


def overlays():
    ovs = []
    for s in SC:
        if s["id"] in GRAPHIC_TEXT: continue
        evs = [e for e in s["events"] if e["kind"] == "SCREEN"]; scr = [e for e in ST[s["id"]]["events"] if e[0] in ("SCREEN", "SCREEN_OVER")]
        for e, (_, label, text) in zip(evs, scr):
            ovs.append(dict(scene=s["id"], label=label, text=text, t0=s["start"] + e["t"], t1=s["start"] + s["dur"] - 0.05,
                            earth=label.startswith(EARTH), cps=45.0))
    return ovs


OVS = overlays()


def draw_overlays(a, t):
    act = [o for o in OVS if o["t0"] <= t <= o["t1"] + 0.25]; y = H - 120
    for o in reversed(act):
        n = int((t - o["t0"]) * o["cps"]) + 1; al = min(1.0, (t - o["t0"]) / 0.2)
        if t > o["t1"]: al *= max(0.0, 1 - (t - o["t1"]) / 0.25)
        im, _ = panel(o["label"], o["text"], n, o["earth"]); y -= im.size[1]
        a = comp(a, im, 96, max(40, y), al); y -= 16
    return a


# ------------------------------------------------------------------ station UI graphics
def ui_bg():
    if "UI_BG" not in _src:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.clip(np.sqrt((xx - W / 2) ** 2 + (yy - H / 2) ** 2) / 1200, 0, 1)
        bg = np.float32([14, 12, 10]) * (1 - r[..., None]) + np.float32([3, 3, 4]) * r[..., None]
        bg = bg * (1 - 0.05 * (np.arange(H) % 4 == 0))[:, None, None]
        _src["UI_BG"] = bg.astype(np.float32)
    return _src["UI_BG"].copy()


def layer(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))


def header(d, label, right=None, y=96, col=AMBER_DIM):
    d.text((140, y), label, font=F_LAB, fill=col + (255,)); d.line([(140, y + 40), (W - 140, y + 40)], fill=col + (140,), width=2)
    if right: d.text((W - 140 - F_UIS.getlength(right), y - 2), right, font=F_UIS, fill=col + (220,))


def bars(d, x, y, n, seed, col=(120, 90, 50, 150), h=12):
    rng = np.random.default_rng(seed)
    for k in range(n):
        w = int(rng.uniform(220, 640)); d.rounded_rectangle([x, y + k * 22, x + w, y + k * 22 + h], radius=5, fill=col)


OUTBOX = [("DAY 16 · 21:02", "IRA → CONTROL"), ("DAY 16 · 23:47", "IRA → MEERA"), ("DAY 17 · 01:15", "IRA → CONTROL · LIN"),
          ("DAY 17 · 02:58", "IRA → MEERA"), ("DAY 17 · 03:40", "IRA → MEERA"), ("DAY 17 · 09:12", "IRA → CONTROL"),
          ("DAY 17 · 14:30", "IRA → CONTROL · LIN"), ("DAY 18 · 00:21", "IRA → MEERA")]


P21_IN = 3.0   # the approved P20 night shot opens the scene, then the outbox


def g_p21(lt):
    ts = ev("P21", "SCREEN")[0]
    key = "P21_" + str(min(int(max(lt - ts, -1) * 40) + 1, 200) if lt >= ts else -1)
    if key not in _src:
        a = ui_bg(); L = layer(); d = ImageDraw.Draw(L); header(d, "OUTBOX")
        for k, (ts, rt) in enumerate(OUTBOX):
            y = 190 + k * 96; hl = k == 4
            if hl: d.rounded_rectangle([120, y - 14, W - 120, y + 78], radius=8, fill=(60, 40, 14, 150), outline=AMBER + (200,), width=2)
            d.text((150, y), ts, font=F_UIB if hl else F_UI, fill=(AMBER if hl else AMBER_DIM) + (255 if hl else 200,))
            d.text((520, y), rt, font=F_UI, fill=(AMBER if hl else AMBER_DIM) + (255 if hl else 170,))
            if hl:
                txt = "Do you remember the tamarind tree?"; n = int(key.split("_")[1])
                if n > 0: d.text((150, y + 40), txt[:n], font=F_UI, fill=AMBER + (255,))
            else: bars(d, 150, y + 44, 1, k, (110, 80, 44, 120))
        _src[key] = np.clip(comp(a, L, 0, 0), 0, 255).astype(np.uint8)
    u = (lt - P21_IN) / (SCN["P21"]["dur"] - P21_IN); return cam(_src[key], 1.0 + 0.10 * ease(u), 0.5, (190 + 4 * 96 + 30) / H)


INBOX = [("DAY 19 · 08:10", "CONTROL"), ("DAY 19 · 11:45", "MEERA"), ("DAY 19 · 15:02", "CONTROL · LIN"), ("DAY 19 · 19:30", "CONTROL"),
         ("DAY 19 · 21:14", "MEERA"), ("DAY 19 · 23:58", "CONTROL"), ("DAY 20 · 06:40", "CONTROL · LIN"), ("DAY 20 · 09:05", "MEERA"),
         ("DAY 20 · 13:20", "CONTROL"), ("DAY 20 · 18:44", "MEERA")]


def g_p22_strip():
    if "P22_STRIP" not in _src:
        rh = 110; Hs = len(INBOX) * rh + 2 * H; L = Image.new("RGBA", (W, Hs), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        for k, (ts, rt) in enumerate(INBOX):
            y = H + k * rh; hl = k == 5
            if hl: d.rounded_rectangle([120, y - 16, W - 120, y + 84], radius=8, fill=(18, 24, 34, 190), outline=COLD_DIM + (200,), width=2)
            d.text((150, y), ts, font=F_UIB if hl else F_UI, fill=(AMBER if hl else AMBER_DIM) + (255 if hl else 190,))
            d.text((520, y), rt, font=F_UI, fill=(AMBER if hl else AMBER_DIM) + (255 if hl else 170,))
            if hl: d.text((150, y + 42), "MERIDIAN. WE CAN HEAR YOU. KEEP THE DISH WHERE IT IS.", font=F_UI, fill=COLD + (255,))
            else: bars(d, 150, y + 46, 1, 50 + k, (110, 80, 44, 120))
        _src["P22_STRIP"] = (L, rh)
    return _src["P22_STRIP"]


def g_p22(lt):
    L, rh = g_p22_strip(); stop = H + 5 * rh + 34 - H // 2  # the Day 19 23:58 row comes to rest at the centre
    u = clamp((lt - 0.1) / 3.4); off = stop - (1 - u) ** 3 * 1500
    a = ui_bg(); top = layer(); d = ImageDraw.Draw(top); header(d, "INBOX")
    view = L.crop((0, int(off), W, int(off) + H)); a = comp(a, view, 0, 0)
    a[:170] *= 0.35; a = comp(a, top, 0, 0); return a


def device(screen_draw, key):
    """Ira's handheld: a dark rugged frame with the screen inside."""
    if key not in _src:
        a = np.zeros((H, W, 3), np.float32) + 4; L = layer(); d = ImageDraw.Draw(L)
        d.rounded_rectangle([250, 90, W - 250, H - 90], radius=46, fill=(22, 22, 24, 255), outline=(60, 58, 56, 255), width=4)
        for cx_, cy_ in ((290, 130), (W - 290, 130), (290, H - 130), (W - 290, H - 130)): d.ellipse([cx_ - 7, cy_ - 7, cx_ + 7, cy_ + 7], fill=(40, 40, 42, 255))
        d.rounded_rectangle([330, 160, W - 330, H - 160], radius=14, fill=(8, 8, 10, 255))
        S_ = Image.new("RGBA", (W - 660, H - 320), (0, 0, 0, 0)); screen_draw(ImageDraw.Draw(S_), S_.size)
        L.alpha_composite(S_, (330, 160)); a = comp(a, L, 0, 0)
        g = cv2.GaussianBlur(np.clip(a, 0, 255), (0, 0), 18) * 0.25; a = a + g * (a < 60)
        _src[key] = np.clip(a, 0, 255).astype(np.uint8)
    return _src[key]


MSG17 = "Do you remember the tamarind tree?"


def p30_rows():
    rng = np.random.default_rng(17); t = 3 * 3600 + 39 * 60 + 18.0; rows = []
    for ch in MSG17:
        t += float(rng.uniform(0.18, 0.62)) + (0.9 if ch == " " and rng.random() < 0.25 else 0)
        rows.append((t, "KEY  '" + ch + "'" if ch != " " else "KEY  SPACE"))
    t += 1.6; rows.append((3 * 3600 + 40 * 60 + 2.4, "SEND · IRA → MEERA")); return rows


def fmt_t(t): return f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{t % 60:06.3f}"


def g_p30(lt):
    rows = p30_rows(); n = min(len(rows), 8 + int(lt * 2.6))
    def draw(d, size, n=n):
        w, h = size; d.text((40, 30), "MISSION RECORDER · DAY 17 · CONSOLE 1", font=F_LAB, fill=AMBER_DIM + (255,))
        d.line([(40, 66), (w - 40, 66)], fill=AMBER_DIM + (120,), width=2); vis = rows[max(0, n - 13):n]
        for k, (t, s) in enumerate(vis):
            last = k == len(vis) - 1; c = (AMBER if last else AMBER_DIM) + (255 if last else 200,)
            d.text((40, 90 + k * 44), fmt_t(t), font=F_UIS, fill=c); d.text((290, 90 + k * 44), "CONSOLE 1", font=F_UIS, fill=c)
            d.text((480, 90 + k * 44), s, font=F_UIS, fill=c)
    a = device(draw, f"P30_{n}"); u = lt / SCN["P30"]["dur"]; return cam(a, 1.0 + 0.08 * ease(u), 0.5, 0.56)


def g_p31(lt):
    def draw(d, size):
        w, h = size; d.text((40, 30), "SEARCH · MISSION RECORDER · DAYS 1–41", font=F_LAB, fill=AMBER_DIM + (255,))
        d.line([(40, 66), (w - 40, 66)], fill=AMBER_DIM + (120,), width=2)
        q = "MESSAGES SIGNED 'CONTROL' OR 'FAMILY' · TYPED AT A CONSOLE"
        for k, l in enumerate(textwrap.wrap(q, 44)): d.text((40, 100 + k * 44), l, font=F_UI, fill=AMBER_DIM + (230,))
        F = ImageFont.truetype(INTER + "InterDisplay-Light.otf", 300); d.text((w / 2, h / 2 + 70), "1", font=F, fill=AMBER + (255,), anchor="mm")
    return device(draw, "P31").astype(np.float32)


P32_TEXT = "Sorry for the silence. The storm hit our end too. Text only until your dish is fixed. Get some sleep."


def p32_typing():
    """Recorder replay keystrokes: uneven rhythm, one typo ('strom') and its correction."""
    rng = np.random.default_rng(3); tgt = P32_TEXT; k = tgt.index("storm"); seq = []
    for i in range(k): seq.append(tgt[:i + 1])
    for j in range(1, 6): seq.append(tgt[:k] + "strom"[:j])
    for j in (4, 3, 2): seq.append(tgt[:k] + "strom"[:j])
    for i in range(k + 2, len(tgt)): seq.append(tgt[:i + 1])
    times = []; t = 0.0
    for s_ in seq: t += float(rng.uniform(0.6, 1.6)) * (2.2 if s_.endswith(". ") else 1.0); times.append(t)
    times = np.array(times) / times[-1] * 4.1 + 0.25; return list(zip(times, seq))


P32_SEQ = None


def g_p32(lt):
    global P32_SEQ
    if P32_SEQ is None: P32_SEQ = p32_typing()
    cur = ""
    for t, s in P32_SEQ:
        if lt >= t: cur = s
    key = "P32_" + cur
    if key not in _src:
        a = ui_bg(); ghost = cold(load("S09").astype(np.float32)); a = a * 0.9 + ghost * 0.10
        L = layer(); d = ImageDraw.Draw(L)
        header(d, "DAY 3 · 02:14 · CONSOLE 1 · ROUTE: LOOPBACK TEST · SIGNED: CONTROL · LIN", "REPLAY  4 MIN 02 S")
        y = 330
        for l in textwrap.wrap(cur, 46) if cur else []:
            d.text((200, y), l, font=ImageFont.truetype(JB + "Regular.ttf", 44), fill=COLD + (255,)); y += 66
        _src[key] = (a, L, cur)
    a, L, cur = _src[key]; a = comp(a.copy(), L, 0, 0)
    if int(lt * 2.2) % 2 == 0 or len(cur) < len(P32_TEXT):  # cursor
        lines = textwrap.wrap(cur, 46) if cur else [""]; F = ImageFont.truetype(JB + "Regular.ttf", 44)
        x = 200 + F.getlength(lines[-1]); y = 330 + 66 * (len(lines) - 1)
        a[y + 8:y + 56, int(x) + 4:int(x) + 28] = a[y + 8:y + 56, int(x) + 4:int(x) + 28] * 0.3 + np.float32(COLD) * 0.7
    return a


def g_p26_card():
    if "P26_CARD" not in _src:
        import soundfile as sf
        env = []
        for f in ("P26_MEERA_1", "P27_MEERA_1"):
            x, sr = sf.read(os.path.join(WK1, "vo", f + ".wav"), dtype="float32"); x = x.mean(1) if x.ndim > 1 else x
            hop = sr // 50; env += [float(np.sqrt(np.mean(x[i:i + hop] ** 2))) for i in range(0, len(x) - hop, hop)]
        env = np.array(env); env = env / env.max(); _src["P26_CARD"] = env
    return _src["P26_CARD"]


def wave_layer(x, y, w, h, prog, col=COLD_DIM, col2=COLD):
    env = g_p26_card(); n = 180; idx = np.linspace(0, len(env) - 1, n).astype(int); L = layer(); d = ImageDraw.Draw(L); bw = w / n
    for k, i in enumerate(idx):
        v = max(0.04, env[i] ** 0.7) * h / 2; c = (col2 if k / n < prog else col) + (255 if k / n < prog else 150,)
        d.rectangle([x + k * bw, y + h / 2 - v, x + k * bw + bw * 0.6, y + h / 2 + v], fill=c)
    return L


def g_p26(lt):
    if "P26_FULL" not in _src:
        a = ui_bg(); L = wave_layer(260, 400, W - 520, 280, 0.0); d = ImageDraw.Draw(L); header(d, "MEERA · AUDIO", col=COLD_DIM)
        d.text((W - 260, 720), "0:21", font=F_UIB, fill=COLD + (255,), anchor="ra"); d.polygon([(260, 735), (260, 765), (286, 750)], fill=COLD + (230,))
        _src["P26_FULL"] = np.clip(comp(a, L, 0, 0), 0, 255).astype(np.uint8)
    return cam(_src["P26_FULL"], 1.0 + 0.05 * ease(lt / P26_CUT))


P26_CUT = None  # set below: the card holds through the narrator line, the photo comes in with Meera's voice


def p26_mini(a, lt):
    m0, m1 = ev("P26", "MEERA"); prog = clamp((lt - m0) / 24.1); al = clamp((lt - P26_CUT) / 0.4) * clamp((SCN["P26"]["dur"] - lt) / 0.4)
    if al <= 0: return a
    L = Image.new("RGBA", (720, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([0, 0, 719, 169], radius=10, fill=(6, 10, 16, 205), outline=COLD_DIM + (170,), width=2)
    d.text((32, 22), "MEERA · AUDIO", font=F_LAB, fill=COLD_DIM + (255,)); d.text((688, 20), "0:21", font=F_UIS, fill=COLD + (255,), anchor="ra")
    wl = wave_layer(32, 66, 656, 80, prog); L.alpha_composite(wl.crop((0, 0, 720, 170)))
    return comp(a, L, 96, H - 120 - 170, al)


def g_p48(a, lt):
    m0 = 0.1; items = ["MISSION RECORDER (FULL)", "IRA VENKAT · AUDIO STATEMENT", "HALO · COMPOSITION LOG · 310 MESSAGES"]
    al = clamp((lt - m0) / 0.25) * clamp((SCN["P48"]["dur"] - 0.05 - lt) / 0.25 + 1)
    n = int((lt - m0) * 45) + 1; L = Image.new("RGBA", (900, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([0, 0, 899, 329], radius=10, fill=(14, 10, 6, 205), outline=AMBER_DIM + (170,), width=2)
    d.text((32, 22), "SENDING TO EARTH", font=F_LAB, fill=AMBER_DIM + (255,)); left = n
    for k, it in enumerate(items):
        sh = it[:max(left, 0)]; left -= len(it)
        if sh: d.text((32, 60 + k * 50), sh, font=F_TXT, fill=AMBER + (255,))
    p = clamp((lt - 2.2) / (SCN["P48"]["dur"] - 2.6)); d.rounded_rectangle([32, 228, 868, 252], radius=6, outline=AMBER_DIM + (200,), width=2)
    if p > 0: d.rounded_rectangle([35, 231, 35 + int(830 * p), 249], radius=5, fill=AMBER + (235,))
    return comp(a, L, 96, H - 120 - 330, al)


def g_schematic(a, lt):
    al = clamp((lt - 0.4) / 0.5); L = Image.new("RGBA", (640, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([0, 0, 639, 299], radius=10, fill=(14, 10, 6, 200), outline=AMBER_DIM + (170,), width=2)
    d.rounded_rectangle([40, 110, 250, 220], radius=8, outline=AMBER_DIM + (230,), width=3)
    d.rounded_rectangle([390, 110, 600, 220], radius=8, outline=AMBER_DIM + (230,), width=3)
    d.line([(60, 196), (230, 196)], fill=(180, 90, 30, 220), width=6)
    d.text((145, 140), "RECORDER", font=F_UIS, fill=AMBER_DIM + (255,), anchor="ma"); d.text((495, 140), "TRANSMITTER", font=F_UIS, fill=AMBER_DIM + (255,), anchor="ma")
    path = [(250, 165), (320, 165), (320, 70), (470, 70), (470, 110)]; prog = clamp((lt - 1.0) / 2.5); total = len(path) - 1
    for k in range(total):
        f = clamp(prog * total - k)
        if f <= 0: break
        (x0, y0), (x1, y1) = path[k], path[k + 1]; d.line([(x0, y0), (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)], fill=AMBER + (255,), width=5)
    d.ellipse([242, 157, 258, 173], fill=AMBER + (255,))
    return comp(a, L, 96, 80, al)


P52_A = story.SCENES[[s["id"] for s in story.SCENES].index("P52")]["events"]


def g_p52(lt):
    t1, t2, t3 = [e["t"] for e in SCN["P52"]["events"]]
    if lt < t3 + 1.2:
        n1 = int((lt - t1) * 45) + 1; n2 = int((lt - t2) * 45) + 1 if lt >= t2 else 0
        key = f"P52_{min(n1, 999)}_{min(n2, 999)}"
        if key not in _src:
            a = ui_bg(); L = layer(); d = ImageDraw.Draw(L); header(d, "INBOX · CONTROL · OKAFOR", col=COLD_DIM); y = 190
            for txt, n in ((P52_A[0][2], n1), (P52_A[1][2], n2)):
                if n <= 0: continue
                d.text((150, y), "CONTROL · OKAFOR", font=F_LAB, fill=COLD_DIM + (255,)); y += 40; left = n
                for l in textwrap.wrap(txt, 66):
                    sh = l[:max(left, 0)]; left -= len(l)
                    if sh: d.text((150, y), sh, font=F_UI, fill=COLD + (255,))
                    y += 46
                y += 36
            _src[key] = np.clip(comp(a, L, 0, 0), 0, 255).astype(np.float32)
        okafor = _src[key]
    if lt < t3 - 0.3: return okafor
    if lt < t3: return okafor * (1 - ease((lt - (t3 - 0.3)) / 0.3))   # Okafor's screen falls to black
    return g_312(lt - t3) * ease(0.15 + (lt - t3) / 1.4)            # the 312th message surfaces out of the dark


def g_312(lt):
    if "M312" not in _src:
        a = np.zeros((H, W, 3), np.float32); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.clip(np.sqrt((xx - W / 2) ** 2 + (yy - H / 2) ** 2) / 1100, 0, 1)[..., None]; a += np.float32([6, 10, 18]) * (1 - r) + np.float32([1, 2, 4]) * r
        L = layer(); d = ImageDraw.Draw(L); F = ImageFont.truetype(JB + "Light.ttf", 56); Fs = ImageFont.truetype(JB + "Light.ttf", 26)
        d.text((W / 2, 400), "DAY 19 · 23:58", font=Fs, fill=(110, 150, 200, 230), anchor="mm")
        d.text((W / 2, 500), "MERIDIAN. WE CAN HEAR YOU.", font=F, fill=BLUE312 + (255,), anchor="mm")
        d.text((W / 2, 590), "KEEP THE DISH WHERE IT IS.", font=F, fill=BLUE312 + (255,), anchor="mm")
        g = L.filter(ImageFilter.GaussianBlur(14)); a = comp(a, g, 0, 0, 0.6); a = comp(a, L, 0, 0)
        _src["M312"] = np.clip(a, 0, 255).astype(np.uint8)
    d = SCN["P52"]["dur"] - [e["t"] for e in SCN["P52"]["events"]][2]
    a = cam(_src["M312"], 1.0 + 0.09 * ease(lt / d), 0.5, 0.48)
    # a narrowband signal: one soft interference band drifts down the frame, and the text breathes with the carrier
    band = np.exp(-((np.arange(H, dtype=np.float32) - (-200 + (lt / d) * (H + 400))) / 40) ** 2)[:, None, None]
    breath = 1.0 + 0.10 * math.sin(2 * math.pi * 0.4 * lt) * clamp(lt / 1.0)
    return a * breath * (1 + 0.35 * band) + band * np.float32([6, 12, 22])


P26_CUT = ev("P26", "MEERA")[0] - 0.15


# ------------------------------------------------------------------ title, snow, opening, end card
def spaced(d, xy, text, font, fill, spacing):
    ws = [font.getlength(c) for c in text]; x = xy[0] - (sum(ws) + spacing * (len(text) - 1)) / 2
    for c, w in zip(text, ws): d.text((x, xy[1]), c, font=font, fill=fill); x += w + spacing


def title_layer():
    if "TITLE" not in _src:
        L = layer(); d = ImageDraw.Draw(L)
        spaced(d, (W / 2, 430), "NOBODY ANSWERED FOR 41 DAYS", F_TITLE, (236, 236, 236, 255), 6)
        spaced(d, (W / 2, 548), "PART 2 · SOMEONE HAD TO ANSWER", F_SUB, AMBER + (255,), 10)
        _src["TITLE"] = L
    return _src["TITLE"]


SNOW = np.random.default_rng(9).uniform(0, 1, (150, 4))


def snow(a, t):
    L = np.zeros((H, W), np.float32)
    for x, y, s, ph in SNOW:
        px = (x * W - 22 * t * (0.6 + s)) % W; py = (y * H + 38 * t * (0.6 + s)) % H
        cv2.circle(L, (int(px), int(py)), 1 + int(s * 2), 0.55 + 0.45 * math.sin(ph * 6 + t), -1, cv2.LINE_AA)
    L = cv2.GaussianBlur(L, (0, 0), 1.2); return a + L[..., None] * np.float32([170, 185, 205])


def logo_keyed(crop, size):
    logo = Image.open(LOGO_PNG).convert("RGB").crop(crop).resize(size, Image.LANCZOS); arr = np.asarray(logo, np.float32)
    al = np.clip((arr.max(axis=2) - 38) / 70, 0, 1) ** 1.2; hh, ww = al.shape; yy, xx = np.mgrid[0:hh, 0:ww]
    al *= np.clip(np.minimum.reduce([xx, ww - 1 - xx, yy, hh - 1 - yy]) / 50.0, 0, 1)
    return arr, al.astype(np.float32)


def opening_setup():
    if "O1" in _src: return _src["O1"]
    arr, al = logo_keyed((330, 0, 1590, 650), (900, 464)); ox, oy = (W - 900) // 2, 150
    rng = np.random.default_rng(5); ys, xs = np.nonzero(al > 0.6); pick = rng.choice(len(xs), 2600, replace=False)
    tgt = np.stack([xs[pick] + ox, ys[pick] + oy], 1).astype(np.float32); ang = rng.uniform(0, 2 * np.pi, 2600); rad = rng.uniform(700, 1300, 2600)
    start = np.stack([W / 2 + np.cos(ang) * rad, 380 + np.sin(ang) * rad * 0.6], 1).astype(np.float32)
    delay = rng.uniform(0.0, 0.7, 2600).astype(np.float32); colr = rng.uniform(0, 1, 2600)
    pc = np.where(colr[:, None] < 0.6, np.float32([242, 175, 70]), np.float32([255, 220, 150]))
    T = layer(); d = ImageDraw.Draw(T); spaced(d, (W / 2, 680), "CS VAULT ORIGINALS", ImageFont.truetype(INTER + "Inter-SemiBold.otf", 44), (238, 205, 130, 255), 16)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.clip(np.sqrt((xx - W / 2) ** 2 + (yy - 420) ** 2) / 1150, 0, 1)[..., None] ** 1.3
    bg = np.float32([10, 16, 34]) * (1 - r) + np.float32([1, 2, 5]) * r
    _src["O1"] = (arr, al[..., None], ox, oy, start, tgt, delay, pc, T, bg); return _src["O1"]


def opening_frame(t):
    arr, al, ox, oy, start, tgt, delay, pc, T, bg = opening_setup()
    a = bg * ease(t / 1.0)
    u = np.clip((t - 0.15 - delay) / 1.9, 0, 1); e = 1 - (1 - u) ** 3; pos = start + (tgt - start) * e[:, None]
    pf = clamp((t - 0.1) / 0.4) * (1 - ease((t - 2.0) / 0.9))
    if pf > 0:
        P = np.zeros((H, W, 3), np.float32)
        for (x, y), c in zip(pos.astype(int), pc):
            if 0 <= x < W and 0 <= y < H: cv2.circle(P, (int(x), int(y)), 2, tuple(float(v) for v in c), -1, cv2.LINE_AA)
        P = P + cv2.GaussianBlur(P, (0, 0), 5) * 1.5; a = a + P * pf * 0.8
    la = ease((t - 1.6) / 1.0)
    if la > 0:
        settle = -6 * (1 - ease((t - 3.15) / 0.6)) if t > 3.15 else -6.0
        sc = 0.975 + 0.025 * ease((t - 1.6) / 1.55); lw, lh = int(900 * sc), int(464 * sc)
        A = cv2.resize(arr, (lw, lh), interpolation=cv2.INTER_AREA); AL = cv2.resize(al[..., 0], (lw, lh), interpolation=cv2.INTER_AREA)[..., None]
        sw = clamp((t - 2.3) / 0.85)  # light sweep across the metal
        if 0 < sw < 1:
            xx = np.arange(lw, dtype=np.float32)[None, :]; yy = np.arange(lh, dtype=np.float32)[:, None]
            band = np.exp(-(((xx + yy * 0.5) - (-300 + sw * (lw + 600))) / 60) ** 2)[..., None]; A = A + band * 120 * AL
        x0, y0 = (W - lw) // 2, int(oy + settle + (464 - lh) / 2); reg = a[y0:y0 + lh, x0:x0 + lw]
        a[y0:y0 + lh, x0:x0 + lw] = reg * (1 - AL * la) + np.clip(A, 0, 255) * AL * la
        gl = clamp((t - 2.85) / 0.5)  # a single amber glint crosses the shield
        if 0 < gl < 1:
            G = np.zeros((H, W), np.float32); gx, gy = int(W / 2 - 160 + 320 * gl), int(oy + 150 + 120 * gl)
            cv2.line(G, (gx - 70, gy), (gx + 70, gy), 1.0, 2, cv2.LINE_AA); cv2.line(G, (gx, gy - 40), (gx, gy + 40), 1.0, 2, cv2.LINE_AA)
            G = G + cv2.GaussianBlur(G, (0, 0), 9) * 2; a = a + G[..., None] * np.float32(AMBER) * math.sin(math.pi * gl)
    ta = ease((t - 3.15) / 0.65)
    if ta > 0: a = comp(a, T, 0, int(-6 * (1 - ease((t - 3.15) / 0.6))), ta)
    return a * (1 - ease((t - 4.05) / 0.45))


_INTRO = {}


def intro_setup():
    """The approved logo artwork, split by brightness key into the shield-and-wings mark and the CS VAULT wordmark
    (both stay exactly as drawn); a dark blue field stands in for the artwork's background until it blooms in."""
    if _INTRO: return _INTRO
    A = np.asarray(Image.open(LOGO_PNG).convert("RGB").resize((W, H), Image.LANCZOS), np.float32)
    k = np.clip((A.max(axis=2) - 38) / 70, 0, 1) ** 1.2; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    def box(x0, y0, x1, y1, f=40):
        return np.clip(np.minimum.reduce([xx - x0, x1 - xx, yy - y0, y1 - yy]) / f, 0, 1)
    M1 = (k * np.maximum(box(330, -60, 1590, 662, 30), box(905, 560, 1035, 682, 12)))[..., None]; M2 = (k * box(385, 655, 1545, 852, 18))[..., None]
    r = np.clip(np.sqrt((xx - W / 2) ** 2 + (yy - 420) ** 2) / 1150, 0, 1)[..., None] ** 1.3
    bg0 = np.float32([10, 16, 34]) * (1 - r) + np.float32([1, 2, 5]) * r
    rng = np.random.default_rng(5); ys, xs = np.nonzero(M1[..., 0] > 0.6); pick = rng.choice(len(xs), 3200, replace=False)
    tgt = np.stack([xs[pick], ys[pick]], 1).astype(np.float32); ang = rng.uniform(0, 2 * np.pi, 3200); rad = rng.uniform(800, 1500, 3200)
    start = np.stack([W / 2 + np.cos(ang) * rad, 360 + np.sin(ang) * rad * 0.6], 1).astype(np.float32)
    delay = rng.uniform(0.0, 1.0, 3200).astype(np.float32); col = A[ys[pick], xs[pick]] * 0.6 + np.float32([255, 215, 140]) * 0.4
    bloom = cv2.GaussianBlur(A * M1, (0, 0), 22)
    T_ = layer(); d = ImageDraw.Draw(T_); spaced(d, (W / 2, 858), "ORIGINALS", ImageFont.truetype(INTER + "Inter-SemiBold.otf", 56), (255, 228, 165, 255), 28)
    sh = T_.filter(ImageFilter.GaussianBlur(9))
    band_ = np.exp(-((np.arange(H, dtype=np.float32) - 890) / 34) ** 2)[:, None] * np.exp(-((np.arange(W, dtype=np.float32) - W / 2) / 520) ** 4)[None, :]
    SCR = Image.fromarray(np.dstack([np.zeros((H, W, 3), np.uint8), (band_ * 175).astype(np.uint8)]), "RGBA")
    _INTRO.update(A=A, M1=M1, M2=M2, bg0=bg0, tgt=tgt, start=start, delay=delay, col=col, bloom=bloom, T=T_, TS=sh, SCR=SCR, xx=xx, yy=yy); return _INTRO


def intro_frame(lt):
    """15 s CS VAULT intro (timing marks shared with synth_v3): out of the dark, gold-and-blue particles gather
    into the shield and wings; the mark locks on the impact (5.0 s) and a light sweep crosses it; the CS VAULT
    wordmark is revealed by a travelling gold light; the full approved artwork blooms in behind; ORIGINALS appears
    on the chimes (9.6 s); a slow push and a second, softer sweep; fade to black."""
    I = intro_setup(); A, M1, M2, xx, yy = I["A"], I["M1"], I["M2"], I["xx"], I["yy"]; hit = S3.INTRO_HIT
    a_bg = ease((lt - 8.0) / 2.4)
    a = I["bg0"] * ease(lt / 1.4) * (1 - a_bg) + A * a_bg
    # particles
    u = np.clip((lt - 0.8 - I["delay"]) / 3.4, 0, 1); e = 1 - (1 - u) ** 3; pos = I["start"] + (I["tgt"] - I["start"]) * e[:, None]
    pf = clamp((lt - 0.6) / 0.8) * (1 - ease((lt - 4.4) / 1.0))
    if pf > 0:
        P = np.zeros((H, W, 3), np.float32)
        for (x, y), c in zip(pos.astype(int), I["col"]):
            if 0 <= x < W and 0 <= y < H: cv2.circle(P, (int(x), int(y)), 2, tuple(float(v) for v in c), -1, cv2.LINE_AA)
        a = a + (P + cv2.GaussianBlur(P, (0, 0), 6) * 1.6) * pf * 0.75
    # the mark
    am = ease((lt - 3.9) / 1.3)
    if am > 0: a = a * (1 - M1 * am) + A * M1 * am
    if lt > hit - 0.05: a = a + I["bloom"] * 1.4 * math.exp(-max(lt - hit, 0) / 0.55)
    # light sweeps across the metal (first across the mark, the second softer across mark and wordmark)
    for t0, dur, g, msk in ((S3.INTRO_SWEEP, 1.4, 130, M1), (S3.INTRO_SWEEP2, 1.6, 80, np.maximum(M1, M2))):
        sw = clamp((lt - t0) / dur)
        if 0 < sw < 1:
            band = np.exp(-(((xx + yy * 0.55) - (-200 + sw * (W + 900))) / 70) ** 2)[..., None]; a = a + band * g * msk
    # the wordmark: revealed left to right by a travelling gold light
    wp = clamp((lt - S3.INTRO_WORD) / 1.6)
    if wp > 0:
        xe = 385 + wp * 1160; m = np.clip((xe - xx) / 60, 0, 1)[..., None] * M2; a = a * (1 - m) + A * m
        if wp < 1: a = a + np.exp(-((xx - xe) / 26) ** 2)[..., None] * M2 * np.float32([255, 205, 120]) * 0.9
    # ORIGINALS
    ta = ease((lt - S3.INTRO_ORIG + 0.15) / 1.0)
    if ta > 0:
        a = comp(a, I["SCR"], 0, 0, ta)
        a = comp(a, Image.merge("RGBA", (*[Image.new("L", (W, H), 0)] * 3, I["TS"].getchannel("A"))), 0, 3, 0.95 * ta)
        a = comp(a, I["T"], 0, int(8 * (1 - ta)), ta)
        rl = ease((lt - S3.INTRO_ORIG) / 1.4)
        if rl > 0:
            L = layer(); d = ImageDraw.Draw(L); w2 = 150 * rl
            for sx in (-1, 1):
                x0 = W / 2 + sx * 230; d.line([(x0 + sx * 20, 892), (x0 + sx * (20 + w2), 892)], fill=(242, 163, 58, 210), width=2)
            a = comp(a, L, 0, 0, ta)
    # camera: settles as the mark locks, then a slow push; fade to black
    z = 1.05 - 0.05 * ease((lt - 1.0) / 4.2) + 0.035 * ease((lt - 9.0) / 6.0)
    a = cam(np.clip(a, 0, 255).astype(np.uint8), z, 0.5, 0.47)
    return a * (1 - ease((lt - S3.INTRO_OUT) / (15.0 - S3.INTRO_OUT - 0.1)))


def headphone_frame(lt):
    """5 s card, the exact message 'For the best experience, wear headphones.' with a headphone icon (v1 card design)."""
    if "O2" not in _src:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.clip(np.sqrt((xx - W / 2) ** 2 + (yy - H / 2) ** 2) / 1100, 0, 1)[..., None] ** 1.4
        bg = np.float32([12, 17, 30]) * (1 - r) + np.float32([2, 3, 5]) * r; L = layer(); d = ImageDraw.Draw(L); col = (232, 232, 236, 235); cx, cy = W / 2, 430
        d.arc([cx - 70, cy - 78, cx + 70, cy + 62], 180, 360, fill=col, width=7)
        for sx in (-1, 1):
            x = cx + sx * 70; d.rounded_rectangle([x - 16, cy - 4, x + 16, cy + 58], radius=12, outline=col, width=6); d.line([(x, cy - 10), (x, cy - 4)], fill=col, width=7)
        Tx = layer(); spaced(ImageDraw.Draw(Tx), (W / 2, 548), "For the best experience, wear headphones.", ImageFont.truetype(INTER + "Inter-Light.otf", 50), (236, 236, 240, 255), 2)
        Ln = layer(); ImageDraw.Draw(Ln).line([(W / 2 - 90, 640), (W / 2 + 90, 640)], fill=AMBER + (200,), width=2)
        _src["O2"] = (bg, L, L.filter(ImageFilter.GaussianBlur(14)), Tx, Ln)
    bg, L, G, Tx, Ln = _src["O2"]; d = 5.0; out = clamp((d - lt) / 0.7)
    a = bg * (0.3 + 0.7 * ease(lt / 0.8)) * (0.3 + 0.7 * out) * ease(lt / 0.25)
    ia = ease((lt - 0.2) / 0.9) * out; glow = 0.35 + 0.25 * math.sin(math.pi * clamp(lt / d)) ** 2
    a = comp(a, G, 0, int(8 * (1 - ia)), ia * glow); a = comp(a, L, 0, int(8 * (1 - ia)), ia)
    ta = ease((lt - 0.6) / 0.9) * out; a = comp(a, Tx, 0, int(6 * (1 - ta)), ta)
    w = ease((lt - 1.1) / 1.2) * out
    if w > 0: a = comp(a, Ln, 0, 0, w)
    return a * out


def logo_sting_frame(lt):
    """2.0 s sting: the approved logo reveal, time-mapped so the logo lands on the audio impact (1.15 s)."""
    tt = float(np.interp(lt, [0.0, 1.15, 1.6, 2.0], [0.7, 2.6, 3.6, 4.5]))
    return opening_frame(tt) * ease(lt / 0.12)


def end_setup():
    if "E1" in _src: return _src["E1"]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.clip(np.sqrt((xx - W / 2) ** 2 + (yy - 400) ** 2) / 1150, 0, 1)[..., None] ** 1.4
    bg = np.float32([18, 22, 34]) * (1 - r) + np.float32([2, 3, 6]) * r
    arr, al = logo_keyed((330, 0, 1590, 860), (780, 532)); cy, rr = 330, 315
    ring = layer(); ImageDraw.Draw(ring).ellipse([W / 2 - rr, cy - rr, W / 2 + rr, cy + rr], outline=AMBER + (150,), width=5)
    glow = layer(); ImageDraw.Draw(glow).ellipse([W / 2 - rr, cy - rr, W / 2 + rr, cy + rr], outline=AMBER + (255,), width=22); glow = glow.filter(ImageFilter.GaussianBlur(26))
    T = layer(); d = ImageDraw.Draw(T)
    spaced(d, (W / 2, 612), "CS VAULT ORIGINALS", ImageFont.truetype(INTER + "Inter-Medium.otf", 22), (205, 205, 210, 235), 8)
    spaced(d, (W / 2, 700), "STAY TUNED FOR PART 3", ImageFont.truetype(INTER + "InterDisplay-SemiBold.otf", 70), (238, 238, 240, 255), 9)
    d.line([(W / 2 - 120, 806), (W / 2 + 120, 806)], fill=AMBER + (220,), width=2)
    spaced(d, (W / 2, 830), "Something on the ice is still listening.", ImageFont.truetype(INTER + "Inter-LightItalic.otf", 40), (190, 215, 255, 255), 2)
    _src["E1"] = (bg, arr, al[..., None], ring, glow, T); return _src["E1"]


def end_frame(lt):
    bg, arr, al, ring, glow, T = end_setup(); d = E1["dur"]; a = max(0.0, min(1.0, lt / 1.2, (d - lt) / 1.4))
    im = bg * a; pulse = 0.55 + 0.3 * math.sin(math.pi * clamp(lt / d)) ** 2  # the ring breathes once
    im = comp(im, glow, 0, 0, a * 0.35 * pulse); im = comp(im, ring, 0, 0, a * (0.5 + 0.3 * pulse))
    x0, y0 = W // 2 - 390, 70; reg = im[y0:y0 + 532, x0:x0 + 780]; im[y0:y0 + 532, x0:x0 + 780] = reg * (1 - al * a) + arr * al * a
    ta = max(0.0, min(1.0, (lt - 0.6) / 1.0, (d - lt) / 1.4)); return comp(im, T, 0, 0, ta)


# ------------------------------------------------------------------ scenes
IMG = {"P03": "S35", "P04": "S06", "P05": "S25", "P06": "S33", "P12": "S15", "P14": "MEERA", "P16": "P13_PHOTO", "P20": "P20",
       "P34": "S08", "P37": "P35", "P41": "P08", "P48": "P10"}


def motion(camtxt, u, t):
    c = camtxt.lower(); e = ease(u); z, cx, cy = 1.02 + 0.03 * e, 0.5, 0.5; slow = "very slow" in c or "extremely slow" in c
    if "push" in c: z = 1.0 + (0.05 if slow else 0.085) * e
    if "pull-out" in c or "pull out" in c: z = 1.085 - (0.05 if slow else 0.085) * e
    if "slide" in c or "lateral" in c or "drift right" in c: z, cx = 1.12, 0.45 + 0.10 * e
    if "circular" in c or "orbit" in c:
        z = 1.09; cx, cy = 0.5 + 0.035 * math.cos(math.pi * (0.25 + 0.8 * e)), 0.5 + 0.02 * math.sin(math.pi * (0.25 + 0.8 * e))
    if c.startswith("static") or "rack focus" in c or c.startswith("locked") or c.startswith("wide, static"): z = 1.0 + 0.025 * e
    if "push" in c and c.startswith("static"): z = 1.0 + 0.04 * e
    return z, cx, cy


TARGET = {"P08": (0.5, 0.4), "P11": (0.62, 0.45), "P13": (0.62, 0.36), "P14": (0.55, 0.5), "P17": (0.66, 0.55), "P19": (0.4, 0.55),
          "P23": (0.4, 0.4), "P28": (0.45, 0.7), "P29": (0.66, 0.6), "P33": (0.6, 0.5), "P36": (0.55, 0.5), "P39": (0.57, 0.47),
          "P44": (0.6, 0.55), "P47": (0.5, 0.45), "P50": (0.5, 0.45), "P54": (0.5, 0.6)}


def scene_pic(sid, t):
    s = SCN[sid]; lt = t - s["start"]; d = s["dur"]; u = lt / d; camtxt = ST[sid]["camera"]
    if sid == "O1": return intro_frame(lt)
    if sid == "O2": return headphone_frame(lt)
    if sid == "P01": return cam(load("P01"), 1.0 + 0.015 * ease(u))
    if sid == "P18":   # opens on the approved P17 image (the photo pinned to the board) as a cutaway
        cut17 = ev("P18", "HALO")[0] - 0.25
        if lt < cut17: return cam(load("P17"), 1.0 + 0.04 * ease(lt / cut17), *TARGET["P17"])
        return cam(load("P18"), 1.0 + 0.04 * ease((lt - cut17) / (d - cut17)))
    if sid == "P28":   # dissolves to the approved P29 (the recorder) mid-line
        tr = d * 0.45; w = ease((lt - tr) / 0.4)
        A = cam(load("P28"), 1.0 + 0.05 * ease(lt / tr), *TARGET["P28"]) if w < 1 else None
        B = cam(load("P29"), 1.0 + 0.05 * ease((lt - tr) / (d - tr)), *TARGET["P29"]) if w > 0 else None
        return A if w <= 0 else (B if w >= 1 else A * (1 - w) + B * w)
    if sid == "P02": return p02_frame(lt)
    if sid == "P07":
        return cam(load("P07"), 1.12, 0.5, 0.40 + 0.20 * ease(lt / (d * 0.72)))  # tilt dish -> horizon; hold on the horizon
    if sid == "P13": r = 0.78 * ease(clamp((lt - 0.2) / (d - 0.2)) ** 0.9); return cam(p13_reveal(r), 1.0 + 0.06 * ease(u), 0.62, 0.36)
    if sid == "P15":
        A = cam(load("P15a"), 1.0 + 0.06 * ease(lt / 4.6), 0.62, 0.5); B = cam(load("S17"), 1.25, 0.61, 0.68)
        w = ease((lt - 3.7) / 0.9); return A if w <= 0 else (B if w >= 1 else A * (1 - w) + B * w)
    if sid == "P16": z = 1.55 - 0.47 * ease(u); return cam(load("P13_PHOTO"), z, 0.62 - 0.12 * ease(u), 0.343 + 0.157 * ease(u))
    if sid == "P21":
        if lt < P21_IN: return cam(load("P20"), 1.02 + 0.03 * ease(lt / P21_IN))
        o = g_p21(lt); w = ease((lt - P21_IN) / 0.35); return o if w >= 1 else cam(load("P20"), 1.05) * (1 - w) + o * w
    if sid == "P22":
        cut = ev("P22", "N", 1)[0] - 0.2
        return g_p22(lt) if lt < cut else cam(load("P20"), 1.02 + 0.02 * ease((lt - cut) / (d - cut)))
    if sid == "P25":
        t0, t1 = ev("P25", "SCREEN"); c1, c2 = t0 + (t1 - t0) * 0.33, t0 + (t1 - t0) * 0.66
        return cam(load("P25b" if c1 <= lt < c2 else "P25a"))
    if sid == "P26": return g_p26(lt) if lt < P26_CUT else cam(load("P26"), 1.0 + 0.03 * ease((lt - P26_CUT) / (d - P26_CUT)))
    if sid == "P30": return g_p30(lt)
    if sid == "P31": return g_p31(lt)
    if sid == "P32": return g_p32(lt)
    if sid == "P34":
        a = cold(cam(load("S08"), 1.0 + 0.05 * ease(u))); gh = cold(cam(load("S08"), 1.0 + 0.05 * ease(u), dx=-9, dy=-3))
        k = 0.20 * (0 if 0.52 < u < 0.56 else 1); return a * (1 - k) + gh * k
    if sid == "P37": return cam(load("P35"), 1.0) * 0.62
    if sid == "P43":
        z = 1.04 + 0.06 * ease(u); return cam(load("P43"), z, 0.5 + 0.004 * math.sin(t * 7.1) + 0.002 * math.sin(t * 13.3), 0.5 + 0.004 * math.sin(t * 5.3 + 1) + 0.002 * math.sin(t * 17.1))
    if sid == "P44":
        k = 1 - ease(lt / 1.2); z = 1.0 + 0.05 * ease(u); cx, cy = TARGET["P44"]
        return cam(load("P44"), z + 0.02 * k, cx + k * (0.004 * math.sin(t * 7.1) + 0.002 * math.sin(t * 13.3)), cy + k * 0.004 * math.sin(t * 5.3 + 1))
    if sid == "P45":
        A = cam(load("P13_PHOTO"), 1.45, 0.62, 0.36); B = cam(load("P45"), 1.0 + 0.04 * ease((lt - 5.6) / (d - 5.6)))
        w = ease((lt - 5.6) / 1.8); return A if w <= 0 else (B if w >= 1 else A * (1 - w) + B * w)
    if sid == "P52": return g_p52(lt)
    if sid == "P53": return cam(load("P53"))
    if sid == "P54":
        a = cam(load("P54"), 1.0 + 0.06 * ease(u), 0.5, 0.6); hs = ev("P54", "HOLD")[0]; tb = 0.70 * hs
        b = math.exp(-((lt - tb) / 0.16) ** 2)  # one faint cold white-blue blink on the ridge line
        if b > 0.003:
            z = 1.0 + 0.06 * ease(u); bw, bh = W / z, H / z; x0 = min(max(0.5 * W - bw / 2, 0), W - bw); y0 = min(max(0.6 * H - bh / 2, 0), H - bh)
            px, py = (1013 - x0) * z, (674 - y0) * z; G = np.zeros((H, W), np.float32); cv2.circle(G, (int(px), int(py)), 2, 1.0, -1, cv2.LINE_AA)
            G = G * 0.9 + cv2.GaussianBlur(G, (0, 0), 6) * 6 + cv2.GaussianBlur(G, (0, 0), 18) * 5
            a = a + G[..., None] * np.float32([170, 215, 255]) * b * 0.85
        return a
    img = IMG.get(sid, sid); z, cx, cy = motion(camtxt, u, t)
    if sid in TARGET: cx, cy = TARGET[sid]
    if sid == "P10": cx = 0.45 + 0.10 * ease(u)
    a = cam(load(img), z, cx, cy)
    if sid in ("P04", "P05"): a = archive(a, 1.0)
    if sid == "P06": a = archive(a, 1 - ease((lt - (ev("P06", "SCREEN")[0] - 0.4)) / 1.2))
    if sid == "P03": a = snow(a, t)
    return a


# transitions at the START of each scene; default dissolve 0.5 s (centred on the boundary)
TRANS = {"P01": ("none", 0), "P02": ("none", 0), "O1": ("cut", 0), "O2": ("cut", 0), "P03": ("fadein", 0.5), "P04": ("dissolve", 0.6),
         "P08": ("dissolve", 0.4), "P13": ("dissolve", 0.4), "P18": ("cut", 0), "P21": ("dissolve", 0.4), "P25": ("cut", 0),
         "P26": ("cut", 0), "P30": ("cut", 0), "P31": ("cut", 0), "P32": ("cut", 0), "P39": ("dissolve", 0.4), "P43": ("cut", 0),
         "P44": ("cut", 0), "P46": ("cut", 0), "P50": ("dissolve", 0.4), "P52": ("cut", 0), "P54": ("dissolve", 0.8)}
DEF_TR = ("dissolve", 0.35)


def scene_index(t):
    for k in range(len(SC) - 1, -1, -1):
        if t >= SC[k]["start"] - 1e-6: return k
    return 0


def scene_full(k, t):
    sid = SC[k]["id"]; a = scene_pic(sid, t); lt = t - SC[k]["start"]
    if sid == "P03":
        ta = ease((lt - 0.3) / 1.2)
        if ta > 0:
            band = np.exp(-((np.arange(H, dtype=np.float32) - 500) / 120) ** 2)[:, None, None]; a = a * (1 - 0.45 * ta * band)
            if "TITLE_SH" not in _src: _src["TITLE_SH"] = title_layer().filter(ImageFilter.GaussianBlur(6))
            sh = _src["TITLE_SH"]; a = comp(a, Image.merge("RGBA", (*[Image.new("L", (W, H), 0)] * 3, sh.getchannel("A"))), 2, 3, 0.8 * ta)
            a = comp(a, title_layer(), 0, 0, ta)
    if sid == "P01": a = p01_text(a, lt)
    if sid == "P25": a = p25_counter(a, lt)
    if sid == "P26": a = p26_mini(a, lt)
    if sid == "P41": a = g_schematic(a, lt - (ev("P41", "N")[0] - 0.4))
    if sid == "P37": a = p37_just_me(a, lt)
    if sid == "P48": a = g_p48(a, lt)
    return a


def p01_text(a, lt):
    txt = "DAY 3 · 02:14 · CONSOLE 1 · KEYBOARD INPUT · 101 CHARACTERS"; t0 = 0.1; n = int((lt - t0) * 26) + 1
    if lt < t0: return a
    L = layer(); d = ImageDraw.Draw(L); d.text((120, 400), "MISSION RECORDER", font=F_LAB, fill=AMBER_DIM + (255,)); y = 446; left = n
    for l in textwrap.wrap(txt, 30):
        sh = l[:max(left, 0)]; left -= len(l)
        if sh: d.text((120, y), sh, font=F_TXT, fill=AMBER + (255,))
        y += 48
    if n <= len(txt) + 4 or int(lt * 2) % 2 == 0:
        lines = textwrap.wrap(txt[:n], 30) or [""]; x = 120 + F_TXT.getlength(lines[-1]) + 6; yy = 446 + 48 * (len(lines) - 1)
        d.rectangle([x, yy + 6, x + 16, yy + 40], fill=AMBER + (220,))
    return comp(a, L, 0, 0, clamp(lt / 0.2) * clamp((SCN["P01"]["dur"] - 0.05 - lt) / 0.15))


def p37_just_me(a, lt):
    """Part 1's final screen, 'Just me.', glowing and slowly fading (reflected in the dark handheld in her lap)."""
    if "P37_P" not in _src:
        im, _ = panel("IRA → EARTH · DAY 41", "Just me.", 99, False); g = im.filter(ImageFilter.GaussianBlur(16)); _src["P37_P"] = (im, g)
    im, g = _src["P37_P"]; d = SCN["P37"]["dur"]; al = clamp(lt / 0.8) * (1 - 0.88 * ease(lt / (d - 0.6)))
    x, y = (W - im.size[0]) // 2 - 120, int(H * 0.60)
    a = comp(a, g, x, y, al * 0.7); return comp(a, im, x, y, al)


def p25_counter(a, lt):
    t0, t1 = ev("P25", "SCREEN"); c1, c2 = t0 + (t1 - t0) * 0.33, t0 + (t1 - t0) * 0.66
    m = 40 * clamp((lt - t0) / (c1 - t0)) + 40 * clamp((lt - c1) / (c2 - c1)) + 3 * clamp((lt - c2) / (t1 - c2))
    L = Image.new("RGBA", (380, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle([0, 0, 379, 109], radius=10, fill=(14, 10, 6, 190), outline=AMBER_DIM + (170,), width=2)
    d.text((28, 18), "ELAPSED", font=F_LAB, fill=AMBER_DIM + (255,)); d.text((28, 50), f"+{int(m):02d} MIN", font=F_TXT, fill=AMBER + (255,))
    return comp(a, L, 96, H - 120 - 110, clamp((lt - t0) / 0.2))


def composite(t):
    if t >= E1["start"]: return end_frame(t - E1["start"]), False
    k = scene_index(t); sid = SC[k]["id"]; a = scene_full(k, t); lt = t - SC[k]["start"]
    tr, d = TRANS.get(sid, DEF_TR)
    if sid in ("O1", "O2"): return a, False
    if k > 0 and tr == "dissolve" and lt < d / 2:
        w = 0.5 + lt / d; a = scene_full(k - 1, t) * (1 - w) + a * w
    if tr in ("dip",) and lt < d / 2: a = a * (lt / (d / 2))
    if tr == "fadein" and lt < d: a = a * ease(lt / d)
    if k + 1 < len(SC):
        ntr, nd = TRANS.get(SC[k + 1]["id"], DEF_TR); rem = SC[k + 1]["start"] - t
        if ntr == "dissolve" and rem < nd / 2: w = 0.5 - rem / nd; a = a * (1 - w) + scene_full(k + 1, t) * w
        if ntr == "dip" and rem < nd / 2: a = a * (rem / (nd / 2))
    if sid == "P54":  # silence, then black
        hs = SC[k]["start"] + ev("P54", "HOLD")[0]; a = a * (1 - ease((t - hs - 0.2) / 1.1))
    return a, True


DYN = ("P21_", "P30_", "P32_", "P52_")


def trim_cache():
    """Per-text-state frames are only reused for a few frames: keep at most 6 of them (the full-res cache OOM'd)."""
    dyn = [k for k in _src if isinstance(k, str) and k.startswith(DYN)]
    for k in dyn[:-6]: del _src[k]


def render_frame(n):
    trim_cache(); t = n / FPS; a, scene = composite(t)
    if scene: a = draw_overlays(a, t)
    return np.clip(a, 0, 255).astype(np.uint8).tobytes()


def preflight():
    ids = [s["id"] for s in SC]; assert ids == [s["id"] for s in story.SCENES], "scene order mismatch with cut.py"
    need = set()
    for sid in ids:
        if sid in ("O1", "O2", "P21", "P22", "P26", "P30", "P31", "P32", "P52"): continue
        need.add(IMG.get(sid, sid))
    need |= {"P01", "P15a", "S17", "P25a", "P25b", "MEERA", "P13", "S09", "P45", "P26", "P20", "P35", "P44", "P17", "P18", "P28", "P29"}
    need.discard("P13_PHOTO"); need -= {"P02", "P15", "P25", "P22"}
    missing = []
    for n in sorted(need):
        try: load(n)
        except Exception as e: missing.append(f"{n}: {e}")
    return missing, sorted(need)


def main():
    os.makedirs(OUT, exist_ok=True); args = sys.argv[1:]
    missing, used = preflight()
    if missing: sys.exit("Missing sources: " + "; ".join(missing))
    print(f"preflight: {len(SC)} entries in cut.py order; sources OK:", ", ".join(used))
    if "--stills" in args:
        d = os.path.join(OUT, "stills"); os.makedirs(d, exist_ok=True)
        pts = [(s["id"], s["start"] + s["dur"] * 0.62) for s in SC] + [("E1", E1["start"] + 2.5)]
        t3 = [e["t"] for e in SCN["P52"]["events"]][2]
        extra = [("P02_end", S("P02") + 1.6), ("P13_r", S("P13") + 2.5), ("P18_cutaway", S("P18") + 0.6), ("P21_a", S("P21") + 1.5),
                 ("P21_b", S("P21") + 9), ("P22_b", S("P22") + 9), ("P25_b", S("P25") + 1.2), ("P26_a", S("P26") + 1.5), ("P26_b", S("P26") + 9),
                 ("P28_b", S("P28") + 10), ("P52_a", S("P52") + 8), ("P52_312a", S("P52") + t3 + 0.5), ("P52_312", S("P52") + t3 + 2.6),
                 ("P54_blink", S("P54") + 0.7 * ev("P54", "HOLD")[0]), ("P54_end", S("P54") + SCN["P54"]["dur"] - 0.1), ("P01_s", S("P01") + 0.4),
                 ("P45_a", S("P45") + 2), ("O1_a", S("O1") + 2.5), ("O1_b", S("O1") + 4.6), ("O1_hit", S("O1") + 5.15), ("O1_sweep", S("O1") + 6.2), ("O1_word", S("O1") + 7.6), ("O1_bloom", S("O1") + 9.0), ("O1_orig", S("O1") + 11.0), ("O1_hold", S("O1") + 13.0), ("O1_out", S("O1") + 14.3), ("O2_a", S("O2") + 0.5), ("O2_b", S("O2") + 2.5), ("P03_t", S("P03") + 1.5), ("P41_s", S("P41") + 10)]
        for name, t in pts + extra:
            Image.frombytes("RGB", (W, H), render_frame(int(round(t * FPS)))).save(os.path.join(d, f"{name}.jpg"), quality=88)
        print("stills in", d); return
    a0, a1 = 0.0, TOTAL
    if "--range" in args: i = args.index("--range"); a0, a1 = float(args[i + 1]), float(args[i + 2])
    n0, n1 = int(round(a0 * FPS)), int(round(a1 * FPS)); seg = 3000; parts = []
    for k, s0 in enumerate(range(n0, n1, seg)):
        s1 = min(s0 + seg, n1); p = os.path.join(OUT, f"_seg_{s0:05d}_{s1:05d}.mp4"); parts.append(p)
        if os.path.exists(p) and "--fresh" not in args: print("  reuse", os.path.basename(p)); continue
        tmp = p + ".part.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-tune", "film", "-profile:v", "high", "-pix_fmt", "yuv420p",
                               "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-x264-params", "threads=3", tmp], stdin=subprocess.PIPE)
        with Pool(3, maxtasksperchild=600) as pool:
            for j, buf in enumerate(pool.imap(render_frame, range(s0, s1), chunksize=10)):
                ff.stdin.write(buf)
                if j % 900 == 0: print(f"  frame {s0 + j}/{n1}", flush=True)
        ff.stdin.close(); assert ff.wait() == 0; os.replace(tmp, p)
    annexb = os.path.join(OUT, "_picture.h264")
    with open(annexb, "wb") as fo:
        for p in parts:
            fo.write(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-c:v", "copy", "-bsf:v", "h264_mp4toannexb", "-f", "h264", "-"],
                                    capture_output=True, check=True).stdout)
    pic = os.path.join(OUT, "_picture.mp4" if "--range" not in args else "_preview_pic.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-fflags", "+genpts", "-r", str(FPS), "-f", "h264", "-i", annexb, "-c:v", "copy",
                    "-video_track_timescale", "15360", pic], check=True); os.remove(annexb)
    master = os.path.join(WK, "audio", "master.wav")
    final = os.path.join(OUT, "NobodyAnswered41Days_Part2_SomeoneHadToAnswer_v3.mp4" if "--range" not in args else "_preview.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-ss", f"{a0:.3f}", "-t", f"{a1 - a0:.3f}", "-i", master, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "320k", "-ar", "48000", "-movflags", "+faststart", "-shortest", final], check=True)
    print("wrote", final)


if __name__ == "__main__":
    main()
