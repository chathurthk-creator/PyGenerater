"""Frame compositor: camera moves, transitions, film texture, subtitles, intro/outro.

Frames are rendered in parallel segments (one ffmpeg/x264 process per worker),
then concatenated losslessly and muxed with the loudness-normalised mix.
"""
from __future__ import annotations

import math
import os
import subprocess
from collections import OrderedDict
from multiprocessing import get_context
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from src.longform import visuals as V
from src.longform.timeline import INTRO_S, Timeline

W, H, FPS = 1920, 1080, 30
XFADE = 0.7
DIP = 1.1
_ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]

_TL: Timeline | None = None      # set in each worker (fork)
_OPTS: dict = {}


def _ease(p):
    p = min(max(p, 0.0), 1.0)
    return p * p * (3 - 2 * p)


# ── camera ──────────────────────────────────────────────────────────────────
def _register_geom():
    pw, ph = 960, 1120
    x0, y0 = V.CW / 2 - pw - 10, V.CH / 2 - ph / 2
    return x0, y0


def camera(v: dict, idx: int):
    """(center0, zoom0, center1, zoom1) on the oversized canvas. zoom 1 = full canvas."""
    cx, cy = V.CW / 2, V.CH / 2
    k = v["kind"]
    drift = 40 if idx % 2 else -40
    default = ((cx - drift, cy + 10), 1.0, (cx + drift, cy - 10), 1.09)
    if k == "register" and v.get("reveal") != "none" and not v.get("closed"):
        x0, y0 = _register_geom()
        names = (x0 + 470, y0 + 520)
        if v.get("focus") == "handwriting":
            return (names, 1.35, (x0 + 420, y0 + 400), 1.75)
        if v.get("focus") == "signature":
            return ((x0 + 1200, y0 + 560), 1.3, (x0 + 1180, y0 + 520), 1.6)
        if v.get("focus") == "rows":
            return ((x0 + 520, y0 + 300), 1.55, (x0 + 520, y0 + 760), 1.55)
        if v.get("note"):
            return ((x0 + 1300, y0 + 700), 1.3, (x0 + 1480, y0 + 840), 1.8)
        if v.get("eighth"):
            return ((x0 + 500, y0 + 760), 1.45, (x0 + 420, y0 + 920), 1.95)
        if v.get("light"):
            return ((x0 + 600, y0 + 700), 1.15, (x0 + 480, y0 + 880), 1.55)
        if v.get("reveal") == "progressive":
            return ((x0 + 520, y0 + 420), 1.5, (x0 + 520, y0 + 560), 1.3)
    if k == "photo" and v.get("focus") == "apart":
        return ((cx, cy), 1.05, (1517, 690), 1.85)
    if k == "photo" and v.get("side") != "back":
        return ((cx, cy), 1.0, (cx - 60, cy + 30), 1.14)
    if k == "package":
        return ((cx, cy), 1.0, (cx + 120, cy - 40), 1.16)
    if k == "quote":
        return ((cx, cy), 1.0, (cx, cy), 1.06)
    if k in ("location",):
        return ((cx, cy + 40), 1.0, (cx, cy - 20), 1.08)
    if k == "map":
        return ((cx, cy), 1.0, (cx + 60, cy + 40), 1.12)
    return default


def _view(shot, idx, t):
    (c0, z0, c1, z1) = camera(shot.visual, idx)
    p = _ease((t - shot.start) / max(shot.end - shot.start, 0.1))
    cx = c0[0] + (c1[0] - c0[0]) * p
    cy = c0[1] + (c1[1] - c0[1]) * p
    z = z0 + (z1 - z0) * p
    vw, vh = V.CW / z, V.CH / z
    cx = min(max(cx, vw / 2), V.CW - vw / 2)
    cy = min(max(cy, vh / 2), V.CH - vh / 2)
    s = W / vw
    return np.float32([[s, 0, -(cx - vw / 2) * s], [0, s, -(cy - vh / 2) * s]])


# ── plate state ─────────────────────────────────────────────────────────────
def _state(shot, t) -> tuple[int, dict]:
    v = shot.visual
    mode, steps = V.reveal_steps(v)
    ctx = {}
    dur = max(shot.end - shot.start, 0.1)
    if mode == "none":
        return 0, ctx
    if mode == "lines":
        return sum(1 for ln in shot.lines if ln.start <= t + 0.08), ctx
    if mode == "words":
        text = v["text"].replace("\"", "").strip()
        n = len(v["text"].split())
        for ln in shot.lines:
            if ln.text.replace("\"", "").strip() == text and ln.words:
                if t < ln.start:
                    return 0, ctx
                spoken = sum(1 for w in ln.words if ln.start + w["start"] <= t + 0.05)
                return min(n, int(round(spoken * n / len(ln.words)))), ctx
        return min(n, int((t - shot.start) / 1.4 * n) + 1), ctx
    if v["kind"] == "register" and v.get("eighth"):
        return min(steps - 1, int(max(t - shot.start - 0.3, 0) / 0.3)), ctx
    span = 0.55 if v["kind"] != "dossier" else 0.4
    st = min(steps, int((t - shot.start) / (dur * span) * steps))
    if v["kind"] == "dossier" and v.get("stamp"):
        if t >= shot.lines[-1].start - 0.05:
            st = 100
    if v["kind"] == "register" and v.get("reveal") == "progressive":
        st = min(7, int((t - shot.start) / (dur * 0.5) * 7))
    return st, ctx


class PlateCache:
    def __init__(self, size=10):
        self.size = size
        self.d: OrderedDict = OrderedDict()

    def get(self, shot_idx, shot, state, ctx):
        key = (shot_idx, state)
        if key in self.d:
            self.d.move_to_end(key)
            return self.d[key]
        arr = V.render_plate(shot.visual, state, ctx)
        self.d[key] = arr
        if len(self.d) > self.size:
            self.d.popitem(last=False)
        return arr


# ── overlays ────────────────────────────────────────────────────────────────
def _vignette():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    v = 1 - 0.42 * np.clip(r - 0.35, 0, 1) ** 1.6
    return v[..., None].astype(np.float32)


def _grade_lut():
    x = np.arange(256, dtype=np.float32) / 255
    s = x + 0.10 * np.sin(2 * np.pi * x) * (x - x * x) * 2   # gentle S-curve
    s = np.clip((x - 0.5) * 1.08 + 0.5, 0, 1) * 0.5 + s * 0.5
    r = np.clip(s * 1.02 + 0.006, 0, 1)
    g = np.clip(s * 1.0 + 0.008 * (1 - x), 0, 1)
    b = np.clip(s * 0.96 + 0.035 * (1 - x) ** 2, 0, 1)
    lut = np.stack([r, g, b], 1) * 255
    return np.clip(lut, 0, 255).astype(np.uint8).reshape(256, 1, 3)


def _grain_bank(n=12, amp=3.2):
    rng = np.random.default_rng(99)
    bank = []
    for _ in range(n):
        g = rng.normal(0, amp, (H // 2, W // 2)).astype(np.float32)
        g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)
        bank.append(g[..., None])
    return bank


def _sub_rgba(text, f):
    """Subtitle: text on a soft translucent plate (readable over bright paper)."""
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    b = tmp.textbbox((0, 0), text, font=f)
    tw, th = b[2] - b[0], f.size
    px, py = 28, 14
    im = Image.new("RGBA", (tw + px * 2, int(th * 1.25) + py * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], radius=12, fill=(6, 6, 8, 150))
    d.text((px - b[0], py + 2), text, font=f, fill=(250, 248, 240, 255))
    return np.asarray(im)


def _text_rgba(text, f, fill=(245, 240, 228), shadow=True, pad=30, spacing=0):
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    if spacing:
        tw = sum(tmp.textlength(c, font=f) for c in text) + spacing * (len(text) - 1)
        th = f.size * 1.3
    else:
        b = tmp.textbbox((0, 0), text, font=f)
        tw, th = b[2] - b[0], b[3] - b[1] + f.size * 0.35
    im = Image.new("RGBA", (int(tw + pad * 2), int(th + pad * 2)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if spacing:
        V.spaced(d, (pad, pad), text, f, fill + (255,), spacing)
    else:
        d.text((pad, pad), text, font=f, fill=fill + (255,))
    if shadow:
        a = im.split()[3].filter(ImageFilter.GaussianBlur(7))
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        sh.putalpha(a.point(lambda v: min(255, int(v * 2.2))))
        sh.alpha_composite(im)
        im = sh
    return np.asarray(im)


def _blend(frame, rgba, x, y, alpha=1.0):
    h, w = rgba.shape[:2]
    x, y = int(x), int(y)
    x0, y0 = max(x, 0), max(y, 0)
    x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    src = rgba[y0 - y:y1 - y, x0 - x:x1 - x]
    a = src[..., 3:4].astype(np.float32) / 255 * alpha
    roi = frame[y0:y1, x0:x1]
    frame[y0:y1, x0:x1] = roi * (1 - a) + src[..., :3].astype(np.float32) * a


class Overlays:
    def __init__(self, tl: Timeline, burn_subs: bool):
        self.tl = tl
        self.vig = _vignette()
        self.lut = _grade_lut()
        self.grain = _grain_bank()
        self.burn = burn_subs
        self.sub_cache: dict = {}
        self.sub_font = V.font("sans", 42, "Medium")
        self.tag = _text_rgba("CS VAULT  ·  DARK FILES   |   FICTION", V.font("cond", 24, "Light"),
                              (220, 210, 190), spacing=4)
        self.chapters: dict = {}
        rng = np.random.default_rng(5)
        self.rain = (rng.uniform(0, W, 420), rng.uniform(0, H, 420), rng.uniform(0.6, 1.0, 420))
        self.sub_idx = 0

    def chapter(self, n, title):
        key = (n, title)
        if key not in self.chapters:
            a = _text_rgba(f"CHAPTER {_ROMAN[n]}", V.font("cond", 30, "Light"), V.AMBER, spacing=10)
            b = _text_rgba(title, V.font("serif", 76, "Bold"), (240, 232, 214))
            self.chapters[key] = (a, b)
        return self.chapters[key]

    def subtitle_at(self, t):
        for a, b, txt in self.tl.subs:   # small list; linear scan is fine
            if a <= t < b:
                if txt not in self.sub_cache:
                    self.sub_cache[txt] = _sub_rgba(txt, self.sub_font)
                return self.sub_cache[txt]
        return None


def _rain(frame, ov, t, strength=1.0):
    xs, ys, sp = ov.rain
    layer = np.zeros((H, W), np.uint8)
    x = (xs - 180 * t * sp) % W
    y = (ys + 1500 * t * sp) % H
    for i in range(len(xs)):
        L = 26 + 34 * sp[i]
        cv2.line(layer, (int(x[i]), int(y[i])), (int(x[i] - L * 0.12), int(y[i] + L)), int(150 * sp[i]), 1, cv2.LINE_AA)
    frame += (layer.astype(np.float32)[..., None] * 0.22 * strength) * np.array([0.85, 0.9, 1.0], np.float32)


def _sirens(frame, t, t0):
    k = min(max((t - t0) / 6.0, 0), 1)
    if k <= 0:
        return
    ph = math.sin(2 * math.pi * 1.4 * t)
    red = max(ph, 0) * 40 * k
    blue = max(-ph, 0) * 46 * k
    ramp = np.linspace(1, 0.2, W, dtype=np.float32)[None, :, None]
    frame += ramp * np.array([red, 0, red * 0.15], np.float32) + ramp[:, ::-1] * np.array([0, blue * 0.3, blue], np.float32)


# ── intro / outro ───────────────────────────────────────────────────────────
class Brand:
    def __init__(self, story):
        self.story = story
        size = 560
        dial = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        d = ImageDraw.Draw(dial)
        c = size / 2
        d.ellipse([20, 20, size - 20, size - 20], outline=(200, 170, 110, 255), width=6)
        d.ellipse([70, 70, size - 70, size - 70], outline=(140, 120, 90, 255), width=2)
        for k in range(60):
            a = k / 60 * 2 * math.pi
            r0 = c - 40 - (16 if k % 5 == 0 else 6)
            d.line([(c + r0 * math.cos(a), c + r0 * math.sin(a)), (c + (c - 40) * math.cos(a), c + (c - 40) * math.sin(a))],
                   fill=(200, 170, 110, 255), width=3 if k % 5 == 0 else 1)
        for k in range(8):
            a = k / 8 * 2 * math.pi
            d.line([(c + 95 * math.cos(a), c + 95 * math.sin(a)), (c + 175 * math.cos(a), c + 175 * math.sin(a))],
                   fill=(110, 96, 74, 255), width=10)
        self.dial = np.asarray(dial)
        inner = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        di = ImageDraw.Draw(inner)
        di.ellipse([c - 95, c - 95, c + 95, c + 95], fill=(16, 16, 18, 255), outline=(200, 170, 110, 255), width=4)
        di.text((c, c + 4), "CS", font=V.font("serif", 96, "Bold"), fill=(230, 200, 140, 255), anchor="mm")
        self.inner = np.asarray(inner)
        self.vault = _text_rgba("CS VAULT", V.font("cond", 92, "Medium"), (236, 228, 210), spacing=26)
        self.dark = _text_rgba("DARK FILES", V.font("cond", 60, "Bold"), (200, 40, 40), spacing=30)
        self.orig = _text_rgba("A  CS VAULT  DARK FILES  ORIGINAL", V.font("cond", 34, "Light"), V.AMBER, spacing=8)
        self.title = _text_rgba(story["title"], V.font("serif", 150, "Bold"), (240, 232, 214))
        self.tag = _text_rgba(story["tagline"], V.font("serif", 46, "Regular"), (200, 192, 176))
        self.fic = _text_rgba("A WORK OF FICTION", V.font("cond", 64, "Medium"), (236, 228, 210), spacing=18)
        f = V.font("sans", 34, "Regular")
        tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
        self.disc = [_text_rgba(l, f, (190, 184, 170), shadow=False) for l in V.wrap(tmp, story["disclaimer"], f, 1300)]
        self.bg = np.asarray(V.dark_bg(41, (8, 9, 12), (24, 22, 20)).resize((W, H)), np.float32)
        credits = ["Written & produced by CS VAULT",
                   story.get("narration_credit", "Narration: neural text-to-speech voice"),
                   "Original score & sound design: generated for this production",
                   "All characters, companies and events are fictional."]
        self.end_title = _text_rgba(story["title"], V.font("serif", 110, "Bold"), (240, 232, 214))
        self.credits = [_text_rgba(c, V.font("sans", 34, "Regular"), (190, 184, 170), shadow=False) for c in credits]
        self.sub = _text_rgba("SUBSCRIBE FOR MORE DARK FILES", V.font("cond", 46, "Medium"), V.AMBER, spacing=10)

    def _center(self, frame, rgba, y, a):
        if a > 0.003:
            _blend(frame, rgba, W / 2 - rgba.shape[1] / 2, y, a)

    def intro(self, t):
        f = self.bg.copy() * min(t / 1.2, 1.0)
        # logo 0–8.2
        a = _ease((t - 0.4) / 1.6) * (1 - _ease((t - 7.9) / 0.6))
        if a > 0:
            ang = -min(t, 7.2) * 28 + (0 if t < 7.2 else 0)
            M = cv2.getRotationMatrix2D((280, 280), ang, 1.0)
            rot = cv2.warpAffine(self.dial, M, (560, 560), flags=cv2.INTER_LINEAR)
            _blend(f, rot, W / 2 - 280, 150, a)
            _blend(f, self.inner, W / 2 - 280, 150, a)
            self._center(f, self.vault, 730, a)
            if t >= 7.2:
                flash = max(0, 1 - (t - 7.2) / 0.25)
                f += flash * 70
                self._center(f, self.dark, 850, a)
        # title 8.5–14.2
        a = _ease((t - 8.5) / 0.9) * (1 - _ease((t - 13.8) / 0.7))
        if a > 0:
            if t >= 8.5:
                f += max(0, 1 - (t - 8.5) / 0.3) * 40
            self._center(f, self.orig, 330, a)
            self._center(f, self.title, 400, a)
            self._center(f, self.tag, 620, a * _ease((t - 9.6) / 1.0))
        # disclaimer 14.6–19.4
        a = _ease((t - 14.6) / 0.8) * (1 - _ease((t - 19.0) / 0.8))
        if a > 0:
            self._center(f, self.fic, 380, a)
            for i, l in enumerate(self.disc):
                self._center(f, l, 510 + i * 54, a)
        return f

    def outro(self, t, total):
        f = self.bg.copy() * min(t / 1.0, 1.0)
        a = _ease((t - 0.6) / 1.0) * (1 - _ease((t - (total - 1.6)) / 1.4))
        self._center(f, self.end_title, 220, a)
        for i, c in enumerate(self.credits):
            self._center(f, c, 470 + i * 62, a * _ease((t - 1.6 - i * 0.5) / 0.8))
        self._center(f, self.sub, 820, a * _ease((t - 4.5) / 0.8))
        return f


# ── main frame function ─────────────────────────────────────────────────────
class Renderer:
    def __init__(self, tl: Timeline, burn_subs=True):
        self.tl = tl
        self.cache = PlateCache(12)
        self.ov = Overlays(tl, burn_subs)
        self.brand = Brand(tl.story)
        self.shot_starts = [s.start for s in tl.shots]
        self.siren_t = next((a for a, n in tl.sfx if n == "sirens"), None)

    def _shot_frame(self, i, t):
        shot = self.tl.shots[i]
        st, ctx = _state(shot, t)
        plate = self.cache.get(i, shot, st, ctx)
        M = _view(shot, i, t)
        return cv2.warpAffine(plate, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)

    def _story_frame(self, t):
        shots = self.tl.shots
        i = max(0, int(np.searchsorted(self.shot_starts, t, side="right")) - 1)
        frame = None
        # transition into shot i+1?
        if i + 1 < len(shots):
            b = shots[i + 1].start
            dip = shots[i + 1].scene_first
            half = (DIP if dip else XFADE) / 2
            if t >= b - half:
                u = (t - (b - half)) / (2 * half)
                if dip:
                    frame = self._shot_frame(i, t) * (1 - _ease(u * 2))
                else:
                    frame = self._shot_frame(i, t) * (1 - _ease(u)) + self._shot_frame(i + 1, t) * _ease(u)
        if frame is None and i > 0:
            b = shots[i].start
            dip = shots[i].scene_first
            half = (DIP if dip else XFADE) / 2
            if t < b + half:
                u = (t - (b - half)) / (2 * half)
                if dip:
                    frame = self._shot_frame(i, t) * _ease(u * 2 - 1)
                else:
                    frame = self._shot_frame(i - 1, t) * (1 - _ease(u)) + self._shot_frame(i, t) * _ease(u)
        if frame is None:
            frame = self._shot_frame(i, t)
        shot = shots[min(i, len(shots) - 1)]
        cur = shots[i]
        if cur.visual.get("rain"):
            _rain(frame, self.ov, t)
        if cur.visual.get("sirens") and self.siren_t is not None:
            _sirens(frame, t, self.siren_t)
        # chapter card
        if cur.scene_first and cur.scene_title:
            n = sum(1 for s in shots[: i + 1] if s.scene_first and s.scene_title) - 1
            a, b = self.ov.chapter(n, cur.scene_title)
            dt = t - cur.start
            al = _ease((dt - 0.4) / 0.7) * (1 - _ease((dt - 4.2) / 0.8))
            if al > 0:
                _blend(frame, a, 96, 80, al)
                _blend(frame, b, 92, 126, al)
        # fade from intro / to outro
        if t < self.tl.story_start + 1.0:
            frame *= _ease(t - self.tl.story_start)
        if t > self.tl.story_end - 1.4:
            frame *= 1 - _ease((t - (self.tl.story_end - 1.4)) / 1.4)
        return frame

    def frame(self, n: int) -> np.ndarray:
        t = n / FPS
        tl = self.tl
        if t < tl.story_start:
            f = self.brand.intro(t)
            story = False
        elif t >= tl.story_end:
            f = self.brand.outro(t - tl.story_end, tl.duration - tl.story_end)
            story = False
        else:
            f = self._story_frame(t)
            story = True
        # film texture
        flick = 1.0 + 0.012 * math.sin(t * 13.1) * math.sin(t * 3.7)
        f *= self.ov.vig * flick
        f += self.ov.grain[n % len(self.ov.grain)]
        if story:
            if self.ov.burn:
                sub = self.ov.subtitle_at(t)
                if sub is not None:
                    _blend(f, sub, W / 2 - sub.shape[1] / 2, H - 132, 1.0)
            _blend(f, self.ov.tag, W - self.ov.tag.shape[1] - 40, 36, 0.55)
        out = np.clip(f, 0, 255).astype(np.uint8)
        return cv2.LUT(out, self.ov.lut)


# ── parallel encode ─────────────────────────────────────────────────────────
def _worker(args):
    a, b, out_path, crf, preset = args
    r = Renderer(_TL, _OPTS.get("burn_subs", True))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", preset, "-crf", str(crf),
           "-pix_fmt", "yuv420p", "-profile:v", "high", "-threads", "2", "-g", str(FPS * 2),
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(out_path)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(a, b):
        p.stdin.write(r.frame(n).tobytes())
    p.stdin.close()
    p.wait()
    return out_path


def render_video(tl: Timeline, audio: Path, out_mp4: Path, work: Path, workers=4, crf=18,
                 preset="medium", burn_subs=True, start=None, end=None, log=print) -> Path:
    global _TL, _OPTS
    _TL, _OPTS = tl, {"burn_subs": burn_subs}
    total = int(round(tl.duration * FPS))
    f0 = int((start or 0) * FPS)
    f1 = min(total, int(end * FPS)) if end else total
    n = f1 - f0
    workers = max(1, min(workers, n // FPS or 1))
    bounds = [f0 + n * k // workers for k in range(workers + 1)]
    work.mkdir(parents=True, exist_ok=True)
    jobs = [(bounds[k], bounds[k + 1], work / f"part{k:02d}.mp4", crf, preset) for k in range(workers)]
    log(f"  rendering {n} frames ({n / FPS:.1f}s) on {workers} workers…")
    with get_context("fork").Pool(workers) as pool:
        parts = pool.map(_worker, jobs)
    lst = work / "parts.txt"
    lst.write_text("".join(f"file '{p.resolve()}'\n" for p in parts))
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst)]
    if start or end:
        cmd += ["-ss", f"{f0 / FPS:.3f}", "-t", f"{n / FPS:.3f}"]
    cmd += ["-i", str(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k",
            "-ar", "48000", "-movflags", "+faststart", "-shortest", str(out_mp4)]
    if start or end:   # audio offset for preview ranges
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
               "-ss", f"{f0 / FPS:.3f}", "-t", f"{n / FPS:.3f}", "-i", str(audio),
               "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "320k",
               "-movflags", "+faststart", "-shortest", str(out_mp4)]
    subprocess.run(cmd, check=True)
    for p in parts:
        p.unlink(missing_ok=True)
    return out_mp4
