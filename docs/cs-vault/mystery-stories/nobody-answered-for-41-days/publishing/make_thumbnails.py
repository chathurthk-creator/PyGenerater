#!/usr/bin/env python3
"""
YouTube thumbnails for "Nobody Answered for 41 Days" (1280x720, 16:9), composed only from approved assets:
  A  "The Watcher"      — the channel owner's T01 (Ira looking up, HALO's ring), repaired:
                          spoiler screen replaced by a wordless amber flatline signal, real CS Vault logo
  B  "Facing HALO"      — S24: Ira from behind, facing the glowing ring
  C  "Behind the Visor" — S22: Ira's eyes behind the visor, an amber ring reflected in the glass
Writes thumbnails/A_*.png, B_*.png, C_*.png, a mobile-size preview sheet, and the final upload JPEG.
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
A = os.path.join(ROOT, "video", "assets")
OUT = os.path.join(HERE, "thumbnails")
W, H = 1280, 720
AMBER = (242, 163, 58)
RED = (226, 30, 38)
INTER = "/usr/share/fonts/opentype/inter/"
MONO_B = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Bold.ttf"


def font(name, size):
    return ImageFont.truetype(INTER + name, size)


def fit(im):
    """Centre-crop to exact 16:9 and resize to 1280x720 (never stretch)."""
    w, h = im.size
    if w / h > 16 / 9:
        nw = round(h * 16 / 9)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = round(w * 9 / 16)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((W, H), Image.LANCZOS)


def cs_vault_logo(width):
    """The real CS Vault logo from the channel intro's final frame, luminance-keyed onto transparency."""
    src = Image.open(os.path.join(A, "branding", "CS_Vault_logo_frame.png")).convert("RGB").crop((330, 0, 1590, 860))
    arr = np.asarray(src, dtype=np.float32)
    alpha = np.clip((arr.max(axis=2) - 38) / 70, 0, 1) ** 1.2
    yy, xx = np.mgrid[0:src.size[1], 0:src.size[0]]
    edge = np.clip(np.minimum.reduce([xx, src.size[0] - 1 - xx, yy, src.size[1] - 1 - yy]) / 60.0, 0, 1)
    src.putalpha(Image.fromarray((alpha * edge * 255).astype(np.uint8)))
    return src.resize((width, round(width * src.size[1] / src.size[0])), Image.LANCZOS)


def dark_patch(im, box, feather=40, color=(6, 9, 16), strength=1.0):
    """Feathered dark cover over a region (used to remove the old badge)."""
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius=feather, fill=int(255 * strength))
    m = m.filter(ImageFilter.GaussianBlur(feather / 2))
    return Image.composite(Image.new("RGB", im.size, color), im, m)


def put_logo(im, width=230, xy=(18, 14), backing=True):
    lg = cs_vault_logo(width)
    if backing:  # soft shadow so the logo reads on any background, even at phone size
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).ellipse([xy[0] - 10, xy[1] - 6, xy[0] + width + 10, xy[1] + lg.size[1] + 10], fill=(0, 0, 0, 150))
        im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(22)))
    im = im.convert("RGBA")
    im.alpha_composite(lg, xy)
    return im.convert("RGB")


def text_with_shadow(im, xy, text, fnt, fill, stroke=4, shadow=14):
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text(xy, text, font=fnt, fill=(0, 0, 0, 230), stroke_width=stroke + 4, stroke_fill=(0, 0, 0, 230))
    im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(shadow)))
    ImageDraw.Draw(im).text(xy, text, font=fnt, fill=fill, stroke_width=stroke, stroke_fill=(10, 10, 12))
    return im.convert("RGB")


def perspective_coeffs(dst, src):
    """Coefficients for Image.transform(PERSPECTIVE) mapping output quad dst onto source quad src."""
    M = []
    for (x, y), (u, v) in zip(dst, src):
        M.append([x, y, 1, 0, 0, 0, -u * x, -u * y])
        M.append([0, 0, 0, x, y, 1, -v * x, -v * y])
    return np.linalg.solve(np.array(M, float), np.array(src, float).reshape(8)).tolist()


def concept_a():
    """T01 repaired: wordless amber flatline screen instead of the spoiler line; real CS Vault logo."""
    t01 = Image.open(os.path.join(A, "thumbnail", "T01_thumbnail_v1.webp")).convert("RGB")
    sx, sy = W / t01.size[0], H / t01.size[1]
    im = fit(t01)
    # 1) the screen: in T01 its glass spans roughly this quad (full-res coords) -> scaled to 1280x720
    quad = [(1188, 622), (1672, 575), (1672, 860), (1150, 868)]
    q = [(x * sx, y * sy) for x, y in quad]
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).polygon(q, fill=255)
    m = m.filter(ImageFilter.GaussianBlur(3))
    pw, ph = 900, 520
    panel = Image.new("RGB", (pw, ph), (14, 9, 4))
    d = ImageDraw.Draw(panel)
    for y in range(0, ph, 6):  # faint scanlines
        d.line([(0, y), (pw, y)], fill=(22, 14, 6))
    glow = Image.new("RGB", (pw, ph), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    # no words: an amber signal trace that flatlines, and a waiting cursor (echoes the red pulse under the title)
    yb, pts = ph * 0.52, []
    for x in range(40, pw - 140, 4):
        k = (x - 40) / (pw - 180)
        amp = 120 * np.exp(-((x - 230) / 38) ** 2) - 70 * np.exp(-((x - 265) / 22) ** 2) + 18 * np.sin(x / 9) * max(0, 0.35 - k)
        pts.append((x, yb - amp))
    gd.line(pts, fill=AMBER, width=10, joint="curve")
    gd.rectangle([pw - 110, yb - 40, pw - 70, yb + 40], fill=AMBER)
    panel = Image.fromarray(np.clip(np.asarray(panel, np.float32) + np.asarray(glow.filter(ImageFilter.GaussianBlur(16)),
                                                                                  np.float32) * 0.8
                                    + np.asarray(glow, np.float32), 0, 255).astype(np.uint8))
    warped = panel.transform((W, H), Image.PERSPECTIVE, perspective_coeffs(q, [(0, 0), (pw, 0), (pw, ph), (0, ph)]),
                             Image.BICUBIC)
    im = Image.composite(warped, im, m)
    # amber spill from the new screen onto the console edge
    spill = Image.new("L", (W, H), 0)
    ImageDraw.Draw(spill).polygon(q, fill=110)
    im = Image.composite(Image.new("RGB", (W, H), (120, 70, 20)), im, spill.filter(ImageFilter.GaussianBlur(40)).point(
        lambda v: int(v * 0.45)))
    # 2) remove the placeholder rocket badge, place the real CS Vault logo
    im = dark_patch(im, (-60, -60, round(255 * sx), round(232 * sy)), feather=46)
    return put_logo(im, 228, (14, 10))


def concept_b():
    im = fit(Image.open(os.path.join(A, "images", "S24.webp")).convert("RGB"))
    arr = np.asarray(im, np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    vign = np.clip(1.15 - np.sqrt(((xx - 860) / 900) ** 2 + ((yy - 330) / 620) ** 2), 0.35, 1)[..., None]
    im = Image.fromarray(np.clip(arr * vign * 1.05, 0, 255).astype(np.uint8))
    im = text_with_shadow(im, (60, 380), "NOBODY", font("InterDisplay-Black.otf", 92), (245, 245, 245))
    im = text_with_shadow(im, (60, 470), "ANSWERED", font("InterDisplay-Black.otf", 92), (245, 245, 245))
    im = text_with_shadow(im, (60, 560), "41 DAYS", font("InterDisplay-Black.otf", 120), RED)
    return put_logo(im, 210, (1052, 14))


def concept_c():
    im = fit(Image.open(os.path.join(A, "images", "S22.webp")).convert("RGB"))
    im = im.filter(ImageFilter.GaussianBlur(0))
    # blur the tiny pseudo-text glyphs in the reflected HUD (noted in 04_image_review.md)
    hud = im.crop((330, 60, 930, 250)).filter(ImageFilter.GaussianBlur(5))
    im.paste(hud, (330, 60))
    ring = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse([700, 150, 1010, 460], outline=AMBER + (200,), width=14)
    ring = ring.filter(ImageFilter.GaussianBlur(4))
    glow = ring.filter(ImageFilter.GaussianBlur(22))
    im = im.convert("RGBA")
    im.alpha_composite(glow)
    im.alpha_composite(ring)
    im = im.convert("RGB")
    im = text_with_shadow(im, (54, 520), "41 DAYS", font("InterDisplay-Black.otf", 150), RED)
    return put_logo(im, 210, (16, 12))


def main():
    os.makedirs(OUT, exist_ok=True)
    out = {}
    for key, fn, name in (("A", concept_a, "A_the_watcher"), ("B", concept_b, "B_facing_halo"),
                          ("C", concept_c, "C_behind_the_visor")):
        im = fn()
        assert im.size == (W, H)
        im.save(os.path.join(OUT, f"{name}.png"))
        out[key] = im
    # mobile check: each concept at YouTube's phone feed size (~360x202) and search size (~168x94)
    sheet = Image.new("RGB", (3 * 380 + 20, 202 + 94 + 60), (24, 24, 28))
    for i, k in enumerate("ABC"):
        sheet.paste(out[k].resize((360, 202), Image.LANCZOS), (20 + i * 380, 20))
        sheet.paste(out[k].resize((168, 94), Image.LANCZOS), (20 + i * 380, 240))
    sheet.save(os.path.join(OUT, "mobile_preview.png"))
    final = os.path.join(HERE, "CS_Vault_Nobody_Answered_for_41_Days_thumbnail.jpg")
    out["A"].save(final, quality=92, optimize=True, progressive=True)
    print("wrote", OUT, "and", final, f"({os.path.getsize(final) // 1024} KB)")


if __name__ == "__main__":
    main()
