"""
Atmospheric layers that make a still image feel alive (CPU-cheap, NumPy).

Each layer moves independently of the background's camera move, which reads
as depth (a parallax-like effect without depth estimation):

  dust          fine particles drifting in the light (slow, near)
  bokeh         large out-of-focus specks drifting faster (very near → strong parallax)
  fog           low, slow-moving haze
  flicker       unsteady practical light (screens, torches)
  light_sweep   a soft beam of light crossing the frame once
  interference  rare horizontal signal glitches (for screens / radio scenes)

Textures are generated once per render and per size, then cropped/shifted per
frame, so each layer costs a few milliseconds per 1080p frame.
"""

from __future__ import annotations

import math

import numpy as np
from PIL import Image, ImageFilter

_CACHE: dict = {}


def _soft_dots(w, h, n, rmin, rmax, blur, seed, bright=(0.5, 1.0)):
    img = Image.new("L", (w, h), 0)
    from PIL import ImageDraw
    d = ImageDraw.Draw(img)
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y = rng.uniform(0, w), rng.uniform(0, h)
        r = rng.uniform(rmin, rmax)
        v = int(255 * rng.uniform(*bright))
        d.ellipse([x - r, y - r, x + r, y + r], fill=v)
    return np.asarray(img.filter(ImageFilter.GaussianBlur(blur)), np.float32) / 255.0


def _textures(w, h):
    key = (w, h)
    if key in _CACHE:
        return _CACHE[key]
    sc = w / 1920
    tw, th = int(w * 1.4), int(h * 1.4)
    rng = np.random.default_rng(3)
    fog_small = rng.random((9, 16)).astype(np.float32)
    fog = np.asarray(Image.fromarray((fog_small * 255).astype(np.uint8)).resize((tw, th), Image.BICUBIC)
                     .filter(ImageFilter.GaussianBlur(40 * sc)), np.float32) / 255.0
    tex = {
        "dust": _soft_dots(tw, th, int(420 * sc * sc) + 60, 0.6 * sc, 1.8 * sc, 0.8 * sc, 11, (0.25, 0.9)),
        "bokeh": _soft_dots(tw, th, 26, 10 * sc, 26 * sc, 9 * sc, 12, (0.08, 0.25)),
        "fog": np.clip((fog - 0.35) * 1.8, 0, 1),
    }
    _CACHE[key] = tex
    return tex


def _crop(tex, w, h, ox, oy):
    th, tw = tex.shape
    x = int(ox) % (tw - w)
    y = int(oy) % (th - h)
    return tex[y:y + h, x:x + w]


def _smooth_noise(t: float, seed: int) -> float:
    return (math.sin(t * 7.1 + seed) * 0.5 + math.sin(t * 13.7 + seed * 2.3) * 0.3
            + math.sin(t * 2.3 + seed * 0.7) * 0.2)


def apply(frame: np.ndarray, layers: list[str], i: int, n: int, fps: int, seed: int = 0) -> np.ndarray:
    """frame: (h, w, 3) uint8 → uint8 with the requested layers composited."""
    if not layers:
        return frame
    h, w = frame.shape[:2]
    t = i / fps
    tex = _textures(w, h)
    f = frame.astype(np.float32)
    sc = w / 1920
    if "fog" in layers:
        a = _crop(tex["fog"], w, h, 400 + t * 18 * sc, 120 + t * 2 * sc)[..., None] * 0.22
        f = f * (1 - a) + np.array([150, 165, 185], np.float32) * a
    if "light_sweep" in layers:
        u = i / max(1, n - 1)
        xs = np.arange(w, dtype=np.float32)[None, :]
        ys = np.arange(h, dtype=np.float32)[:, None]
        band = np.exp(-(((xs + ys * 0.5) - (-0.3 + 1.6 * u) * w) / (0.16 * w)) ** 2)
        f += band[..., None] * np.array([34, 30, 22], np.float32)
    lit = None
    if "dust" in layers or "bokeh" in layers:
        # particles only show where there is light (motes in a beam), like real dust
        small = frame[::8, ::8].mean(2).astype(np.float32) / 255.0
        lit = np.asarray(Image.fromarray((np.clip(small * 2.2, 0, 1) ** 1.3 * 255).astype(np.uint8))
                         .resize((w, h), Image.BILINEAR), np.float32)[..., None] / 255.0
    if "dust" in layers:
        d = _crop(tex["dust"], w, h, 300 + t * 9 * sc, 500 - t * 14 * sc)
        f += d[..., None] * lit * np.array([225, 230, 240], np.float32) * 0.8
    if "bokeh" in layers:
        b = _crop(tex["bokeh"], w, h, 200 + t * 30 * sc, 300 - t * 10 * sc)
        f += b[..., None] * (0.3 + 0.7 * lit) * np.array([200, 215, 235], np.float32)
    if "flicker" in layers:
        k = 1 + 0.045 * _smooth_noise(t, seed)
        if (i * 7919 + seed) % 97 == 0:                       # an occasional dip
            k *= 0.82
        f *= k
    out = np.clip(f, 0, 255).astype(np.uint8)
    if "interference" in layers and ((i * 2654435761 + seed) % 1000) < 22:
        rng = np.random.default_rng(i + seed)
        y0 = int(rng.uniform(0, h * 0.85))
        hh = int(rng.uniform(h * 0.02, h * 0.12))
        shift = int(rng.uniform(-40, 40) * sc)
        out[y0:y0 + hh] = np.roll(out[y0:y0 + hh], shift, axis=1)
        out[y0:y0 + hh, :, 0] = np.roll(out[y0:y0 + hh, :, 0], int(6 * sc), axis=1)   # slight colour split
    return out
