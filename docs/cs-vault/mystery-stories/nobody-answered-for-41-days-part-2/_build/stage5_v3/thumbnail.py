#!/usr/bin/env python3
"""YouTube thumbnails for Part 2 (1280x720 JPG, under 2 MB), composed from approved scene images only (no new or
modified images): A = P40 (Ira facing HALO's ring), B = P54 (the dish on the horizon) with the 312th message."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); P2 = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(P2, "stage5", "thumbnail"); os.makedirs(OUT, exist_ok=True)
W, H = 2560, 1440   # drawn at 2x, saved at 1280x720
INTER = "/usr/share/fonts/opentype/inter/"
F = lambda name, s: ImageFont.truetype(INTER + name, s)
AMBER, ICE = (255, 170, 60), (175, 225, 255)


def src(name, z=1.0, cx=0.5, cy=0.5):
    im = Image.open(os.path.join(P2, "stage4", "scenes", name + ".webp")).convert("RGB")
    w, h = im.size; bw, bh = w / z, h / z; x0 = min(max(cx * w - bw / 2, 0), w - bw); y0 = min(max(cy * h - bh / 2, 0), h - bh)
    return im.crop((int(x0), int(y0), int(x0 + bw), int(y0 + bh))).resize((W, H), Image.LANCZOS)


def grade(im, bright=1.0, contrast=1.15, sat=1.1):
    im = ImageEnhance.Brightness(im).enhance(bright); im = ImageEnhance.Contrast(im).enhance(contrast); return ImageEnhance.Color(im).enhance(sat)


def shade(im, fn):
    a = np.asarray(im, np.float32); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); return Image.fromarray(np.clip(a * fn(xx / W, yy / H)[..., None], 0, 255).astype(np.uint8))


def text(im, xy, s, font, fill, glow=None, stroke=10, anchor="la", glow_r=28, glow_a=1.0):
    L = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.text(xy, s, font=font, fill=fill + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    if glow:
        G = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(G).text(xy, s, font=font, fill=glow + (255,), anchor=anchor)
        G = G.filter(ImageFilter.GaussianBlur(glow_r)); im = Image.alpha_composite(im, Image.blend(Image.new("RGBA", im.size, (0, 0, 0, 0)), G, glow_a))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 8, xy[1] + 10), s, font=font, fill=(0, 0, 0, 200), anchor=anchor, stroke_width=stroke)
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); return Image.alpha_composite(im, L)


def badge(im, xy, s):
    d = ImageDraw.Draw(im); f = F("InterDisplay-ExtraBold.otf", 64); w = d.textlength(s, font=f) + 70
    d.rounded_rectangle([xy[0], xy[1], xy[0] + w, xy[1] + 100], radius=18, fill=AMBER + (255,))
    d.text((xy[0] + 35, xy[1] + 50), s, font=f, fill=(20, 12, 4, 255), anchor="lm"); return im


def save(im, name):
    p = os.path.join(OUT, name); im.convert("RGB").resize((1280, 720), Image.LANCZOS).save(p, quality=92, optimize=True); return p


def thumb_a():
    """Ira facing HALO: '312 MESSAGES' / 'EARTH SENT NONE.'"""
    im = grade(src("P40", 1.08, 0.62, 0.48), 1.25, 1.2, 1.15)
    im = shade(im, lambda x, y: np.clip(0.30 + 1.1 * (x - 0.05), 0.30, 1.0))   # darker left side for the text
    im = im.convert("RGBA")
    im = text(im, (110, 300), "312", F("InterDisplay-Black.otf", 420), AMBER, glow=(255, 140, 30), stroke=12, glow_a=0.9)
    im = text(im, (120, 790), "MESSAGES.", F("InterDisplay-Black.otf", 150), (255, 255, 255), stroke=9)
    im = text(im, (120, 1010), "EARTH SENT", F("InterDisplay-Black.otf", 150), (255, 255, 255), stroke=9)
    im = text(im, (120, 1170), "NONE.", F("InterDisplay-Black.otf", 150), AMBER, glow=(255, 140, 30), stroke=9, glow_a=0.6)
    im = badge(im, (110, 110), "PART 2"); return save(im, "thumbnail_A_312_messages.jpg")


def thumb_b():
    """The dish on the horizon: 'WE CAN HEAR YOU.' (the 312th message) / 'NOT FROM EARTH'"""
    im = grade(src("P54", 1.12, 0.47, 0.5), 1.35, 1.2, 1.15)
    im = shade(im, lambda x, y: np.clip(1.0 - 0.75 * np.clip((y - 0.55) / 0.35, 0, 1), 0.25, 1.0))   # dark lower third
    im = im.convert("RGBA")
    im = text(im, (W / 2, 1060), "WE CAN HEAR YOU.", F("InterDisplay-Black.otf", 230), ICE, glow=(90, 170, 255), stroke=11, anchor="mm", glow_r=36)
    d = ImageDraw.Draw(im); f = F("InterDisplay-ExtraBold.otf", 84); s = "MESSAGE #312 · NOT FROM EARTH"
    im = text(im, (W / 2, 1270), s, f, AMBER, stroke=7, anchor="mm")
    im = badge(im, (110, 110), "PART 2"); return save(im, "thumbnail_B_we_can_hear_you.jpg")


if __name__ == "__main__":
    for p in (thumb_a(), thumb_b()): print(p, os.path.getsize(p) // 1024, "KB")
