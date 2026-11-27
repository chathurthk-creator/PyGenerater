"""
House-style SVG drawing kit for character concepts.

This is the visual prototype stage: it draws original, anime-inspired cartoon
characters as layered SVG. The same face kit (eyes, brows, mouths, comedy
symbols) is what the animation rigs will reuse later, so expressions drawn
here are exactly what will animate.

House-style signatures (shared by every character, so the channel has one
recognizable look):
  * coloured outlines (a deep shade of each fill), never flat black;
  * one-step cel shading on every shape (light from top-left);
  * eyes with a round highlight + a small four-point STAR glint;
  * blush with three short hatch strokes.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field


# ── colour helpers ───────────────────────────────────────────────────────────
def _rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _hex(r: float, g: float, b: float) -> str:
    c = lambda v: max(0, min(255, int(round(v))))
    return f"#{c(r):02x}{c(g):02x}{c(b):02x}"


def mix(a: str, b: str, t: float) -> str:
    ra, ga, ba = _rgb(a)
    rb, gb, bb = _rgb(b)
    return _hex(ra + (rb - ra) * t, ga + (gb - ga) * t, ba + (bb - ba) * t)


INK = "#2b1d3a"          # deep plum: the base of every outline


def shade(c: str, t: float = 0.22) -> str:
    """Cel-shadow tone: darken toward a cool plum, not grey."""
    return mix(c, "#3a2a5c", t)


def line(c: str) -> str:
    """Coloured outline for a fill."""
    return mix(c, INK, 0.72)


def light(c: str, t: float = 0.45) -> str:
    return mix(c, "#ffffff", t)


def f(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


# ── SVG builder ──────────────────────────────────────────────────────────────
@dataclass
class SVG:
    w: int
    h: int
    parts: list[str] = field(default_factory=list)
    defs: list[str] = field(default_factory=list)
    _n: int = 0

    def uid(self, p: str = "i") -> str:
        self._n += 1
        return f"{p}{self._n}"

    def add(self, s: str) -> None:
        self.parts.append(s)

    def render(self, viewbox: tuple[float, float, float, float] | None = None,
               out_w: int | None = None, out_h: int | None = None) -> str:
        vb = viewbox or (0, 0, self.w, self.h)
        ow = out_w or int(vb[2])
        oh = out_h or int(vb[3])
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{ow}" height="{oh}" '
            f'viewBox="{" ".join(f(v) for v in vb)}">'
            f'<defs>{"".join(self.defs)}</defs>{"".join(self.parts)}</svg>'
        )

    # A filled shape with one-step cel shading and a coloured outline.
    def cel(self, d: str, fill: str, *, sx: float = -7, sy: float = -6,
            sw: float = 4.5, outline: str | None = None, shadow: str | None = None,
            extra: str = "") -> None:
        cid = self.uid("c")
        self.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        self.add(f'<path d="{d}" fill="{shadow or shade(fill)}"/>')
        self.add(f'<path d="{d}" fill="{fill}" transform="translate({f(sx)},{f(sy)})" '
                 f'clip-path="url(#{cid})"/>')
        if extra:
            self.add(f'<g clip-path="url(#{cid})">{extra}</g>')
        self.add(f'<path d="{d}" fill="none" stroke="{outline or line(fill)}" '
                 f'stroke-width="{f(sw)}" stroke-linejoin="round" stroke-linecap="round"/>')

    # A limb: thick rounded stroke with outline underneath and a shade stripe.
    def limb(self, pts: list[tuple[float, float]], width: float, fill: str,
             sw: float = 4.5) -> None:
        d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts)
        self.add(f'<path d="{d}" fill="none" stroke="{line(fill)}" stroke-width="{f(width + sw * 2)}" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')
        self.add(f'<path d="{d}" fill="none" stroke="{shade(fill)}" stroke-width="{f(width)}" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')
        # light side: same path nudged up-left and thinner
        d2 = "M" + " L".join(f"{f(x - width * 0.12)},{f(y - width * 0.08)}" for x, y in pts)
        self.add(f'<path d="{d2}" fill="none" stroke="{fill}" stroke-width="{f(width * 0.66)}" '
                 f'stroke-linecap="round" stroke-linejoin="round"/>')


# ── small primitives ─────────────────────────────────────────────────────────
def star4(x: float, y: float, r: float, fill: str = "#ffffff", rot: float = 0) -> str:
    """Four-point star glint (house signature)."""
    k = r * 0.28
    pts = []
    for i in range(8):
        a = math.radians(rot + i * 45)
        rr = r if i % 2 == 0 else k
        pts.append((x + rr * math.sin(a), y - rr * math.cos(a)))
    d = "M" + " L".join(f"{f(px)},{f(py)}" for px, py in pts) + "Z"
    return f'<path d="{d}" fill="{fill}"/>'


def stroke(d: str, color: str, w: float, extra: str = "") -> str:
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{f(w)}" '
            f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')


# ── face kit ─────────────────────────────────────────────────────────────────
@dataclass
class Face:
    skin: str
    iris: str
    lash: str = INK
    brow: str = INK
    blush: str = "#ff7fa3"
    teen: bool = False
    eye_scale: float = 1.0       # character-specific eye size
    lash_flick: float = 1.0      # outer lash flick length (style variety)


EXPRESSIONS = {
    # name: (eyes, brows-tilt, brows-raise, mouth, extras)
    "happy":      ("open",    0,   0, "grin",   ["blush"]),
    "joy":        ("happy",   -4,  6, "grin",   ["blush", "sparkles"]),
    "smile":      ("open",    0,   0, "smile",  ["blush"]),
    "shock":      ("shock",  -14, 16, "scream", ["shocklines", "sweat"]),
    "angry":      ("angry",   22, -6, "shout",  ["vein"]),
    "smug":       ("smug",    10, -2, "smirk",  []),
    "deadpan":    ("half",     0, -4, "flat",   ["sweat"]),
    "sleepy":     ("closed",  -6,  0, "o_small", ["zzz", "blush"]),
    "starry":     ("sparkle", -8,  8, "grin",   ["sparkles", "blush"]),
    "nervous":    ("open",   -16,  8, "wavy",   ["sweat", "blush"]),
    "pout":       ("angry",   14, -2, "pout",   ["blush", "puff"]),
    "determined": ("angry",   12, -4, "smile_c", ["sparkles"]),
    "cry":        ("closed", -18, 10, "wail",   ["tears"]),
    "mischief":   ("smug",     8,  0, "cat",    ["blush"]),
    "curious":    ("open",    -6, 10, "o_small", ["question"]),
    "calm":       ("half",     -2, 2, "smile",  []),
}


def _eye(svg: SVG, fc: Face, ex: float, ey: float, w: float, h: float, side: int,
         mode: str, look: tuple[float, float] = (0, 0)) -> None:
    """One eye. Local coordinates: outer corner at +x (mirrored for left eye)."""
    lash = fc.lash
    g: list[str] = []
    tr = f'translate({f(ex)},{f(ey)}) scale({side},1)'
    if mode in ("happy", "closed"):
        if mode == "happy":
            d = f"M{f(-0.48*w)},{f(0.18*h)} Q{f(0)},{f(-0.55*h)} {f(0.5*w)},{f(0.18*h)}"
        else:
            d = f"M{f(-0.5*w)},{f(0)} Q{f(0)},{f(0.32*h)} {f(0.5*w)},{f(-0.02*h)}"
        g.append(stroke(d, lash, max(5, w * 0.16)))
        g.append(stroke(f"M{f(0.46*w)},{f(0.05*h if mode=='happy' else -0.02*h)} "
                        f"L{f(0.66*w)},{f(-0.12*h)}", lash, max(3.5, w * 0.1)))
        svg.add(f'<g transform="{tr}">{"".join(g)}</g>')
        return

    if fc.teen:
        white = (f"M{f(-0.5*w)},{f(0.12*h)} C{f(-0.44*w)},{f(-0.42*h)} {f(0.38*w)},{f(-0.6*h)} "
                 f"{f(0.56*w)},{f(-0.14*h)} C{f(0.52*w)},{f(0.32*h)} {f(0.2*w)},{f(0.5*h)} "
                 f"{f(0)},{f(0.5*h)} C{f(-0.3*w)},{f(0.5*h)} {f(-0.48*w)},{f(0.36*h)} "
                 f"{f(-0.5*w)},{f(0.12*h)}Z")
    else:
        white = (f"M{f(-0.5*w)},{f(0.05*h)} C{f(-0.5*w)},{f(-0.46*h)} {f(0.44*w)},{f(-0.6*h)} "
                 f"{f(0.52*w)},{f(-0.1*h)} C{f(0.56*w)},{f(0.36*h)} {f(0.22*w)},{f(0.53*h)} "
                 f"{f(0)},{f(0.53*h)} C{f(-0.3*w)},{f(0.53*h)} {f(-0.5*w)},{f(0.36*h)} "
                 f"{f(-0.5*w)},{f(0.05*h)}Z")
    cid = svg.uid("e")
    gid = svg.uid("g")
    svg.defs.append(f'<clipPath id="{cid}"><path d="{white}"/></clipPath>')
    iris = fc.iris
    svg.defs.append(
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{shade(iris, 0.55)}"/>'
        f'<stop offset="0.55" stop-color="{iris}"/>'
        f'<stop offset="1" stop-color="{light(iris, 0.55)}"/></linearGradient>')

    g.append(f'<path d="{white}" fill="#ffffff"/>')
    inner: list[str] = []
    lx, ly = look[0] * side, look[1]
    if mode == "shock":
        inner.append(f'<circle cx="{f(lx*w)}" cy="{f(0.05*h+ly*h)}" r="{f(0.1*w)}" fill="{INK}"/>')
    else:
        ir_x, ir_y = 0.37 * w, (0.44 if not fc.teen else 0.42) * h
        icx, icy = 0.02 * w + lx * w, 0.07 * h + ly * h
        inner.append(f'<ellipse cx="{f(icx)}" cy="{f(icy)}" rx="{f(ir_x)}" ry="{f(ir_y)}" '
                     f'fill="url(#{gid})" stroke="{shade(iris, 0.6)}" stroke-width="{f(max(2, w*0.05))}"/>')
        if mode == "sparkle":
            inner.append(star4(icx, icy, ir_y * 0.9, "#ffffff"))
            inner.append(star4(icx - side * 0.0, icy, ir_y * 0.35, light(iris, 0.7)))
        else:
            inner.append(f'<ellipse cx="{f(icx)}" cy="{f(icy - 0.02*h)}" rx="{f(0.16*w)}" '
                         f'ry="{f(0.24*h if not fc.teen else 0.22*h)}" fill="{shade(iris, 0.75)}"/>')
            # highlights: same absolute side on both eyes (light from top-left)
            hx = -0.14 * w * side
            inner.append(f'<circle cx="{f(icx + hx)}" cy="{f(icy - 0.2*h)}" r="{f(0.13*w)}" fill="#ffffff"/>')
            inner.append(star4(icx - hx * 0.9, icy + 0.2 * h, 0.1 * w, "#ffffff", 0))
            inner.append(f'<circle cx="{f(icx - hx*0.2)}" cy="{f(icy + 0.28*h)}" r="{f(0.04*w)}" '
                         f'fill="#ffffff" opacity="0.8"/>')
    # upper-lid shadow on the white
    inner.append(f'<path d="M{f(-0.6*w)},{f(-0.7*h)} L{f(0.7*w)},{f(-0.7*h)} L{f(0.7*w)},{f(-0.2*h)} '
                 f'Q{f(0)},{f(-0.18*h)} {f(-0.6*w)},{f(-0.12*h)}Z" fill="{shade(iris,0.7)}" opacity="0.18"/>')
    g.append(f'<g clip-path="url(#{cid})">{"".join(inner)}</g>')

    # lids for angry / half / smug
    sk = fc.skin
    if mode == "angry":
        g.append(f'<path d="M{f(-0.75*w)},{f(-0.9*h)} L{f(0.8*w)},{f(-0.9*h)} L{f(0.8*w)},{f(-0.4*h)} '
                 f'L{f(-0.75*w)},{f(0.06*h)}Z" fill="{sk}"/>')
        g.append(stroke(f"M{f(-0.56*w)},{f(0.02*h)} L{f(0.66*w)},{f(-0.38*h)}", lash, max(5, w * 0.17)))
    elif mode in ("half", "smug"):
        y_in, y_out = (-0.02 * h, -0.08 * h) if mode == "half" else (0.06 * h, -0.14 * h)
        g.append(f'<path d="M{f(-0.75*w)},{f(-0.9*h)} L{f(0.8*w)},{f(-0.9*h)} L{f(0.8*w)},{f(y_out)} '
                 f'L{f(-0.75*w)},{f(y_in)}Z" fill="{sk}"/>')
        g.append(stroke(f"M{f(-0.54*w)},{f(y_in)} Q{f(0)},{f((y_in+y_out)/2 - 0.06*h)} "
                        f"{f(0.62*w)},{f(y_out)}", lash, max(5, w * 0.16)))
        g.append(stroke(f"M{f(0.56*w)},{f(y_out)} L{f(0.72*w)},{f(y_out-0.1*h)}", lash, max(3.5, w * 0.1)))
        if mode == "smug":
            g.append(f'<path d="M{f(-0.7*w)},{f(0.9*h)} L{f(0.7*w)},{f(0.9*h)} L{f(0.7*w)},{f(0.36*h)} '
                     f'Q{f(0)},{f(0.2*h)} {f(-0.7*w)},{f(0.38*h)}Z" fill="{sk}"/>')
            g.append(stroke(f"M{f(-0.42*w)},{f(0.36*h)} Q{f(0)},{f(0.22*h)} {f(0.42*w)},{f(0.34*h)}",
                            shade(sk, 0.5), max(2, w * 0.05)))
    else:
        # upper lash crescent with outer flick
        fl = fc.lash_flick
        if fc.teen:
            lashd = (f"M{f(-0.58*w)},{f(0.14*h)} C{f(-0.5*w)},{f(-0.52*h)} {f(0.36*w)},{f(-0.78*h)} "
                     f"{f(0.62*w)},{f(-0.2*h)} L{f((0.62+0.2*fl)*w)},{f(-0.36*h)} "
                     f"L{f(0.64*w)},{f(0.02*h)} C{f(0.42*w)},{f(-0.56*h)} {f(-0.44*w)},{f(-0.38*h)} "
                     f"{f(-0.5*w)},{f(0.16*h)}Z")
        else:
            lashd = (f"M{f(-0.57*w)},{f(0.06*h)} C{f(-0.52*w)},{f(-0.6*h)} {f(0.42*w)},{f(-0.76*h)} "
                     f"{f(0.58*w)},{f(-0.16*h)} L{f((0.58+0.16*fl)*w)},{f(-0.3*h)} "
                     f"L{f(0.6*w)},{f(0.0)} C{f(0.46*w)},{f(-0.52*h)} {f(-0.42*w)},{f(-0.44*h)} "
                     f"{f(-0.5*w)},{f(0.08*h)}Z")
        if mode == "shock":
            g.append(stroke(f"M{f(-0.5*w)},{f(0.0)} C{f(-0.46*w)},{f(-0.5*h)} {f(0.44*w)},{f(-0.62*h)} "
                            f"{f(0.54*w)},{f(-0.1*h)}", lash, max(3, w * 0.08)))
        else:
            g.append(f'<path d="{lashd}" fill="{lash}"/>')
        if fc.teen and mode != "shock":
            g.append(stroke(f"M{f(-0.3*w)},{f(-0.78*h)} Q{f(0.2*w)},{f(-0.98*h)} {f(0.56*w)},{f(-0.66*h)}",
                            shade(sk, 0.45), max(2, w * 0.045)))
    # lower lash tick
    if mode not in ("smug",):
        g.append(stroke(f"M{f(0.18*w)},{f(0.52*h)} Q{f(0.4*w)},{f(0.46*h)} {f(0.5*w)},{f(0.3*h)}",
                        lash, max(2.2, w * 0.06)))
    svg.add(f'<g transform="{tr}">{"".join(g)}</g>')


def _brow(svg: SVG, fc: Face, bx: float, by: float, bw: float, side: int,
          tilt: float, raise_: float, thick: float) -> None:
    # positive tilt = inner end DOWN (angry). Inner side is local -x.
    d = f"M{f(-0.5*bw)},{f(4)} Q{f(-0.05*bw)},{f(-0.22*bw)} {f(0.5*bw)},{f(2)}"
    svg.add(f'<g transform="translate({f(bx)},{f(by - raise_)}) scale({side},1) rotate({f(-tilt)})">'
            f'{stroke(d, fc.brow, thick)}</g>')


def _mouth(svg: SVG, fc: Face, mx: float, my: float, m: float, kind: str) -> None:
    ol = line(fc.skin)
    inside, tongue = "#8a1f45", "#ff8296"
    w = max(3.5, m * 0.16)
    if kind == "smile":
        svg.add(stroke(f"M{f(mx-0.55*m)},{f(my-0.05*m)} Q{f(mx)},{f(my+0.55*m)} {f(mx+0.55*m)},{f(my-0.05*m)}", ol, w))
    elif kind == "smile_c":
        svg.add(stroke(f"M{f(mx-0.45*m)},{f(my)} Q{f(mx)},{f(my+0.35*m)} {f(mx+0.5*m)},{f(my-0.12*m)}", ol, w))
    elif kind == "cat":
        svg.add(stroke(f"M{f(mx-0.6*m)},{f(my-0.1*m)} Q{f(mx-0.3*m)},{f(my+0.4*m)} {f(mx)},{f(my)} "
                       f"Q{f(mx+0.3*m)},{f(my+0.4*m)} {f(mx+0.6*m)},{f(my-0.1*m)}", ol, w))
    elif kind == "flat":
        svg.add(stroke(f"M{f(mx-0.32*m)},{f(my)} L{f(mx+0.32*m)},{f(my)}", ol, w))
    elif kind == "smirk":
        svg.add(stroke(f"M{f(mx-0.38*m)},{f(my+0.06*m)} Q{f(mx+0.15*m)},{f(my+0.16*m)} {f(mx+0.55*m)},{f(my-0.22*m)}", ol, w))
    elif kind == "pout":
        svg.add(stroke(f"M{f(mx-0.25*m)},{f(my+0.1*m)} Q{f(mx)},{f(my-0.15*m)} {f(mx+0.25*m)},{f(my+0.1*m)}", ol, w))
    elif kind == "wavy":
        svg.add(stroke(f"M{f(mx-0.6*m)},{f(my)} q{f(0.15*m)},{f(-0.18*m)} {f(0.3*m)},0 t{f(0.3*m)},0 "
                       f"t{f(0.3*m)},0 t{f(0.3*m)},0", ol, w))
    elif kind == "o_small":
        svg.add(f'<ellipse cx="{f(mx)}" cy="{f(my+0.08*m)}" rx="{f(0.16*m)}" ry="{f(0.2*m)}" '
                f'fill="{inside}" stroke="{ol}" stroke-width="{f(w*0.8)}"/>')
    else:
        if kind == "grin":
            d = (f"M{f(mx-0.62*m)},{f(my-0.12*m)} Q{f(mx)},{f(my+0.04*m)} {f(mx+0.62*m)},{f(my-0.12*m)} "
                 f"Q{f(mx+0.5*m)},{f(my+0.95*m)} {f(mx)},{f(my+0.95*m)} Q{f(mx-0.5*m)},{f(my+0.95*m)} "
                 f"{f(mx-0.62*m)},{f(my-0.12*m)}Z")
        elif kind == "scream":
            d = (f"M{f(mx-0.38*m)},{f(my+0.05*m)} Q{f(mx)},{f(my-0.32*m)} {f(mx+0.38*m)},{f(my+0.05*m)} "
                 f"Q{f(mx+0.46*m)},{f(my+1.15*m)} {f(mx)},{f(my+1.15*m)} Q{f(mx-0.46*m)},{f(my+1.15*m)} "
                 f"{f(mx-0.38*m)},{f(my+0.05*m)}Z")
        elif kind == "wail":
            d = (f"M{f(mx-0.7*m)},{f(my+0.3*m)} Q{f(mx)},{f(my-0.3*m)} {f(mx+0.7*m)},{f(my+0.3*m)} "
                 f"Q{f(mx+0.4*m)},{f(my+0.95*m)} {f(mx)},{f(my+0.95*m)} Q{f(mx-0.4*m)},{f(my+0.95*m)} "
                 f"{f(mx-0.7*m)},{f(my+0.3*m)}Z")
        else:  # shout: flat-top angry open mouth with teeth
            d = (f"M{f(mx-0.6*m)},{f(my)} L{f(mx+0.6*m)},{f(my)} Q{f(mx+0.5*m)},{f(my+0.85*m)} "
                 f"{f(mx)},{f(my+0.85*m)} Q{f(mx-0.5*m)},{f(my+0.85*m)} {f(mx-0.6*m)},{f(my)}Z")
        cid = svg.uid("m")
        svg.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        svg.add(f'<path d="{d}" fill="{inside}"/>')
        teeth = ""
        if kind in ("grin", "shout"):
            teeth = f'<rect x="{f(mx-m)}" y="{f(my-0.5*m)}" width="{f(2*m)}" height="{f(0.62*m)}" fill="#ffffff"/>'
        svg.add(f'<g clip-path="url(#{cid})">{teeth}'
                f'<ellipse cx="{f(mx+0.05*m)}" cy="{f(my+1.0*m)}" rx="{f(0.42*m)}" ry="{f(0.36*m)}" fill="{tongue}"/></g>')
        svg.add(f'<path d="{d}" fill="none" stroke="{ol}" stroke-width="{f(w)}" stroke-linejoin="round"/>')


def draw_face(svg: SVG, fc: Face, cx: float, cy: float, r: float, expr: str = "happy",
              look: tuple[float, float] = (0, 0), nose: bool = True) -> None:
    eyes, tilt, raise_, mouth, extras = EXPRESSIONS[expr]
    s = fc.eye_scale
    if fc.teen:
        ew, eh, ex, ey = 0.4 * r * s, 0.41 * r * s, 0.4 * r, cy + 0.24 * r
        my, m = cy + 0.74 * r, 0.2 * r
        by, bw, bt = ey - 0.42 * r, 0.34 * r, max(4, 0.06 * r)
    else:
        ew, eh, ex, ey = 0.37 * r * s, 0.5 * r * s, 0.42 * r, cy + 0.2 * r
        my, m = cy + 0.62 * r, 0.17 * r
        by, bw, bt = ey - 0.44 * r * s, 0.26 * r, max(4, 0.05 * r)
    if eyes == "shock":
        ew, eh = ew * 1.08, eh * 1.08

    # blush first (under eyes)
    if "blush" in extras or "puff" in extras:
        for sd in (-1, 1):
            bx = cx + sd * (0.6 if not fc.teen else 0.56) * r
            byy = ey + (0.36 if not fc.teen else 0.3) * r
            svg.add(f'<ellipse cx="{f(bx)}" cy="{f(byy)}" rx="{f(0.17*r)}" ry="{f(0.075*r)}" '
                    f'fill="{fc.blush}" opacity="0.55"/>')
            for k in (-1, 0, 1):
                x0 = bx + k * 0.06 * r
                svg.add(stroke(f"M{f(x0+0.02*r)},{f(byy-0.04*r)} L{f(x0-0.02*r)},{f(byy+0.04*r)}",
                               mix(fc.blush, INK, 0.25), max(1.6, 0.012 * r)))
    for sd in (-1, 1):
        _eye(svg, fc, cx + sd * ex, ey, ew, eh, sd, eyes, look)
        _brow(svg, fc, cx + sd * ex * 0.98, by, bw, sd, tilt, raise_ * r / 100, bt)
    if nose:
        if fc.teen:
            svg.add(stroke(f"M{f(cx+0.02*r)},{f(cy+0.44*r)} L{f(cx-0.03*r)},{f(cy+0.52*r)} L{f(cx+0.03*r)},{f(cy+0.53*r)}",
                           shade(fc.skin, 0.55), max(2, 0.025 * r)))
        else:
            svg.add(f'<ellipse cx="{f(cx)}" cy="{f(cy+0.46*r)}" rx="{f(0.025*r)}" ry="{f(0.018*r)}" '
                    f'fill="{shade(fc.skin, 0.5)}"/>')
    _mouth(svg, fc, cx, my, m, mouth)
    if "puff" in extras:
        svg.add(f'<ellipse cx="{f(cx+0.45*r)}" cy="{f(my-0.02*r)}" rx="{f(0.12*r)}" ry="{f(0.1*r)}" '
                f'fill="{light(fc.skin,0.4)}" opacity="0.7"/>')
    if "tears" in extras:
        for sd in (-1, 1):
            x0 = cx + sd * ex
            d = (f"M{f(x0-0.1*r)},{f(ey+0.1*r)} Q{f(x0+sd*0.0)},{f(ey+0.55*r)} {f(x0+sd*0.05*r)},{f(ey+0.9*r)} "
                 f"L{f(x0+sd*0.2*r)},{f(ey+0.9*r)} Q{f(x0+sd*0.15*r)},{f(ey+0.5*r)} {f(x0+0.1*r)},{f(ey+0.1*r)}Z")
            svg.add(f'<path d="{d}" fill="#8fd8ff" opacity="0.9" stroke="#3a8ccf" stroke-width="2.5"/>')


def comedy_marks(svg: SVG, expr: str, cx: float, cy: float, r: float) -> None:
    """Anime comedy symbols drawn AROUND the head (after hair)."""
    extras = EXPRESSIONS[expr][4]
    if "sweat" in extras:
        x, y = cx + 0.92 * r, cy - 0.35 * r
        d = (f"M{f(x)},{f(y-0.22*r)} Q{f(x+0.14*r)},{f(y+0.02*r)} {f(x+0.1*r)},{f(y+0.1*r)} "
             f"A{f(0.1*r)},{f(0.1*r)} 0 1 1 {f(x-0.1*r)},{f(y+0.1*r)} Q{f(x-0.14*r)},{f(y+0.02*r)} {f(x)},{f(y-0.22*r)}Z")
        svg.add(f'<path d="{d}" fill="#bfeaff" stroke="#3b8fd6" stroke-width="3.5" stroke-linejoin="round"/>')
        svg.add(f'<ellipse cx="{f(x-0.03*r)}" cy="{f(y+0.06*r)}" rx="{f(0.025*r)}" ry="{f(0.045*r)}" fill="#ffffff"/>')
    if "vein" in extras:
        x, y, k = cx + 0.62 * r, cy - 0.78 * r, 0.13 * r
        for ang in (0, 90, 180, 270):
            svg.add(f'<g transform="translate({f(x)},{f(y)}) rotate({ang})">'
                    f'{stroke(f"M{f(0.25*k)},{f(-1.0*k)} Q{f(0.3*k)},{f(-0.3*k)} {f(1.0*k)},{f(-0.25*k)}", "#ff2f55", max(4, 0.035*r))}</g>')
    if "sparkles" in extras:
        for (dx, dy, rr, col) in ((-1.15, -0.55, 0.16, "#ffe45c"), (1.12, -0.75, 0.12, "#ffffff"),
                                  (1.25, -0.2, 0.08, "#ffe45c"), (-1.25, -0.05, 0.07, "#ffffff")):
            x, y = cx + dx * r, cy + dy * r
            svg.add(star4(x, y, rr * r * 1.12, "#ffffff"))
            svg.add(star4(x, y, rr * r, col))
    if "shocklines" in extras:
        for i, a in enumerate((-60, -30, 0, 30, 60)):
            rad = math.radians(a - 90)
            x1, y1 = cx + math.cos(rad) * 1.25 * r, cy - 0.2 * r + math.sin(rad) * 1.25 * r
            x2, y2 = cx + math.cos(rad) * 1.55 * r, cy - 0.2 * r + math.sin(rad) * 1.55 * r
            svg.add(stroke(f"M{f(x1)},{f(y1)} L{f(x2)},{f(y2)}", INK, max(4, 0.035 * r)))
    if "zzz" in extras:
        for i, (dx, dy, s) in enumerate(((0.95, -0.6, 0.22), (1.22, -0.92, 0.17), (1.42, -1.18, 0.13))):
            x, y, k = cx + dx * r, cy + dy * r, s * r
            svg.add(stroke(f"M{f(x)},{f(y)} L{f(x+k)},{f(y)} L{f(x)},{f(y+k)} L{f(x+k)},{f(y+k)}",
                           "#7f6bd6", max(3.5, 0.03 * r)))
    if "question" in extras:
        x, y = cx + 1.05 * r, cy - 0.75 * r
        svg.add(f'<text x="{f(x)}" y="{f(y)}" font-family="Arial Black, Arial, sans-serif" '
                f'font-weight="900" font-size="{f(0.55*r)}" fill="#ffd23f" stroke="{INK}" '
                f'stroke-width="5" paint-order="stroke">?</text>')
