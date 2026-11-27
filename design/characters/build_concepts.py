"""Build round-1 concept art: full-body hero pose + expression busts per concept.

    python -m design.characters.build_concepts            # all concepts
    python -m design.characters.build_concepts pip_a      # one concept

Writes PNGs to design/characters/concepts/<key>/.
"""

from __future__ import annotations

import sys
from pathlib import Path

from PIL import Image

from design.characters.cast import CONCEPTS
from design.characters.kit import SVG
from design.characters.render import svgs_to_png

OUT = Path(__file__).resolve().parent / "concepts"


def _trim(p: Path, pad: int = 12) -> None:
    im = Image.open(p).convert("RGBA")
    bb = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    if bb:
        x0, y0, x1, y1 = bb
        im = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))
    im.save(p)


def build(keys: list[str] | None = None, scale: float = 2.0) -> list[Path]:
    jobs: list[tuple[str, Path]] = []
    for c in CONCEPTS:
        if keys and c.key not in keys:
            continue
        t = c.template
        d = OUT / c.key
        # full body, hero expression
        s = SVG(t["W"], t["H"])
        c.draw(s, c.hero_expr)
        jobs.append((s.render((-120, -200, t["W"] + 240, t["H"] + 200)), d / "full.png"))
        # silhouette (readability test)
        sil = SVG(t["W"], t["H"])
        c.draw(sil, c.hero_expr)
        sil.defs.append('<filter id="sil"><feColorMatrix type="matrix" values="0 0 0 0 0.17 0 0 0 0 0.11 0 0 0 0 0.23 0 0 0 1 0"/></filter>')
        body = "".join(sil.parts)
        sil.parts = [f'<g filter="url(#sil)">{body}</g>']
        jobs.append((sil.render((-120, -200, t["W"] + 240, t["H"] + 200), int((t["W"] + 240) / 3), int((t["H"] + 200) / 3)),
                     d / "silhouette.png"))
        # expression busts
        cx, cy, r = t["cx"], t["cy"], t["r"]
        if c.mode == "teen":            # head is drawn scaled 1.24 about the neck
            cy, r = 316 + (cy - 300) * 1.24, r * 1.24
        for e in c.expressions:
            s = SVG(t["W"], t["H"])
            c.draw(s, e)
            vb = (cx - 1.75 * r, cy - 2.05 * r, 3.5 * r, 3.55 * r)
            jobs.append((s.render(vb, 420, int(420 * 3.55 / 3.5)), d / f"expr_{e}.png"))
    svgs_to_png(jobs, scale=scale)
    outs = [p for _, p in jobs]
    for p in outs:
        _trim(p)
    return outs


if __name__ == "__main__":
    for p in build(sys.argv[1:] or None):
        print(p.relative_to(OUT.parent.parent.parent))


def compose_sheet(key: str) -> Path:
    """One transparent sheet per concept: hero pose | 2x2 expressions | silhouette."""
    from design.characters.cast import CONCEPTS as _C
    c = next(x for x in _C if x.key == key)
    d = OUT / key
    W, H = 1400, 1000
    sheet = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    def fit(im, bw, bh):
        s = min(bw / im.width, bh / im.height)
        return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)

    full = fit(Image.open(d / "full.png"), 620, 960)
    sheet.alpha_composite(full, ((640 - full.width) // 2, (H - full.height) // 2))
    for i, e in enumerate(c.expressions):
        im = fit(Image.open(d / f"expr_{e}.png"), 330, 330)
        cx, cy = 660 + (i % 2) * 360, 20 + (i // 2) * 360
        sheet.alpha_composite(im, (cx + (340 - im.width) // 2, cy + (340 - im.height) // 2))
    sil = fit(Image.open(d / "silhouette.png"), 260, 250)
    sheet.alpha_composite(sil, (1040 - sil.width // 2 + 160, 745 + (250 - sil.height) // 2))
    out = d / "sheet.png"
    sheet.save(out)
    return out


def expression_range(key: str, exprs: list[str], out_name: str) -> Path:
    from design.characters.cast import CONCEPTS as _C
    c = next(x for x in _C if x.key == key)
    t = c.template
    cx, cy, r = t["cx"], t["cy"], t["r"]
    if c.mode == "teen":
        cy, r = 316 + (cy - 300) * 1.24, r * 1.24
    jobs = []
    for e in exprs:
        s = SVG(t["W"], t["H"])
        c.draw(s, e)
        vb = (cx - 1.75 * r, cy - 2.05 * r, 3.5 * r, 3.3 * r)
        jobs.append((s.render(vb, 300, int(300 * 3.3 / 3.5)), OUT / "_tmp" / f"{key}_{e}.png"))
    svgs_to_png(jobs, scale=1.5)
    ims = [Image.open(p) for _, p in jobs]
    strip = Image.new("RGBA", (sum(i.width for i in ims), max(i.height for i in ims)), (0, 0, 0, 0))
    x = 0
    for im in ims:
        strip.alpha_composite(im, (x, 0))
        x += im.width
    out = OUT / out_name
    strip.save(out)
    for _, p in jobs:
        p.unlink()
    (OUT / "_tmp").rmdir()
    return out
