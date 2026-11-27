"""
Scene images for Phase 1: IMPORT first, placeholders only for previews.

Import rules — drop files into projects/<slug>/images/ named after the scene:
    s01.png, s02.jpg, s03.webp …           (preferred)
or import from any folder with `python -m src.studio import-images <slug> <folder>`,
which also understands names like "01.png", "scene_1.jpg", "s1-dish.png".

Missing images get a clearly labelled placeholder (dark mood gradient + the
scene's visual description) so the cut can be previewed before the art exists.
Final approval refuses placeholders.
"""

from __future__ import annotations

import hashlib
import re
import shutil
import textwrap
from pathlib import Path

from src.studio.project import Project

EXTS = (".png", ".jpg", ".jpeg", ".webp")
MIN_WIDTH = 1280

# (top colour, bottom colour) per music mood — dark, cinematic
MOOD_COLORS = {
    "mysterious": ((10, 18, 38), (28, 52, 78)), "tense": ((22, 10, 14), (70, 24, 30)),
    "calm": ((12, 22, 30), (40, 70, 80)), "emotional": ((24, 14, 30), (80, 50, 70)),
    "adventure": ((14, 20, 34), (90, 70, 40)), "dark": ((6, 6, 10), (30, 28, 36)),
    "hopeful": ((20, 24, 40), (120, 90, 60)),
}


def sha(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()[:16]


def scene_file(p: Project, scene_id: str) -> Path | None:
    for ext in EXTS:
        f = p.dir / "images" / f"{scene_id}{ext}"
        if f.exists():
            return f
    return None


def image_inputs(p: Project) -> list:
    """Fingerprint input: which files exist for which scene (name, size, mtime)."""
    out = []
    for s in p.scenes:
        f = scene_file(p, s.id)
        g = scene_file(p, s.image_from) if s.image_from else None
        out.append((s.id, f.name if f else None, f.stat().st_size if f else 0,
                    int(f.stat().st_mtime) if f else 0, s.visual, s.mood, s.image_from,
                    int(g.stat().st_mtime) if g else 0))
    return out


def _number_in(name: str) -> int | None:
    stem = Path(name).stem.lower()
    m = re.match(r"^(?:s|scene)?[_\- ]?0*(\d{1,3})(?:\D|$)", stem)
    return int(m.group(1)) if m else None


def import_folder(p: Project, folder: str | Path) -> dict:
    """Copy images from `folder` into the project, matched to scenes by number."""
    folder = Path(folder)
    if not folder.is_dir():
        raise FileNotFoundError(f"not a folder: {folder}")
    by_num = {s.index + 1: s for s in p.scenes}
    done, skipped = [], []
    for f in sorted(folder.iterdir()):
        if f.suffix.lower() not in EXTS:
            continue
        n = _number_in(f.name)
        sc = by_num.get(n) if n else None
        if not sc:
            skipped.append(f.name)
            continue
        for old in (p.dir / "images").glob(f"{sc.id}.*"):
            if old.suffix.lower() in EXTS:
                old.unlink()
        shutil.copyfile(f, p.dir / "images" / f"{sc.id}{f.suffix.lower()}")
        done.append(f"{f.name} → {sc.id}")
    return {"imported": done, "skipped": skipped}


def resolve_images(p: Project, log=print) -> dict:
    """Attach an imported image or a placeholder to every scene."""
    from PIL import Image
    imported, placeholders, warnings = 0, 0, []
    for s in p.scenes:
        f = scene_file(p, s.id) or (scene_file(p, s.image_from) if s.image_from else None)
        if f:
            try:
                with Image.open(f) as im:
                    w, h = im.size
                if w < MIN_WIDTH:
                    warnings.append(f"{s.id}: image is {w}×{h}; ≥1920×1080 looks much better")
                if abs(w / h - 16 / 9) > 0.25:
                    warnings.append(f"{s.id}: aspect {w}×{h} is not 16:9 — it will be cropped to fill")
            except Exception as e:
                warnings.append(f"{s.id}: unreadable image ({e}) — using placeholder")
                f = None
        if f:
            s.image.path, s.image.source, s.image.sha = f"images/{f.name}", "imported", sha(f)
            imported += 1
        elif s.image_from:      # reused shot whose source image is still missing: share its placeholder
            ph = p.dir / "images" / "placeholders" / f"{s.image_from}.jpg"
            src = next((x for x in p.scenes if x.id == s.image_from), s)
            make_placeholder(ph, s.image_from, src.visual, src.mood, p.render.width, p.render.height)
            s.image.path, s.image.source, s.image.sha = f"images/placeholders/{ph.name}", "placeholder", sha(ph)
            placeholders += 1
        else:
            ph = p.dir / "images" / "placeholders" / f"{s.id}.jpg"
            make_placeholder(ph, s.id, s.visual, s.mood, p.render.width, p.render.height)
            s.image.path, s.image.source, s.image.sha = f"images/placeholders/{s.id}.jpg", "placeholder", sha(ph)
            placeholders += 1
    for w in warnings:
        log(f"  ⚠ {w}")
    return {"imported": imported, "placeholders": placeholders, "warnings": warnings}


def make_placeholder(out: Path, scene_id: str, visual: str, mood: str, w: int, h: int) -> None:
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    from src.utils import get_font
    c1, c2 = MOOD_COLORS.get(mood, MOOD_COLORS["mysterious"])
    t = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(c1) * (1 - t) + np.array(c2) * t) * np.ones((1, w, 1))
    # soft light bloom, deterministic per scene
    rng = np.random.default_rng(int(hashlib.md5(scene_id.encode()).hexdigest()[:8], 16))
    cx, cy = rng.uniform(0.3, 0.7) * w, rng.uniform(0.35, 0.6) * h
    yy, xx = np.mgrid[0:h, 0:w]
    bloom = np.exp(-(((xx - cx) / (0.35 * w)) ** 2 + ((yy - cy) / (0.3 * h)) ** 2))[..., None]
    arr = np.clip(arr + bloom * np.array(c2) * 0.9, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr).filter(ImageFilter.GaussianBlur(2))
    d = ImageDraw.Draw(img)
    f_small, f_text = get_font(30, bold=True), get_font(38, bold=False)
    d.text((60, 50), f"{scene_id.upper()} · PLACEHOLDER — IMPORT AN IMAGE", font=f_small, fill=(230, 200, 120))
    y = h // 2 - 120
    for line in textwrap.wrap(visual, 70)[:6]:
        d.text((w // 2, y), line, font=f_text, fill=(225, 230, 240), anchor="mm")
        y += 54
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "JPEG", quality=90)
