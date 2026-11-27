"""
Round-1 character concepts: 4 main characters x 3 distinct design directions.

Every concept is drawn with the shared house-style kit (kit.py) so the 12
options can be compared fairly. Names are working titles.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Callable

from design.characters.kit import (
    INK, SVG, Face, comedy_marks, draw_face, f, light, line, mix, shade, star4, stroke,
)

# ── geometry helpers ─────────────────────────────────────────────────────────
_TOK = re.compile(r"[MLCQZ]|-?\d*\.?\d+")


def rp(spec: str, cx: float, cy: float, r: float) -> str:
    """Head-relative path (unit = head radius, origin = head centre) -> pixels."""
    out, nums = [], []
    for t in _TOK.findall(spec):
        if t.isalpha():
            out.append(t)
        else:
            nums.append(float(t))
            if len(nums) == 2:
                out.append(f"{f(cx + nums[0] * r)},{f(cy + nums[1] * r)}")
                nums = []
    return " ".join(out)


def zig(pts: list[tuple[float, float]], bulge: float = 0.08) -> str:
    """Curved spikes through pts (relative). Assumes the pen is at pts[0]."""
    s = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy) or 1
        px, py = -dy / ln, dx / ln
        s.append(f"Q{mx + px * bulge:.3f},{my + py * bulge:.3f} {x2:.3f},{y2:.3f}")
    return " ".join(s)


KID_HEAD = "M-1,0 C-1,-0.56 -0.56,-1 0,-1 C0.56,-1 1,-0.56 1,0 C1,0.6 0.5,0.99 0,1 C-0.5,0.99 -1,0.6 -1,0 Z"
TEEN_HEAD = "M-1,0 C-1,-0.56 -0.56,-1 0,-1 C0.56,-1 1,-0.56 1,0 C0.96,0.6 0.4,1.07 0,1.14 C-0.4,1.07 -0.96,0.6 -1,0 Z"
SHINE = "M-0.72,-0.6 Q-0.1,-0.98 0.62,-0.7 L0.56,-0.6 Q0.4,-0.7 0.34,-0.62 Q0.25,-0.74 0.1,-0.7 Q0,-0.8 -0.14,-0.72 Q-0.3,-0.78 -0.4,-0.62 Q-0.55,-0.66 -0.62,-0.52 Z"

KID = dict(W=600, H=900, cx=300, cy=268, r=150)
TEEN = dict(W=600, H=1300, cx=300, cy=212, r=92)


def ear(svg: SVG, cx, cy, r, skin, side):
    d = rp(f"M{side*0.9},-0.05 C{side*1.16},-0.14 {side*1.18},0.32 {side*0.92},0.36 Z", cx, cy, r)
    svg.cel(d, skin, sw=4)


def hand(svg: SVG, x, y, rr, color):
    d = f"M{f(x-rr)},{f(y)} A{f(rr)},{f(rr)} 0 1 1 {f(x+rr)},{f(y)} A{f(rr)},{f(rr)} 0 1 1 {f(x-rr)},{f(y)}Z"
    svg.cel(d, color, sx=-3, sy=-3, sw=4)


def shoe(svg: SVG, x, y, rx, ry, color, sole="#ffffff", side=1):
    d = (f"M{f(x-rx)},{f(y+ry*0.5)} C{f(x-rx)},{f(y-ry*1.1)} {f(x+rx*0.2)},{f(y-ry*1.3)} "
         f"{f(x+rx*0.55*side if side>0 else x+rx*0.2)},{f(y-ry*0.6)} C{f(x+rx*1.05)},{f(y-ry*0.4)} "
         f"{f(x+rx)},{f(y+ry*0.6)} {f(x+rx*0.7)},{f(y+ry*0.8)} L{f(x-rx*0.8)},{f(y+ry*0.8)} Z")
    svg.cel(d, color, sw=4)
    svg.add(stroke(f"M{f(x-rx*0.92)},{f(y+ry*0.58)} L{f(x+rx*0.85)},{f(y+ry*0.58)}", sole, max(5, ry*0.3)))


@dataclass
class Concept:
    key: str
    character: str        # character id (pip / momo / kai / rin)
    mode: str             # kids | teen
    name: str
    direction: str        # design direction title
    tagline: str
    personality: str
    movement: str
    signature: str
    palette: list[tuple[str, str]]
    expressions: list[str]
    hero_expr: str
    draw: Callable[[SVG, str], None] = field(repr=False, default=None)
    template: dict = field(default_factory=dict, repr=False)


# ══════════════════════════════════════════════════════════════════════════════
#  PIP — kids lead, hyper fox kid
# ══════════════════════════════════════════════════════════════════════════════
def pip_a(svg: SVG, expr: str) -> None:
    """Comet Scarf — kemonomimi fox kid, teal comet scarf, bolt ear tufts."""
    cx, cy, r = 300, 268, 150
    hair, tip, skin, scarf = "#ff8a2a", "#fff1d6", "#ffe2cc", "#1fc0b3"
    R = lambda s: rp(s, cx, cy, r)
    # tail (behind everything)
    svg.cel("M372,560 C470,560 520,470 500,390 C495,360 520,330 548,318 C528,312 520,300 524,282 "
            "C500,300 470,300 455,330 C440,380 440,450 372,500 Z", hair, sw=4.5)
    svg.cel("M524,282 C505,298 480,302 468,322 C488,326 505,320 518,334 C522,316 538,312 548,318 "
            "C530,310 520,298 524,282 Z", tip, sw=3.5)
    # scarf tails flying out behind (comet)
    svg.cel("M352,424 C400,412 430,446 478,442 C520,438 542,414 572,420 C556,438 552,456 566,474 "
            "C534,464 512,482 470,486 C420,490 396,460 362,458 Z", scarf)
    svg.cel("M360,446 C392,452 420,500 458,508 C490,514 506,500 526,512 C510,522 508,536 516,552 "
            "C490,544 470,552 446,544 C410,532 392,488 360,470 Z", shade(scarf, 0.12))
    svg.add(star4(566, 446, 18, "#ffd23f"))
    # hair back
    svg.cel(R("M-1.08,0.35 C-1.25,-0.4 -0.9,-1.12 0,-1.14 C0.9,-1.12 1.25,-0.4 1.08,0.35 "
              "L0.95,0.12 L0.98,0.5 L0.8,0.25 Z"), hair, sx=-8, sy=-7)
    # legs + shoes
    svg.limb([(272, 600), (268, 748)], 44, skin)
    svg.limb([(328, 600), (332, 748)], 44, skin)
    shoe(svg, 262, 770, 46, 26, "#ff8a2a", side=-1)
    shoe(svg, 340, 770, 46, 26, "#ff8a2a")
    for x in (262, 340):
        svg.add(stroke(f"M{x-14},{752} L{x+10},{758} M{x-14},{762} L{x+10},{752}", scarf, 5))
    # shorts
    svg.cel("M222,560 L378,560 L392,650 L308,656 L300,618 L292,656 L208,650 Z", "#2e3c84")
    # tee
    svg.cel("M236,400 Q300,388 364,400 L388,578 Q300,598 212,578 Z", "#fff6e8")
    svg.add(star4(300, 498, 26, "#ff8a2a"))
    svg.add(star4(300, 498, 12, "#ffd23f"))
    # arms: left rest, right waving
    svg.limb([(242, 420), (214, 492), (206, 540)], 38, skin)
    hand(svg, 206, 556, 24, skin)
    svg.limb([(358, 420), (420, 396), (462, 330)], 38, skin)
    hand(svg, 468, 312, 25, skin)
    svg.add(stroke("M488,284 Q500,300 496,320 M500,270 Q518,296 512,328", "#ffd23f", 5))
    # scarf wrap at neck
    svg.cel("M222,402 C262,378 338,378 378,402 C384,426 372,444 352,446 C320,430 280,430 248,446 "
            "C226,444 216,426 222,402 Z", scarf)
    svg.add(stroke("M250,420 C290,408 320,408 352,420", shade(scarf, 0.35), 4))
    # head
    for sd in (-1, 1):
        ear(svg, cx, cy, r, skin, sd)
    svg.cel(R(KID_HEAD), skin, sx=-9, sy=-8)
    fc = Face(skin=skin, iris="#16b3b0", lash="#3a1f2b", brow="#b24a14", eye_scale=1.05)
    draw_face(svg, fc, cx, cy, r, expr)
    # fox ears
    for sd in (-1, 1):
        svg.cel(R(f"M{sd*0.42},-0.88 C{sd*0.5},-1.4 {sd*0.86},-1.72 {sd*1.02},-1.78 "
                  f"C{sd*1.12},-1.4 {sd*1.06},-0.95 {sd*0.92},-0.62 Z"), hair, sx=-6, sy=-5)
        svg.add(f'<path d="{R(f"M{sd*0.55},-0.9 C{sd*0.64},-1.3 {sd*0.86},-1.52 {sd*0.97},-1.58 C{sd*1.02},-1.3 {sd*0.98},-1.0 {sd*0.88},-0.78 Z")}" fill="{tip}"/>')
        # lightning-bolt tuft (signature)
        svg.add(f'<path d="{R(f"M{sd*0.66},-0.96 L{sd*0.86},-1.2 L{sd*0.78},-1.22 L{sd*0.94},-1.44 L{sd*0.7},-1.18 L{sd*0.78},-1.16 Z")}" fill="#ffd23f" stroke="{line("#ffd23f")}" stroke-width="2.5"/>')
        svg.add(f'<path d="{R(f"M{sd*0.98},-1.62 C{sd*1.02},-1.72 {sd*1.02},-1.75 {sd*1.02},-1.78 C{sd*0.92},-1.74 {sd*0.88},-1.7 {sd*0.86},-1.66 Z")}" fill="#4a2a1a"/>')
    # front hair: swooshy spikes + cream tips
    bangs = [(1.06, 0.32), (0.9, -0.1), (0.74, 0.08), (0.58, -0.42), (0.4, -0.06), (0.2, -0.5),
             (0.02, -0.02), (-0.18, -0.5), (-0.4, -0.1), (-0.56, -0.44), (-0.74, 0.06), (-0.9, -0.12), (-1.06, 0.32)]
    front = "M-1.06,0.32 C-1.14,-0.5 -0.66,-1.14 0.02,-1.14 C0.7,-1.14 1.16,-0.52 1.06,0.32 " + zig(bangs, -0.06) + " Z"
    svg.cel(R(front), hair, sx=-8, sy=-7, extra=f'<path d="{R(SHINE)}" fill="{light(hair,0.55)}" opacity="0.85"/>')
    for (x, y) in ((0.02, -0.02), (0.4, -0.06), (-0.4, -0.1), (0.74, 0.08), (-0.74, 0.06)):
        svg.add(f'<path d="{R(f"M{x-0.07},{y-0.16} Q{x},{y-0.02} {x},{y} Q{x+0.02},{y-0.06} {x+0.07},{y-0.17} Z")}" fill="{tip}"/>')
    # ahoge
    svg.cel(R("M-0.05,-1.1 C-0.1,-1.45 0.25,-1.6 0.4,-1.42 C0.2,-1.46 0.08,-1.36 0.1,-1.12 Z"), hair, sw=4)
    comedy_marks(svg, expr, cx, cy, r)


def pip_b(svg: SVG, expr: str) -> None:
    """Sky Courier — full talking fox, aviator cap + goggles, courier satchel."""
    cx, cy, r = 300, 268, 150
    fur, white, cap, vest = "#ff6a3d", "#fff7ee", "#8a5236", "#3f9cff"
    R = lambda s: rp(s, cx, cy, r)
    # tail with zig fur edge
    svg.cel("M380,590 C480,600 540,520 520,420 C512,385 535,350 520,330 C500,350 470,345 460,370 "
            "C470,420 440,500 380,540 Z", fur)
    svg.cel("M520,330 C505,348 478,346 466,366 C482,380 500,382 518,392 C530,370 534,348 520,330 Z", white, sw=3.5)
    # legs (fur) + boots
    svg.limb([(270, 600), (266, 742)], 46, fur)
    svg.limb([(330, 600), (334, 742)], 46, fur)
    shoe(svg, 260, 768, 48, 28, "#5a3a2c", sole="#d9b38c", side=-1)
    shoe(svg, 342, 768, 48, 28, "#5a3a2c", sole="#d9b38c")
    # body fur + white chest
    svg.cel("M234,400 Q300,384 366,400 L392,590 Q300,616 208,590 Z", fur)
    svg.add(f'<path d="M262,410 Q300,470 338,410 L346,560 Q300,580 254,560 Z" fill="{white}"/>')
    # vest (open)
    svg.cel("M232,404 L276,410 L268,592 L210,584 Z", vest)
    svg.cel("M368,404 L324,410 L332,592 L390,584 Z", vest)
    svg.add(star4(356, 452, 13, "#ffd23f"))
    # satchel strap + bag
    svg.add(stroke("M240,410 L360,560", line("#e64545"), 24))
    svg.add(stroke("M240,410 L360,560", "#ff5a5a", 17))
    svg.add(stroke("M240,410 L360,560", "#ffffff", 4, 'stroke-dasharray="10 12"'))
    svg.cel("M330,548 L410,540 L418,612 L338,620 Z", "#ffd23f")
    svg.cel("M330,548 L410,540 L412,572 L332,580 Z", "#f0b81c", sw=3.5)
    svg.add(f'<circle cx="372" cy="568" r="7" fill="#ff5a5a" stroke="{INK}" stroke-width="3"/>')
    # arms: left rest, right fist-pump
    svg.limb([(242, 420), (216, 494), (210, 540)], 40, fur)
    hand(svg, 210, 556, 25, white)
    svg.limb([(358, 420), (404, 398), (420, 336)], 40, fur)
    hand(svg, 421, 318, 27, white)
    svg.add(stroke("M405,312 L432,310 M406,324 L434,322", line(white), 3.5))
    # head: fox face with cheek fluff
    for sd in (-1, 1):
        svg.cel(R(f"M{sd*0.3},-0.9 C{sd*0.38},-1.5 {sd*0.7},-1.86 {sd*0.86},-1.9 C{sd*1.02},-1.5 {sd*1.0},-1.0 {sd*0.86},-0.6 Z"), fur, sx=-6, sy=-5)
        svg.add(f'<path d="{R(f"M{sd*0.44},-0.92 C{sd*0.52},-1.38 {sd*0.72},-1.64 {sd*0.82},-1.68 C{sd*0.92},-1.36 {sd*0.9},-1.0 {sd*0.8},-0.72 Z")}" fill="#3b2230"/>')
    head = ("M-1,-0.08 C-1,-0.68 -0.56,-1.02 0,-1.02 C0.56,-1.02 1,-0.68 1,-0.08 L1.3,0.12 L1.04,0.24 "
            "L1.26,0.44 L0.88,0.56 C0.62,0.94 0.28,1.0 0,1.0 C-0.28,1.0 -0.62,0.94 -0.88,0.56 L-1.26,0.44 "
            "L-1.04,0.24 L-1.3,0.12 Z")
    muzzle = ("M-0.92,0.5 C-0.74,0.24 -0.3,0.28 0,0.4 C0.3,0.28 0.74,0.24 0.92,0.5 C0.62,0.94 0.28,1.0 0,1.0 "
              "C-0.28,1.0 -0.62,0.94 -0.92,0.5 Z")
    svg.cel(R(head), fur, sx=-9, sy=-8,
            extra=f'<path d="{R(muzzle)}" fill="{white}"/><path d="{R("M-0.16,-1.05 Q0,-0.7 0.16,-1.05 Z")}" fill="{white}"/>')
    fc = Face(skin=fur, iris="#ffb21a", lash="#3b1a1a", brow="#8a2a12", eye_scale=1.0, lash_flick=1.4)
    draw_face(svg, fc, cx, cy, r, expr, nose=False)
    svg.add(f'<path d="{R("M-0.1,0.42 Q0,0.36 0.1,0.42 Q0.06,0.52 0,0.54 Q-0.06,0.52 -0.1,0.42 Z")}" fill="#2b1d2a"/>')
    # aviator cap with ear flaps + goggles
    svg.cel(R("M-0.98,-0.18 C-1.02,-0.82 -0.56,-1.16 0,-1.16 C0.56,-1.16 1.02,-0.82 0.98,-0.18 "
              "C0.7,-0.5 -0.7,-0.5 -0.98,-0.18 Z"), cap, sx=-8, sy=-7,
            extra=f'<path d="{R("M-0.6,-0.9 Q0,-1.15 0.55,-0.95 L0.5,-0.86 Q0,-1.04 -0.56,-0.82 Z")}" fill="{light(cap,0.4)}"/>')
    svg.add(stroke(R("M-0.95,-0.3 C-0.6,-0.66 0.6,-0.66 0.95,-0.3"), "#f2d6b3", 9))
    svg.add(stroke(R("M-0.92,-0.62 C-0.5,-0.9 0.5,-0.9 0.92,-0.62"), "#3b2a33", 12))
    for sd in (-1, 1):
        x, y = cx + sd * 0.36 * r, cy - 0.78 * r
        svg.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(0.25*r)}" fill="#c9a24a" stroke="{line("#c9a24a")}" stroke-width="5"/>')
        svg.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(0.18*r)}" fill="#8fe3ff" stroke="#3b6f8a" stroke-width="3"/>')
        svg.add(f'<path d="M{f(x-0.1*r)},{f(y-0.05*r)} Q{f(x-0.05*r)},{f(y-0.13*r)} {f(x+0.05*r)},{f(y-0.12*r)}" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round"/>')
    comedy_marks(svg, expr, cx, cy, r)


def pip_c(svg: SVG, expr: str) -> None:
    """Fox Hoodie — human kid in an oversized fox-ear hoodie, tail keychain."""
    cx, cy, r = 300, 268, 150
    hood, rim, skin, shorts, mint = "#ff7a1a", "#fff1d6", "#f6c9a0", "#6b4bd6", "#4fe0b0"
    hairc = "#6a2c22"
    R = lambda s: rp(s, cx, cy, r)
    # hood back (big silhouette) with ears
    for sd in (-1, 1):
        svg.cel(R(f"M{sd*0.32},-1.0 C{sd*0.46},-1.5 {sd*0.86},-1.72 {sd*1.06},-1.7 C{sd*1.12},-1.3 {sd*1.06},-0.92 {sd*0.92},-0.7 Z"), hood, sx=-6, sy=-5)
        svg.add(f'<path d="{R(f"M{sd*0.48},-1.02 C{sd*0.6},-1.38 {sd*0.88},-1.52 {sd*0.98},-1.5 C{sd*1.0},-1.22 {sd*0.96},-0.98 {sd*0.86},-0.82 Z")}" fill="{rim}"/>')
    svg.cel(R("M-1.22,0.55 C-1.38,-0.5 -0.8,-1.24 0,-1.24 C0.8,-1.24 1.38,-0.5 1.22,0.55 C0.9,0.95 -0.9,0.95 -1.22,0.55 Z"), hood, sx=-9, sy=-8)
    # legs + sneakers + socks
    svg.limb([(272, 618), (268, 742)], 42, skin)
    svg.limb([(328, 618), (332, 742)], 42, skin)
    for x in (268, 332):
        svg.add(stroke(f"M{x-20},735 L{x+20},735", "#ffffff", 16))
    shoe(svg, 262, 770, 46, 26, mint, side=-1)
    shoe(svg, 340, 770, 46, 26, mint)
    svg.cel("M224,590 L376,590 L388,664 L306,668 L300,630 L294,668 L212,664 Z", shorts)
    # oversized hoodie body
    svg.cel("M222,398 Q300,380 378,398 L414,610 Q300,640 186,610 Z", hood)
    svg.cel("M248,520 L352,520 L364,590 Q300,600 236,590 Z", shade(hood, 0.12), sw=3.5)
    svg.add(stroke("M276,416 L270,478 M324,416 L330,478", rim, 6))
    svg.add(f'<circle cx="270" cy="484" r="7" fill="{rim}"/><circle cx="330" cy="484" r="7" fill="{rim}"/>')
    # tail keychain hanging from pocket
    svg.add(stroke("M364,566 L384,600", "#c9c9d6", 4))
    svg.cel("M384,600 C410,606 420,640 404,668 C396,648 384,640 372,640 C366,626 370,608 384,600 Z", hood, sw=3.5)
    svg.add(f'<path d="M404,668 C400,656 392,650 384,650 C392,662 398,666 404,668 Z" fill="{rim}"/>')
    # sleeves past the hands (sweater paws) — right hand to mouth (mischief giggle)
    svg.limb([(240, 418), (208, 500), (202, 556)], 46, hood)
    svg.add(f'<ellipse cx="201" cy="570" rx="26" ry="18" fill="{rim}" stroke="{line(rim)}" stroke-width="4"/>')
    # head
    svg.cel(R(KID_HEAD), skin, sx=-9, sy=-8)
    fc = Face(skin=skin, iris="#8a5cff", lash="#3a1f2b", brow=hairc, eye_scale=1.0)
    draw_face(svg, fc, cx, cy, r, expr)
    for (x, y) in ((-0.6, 0.38), (-0.52, 0.44), (-0.66, 0.46), (0.6, 0.38), (0.52, 0.44), (0.66, 0.46)):
        svg.add(f'<circle cx="{f(cx+x*r)}" cy="{f(cy+y*r)}" r="3.2" fill="{shade(skin,0.45)}"/>')
    # hair peeking out of hood: chunky bangs + one ahoge
    bangs = [(0.86, -0.1), (0.66, -0.18), (0.5, -0.56), (0.34, -0.2), (0.12, -0.6), (-0.06, -0.16),
             (-0.26, -0.58), (-0.46, -0.2), (-0.62, -0.52), (-0.86, -0.1)]
    svg.cel(R("M-0.86,-0.1 C-0.9,-0.74 -0.5,-1.02 0,-1.02 C0.5,-1.02 0.9,-0.74 0.86,-0.1 " + zig(bangs[1:], 0.05) + " Z"),
            hairc, sx=-7, sy=-6, extra=f'<path d="{R(SHINE)}" fill="{light(hairc,0.45)}" opacity="0.8"/>')
    # hood rim (fluffy) framing the face
    svg.add(stroke(R("M-0.98,0.62 C-1.18,-0.3 -0.7,-1.1 0,-1.1 C0.7,-1.1 1.18,-0.3 0.98,0.62"), line(rim), 30))
    svg.add(stroke(R("M-0.98,0.62 C-1.18,-0.3 -0.7,-1.1 0,-1.1 C0.7,-1.1 1.18,-0.3 0.98,0.62"), rim, 22))
    svg.add(stroke(R("M-0.98,0.62 C-1.18,-0.3 -0.7,-1.1 0,-1.1 C0.7,-1.1 1.18,-0.3 0.98,0.62"), light(rim, 0.6), 6, 'stroke-dasharray="4 14"'))
    svg.cel(R("M0.08,-1.2 C0.0,-1.5 0.3,-1.62 0.46,-1.5 C0.28,-1.5 0.18,-1.4 0.2,-1.2 Z"), hairc, sw=4)
    # right sleeve raised to mouth — drawn over the face
    svg.limb([(360, 418), (396, 478), (360, 440)], 46, hood)
    svg.add(f'<ellipse cx="350" cy="432" rx="26" ry="20" fill="{rim}" stroke="{line(rim)}" stroke-width="4"/>')
    comedy_marks(svg, expr, cx, cy, r)


# ══════════════════════════════════════════════════════════════════════════════
#  MOMO — kids co-lead, sleepy panda girl who solves things slowly
# ══════════════════════════════════════════════════════════════════════════════
def momo_a(svg: SVG, expr: str) -> None:
    """Pillow Panda — full panda kid, star nightcap, cloud pillow she never lets go."""
    cx, cy, r = 300, 268, 150
    white, black, lil, pink = "#fbf8ff", "#2e2a3a", "#b9a2ff", "#ffb3cf"
    R = lambda s: rp(s, cx, cy, r)
    # legs (black) + feet
    svg.limb([(268, 600), (264, 742)], 50, black)
    svg.limb([(332, 600), (336, 742)], 50, black)
    for x in (258, 342):
        svg.cel(f"M{x-44},{780} C{x-46},{738} {x+46},{738} {x+44},{780} Z", black, sw=4)
        svg.add(f'<ellipse cx="{x}" cy="770" rx="16" ry="9" fill="{pink}"/>')
    # onesie body
    svg.cel("M226,396 Q300,380 374,396 L404,600 Q300,628 196,600 Z", lil)
    for (x, y) in ((240, 450), (348, 470), (262, 560), (336, 572), (300, 520)):
        svg.add(star4(x, y, 10, "#fff2a8"))
    # head: ears, round white face, eye patches
    for sd in (-1, 1):
        x, y = cx + sd * 0.76 * r, cy - 0.78 * r
        svg.cel(f"M{f(x-0.32*r)},{f(y)} A{f(0.32*r)},{f(0.32*r)} 0 1 1 {f(x+0.32*r)},{f(y)} A{f(0.32*r)},{f(0.32*r)} 0 1 1 {f(x-0.32*r)},{f(y)}Z", black)
    svg.cel(R("M-1.04,0.05 C-1.04,-0.6 -0.58,-1.02 0,-1.02 C0.58,-1.02 1.04,-0.6 1.04,0.05 C1.04,0.66 0.52,1.0 0,1.0 C-0.52,1.0 -1.04,0.66 -1.04,0.05 Z"), white, sx=-9, sy=-8)
    for sd in (-1, 1):
        svg.add(f'<ellipse cx="{f(cx+sd*0.44*r)}" cy="{f(cy+0.24*r)}" rx="{f(0.3*r)}" ry="{f(0.38*r)}" '
                f'transform="rotate({sd*-28} {f(cx+sd*0.44*r)} {f(cy+0.24*r)})" fill="{black}"/>')
    fc = Face(skin=white, iris="#9b7bff", lash="#ffffff", brow=black, blush="#ff8fb6", eye_scale=0.92)
    draw_face(svg, fc, cx, cy, r, expr, nose=False)
    svg.add(f'<ellipse cx="{cx}" cy="{f(cy+0.48*r)}" rx="14" ry="9" fill="{black}"/>')
    # nightcap flopping to the side with star pompom
    svg.cel(R("M-0.92,-0.48 C-0.9,-1.1 0.1,-1.36 0.72,-1.02 C1.1,-0.82 1.3,-0.4 1.5,0.12 C1.2,-0.1 0.98,-0.36 0.9,-0.5 C0.4,-0.72 -0.4,-0.72 -0.92,-0.48 Z"),
            lil, sx=-8, sy=-7)
    svg.add(stroke(R("M-0.94,-0.46 C-0.4,-0.74 0.4,-0.74 0.94,-0.46"), line("#ffffff"), 24))
    svg.add(stroke(R("M-0.94,-0.46 C-0.4,-0.74 0.4,-0.74 0.94,-0.46"), "#ffffff", 17))
    svg.add(star4(cx + 1.5 * r, cy + 0.14 * r, 40, line("#ffe45c")))
    svg.add(star4(cx + 1.5 * r, cy + 0.14 * r, 34, "#ffe45c"))
    # cloud pillow hugged in front
    cloud = ("M200,520 C180,480 230,452 262,470 C272,436 330,432 344,466 C376,448 420,476 402,518 "
             "C432,540 410,590 372,584 C356,612 300,614 284,590 C252,612 200,596 206,566 C176,560 178,530 200,520 Z")
    svg.cel(cloud, pink, sx=-8, sy=-7)
    svg.add(f'<path d="M270,528 Q278,520 286,528 M314,528 Q322,520 330,528" stroke="{line(pink)}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    svg.add(f'<path d="M290,548 Q300,556 310,548" stroke="{line(pink)}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    # arms hugging over the pillow
    svg.limb([(234, 420), (218, 500), (258, 548)], 42, black)
    svg.limb([(366, 420), (382, 500), (342, 548)], 42, black)
    comedy_marks(svg, expr, cx, cy, r)


def momo_b(svg: SVG, expr: str) -> None:
    """Panda Buns — human girl, panda-bun hair, sleep mask with drawn-on 'awake' eyes."""
    cx, cy, r = 300, 268, 150
    hair, skin, sweat, mint = "#2a2633", "#ffe0cc", "#c5b3ff", "#7fe6c8"
    R = lambda s: rp(s, cx, cy, r)
    # buns (panda ears) + back hair
    for sd in (-1, 1):
        x, y, rr = cx + sd * 0.82 * r, cy - 0.74 * r, 0.36 * r
        svg.cel(f"M{f(x-rr)},{f(y)} A{f(rr)},{f(rr)} 0 1 1 {f(x+rr)},{f(y)} A{f(rr)},{f(rr)} 0 1 1 {f(x-rr)},{f(y)}Z", hair)
        svg.add(f'<path d="M{f(x-rr*0.6)},{f(y-rr*0.3)} Q{f(x)},{f(y-rr*0.9)} {f(x+rr*0.5)},{f(y-rr*0.5)}" stroke="{light(hair,0.4)}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    svg.cel(R("M-1.1,0.7 C-1.22,-0.4 -0.8,-1.1 0,-1.1 C0.8,-1.1 1.22,-0.4 1.1,0.7 C0.8,0.82 -0.8,0.82 -1.1,0.7 Z"), hair)
    # legs, panda slippers
    svg.limb([(272, 610), (268, 742)], 40, skin)
    svg.limb([(328, 610), (332, 742)], 40, skin)
    for x in (260, 340):
        svg.cel(f"M{x-48},{786} C{x-50},{740} {x+50},{740} {x+48},{786} Z", "#ffffff", sw=4)
        svg.add(f'<circle cx="{x-24}" cy="748" r="11" fill="{hair}"/><circle cx="{x+24}" cy="748" r="11" fill="{hair}"/>')
        svg.add(f'<ellipse cx="{x-12}" cy="768" rx="8" ry="10" fill="{hair}"/><ellipse cx="{x+12}" cy="768" rx="8" ry="10" fill="{hair}"/>')
    svg.cel("M226,580 L374,580 L382,640 L302,646 L300,622 L298,646 L218,640 Z", mint)
    # oversized pajama sweater with paws (sleeves cover hands)
    svg.cel("M218,396 Q300,378 382,396 L420,618 Q300,650 180,618 Z", sweat)
    for y in (470, 530, 590):
        svg.add(stroke(f"M{208 + (y-470)*0.1},{y} Q300,{y+14} {392 - (y-470)*0.1},{y}", light(sweat, 0.5), 9))
    svg.add(f'<circle cx="300" cy="438" r="18" fill="#ffffff" stroke="{line("#ffffff")}" stroke-width="3"/>')
    svg.add(f'<circle cx="294" cy="434" r="4" fill="{hair}"/><circle cx="306" cy="434" r="4" fill="{hair}"/>')
    svg.limb([(236, 416), (196, 506), (196, 588)], 52, sweat)
    svg.limb([(364, 416), (404, 506), (404, 588)], 52, sweat)
    # head
    svg.cel(R(KID_HEAD), skin, sx=-9, sy=-8)
    fc = Face(skin=skin, iris="#5f8cff", lash="#2a2633", brow=hair, eye_scale=1.0)
    draw_face(svg, fc, cx, cy, r, expr)
    # straight blunt bangs with a white streak
    svg.cel(R("M-1.0,0.25 C-1.08,-0.55 -0.62,-1.08 0,-1.08 C0.62,-1.08 1.08,-0.55 1.0,0.25 L0.9,0.1 "
              "L0.86,-0.3 Q0.5,-0.24 0.42,-0.32 Q0.2,-0.22 0.04,-0.3 Q-0.2,-0.22 -0.36,-0.32 Q-0.56,-0.22 -0.86,-0.3 L-0.9,0.1 Z"),
            hair, sx=-8, sy=-7, extra=f'<path d="{R(SHINE)}" fill="{light(hair,0.35)}" opacity="0.9"/>')
    svg.add(f'<path d="{R("M0.1,-1.06 Q0.3,-0.7 0.3,-0.3 L0.42,-0.32 Q0.42,-0.74 0.26,-1.04 Z")}" fill="#f4f0ff"/>')
    # sleep mask pushed up, with drawn-on wide-awake eyes (the gag)
    svg.cel(R("M-0.82,-0.78 C-0.5,-0.96 0.5,-0.96 0.82,-0.78 C0.86,-0.56 0.6,-0.46 0.32,-0.52 C0.16,-0.48 -0.16,-0.48 -0.32,-0.52 C-0.6,-0.46 -0.86,-0.56 -0.82,-0.78 Z"), "#ff9ec4", sw=4)
    for sd in (-1, 1):
        x, y = cx + sd * 0.42 * r, cy - 0.68 * r
        svg.add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="20" ry="13" fill="#ffffff" stroke="{INK}" stroke-width="3"/>')
        svg.add(f'<circle cx="{f(x+sd*2)}" cy="{f(y)}" r="6" fill="{INK}"/>')
        svg.add(stroke(f"M{f(x-18)},{f(y-14)} L{f(x-24)},{f(y-22)} M{f(x)},{f(y-14)} L{f(x)},{f(y-24)} M{f(x+18)},{f(y-14)} L{f(x+24)},{f(y-22)}", INK, 3))
    comedy_marks(svg, expr, cx, cy, r)


def momo_c(svg: SVG, expr: str) -> None:
    """Leaf Umbrella — panda-ear beanie, giant round glasses, mint raincoat, leaf umbrella."""
    cx, cy, r = 300, 268, 150
    hair, skin, coat, boot, leaf = "#2a2633", "#e3ad86", "#7fe0c4", "#ffd23f", "#53c25a"
    R = lambda s: rp(s, cx, cy, r)
    # leaf umbrella behind (held in right hand)
    svg.add(stroke("M412,600 L446,150", "#6b4a2c", 9))
    svg.cel("M250,170 C300,60 470,40 560,110 C600,140 610,190 590,230 C560,200 520,196 500,214 "
            "C470,186 430,186 410,210 C380,184 330,188 316,214 C300,196 270,190 250,170 Z", leaf, sx=-9, sy=-8)
    svg.add(stroke("M262,180 C340,120 460,100 584,190", shade(leaf, 0.4), 5))
    for x in (330, 400, 470, 540):
        svg.add(stroke(f"M{x},{150 - (x-330)*0.12} L{x+18},{205 - (x-330)*0.02}", shade(leaf, 0.4), 4))
    # hair back (bob)
    svg.cel(R("M-1.1,0.62 C-1.2,-0.4 -0.78,-1.06 0,-1.06 C0.78,-1.06 1.2,-0.4 1.1,0.62 C0.9,0.7 0.8,0.56 0.78,0.4 L-0.78,0.4 C-0.8,0.56 -0.9,0.7 -1.1,0.62 Z"), hair)
    # boots + legs
    svg.limb([(272, 620), (268, 720)], 40, skin)
    svg.limb([(328, 620), (332, 720)], 40, skin)
    for x in (262, 338):
        svg.cel(f"M{x-30},{688} L{x+30},{688} L{x+34},{760} Q{x+60},{762} {x+58},{786} L{x-36},{786} Z", boot, sw=4)
    # raincoat (A-line) with big buttons + hood behind neck
    svg.cel("M224,396 Q300,380 376,396 L420,640 Q300,664 180,640 Z", coat)
    svg.add(stroke("M300,400 L300,650", line(coat), 4))
    for y in (450, 510, 570):
        svg.add(f'<circle cx="320" cy="{y}" r="11" fill="{boot}" stroke="{line(boot)}" stroke-width="3.5"/>')
    svg.cel("M206,560 L262,556 L262,600 L206,604 Z", shade(coat, 0.1), sw=3.5)
    # arms: left rest, right holding umbrella stick
    svg.limb([(238, 418), (210, 500), (206, 556)], 44, coat)
    hand(svg, 206, 572, 23, skin)
    svg.limb([(362, 418), (404, 470), (418, 500)], 44, coat)
    hand(svg, 420, 506, 23, skin)
    # head
    svg.cel(R(KID_HEAD), skin, sx=-9, sy=-8)
    fc = Face(skin=skin, iris="#3b7a5a", lash="#2a2633", brow=hair, eye_scale=0.9)
    draw_face(svg, fc, cx, cy, r, expr)
    # big round glasses (signature)
    for sd in (-1, 1):
        x, y = cx + sd * 0.42 * r, cy + 0.2 * r
        svg.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(0.33*r)}" fill="#ffffff" fill-opacity="0.12" stroke="#c0872a" stroke-width="7"/>')
        svg.add(stroke(f"M{f(x-0.2*r)},{f(y-0.12*r)} L{f(x-0.08*r)},{f(y-0.24*r)}", "#ffffff", 5, 'opacity="0.9"'))
    svg.add(stroke(f"M{f(cx-0.09*r)},{f(cy+0.16*r)} Q{f(cx)},{f(cy+0.1*r)} {f(cx+0.09*r)},{f(cy+0.16*r)}", "#c0872a", 6))
    # side-parted bangs
    svg.cel(R("M-1.02,0.3 C-1.1,-0.5 -0.66,-1.04 0,-1.04 C0.66,-1.04 1.1,-0.5 1.02,0.3 L0.9,0.1 Q0.84,-0.3 0.5,-0.4 Q0.2,-0.26 -0.1,-0.44 Q-0.5,-0.24 -0.86,-0.2 L-0.92,0.1 Z"),
            hair, sx=-8, sy=-7)
    # panda-ear beanie
    for sd in (-1, 1):
        x, y, rr = cx + sd * 0.72 * r, cy - 0.86 * r, 0.25 * r
        svg.cel(f"M{f(x-rr)},{f(y)} A{f(rr)},{f(rr)} 0 1 1 {f(x+rr)},{f(y)} A{f(rr)},{f(rr)} 0 1 1 {f(x-rr)},{f(y)}Z", hair)
    svg.cel(R("M-0.96,-0.42 C-0.98,-0.98 -0.5,-1.22 0,-1.22 C0.5,-1.22 0.98,-0.98 0.96,-0.42 C0.5,-0.58 -0.5,-0.58 -0.96,-0.42 Z"), "#ffffff", sx=-7, sy=-6)
    svg.add(stroke(R("M-0.98,-0.44 C-0.5,-0.62 0.5,-0.62 0.98,-0.44"), line(coat), 22))
    svg.add(stroke(R("M-0.98,-0.44 C-0.5,-0.62 0.5,-0.62 0.98,-0.44"), coat, 15))
    comedy_marks(svg, expr, cx, cy, r)


# ══════════════════════════════════════════════════════════════════════════════
#  KAI — teen lead, overconfident inventor
# ══════════════════════════════════════════════════════════════════════════════
HEAD_T = "translate(300,316) scale(1.24) translate(-300,-300)"
LEG_T = "translate(300,620) scale(0.84) translate(-300,-620)"


def gopen(svg, t):
    svg.add(f'<g transform="{t}">')


def gclose(svg):
    svg.add("</g>")


def _teen_neck(svg, skin):
    svg.cel("M282,290 L318,290 L320,366 L280,366 Z", skin, sw=4, shadow=shade(skin, 0.3))


def _teen_legs(svg, pants, shoes_c, sole="#ffffff", skirt=False, tights=None):
    gopen(svg, LEG_T)
    _teen_legs_inner(svg, pants, shoes_c, sole, skirt, tights)
    gclose(svg)


def _teen_legs_inner(svg, pants, shoes_c, sole, skirt, tights):
    if skirt:
        svg.limb([(270, 640), (266, 880), (262, 1100)], 40, tights)
        svg.limb([(330, 640), (336, 880), (340, 1100)], 40, tights)
    else:
        svg.limb([(270, 620), (264, 870), (260, 1100)], 54, pants)
        svg.limb([(330, 620), (338, 870), (342, 1100)], 54, pants)
    shoe(svg, 254, 1124, 46, 22, shoes_c, sole=sole, side=-1)
    shoe(svg, 348, 1124, 46, 22, shoes_c, sole=sole)


def kai_a(svg: SVG, expr: str) -> None:
    """Spark — spiky teal hair, orange goggles, cropped mechanic jacket, giant wrench."""
    cx, cy, r = 300, 212, 92
    hair, skin, jacket, accent, tee = "#18b3a4", "#ecb48c", "#33384a", "#ff8a1f", "#f5f2ea"
    R = lambda s: rp(s, cx, cy, r)
    # spiky back hair
    back = [(-1.08, 0.5), (-1.42, 0.1), (-1.18, -0.2), (-1.5, -0.62), (-1.0, -0.8), (-1.12, -1.36),
            (-0.5, -1.18), (-0.2, -1.66), (0.18, -1.2), (0.7, -1.56), (0.76, -1.0), (1.4, -1.0),
            (1.06, -0.5), (1.46, -0.2), (1.08, 0.12), (1.3, 0.5), (1.0, 0.56)]
    gopen(svg, HEAD_T)
    svg.cel(R("M-1.08,0.5 " + zig(back[1:], 0.05) + " Z"), hair, sx=-6, sy=-5)
    gclose(svg)
    _teen_legs(svg, "#3c5a63", "#ff8a1f")
    _teen_neck(svg, skin)
    # tee + cropped open jacket with orange cuffs
    svg.cel("M224,372 Q300,352 376,372 L384,470 Q372,560 368,624 L232,624 Q228,560 216,470 Z", tee)
    svg.add(stroke("M266,470 L300,430 L334,470 L300,510 Z", accent, 6))
    svg.cel("M214,370 L268,362 L282,560 L222,566 Q216,470 214,370 Z", jacket)
    svg.cel("M386,370 L332,362 L318,560 L378,566 Q384,470 386,370 Z", jacket)
    svg.add(stroke("M226,566 L280,560 M320,560 L374,566", accent, 10))
    # tool belt + wrench pocket
    svg.cel("M230,600 L370,600 L372,628 L228,628 Z", "#7a5233", sw=3.5)
    svg.cel("M330,610 L366,610 L362,668 L334,668 Z", "#8f6340", sw=3.5)
    # left hand on hip
    svg.limb([(226, 386), (178, 480), (236, 560)], 38, jacket)
    svg.add(stroke("M190,498 L176,474", accent, 9))
    hand(svg, 240, 568, 20, "#2a2a33")
    # head
    gopen(svg, HEAD_T)
    svg.cel(R(TEEN_HEAD), skin, sx=-6, sy=-5)
    for sd in (-1, 1):
        ear(svg, cx, cy, r, skin, sd)
    fc = Face(skin=skin, iris="#ff8a1f", lash="#1f1a24", brow="#0f5f63", teen=True, lash_flick=0.6)
    draw_face(svg, fc, cx, cy, r, expr)
    # sharp swept bangs
    bangs = [(1.04, 0.34), (0.9, -0.24), (0.72, 0.06), (0.62, -0.5), (0.36, -0.1), (0.24, -0.56),
             (0.0, -0.18), (-0.14, -0.6), (-0.4, -0.12), (-0.56, -0.5), (-0.8, 0.02), (-0.92, -0.28), (-1.04, 0.34)]
    svg.cel(R("M-1.04,0.34 C-1.14,-0.6 -0.6,-1.16 0.04,-1.16 C0.72,-1.14 1.16,-0.6 1.04,0.34 " + zig(bangs[1:], -0.05) + " Z"),
            hair, sx=-6, sy=-5, extra=f'<path d="{R(SHINE)}" fill="{light(hair,0.6)}" opacity="0.85"/>')
    # goggles pushed up into the hair
    svg.add(stroke(R("M-1.02,-0.6 C-0.5,-0.95 0.5,-0.95 1.02,-0.6"), "#2a2733", 13))
    for sd in (-1, 1):
        x, y = cx + sd * 0.38 * r, cy - 0.8 * r
        svg.add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(0.3*r)}" ry="{f(0.24*r)}" fill="#3b3540" stroke="{INK}" stroke-width="4"/>')
        svg.add(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(0.22*r)}" ry="{f(0.17*r)}" fill="#ffb347" stroke="#c75b12" stroke-width="3"/>')
        svg.add(stroke(f"M{f(x-0.12*r)},{f(y-0.04*r)} L{f(x-0.02*r)},{f(y-0.12*r)}", "#fff3d1", 4))
    comedy_marks(svg, expr, cx, cy, r)
    gclose(svg)
    # right arm: giant wrench resting on shoulder
    svg.add(stroke("M330,560 L470,180", line("#b8c0cc"), 30))
    svg.add(stroke("M330,560 L470,180", "#b8c0cc", 22))
    svg.add(stroke("M326,552 L466,172", "#e6ebf2", 7))
    svg.cel("M440,150 C470,120 520,140 512,186 L486,182 L484,206 L506,212 C490,250 440,240 438,206 Z", "#b8c0cc", sw=5)
    svg.limb([(374, 386), (424, 470), (382, 430)], 38, jacket)
    svg.add(stroke("M412,484 L428,458", accent, 9))
    hand(svg, 376, 424, 21, "#2a2a33")



def kai_b(svg: SVG, expr: str) -> None:
    """Static — asymmetric undercut with a lightning streak, tech eyepiece, oversized lab coat."""
    cx, cy, r = 300, 212, 92
    hair, skin, coat, tee, volt = "#232c66", "#ffd8c0", "#f4f6fb", "#ffe23a", "#ffe23a"
    R = lambda s: rp(s, cx, cy, r)
    gopen(svg, HEAD_T)
    svg.cel(R("M-1.0,0.3 C-1.1,-0.7 -0.5,-1.22 0.2,-1.2 C0.9,-1.18 1.3,-0.6 1.1,0.4 Z"), hair, sx=-6, sy=-5)
    gclose(svg)
    # lab coat back panel (long, oversized silhouette)
    svg.cel("M206,372 L394,372 L436,900 L164,900 Z", coat)
    _teen_legs(svg, "#1c1c26", volt, sole="#1c1c26")
    _teen_neck(svg, skin)
    svg.cel("M226,372 Q300,352 374,372 L380,470 Q370,560 366,624 L234,624 Q230,560 220,470 Z", tee)
    svg.add(f'<path d="M290,440 L318,440 L300,480 L322,480 L284,540 L296,494 L276,494 Z" fill="{hair}"/>')
    # coat fronts open + lapels
    svg.cel("M206,372 L262,366 L284,460 L262,900 L164,900 Z", coat)
    svg.cel("M394,372 L338,366 L316,460 L338,900 L436,900 Z", coat)
    svg.add(stroke("M262,366 L292,450 M338,366 L308,450", line(coat), 5))
    svg.add(f'<rect x="352" y="470" width="44" height="54" rx="6" fill="{shade(coat,0.12)}" stroke="{line(coat)}" stroke-width="4"/>')
    svg.add(stroke("M362,462 L362,500 M376,458 L376,500", "#ff4d6d", 6))
    # rolled sleeves: left arm in pocket-ish, right arm fist up (determined)
    svg.limb([(222, 386), (196, 510), (198, 600)], 44, coat)
    svg.add(stroke("M182,592 L214,592", shade(coat, 0.25), 14))
    hand(svg, 198, 622, 21, skin)
    # head
    gopen(svg, HEAD_T)
    svg.cel(R(TEEN_HEAD), skin, sx=-6, sy=-5)
    for sd in (-1, 1):
        ear(svg, cx, cy, r, skin, sd)
    fc = Face(skin=skin, iris="#2f8cff", lash="#1b1f3d", brow=hair, teen=True)
    draw_face(svg, fc, cx, cy, r, expr)
    # asymmetric swept fringe: undercut on the left, long sweep to the right
    kb = [(1.18, 0.3), (1.0, -0.16), (0.86, 0.08), (0.72, -0.42), (0.5, -0.08), (0.3, -0.56), (0.04, -0.26),
          (-0.18, -0.6), (-0.44, -0.36), (-0.64, -0.68), (-0.98, -0.1)]
    svg.cel(R("M-0.98,-0.1 C-1.04,-0.76 -0.5,-1.2 0.2,-1.2 C0.9,-1.18 1.32,-0.62 1.18,0.3 " + zig(kb[1:], -0.06) + " Z"),
            hair, sx=-6, sy=-5, extra=f'<path d="{R(SHINE)}" fill="{light(hair,0.45)}" opacity="0.85"/>')
    svg.add(f'<path d="{R("M-0.98,-0.1 Q-0.92,-0.5 -0.62,-0.66 Q-0.8,-0.36 -0.86,0.1 Z")}" fill="{shade(hair,0.2)}" opacity="0.6"/>')
    # lightning streak
    svg.add(f'<path d="{R("M0.3,-1.18 L0.52,-0.86 L0.4,-0.84 L0.72,-0.4 L0.46,-0.74 L0.58,-0.76 Z")}" fill="{volt}" stroke="{line(volt)}" stroke-width="3"/>')
    # tech eyepiece over the right eye
    x, y = cx + 0.39 * r, cy + 0.22 * r
    svg.add(stroke(f"M{f(x+0.3*r)},{f(y)} L{f(cx+1.0*r)},{f(cy+0.05*r)}", "#3a3f5c", 6))
    svg.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(0.3*r)}" fill="{volt}" fill-opacity="0.28" stroke="#3a3f5c" stroke-width="6"/>')
    svg.add(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(0.36*r)}" fill="none" stroke="{volt}" stroke-width="3" stroke-dasharray="6 6"/>')
    svg.add(f'<circle cx="{f(cx+1.0*r)}" cy="{f(cy+0.05*r)}" r="7" fill="#ff4d6d"/>')
    comedy_marks(svg, expr, cx, cy, r)
    gclose(svg)
    # right arm: fist raised
    svg.limb([(378, 386), (430, 470), (440, 380)], 44, coat)
    svg.add(stroke("M424,402 L456,402", shade(coat, 0.25), 14))
    hand(svg, 440, 366, 23, skin)
    svg.add(stroke("M428,358 L452,356 M428,370 L452,368", line(skin), 3))



def kai_c(svg: SVG, expr: str) -> None:
    """Patchwork — messy purple hair, headlamp headband, patched bomber, robo-arm backpack."""
    cx, cy, r = 300, 212, 92
    hair, skin, bomber, lime, cream = "#4b2a7a", "#c98a62", "#5d6b3b", "#b6ff3c", "#f3ead2"
    R = lambda s: rp(s, cx, cy, r)
    # backpack + robotic arm behind
    svg.cel("M200,380 L400,380 L410,600 L190,600 Z", "#3a3648")
    svg.add(stroke("M392,420 L470,330 L500,250", line("#9aa3b5"), 26))
    svg.add(stroke("M392,420 L470,330 L500,250", "#9aa3b5", 18))
    for (x, y) in ((470, 330), (500, 250)):
        svg.add(f'<circle cx="{x}" cy="{y}" r="15" fill="#ff7a3d" stroke="{INK}" stroke-width="4"/>')
    svg.add(stroke("M500,250 L490,206 M500,250 L528,214", "#9aa3b5", 10))
    svg.add(stroke("M520,190 L536,226", "#ffd23f", 8))
    # messy back hair
    back = [(-1.12, 0.4), (-1.32, -0.1), (-1.14, -0.4), (-1.26, -0.86), (-0.8, -1.12), (-0.5, -1.4),
            (0.0, -1.24), (0.46, -1.42), (0.8, -1.12), (1.26, -0.9), (1.16, -0.4), (1.34, -0.06), (1.12, 0.4)]
    gopen(svg, HEAD_T)
    svg.cel(R("M-1.12,0.4 " + zig(back[1:], 0.12) + " Z"), hair, sx=-6, sy=-5)
    gclose(svg)
    _teen_legs(svg, cream, "#4a3f36", sole="#d6c9a8")
    _teen_neck(svg, skin)
    svg.cel("M226,372 Q300,352 374,372 L380,470 Q370,560 366,624 L234,624 Q230,560 220,470 Z", lime)
    # bomber jacket open with patches
    svg.cel("M210,372 L270,362 L284,600 L220,606 Q212,480 210,372 Z", bomber)
    svg.cel("M390,372 L330,362 L316,600 L380,606 Q388,480 390,372 Z", bomber)
    svg.add(stroke("M220,600 L284,596 M316,596 L380,600", "#8a3f5f", 12))
    svg.add(f'<circle cx="244" cy="440" r="17" fill="#ff7a3d" stroke="{INK}" stroke-width="3.5"/>')
    svg.add(star4(244, 440, 11, "#ffe45c"))
    svg.add(f'<path d="M340,470 L372,470 L356,446 Z" fill="#62c8ff" stroke="{INK}" stroke-width="3.5"/>')
    svg.add(f'<rect x="236" y="510" width="34" height="26" rx="5" fill="{cream}" stroke="{INK}" stroke-width="3.5"/>')
    svg.add(stroke("M244,523 L262,523", "#8a3f5f", 4))
    svg.add(stroke("M216,380 L232,600", "#2a2733", 8))
    svg.add(stroke("M384,380 L368,600", "#2a2733", 8))
    # arms: left holding screwdriver up, right in thumbs-up
    svg.limb([(224, 386), (192, 500), (200, 610)], 40, bomber)
    svg.add(stroke("M186,600 L214,602", "#8a3f5f", 12))
    hand(svg, 200, 628, 21, skin)
    svg.limb([(376, 386), (420, 480), (380, 470)], 40, bomber)
    svg.add(stroke("M392,486 L374,456", "#8a3f5f", 12))
    hand(svg, 372, 462, 21, skin)
    svg.cel("M366,440 C362,420 376,416 380,440 Z", skin, sw=3.5)
    # head
    gopen(svg, HEAD_T)
    svg.cel(R(TEEN_HEAD), skin, sx=-6, sy=-5)
    for sd in (-1, 1):
        ear(svg, cx, cy, r, skin, sd)
    fc = Face(skin=skin, iris="#9cff3c", lash="#1d1430", brow=hair, teen=True)
    draw_face(svg, fc, cx, cy, r, expr)
    # curly messy bangs (rounded clumps)
    bangs = [(1.06, 0.3), (0.92, -0.1), (0.72, -0.16), (0.6, -0.46), (0.36, -0.3), (0.16, -0.5),
             (-0.06, -0.26), (-0.28, -0.52), (-0.48, -0.24), (-0.7, -0.44), (-0.9, -0.08), (-1.06, 0.3)]
    svg.cel(R("M-1.06,0.3 C-1.16,-0.6 -0.62,-1.16 0.0,-1.16 C0.62,-1.16 1.16,-0.6 1.06,0.3 " + zig(bangs[1:], 0.12) + " Z"),
            hair, sx=-6, sy=-5, extra=f'<path d="{R(SHINE)}" fill="{light(hair,0.45)}" opacity="0.8"/>')
    # headlamp headband
    svg.add(stroke(R("M-1.04,-0.48 C-0.5,-0.82 0.5,-0.82 1.04,-0.48"), line(lime), 18))
    svg.add(stroke(R("M-1.04,-0.48 C-0.5,-0.82 0.5,-0.82 1.04,-0.48"), lime, 12))
    svg.add(f'<rect x="{f(cx-0.2*r)}" y="{f(cy-0.98*r)}" width="{f(0.4*r)}" height="{f(0.28*r)}" rx="8" fill="#3a3648" stroke="{INK}" stroke-width="4"/>')
    svg.add(f'<circle cx="{cx}" cy="{f(cy-0.84*r)}" r="{f(0.09*r)}" fill="#fff7b0" stroke="#e0b100" stroke-width="3"/>')
    comedy_marks(svg, expr, cx, cy, r)
    gclose(svg)


# ══════════════════════════════════════════════════════════════════════════════
#  RIN — teen co-lead, deadpan genius whose reactions steal scenes
# ══════════════════════════════════════════════════════════════════════════════
def rin_a(svg: SVG, expr: str) -> None:
    """Silver Clip — long midnight hair, blunt bangs, triangle clip, original uniform + book."""
    cx, cy, r = 300, 212, 92
    hair, skin, blazer, ribbon, silver = "#1f2a5c", "#ffe3d1", "#26305e", "#d6335c", "#d7dbe6"
    R = lambda s: rp(s, cx, cy, r)
    gopen(svg, HEAD_T)
    svg.cel(R("M-1.06,0.0 C-1.16,-0.8 -0.6,-1.14 0,-1.14 C0.6,-1.14 1.16,-0.8 1.06,0.0 L1.12,4.1 "
              "Q0.9,4.3 0.7,4.06 Q0.5,4.32 0.3,4.1 L-0.3,4.1 Q-0.5,4.32 -0.7,4.06 Q-0.9,4.3 -1.12,4.1 Z"),
            hair, sx=-6, sy=-5)
    gclose(svg)
    _teen_legs(svg, None, "#3a2a2a", sole="#1c1414", skirt=True, tights="#2a2733")
    _teen_neck(svg, skin)
    # pleated skirt (knee length)
    svg.cel("M238,590 L362,590 L396,790 L204,790 Z", "#5a6178")
    for x in (240, 270, 300, 330, 360):
        svg.add(stroke(f"M{300 + (x-300)*0.5},{600} L{x},{786}", shade("#5a6178", 0.3), 3.5))
    svg.add(stroke("M210,770 L390,770", ribbon, 5))
    # shirt + blazer + ribbon
    svg.cel("M226,372 Q300,352 374,372 L380,470 Q370,560 366,610 L234,610 Q230,560 220,470 Z", "#f7f5fb")
    svg.cel("M212,372 L272,364 L300,460 L292,612 L226,612 Q214,480 212,372 Z", blazer)
    svg.cel("M388,372 L328,364 L300,460 L308,612 L374,612 Q386,480 388,372 Z", blazer)
    svg.cel("M300,392 L270,378 L262,410 L300,404 L338,410 L330,378 Z", ribbon, sw=3.5)
    svg.add(f'<path d="M296,404 L286,446 L300,436 L314,446 L304,404 Z" fill="{ribbon}" stroke="{line(ribbon)}" stroke-width="3"/>')
    svg.add(f'<path d="M340,470 L362,470 L351,492 Z" fill="{silver}" stroke="{line(silver)}" stroke-width="2.5"/>')
    # cream cardigan sleeves (sweater paws)
    svg.limb([(224, 386), (200, 512), (200, 618)], 42, "#f2e4c8")
    svg.limb([(376, 386), (404, 500), (336, 520)], 42, "#f2e4c8")
    hand(svg, 200, 636, 19, skin)
    # book held to chest
    svg.cel("M292,452 L380,470 L366,584 L278,566 Z", "#3b7a6e", sw=4)
    svg.add(stroke("M300,462 L286,566", "#f7f5fb", 7))
    svg.add(f'<path d="M318,490 L350,496 M316,504 L344,510" stroke="#e6d27a" stroke-width="4" stroke-linecap="round"/>')
    hand(svg, 334, 520, 19, skin)
    # head
    gopen(svg, HEAD_T)
    svg.cel(R(TEEN_HEAD), skin, sx=-6, sy=-5)
    fc = Face(skin=skin, iris="#d6335c", lash="#15183a", brow=hair, teen=True, lash_flick=1.3)
    draw_face(svg, fc, cx, cy, r, expr)
    # blunt bangs + long side locks
    svg.cel(R("M-1.04,0.1 C-1.12,-0.7 -0.6,-1.14 0,-1.14 C0.6,-1.14 1.12,-0.7 1.04,0.1 L1.06,1.3 L0.86,1.1 "
              "L0.8,-0.04 L0.74,-0.22 Q0.4,-0.18 0.0,-0.22 Q-0.4,-0.18 -0.74,-0.22 L-0.8,-0.04 L-0.86,1.1 L-1.06,1.3 Z"),
            hair, sx=-6, sy=-5, extra=f'<path d="{R(SHINE)}" fill="{light(hair,0.45)}" opacity="0.9"/>')
    # silver triangle clip (signature)
    svg.add(f'<path d="{R("M0.46,-0.62 L0.8,-0.5 L0.56,-0.3 Z")}" fill="{silver}" stroke="{line(silver)}" stroke-width="3.5"/>')
    svg.add(star4(cx + 0.6 * r, cy - 0.48 * r, 7, "#ffffff"))
    comedy_marks(svg, expr, cx, cy, r)
    gclose(svg)


def rin_b(svg: SVG, expr: str) -> None:
    """Sharp Bob — asymmetric lilac bob, big headphones, oversized black hoodie, phone."""
    cx, cy, r = 300, 212, 92
    hair, skin, hood, mint = "#cdbfff", "#f3c7a6", "#242130", "#5fe3c0"
    R = lambda s: rp(s, cx, cy, r)
    gopen(svg, HEAD_T)
    svg.cel(R("M-1.12,0.9 C-1.24,-0.6 -0.62,-1.16 0,-1.16 C0.62,-1.16 1.24,-0.6 1.12,1.2 L0.6,1.0 L-0.6,0.86 Z"), hair, sx=-6, sy=-5)
    gclose(svg)
    _teen_legs(svg, mint, "#f4f4f8", sole="#242130")
    _teen_neck(svg, skin)
    # oversized hoodie
    svg.cel("M210,376 Q300,350 390,376 L400,560 Q404,620 396,660 L204,660 Q196,620 200,560 Z", hood)
    svg.cel("M250,540 L350,540 L360,610 L240,610 Z", shade(hood, 0.1), sw=3.5)
    svg.add(stroke("M280,384 L276,452 M320,384 L324,452", mint, 5))
    svg.add(f'<circle cx="276" cy="458" r="6" fill="{mint}"/><circle cx="324" cy="458" r="6" fill="{mint}"/>')
    svg.add(f'<text x="300" y="512" text-anchor="middle" font-family="Arial Black, Arial, sans-serif" font-weight="900" font-size="30" fill="{mint}">404</text>')
    # arms: left in pocket area, right holding phone
    svg.limb([(214, 392), (190, 510), (238, 580)], 46, hood)
    svg.limb([(386, 392), (410, 500), (352, 500)], 46, hood)
    svg.cel("M326,470 L364,462 L374,540 L336,548 Z", "#111018", sw=4)
    svg.add(f'<path d="M332,476 L362,470 L370,532 L340,538 Z" fill="#7fd8ff" opacity="0.8"/>')
    hand(svg, 350, 520, 19, skin)
    # headphones around neck
    svg.add(stroke("M246,350 C250,394 350,394 354,350", "#15141c", 14))
    for x in (244, 356):
        svg.add(f'<ellipse cx="{x}" cy="352" rx="24" ry="30" fill="#15141c" stroke="{INK}" stroke-width="3"/>')
        svg.add(f'<ellipse cx="{x}" cy="352" rx="13" ry="17" fill="{mint}"/>')
    # head
    gopen(svg, HEAD_T)
    svg.cel(R(TEEN_HEAD), skin, sx=-6, sy=-5)
    fc = Face(skin=skin, iris="#20c49b", lash="#1d1730", brow=shade(hair, 0.5), teen=True, lash_flick=1.5)
    draw_face(svg, fc, cx, cy, r, expr)
    # asymmetric bob: short left, long sharp right lock, swept bangs
    svg.cel(R("M-1.08,0.72 C-1.18,-0.6 -0.6,-1.16 0,-1.16 C0.62,-1.16 1.18,-0.6 1.14,1.2 L0.86,0.88 "
              "L0.84,0.1 Q0.7,-0.32 0.46,-0.3 Q0.1,-0.06 -0.24,-0.4 Q-0.5,-0.16 -0.84,-0.18 L-0.88,0.56 Z"),
            hair, sx=-6, sy=-5, extra=f'<path d="{R(SHINE)}" fill="#ffffff" opacity="0.7"/>')
    svg.add(f'<path d="{R("M0.92,0.3 L1.08,0.96 L0.96,0.9 Z")}" fill="{mint}"/>')
    comedy_marks(svg, expr, cx, cy, r)
    gclose(svg)


def rin_c(svg: SVG, expr: str) -> None:
    """Strategist — high ponytail with crimson cord, sharp glasses, track jacket, chess queen."""
    cx, cy, r = 300, 212, 92
    hair, skin, jacket, crimson, cream = "#5b2e25", "#d9a07a", "#3f4c63", "#e23b4a", "#f4ecdc"
    R = lambda s: rp(s, cx, cy, r)
    # ponytail sweeping out behind
    gopen(svg, HEAD_T)
    svg.cel(R("M0.3,-1.06 C1.0,-1.5 1.7,-1.0 1.66,0.0 C1.62,0.9 1.2,1.6 1.4,2.4 C1.0,2.0 0.9,1.2 1.08,0.4 "
              "C1.16,-0.2 0.9,-0.7 0.5,-0.8 Z"), hair, sx=-6, sy=-5)
    gclose(svg)
    gopen(svg, HEAD_T)
    svg.cel(R("M-1.04,0.3 C-1.14,-0.6 -0.6,-1.12 0,-1.12 C0.6,-1.12 1.14,-0.6 1.04,0.3 Z"), hair)
    gclose(svg)
    _teen_legs(svg, "#3a3f52", "#f7f7fa", sole=crimson)
    _teen_neck(svg, skin)
    svg.cel("M226,372 Q300,352 374,372 L380,470 Q370,560 366,624 L234,624 Q230,560 220,470 Z", cream)
    # track jacket half-zipped with crimson stripes
    svg.cel("M212,372 L284,364 L296,620 L224,624 Q214,480 212,372 Z", jacket)
    svg.cel("M388,372 L316,364 L304,620 L376,624 Q386,480 388,372 Z", jacket)
    svg.add(stroke("M262,366 L276,400 M338,366 L324,400", crimson, 6))
    svg.add(stroke("M296,470 L296,620 M304,470 L304,620", "#c9ced8", 3))
    # left arm: hand on hip
    svg.limb([(224, 386), (176, 484), (236, 562)], 40, jacket)
    svg.add(stroke("M222,392 L180,474", crimson, 6))
    hand(svg, 240, 570, 19, skin)
    # head
    gopen(svg, HEAD_T)
    svg.cel(R(TEEN_HEAD), skin, sx=-6, sy=-5)
    for sd in (-1, 1):
        ear(svg, cx, cy, r, skin, sd)
    fc = Face(skin=skin, iris="#b8862a", lash="#22141a", brow=hair, teen=True)
    draw_face(svg, fc, cx, cy, r, expr)
    # sharp rectangular glasses with glint
    for sd in (-1, 1):
        x, y = cx + sd * 0.39 * r, cy + 0.22 * r
        svg.add(f'<rect x="{f(x-0.3*r)}" y="{f(y-0.2*r)}" width="{f(0.6*r)}" height="{f(0.38*r)}" rx="6" fill="#ffffff" fill-opacity="0.12" stroke="{crimson}" stroke-width="5"/>')
    svg.add(stroke(f"M{f(cx-0.09*r)},{f(cy+0.16*r)} L{f(cx+0.09*r)},{f(cy+0.16*r)}", crimson, 5))
    svg.add(stroke(f"M{f(cx+0.18*r)},{f(cy+0.12*r)} L{f(cx+0.34*r)},{f(cy-0.02*r)} M{f(cx+0.3*r)},{f(cy+0.2*r)} L{f(cx+0.52*r)},{f(cy+0.0*r)}", "#ffffff", 5, 'opacity="0.85"'))
    # side-swept parted bangs
    svg.cel(R("M-1.04,0.24 C-1.12,-0.6 -0.6,-1.12 0,-1.12 C0.6,-1.12 1.12,-0.6 1.04,0.24 L0.9,-0.1 "
              "Q0.6,-0.5 0.2,-0.58 Q0.3,-0.4 0.16,-0.24 Q-0.2,-0.5 -0.5,-0.36 Q-0.7,-0.2 -0.9,0.1 Z"),
            hair, sx=-6, sy=-5, extra=f'<path d="{R(SHINE)}" fill="{light(hair,0.45)}" opacity="0.85"/>')
    svg.add(stroke(R("M0.42,-1.02 L0.62,-0.86"), crimson, 12))
    svg.add(f'<circle cx="{f(cx+0.52*r)}" cy="{f(cy-0.94*r)}" r="9" fill="{crimson}" stroke="{line(crimson)}" stroke-width="3"/>')
    comedy_marks(svg, expr, cx, cy, r)
    gclose(svg)
    # right arm raised holding a chess queen
    svg.limb([(376, 386), (424, 470), (428, 380)], 40, jacket)
    svg.add(stroke("M380,392 L420,462", crimson, 6))
    svg.cel("M412,348 L444,348 L440,330 L452,300 L440,296 L436,284 L428,296 L420,284 L416,296 L404,300 L416,330 Z", "#fafafa", sw=4)
    svg.add(f'<circle cx="428" cy="278" r="7" fill="#fafafa" stroke="{line("#fafafa")}" stroke-width="3"/>')
    hand(svg, 428, 360, 20, skin)



# ── registry ─────────────────────────────────────────────────────────────────
CONCEPTS: list[Concept] = [
    Concept("pip_a", "pip", "kids", "Pip", "A · Comet Scarf",
            "A fox-eared kid who runs faster than his own ideas.",
            "Hyper, brave, talks before thinking, apologises at top speed.",
            "Bouncy and zippy: zigzag runs, mid-air spins, scarf trails like a comet.",
            "Teal comet scarf · lightning-bolt ear tufts · white-tipped fox tail",
            [("#ff8a2a", "Fox orange"), ("#1fc0b3", "Comet teal"), ("#fff1d6", "Cream"), ("#2e3c84", "Navy")],
            ["joy", "shock", "determined", "mischief"], "joy", pip_a, KID),
    Concept("pip_b", "pip", "kids", "Pip", "B · Sky Courier",
            "A real little fox who delivers mail by paper glider (badly).",
            "Eager, overconfident, never gives up, terrible at directions.",
            "Springy hops, salutes, slides to a stop, ears flatten when caught.",
            "Aviator cap + brass goggles · red courier satchel · cheek-fluff silhouette",
            [("#ff6a3d", "Ember fox"), ("#3f9cff", "Sky blue"), ("#ffd23f", "Satchel gold"), ("#8a5236", "Leather")],
            ["determined", "shock", "joy", "nervous"], "determined", pip_b, KID),
    Concept("pip_c", "pip", "kids", "Pip", "C · Fox Hoodie",
            "An ordinary kid who believes his fox hoodie gives him powers.",
            "Playful prankster, dramatic, secretly kind, giggles behind his sleeve.",
            "Sneaky tiptoes, dramatic poses, flops into the hood when embarrassed.",
            "Oversized fox-ear hoodie · sweater-paw sleeves · tail keychain · freckles",
            [("#ff7a1a", "Hoodie orange"), ("#6b4bd6", "Grape"), ("#4fe0b0", "Mint"), ("#6a2c22", "Chestnut")],
            ["mischief", "joy", "shock", "pout"], "mischief", pip_c, KID),
    Concept("momo_a", "momo", "kids", "Momo", "A · Pillow Panda",
            "A sleepy panda who solves every problem... eventually.",
            "Calm, sweet, unexpectedly wise, falls asleep mid-sentence.",
            "Slow waddle, sudden bursts of speed when food appears, pillow flops.",
            "Star nightcap with pompom · cloud pillow she never lets go",
            [("#2e2a3a", "Panda ink"), ("#fbf8ff", "Snow"), ("#b9a2ff", "Lilac"), ("#ffb3cf", "Cloud pink")],
            ["sleepy", "smile", "starry", "cry"], "sleepy", momo_a, KID),
    Concept("momo_b", "momo", "kids", "Momo", "B · Panda Buns",
            "A girl whose sleep mask looks more awake than she does.",
            "Dozy, gentle, surprisingly sharp, deadpan one-liners for kids.",
            "Floppy sleeves swing, sleep-walks into the right answer, tiny happy hops.",
            "Panda-bun hair · sleep mask with drawn-on eyes · panda slippers",
            [("#2a2633", "Bun black"), ("#c5b3ff", "Pajama lilac"), ("#7fe6c8", "Mint"), ("#ff9ec4", "Mask pink")],
            ["calm", "sleepy", "shock", "joy"], "calm", momo_b, KID),
    Concept("momo_c", "momo", "kids", "Momo", "C · Leaf Umbrella",
            "A thoughtful panda-girl explorer who never forgets her leaf umbrella.",
            "Curious, slow and careful, asks 'but why?', brave when it matters.",
            "Careful steps, umbrella twirls, glasses push-up, puddle stomps.",
            "Giant leaf umbrella · panda-ear beanie · huge round glasses · yellow boots",
            [("#7fe0c4", "Raincoat mint"), ("#ffd23f", "Boot yellow"), ("#53c25a", "Leaf green"), ("#2a2633", "Panda black")],
            ["curious", "smile", "starry", "nervous"], "curious", momo_c, KID),
    Concept("kai_a", "kai", "teen", "Kai", "A · Spark",
            "Builds anything. Explains nothing. Explodes occasionally.",
            "Overconfident inventor, loyal, loud, terrible at admitting mistakes.",
            "Swaggering lean, wrench twirls, big confident points, dramatic recoils.",
            "Spiky teal hair · orange goggles · giant wrench · cropped mechanic jacket",
            [("#18b3a4", "Teal"), ("#ff8a1f", "Spark orange"), ("#33384a", "Charcoal"), ("#f5f2ea", "Off-white")],
            ["smug", "shock", "determined", "nervous"], "smug", kai_a, TEEN),
    Concept("kai_b", "kai", "teen", "Kai", "B · Static",
            "Self-declared genius with a lab coat two sizes too big.",
            "Theatrical, competitive, fast talker, cracks under deadpan stares.",
            "Coat-flare spins, fist-up declarations, eyepiece taps, jittery energy.",
            "Asymmetric undercut with lightning streak · tech eyepiece · oversized lab coat",
            [("#232c66", "Midnight"), ("#ffe23a", "Volt yellow"), ("#f4f6fb", "Lab white"), ("#ff4d6d", "Alert red")],
            ["determined", "smug", "shock", "angry"], "determined", kai_b, TEEN),
    Concept("kai_c", "kai", "teen", "Kai", "C · Patchwork",
            "Fixes the school's broken stuff with a backpack that has its own arm.",
            "Chill tinkerer, generous, chaotic, talks to his robot arm like a pet.",
            "Loose relaxed walk, robo-arm gestures for him, thumbs-ups, slapstick tumbles.",
            "Headlamp headband · patch-covered bomber · robotic-arm backpack",
            [("#4b2a7a", "Plum"), ("#b6ff3c", "Lime"), ("#5d6b3b", "Olive"), ("#f3ead2", "Cream")],
            ["mischief", "joy", "shock", "nervous"], "mischief", kai_c, TEEN),
    Concept("rin_a", "rin", "teen", "Rin", "A · Silver Clip",
            "Top of the class. Zero reactions. Until there are.",
            "Deadpan genius, secretly caring, devastating one-liners, rare huge laugh.",
            "Precise minimal movement, page flips, slow head turns, sudden comic snaps.",
            "Long midnight hair + blunt bangs · single silver triangle clip · book",
            [("#1f2a5c", "Midnight"), ("#d6335c", "Cranberry"), ("#d7dbe6", "Silver"), ("#f2e4c8", "Cardigan")],
            ["deadpan", "smug", "shock", "angry"], "deadpan", rin_a, TEEN),
    Concept("rin_b", "rin", "teen", "Rin", "B · Sharp Bob",
            "Headphones on, world off. Notices everything anyway.",
            "Cool, dry humour, music nerd, protective of friends, hates being impressed.",
            "Slouchy cool idle, headphone tugs, phone glances, eye-rolls with full head.",
            "Asymmetric lilac bob · big headphones · oversized '404' hoodie",
            [("#cdbfff", "Lilac"), ("#242130", "Hoodie black"), ("#5fe3c0", "Mint"), ("#f3c7a6", "Warm skin")],
            ["calm", "deadpan", "smug", "shock"], "calm", rin_b, TEEN),
    Concept("rin_c", "rin", "teen", "Rin", "C · Strategist",
            "Treats every school problem like a chess match. Usually wins.",
            "Calculating, competitive, dramatic glasses glints, soft spot for underdogs.",
            "Sharp turns, ponytail whips, hand-on-hip, chess-piece flourishes.",
            "High ponytail with crimson cord · sharp glasses · track jacket · chess queen",
            [("#5b2e25", "Chestnut"), ("#e23b4a", "Crimson"), ("#3f4c63", "Slate"), ("#f4ecdc", "Cream")],
            ["smug", "deadpan", "shock", "joy"], "smug", rin_c, TEEN),
]
