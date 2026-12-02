"""Illustration helpers for hand-authored layered SVG.

The artwork itself is authored as bezier paths (the same thing an illustrator produces in Inkscape); these helpers
only add what a vector brush does: tapered ink strokes (variable width along a path), clipped shading layers and
named Inkscape layers so every part can be edited by hand and animated separately.
"""
import math
K = [1.0]   # global pen-weight multiplier (raise it when artwork is shown reduced)
from svgpathtools import parse_path

def taper(d, w0=1.0, wmax=4.0, w1=1.0, n=48, peak=0.5, fill="#2C1E19", opacity=1.0, extra=""):
    """A brush stroke along path d whose width rises from w0 to wmax (at `peak`) and falls to w1."""
    w0, wmax, w1 = w0 * K[0], wmax * K[0], w1 * K[0]
    p = parse_path(d)
    L = p.length()
    if L < 1e-6:
        return ""
    left, right = [], []
    for i in range(n + 1):
        s = i / n
        t = p.ilength(s * L, s_tol=1e-3) if 0 < s < 1 else s
        pt = p.point(t)
        try:
            nv = p.normal(t)
        except Exception:
            nv = complex(0, 1)
        if s <= peak:
            k = s / peak if peak else 1
            w = w0 + (wmax - w0) * math.sin(k * math.pi / 2)
        else:
            k = (s - peak) / (1 - peak)
            w = w1 + (wmax - w1) * math.cos(k * math.pi / 2)
        left.append(pt + nv * w / 2)
        right.append(pt - nv * w / 2)
    pts = left + right[::-1]
    dd = "M " + " L ".join(f"{z.real:.1f},{z.imag:.1f}" for z in pts) + " Z"
    op = f' opacity="{opacity}"' if opacity != 1 else ""
    return f'<path d="{dd}" fill="{fill}"{op} {extra}/>'

class Doc:
    def __init__(self, w, h, bg=None):
        self.w, self.h, self.parts, self.defs, self.n = w, h, [], [], 0
        self.bg = bg
    def uid(self, s="id"):
        self.n += 1
        return f"{s}{self.n}"
    def layer(self, name, body, transform=""):
        tr = f' transform="{transform}"' if transform else ""
        return f'<g inkscape:groupmode="layer" inkscape:label="{name}" id="{name}"{tr}>{body}</g>'
    def clip(self, d):
        i = self.uid("c")
        self.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
        return i
    def shaded(self, d, fill, shadows=(), lights=(), line=None, lw=2.5, name=None):
        """A filled shape with shadow/highlight shapes clipped inside it and an optional thin contour."""
        c = self.clip(d)
        inner = "".join(f'<path d="{s}" fill="{col}" opacity="{op}"/>' for s, col, op in shadows)
        inner += "".join(f'<path d="{s}" fill="{col}" opacity="{op}"/>' for s, col, op in lights)
        out = f'<path d="{d}" fill="{fill}"/>'
        if inner:
            out += f'<g clip-path="url(#{c})">{inner}</g>'
        if line:
            out += f'<path d="{d}" fill="none" stroke="{line}" stroke-width="{lw * K[0]}" stroke-linejoin="round"/>'
        return out
    def svg(self, body):
        bg = f'<rect width="{self.w}" height="{self.h}" fill="{self.bg}"/>' if self.bg else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" '
                f'width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}"><defs>{"".join(self.defs)}</defs>{bg}{body}</svg>')
