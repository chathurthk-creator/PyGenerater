"""Bring ChatGPT-made illustrations into the episode.

Put files named by ID (IL01.png, IL02.jpg, …) in psych/episodes/ep01-replay/images/. Each one is cropped to
16:9 around its centre (or a focus point you give in FOCUS below), upscaled with Lanczos to 2880×1620 (headroom
for camera moves), and written to psych/remotion/public/ep01/<ID>/bg.png, plus a small composite.jpg preview.
The originals are never modified.
"""
import sys
from pathlib import Path
from PIL import Image
HERE = Path(__file__).resolve().parent
OUT = HERE.parents[2] / 'psych' / 'remotion' / 'public' / 'ep01'
W, H = 2880, 1620
FOCUS = {}          # e.g. {'IL05': (0.5, 0.4)} to bias the 16:9 crop upward

def ingest(p: Path):
    im = Image.open(p).convert('RGB')
    fx, fy = FOCUS.get(p.stem, (.5, .5))
    w, h = im.size
    if w / h > 16 / 9:
        nw = int(h * 16 / 9); x = int(min(max(0, fx * w - nw / 2), w - nw)); box = (x, 0, x + nw, h)
    else:
        nh = int(w * 9 / 16); y = int(min(max(0, fy * h - nh / 2), h - nh)); box = (0, y, w, y + nh)
    im = im.crop(box).resize((W, H), Image.LANCZOS)
    d = OUT / p.stem; d.mkdir(parents=True, exist_ok=True)
    for old in ('ch.png', 'fg.png'):
        (d / old).unlink(missing_ok=True)          # a ChatGPT image is a single flat layer
    im.save(d / 'bg.png'); im.resize((960, 540)).save(d / 'composite.jpg', quality=88)
    note = '  ⚠ small source: keep zoom gentle' if w < 1600 else ''
    print(p.stem, 'source', (w, h), '→', im.size, note)

if __name__ == '__main__':
    files = sorted(f for f in (HERE / 'images').glob('IL*.*') if f.suffix.lower() in ('.png', '.jpg', '.jpeg', '.webp'))
    if not files:
        print('No images yet: add IL01.png, IL02.png … to', HERE / 'images'); sys.exit(0)
    for f in files:
        ingest(f)
