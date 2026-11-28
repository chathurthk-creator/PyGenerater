import sys
sys.path.insert(0, "/home/user/PyGenerater")
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont
from src.studio.render import _cover

ROOT = "/home/user/PyGenerater"
IMG = f"{ROOT}/projects/the-quiet-frequency/images"
OUT = f"{ROOT}/projects/the-quiet-frequency/publish/thumbnails"
import os; os.makedirs(OUT, exist_ok=True)
W, H = 1280, 720
BLACK = f"{ROOT}/assets/fonts/studio/InterDisplay-Black.otf"
SEMI = f"{ROOT}/assets/fonts/studio/InterDisplay-SemiBold.otf"
EMB = Image.open(f"{ROOT}/assets/branding/cs_vault_emblem.png").convert("RGBA")

def base(scene, crop_shift=0.0, sat=1.15, con=1.18, bright=1.0):
    im = Image.open(f"{IMG}/{scene}.webp").convert("RGB")
    im = _cover(im, W, H)
    if crop_shift:
        im = _cover(Image.open(f"{IMG}/{scene}.webp").convert("RGB"), int(W * 1.15), int(H * 1.15))
        x = int((im.width - W) * (0.5 + crop_shift)); y = (im.height - H) // 2
        im = im.crop((x, y, x + W, y + H))
    im = ImageEnhance.Contrast(im).enhance(con)
    im = ImageEnhance.Color(im).enhance(sat)
    return ImageEnhance.Brightness(im).enhance(bright)

def side_shade(im, side="left", strength=0.75, width=0.62):
    a = np.zeros((H, W), np.float32)
    xs = np.linspace(0, 1, W)
    ramp = np.clip(1 - xs / width, 0, 1) ** 1.4 if side == "left" else np.clip((xs - (1 - width)) / width, 0, 1) ** 1.4
    a[:] = ramp * strength
    arr = np.asarray(im, np.float32) * (1 - a[..., None])
    return Image.fromarray(arr.astype(np.uint8))

def vignette(im, k=0.45):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) / 1.414
    arr = np.asarray(im, np.float32) * (1 - k * np.clip(r, 0, 1) ** 2)[..., None]
    return Image.fromarray(arr.astype(np.uint8))

def text(im, lines, x, y, anchor="la", glow=None):
    """lines: [(text, size, fill)] stacked; bold stroke + soft shadow + optional coloured glow."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d, sd = ImageDraw.Draw(layer), ImageDraw.Draw(shadow)
    cy = y
    for t, size, fill, font in lines:
        f = ImageFont.truetype(font, size)
        sd.text((x + 6, cy + 8), t, font=f, fill=(0, 0, 0, 220), anchor=anchor, stroke_width=10, stroke_fill=(0, 0, 0, 220))
        d.text((x, cy), t, font=f, fill=fill, anchor=anchor, stroke_width=max(4, size // 18), stroke_fill=(8, 8, 12, 255))
        cy += int(size * 1.02)
    out = Image.alpha_composite(im.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(10)))
    if glow:
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        g.paste(Image.new("RGBA", (W, H), glow), (0, 0), layer.getchannel("A").filter(ImageFilter.GaussianBlur(18)))
        out = Image.alpha_composite(out, g)
    return Image.alpha_composite(out, layer)

def badge(im, label="PART 1", x=None, y=34, color=(214, 40, 40)):
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(SEMI, 30)
    tw = d.textlength(label, font=f)
    x = x if x is not None else 40
    d.rounded_rectangle([x, y, x + tw + 40, y + 54], radius=10, fill=color)
    d.text((x + 20, y + 27), label, font=f, fill=(255, 255, 255), anchor="lm")
    return im

def emblem(im, size=104, pos="tr"):
    e = EMB.resize((round(EMB.width * size / EMB.height), size), Image.LANCZOS)
    x = W - e.width - 26 if pos == "tr" else 26
    y = 22 if pos == "tr" else H - size - 22
    im.paste(e, (x, y), e)
    return im

def save(im, name):
    im.convert("RGB").save(f"{OUT}/{name}.jpg", "JPEG", quality=93)

RED, AMBER, GREEN, WHITE = (255, 70, 60, 255), (255, 190, 90, 255), (110, 255, 150, 255), (248, 244, 236, 255)

# A — the eyes: fear + countdown
im = vignette(side_shade(base("s07", crop_shift=0.12), "left", 0.7, 0.6), 0.35)
im = text(im, [("IT WAS", 112, WHITE, BLACK), ("COUNTING", 132, RED, BLACK), ("DOWN", 132, RED, BLACK)], 56, 190, glow=(255, 40, 30, 90))
save(emblem(badge(im)), "A_counting_down")

# B — the glowing shed: who sent it? (text over Lena's dark back, shed stays clear)
im = vignette(side_shade(base("s20", sat=1.3, bright=1.08), "left", 0.45, 0.45), 0.25)
im = text(im, [("WHO SENT", 112, WHITE, BLACK), ("THIS?", 150, GREEN, BLACK)], 48, 400, glow=(60, 255, 120, 80))
save(emblem(badge(im)), "B_who_sent_this")

# C — the receiver: the message (text in the dark wall above it)
im = vignette(base("s11", sat=1.2, bright=1.05), 0.3)
top = np.zeros((H, W), np.float32); top[:] = np.clip(1 - np.linspace(0, 1, H) / 0.55, 0, 1)[:, None] ** 1.3 * 0.6
im = Image.fromarray((np.asarray(im, np.float32) * (1 - top[..., None])).astype(np.uint8))
im = text(im, [("\u201cHELLO, LENA.\u201d", 104, GREEN, BLACK), ("YOU ARE EARLY", 50, WHITE, SEMI)],
          W - 52, 104, anchor="ra", glow=(60, 255, 120, 70))
save(emblem(badge(im), size=96), "C_hello_lena")

# D — the dish: 3:17 AM
im = vignette(side_shade(base("s05", sat=1.1, bright=1.05), "right", 0.65, 0.55), 0.3)
im = text(im, [("3:17 AM", 168, AMBER, BLACK), ("THE SKY STARTED", 58, WHITE, SEMI), ("COUNTING DOWN", 58, WHITE, SEMI)],
          W - 52, 250, anchor="ra", glow=(255, 170, 60, 70))
save(emblem(badge(im)), "D_317_am")

# contact sheet at real YouTube sizes (big + small) to judge readability
names = ["A_counting_down", "B_who_sent_this", "C_hello_lena", "D_317_am"]
sheet = Image.new("RGB", (1280, 720 + 200), (18, 18, 22))
for i, n in enumerate(names):
    t = Image.open(f"{OUT}/{n}.jpg")
    sheet.paste(t.resize((640, 360)), ((i % 2) * 640, (i // 2) * 360))
    sheet.paste(t.resize((320, 180)), (i * 320, 720 + 10))
sheet.save("/tmp/claude-0/s/thumbs_sheet.png")
print("ok")
