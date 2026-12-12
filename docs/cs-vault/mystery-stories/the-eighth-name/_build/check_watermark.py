"""Intake check: flag any image that carries the visible Gemini sparkle.

Usage: python3 check_watermark.py IMAGE [IMAGE ...]
The template is cut from a known-marked reference and searched for in the
bottom-right corner, where Gemini places it, at scales around the expected size. Exit code 1 if any image is flagged.
A pass here does not replace the visual check for stray text or logos.
"""
import sys, pathlib
import cv2, numpy as np

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE_SRC = HERE.parent / "references" / "REF_APARTMENT_v1.webp"
BOX = (1882, 1012, 1940, 1070)          # sparkle in the 2000x1125 reference
THRESH = 0.55


def edges(g):
    """Local-contrast map: works on dark and light backgrounds alike."""
    g = g.astype(np.float32)
    return g - cv2.GaussianBlur(g, (0, 0), 6)   # signed: the mark is brighter than its surround


def template():
    g = cv2.imread(str(TEMPLATE_SRC), cv2.IMREAD_GRAYSCALE)
    x0, y0, x1, y1 = BOX
    return edges(g[y0:y1, x0:x1])


def score(path, tpl):
    g = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if g is None:
        raise SystemExit(f"cannot read {path}")
    h, w = g.shape
    best = 0.0
    for s in (0.8, 0.9, 1.0, 1.12, 1.25):
        sc = w / 2000 * s
        t = cv2.resize(tpl, None, fx=sc, fy=sc)
        cw, ch = int(w * 0.12), int(h * 0.16)
        for (x, y) in ((w - cw, h - ch),):  # Gemini places it bottom-right
            roi = edges(g[y:y + ch, x:x + cw])
            if roi.shape[0] < t.shape[0] or roi.shape[1] < t.shape[1]:
                continue
            best = max(best, float(cv2.matchTemplate(roi, t, cv2.TM_CCOEFF_NORMED).max()))
    return best


def main(paths):
    tpl, bad = template(), 0
    for p in paths:
        sc = score(p, tpl)
        flag = sc >= THRESH
        bad += flag
        print(f"{'WATERMARK' if flag else 'clean    '}  {sc:.2f}  {p}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
