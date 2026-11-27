"""
Hero rig — the channel's main character (anime version of the CS Knowledge
Vault host), drawn from the reference illustration.

Front-view cutout rig, fully parametric so it can be animated frame by frame:
  * face: blink, look direction, head turn, brows, eye openness, mouth
    (smile + lip-sync openness), expression presets;
  * body: arm forward-kinematics with hand gestures, lean, wind on hair/shirt;
  * headphones: interpolates between 'neck', 'hand' and 'head';
  * lighting: coloured rim lights + face glow for cinematic scenes.

Units: pixels with the head radius R = 100 and the head centre at (0, 0).
Place the rig in a scene with an SVG transform.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, replace

from design.characters.kit import SVG, f, light, mix, shade, star4, stroke
from design.characters.cast import rp, zig

R = 100.0


def H(spec: str, dx: float = 0, dy: float = 0) -> str:
    return rp(spec, dx, dy, R)


# ── palette (sampled from the reference) ─────────────────────────────────────
SKIN = "#d99a68"
SKIN_SH = "#b8744a"
HAIR = "#2b1a14"
HAIR_HI = "#6b4632"
BEARD = "#2a1912"
IRIS = "#7a4422"
SHIRT = "#b5141f"
SHIRT_SH = "#86101a"
PHONES = "#1d1b22"
PHONES_RED = "#e0202c"
WATCH = "#18181c"
JEANS = "#2c3550"
LINE = "#3a1d14"          # warm dark outline for skin/shirt


def lerp(a, b, t):
    return a + (b - a) * t


@dataclass
class Pose:
    # face
    blink: float = 0.0            # 0 open … 1 closed
    eye_open: float = 1.0         # 1 normal, 1.25 wide, 0.8 narrowed
    look: tuple = (0.0, 0.0)      # iris offset (-1..1, -1..1)
    turn: float = 0.0             # head turn -1..1 (fake 3/4)
    tilt: float = 0.0             # head roll in degrees
    brow_l: float = 0.0           # raise (+) in R-units*100 (left = viewer's left)
    brow_r: float = 0.0
    brow_tilt: float = 0.0        # + = inner ends down (determined/angry)
    smile: float = 0.4            # -1 frown … 1 big smile
    mouth_open: float = 0.0       # 0..1 (lip sync)
    mouth_round: float = 0.0      # 0..1 ("o" shapes)
    smirk: float = 0.0            # asymmetric smile (+ = right corner up)
    squint: float = 0.0           # lower lids up (happy / determined)
    # body
    lean: float = 0.0             # forward lean (scales head/torso slightly)
    arm_l: tuple = (12.0, 10.0)   # (shoulder angle, elbow bend) degrees, viewer-left arm
    arm_r: tuple = (12.0, 10.0)
    hand_l: str = "relaxed"
    hand_r: str = "relaxed"
    phones: str = "neck"          # neck | hand | head
    phones_t: float = 0.0         # transition progress toward next state
    phones_to: str = "neck"
    wind: float = 0.0             # 0..1 wind strength
    t: float = 0.0                # time, for wind flutter
    full_body: bool = False
    # light
    rim_l: str = "#5b7cff"        # rim light colour from the left
    rim_r: str = "#ff9a4a"        # rim light colour from the right
    rim_k: float = 0.8
    glow: float = 0.0             # screen glow on the face/chest (0..1)
    glow_c: str = "#9fe8ff"


EXPR = {
    "relaxed":    dict(smile=0.35, brow_l=0, brow_r=0, brow_tilt=0, eye_open=1.0, squint=0.05, mouth_round=0, smirk=0.15),
    "confused":   dict(smile=-0.1, brow_l=9, brow_r=-3, brow_tilt=-4, eye_open=1.02, squint=0.0, mouth_round=0.0, smirk=-0.35),
    "surprised":  dict(smile=0.0, brow_l=14, brow_r=14, brow_tilt=-6, eye_open=1.28, squint=0.0, mouth_round=0.8, smirk=0),
    "determined": dict(smile=0.1, brow_l=-3, brow_r=-3, brow_tilt=9, eye_open=0.9, squint=0.25, mouth_round=0, smirk=0.2),
    "confident":  dict(smile=0.85, brow_l=4, brow_r=2, brow_tilt=0, eye_open=0.95, squint=0.35, mouth_round=0, smirk=0.25),
    "wonder":     dict(smile=0.5, brow_l=8, brow_r=8, brow_tilt=-3, eye_open=1.15, squint=0.0, mouth_round=0.2, smirk=0),
}


def with_expr(p: Pose, name: str, k: float = 1.0) -> Pose:
    """Blend pose p toward an expression preset by k (0..1)."""
    e = EXPR[name]
    return replace(p, **{key: lerp(getattr(p, key), val, k) for key, val in e.items()})


def blend_expr(p: Pose, a: str, b: str, k: float) -> Pose:
    p = with_expr(p, a, 1.0)
    return with_expr(p, b, k)


# ── helpers ──────────────────────────────────────────────────────────────────
def _clip(svg: SVG, d: str) -> str:
    cid = svg.uid("k")
    svg.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
    return cid


def rim(svg: SVG, d: str, color: str, dx: float, dy: float, w: float = 10, op: float = 0.9) -> None:
    """Inner rim light: the shape's edge offset away from the light, clipped."""
    cid = _clip(svg, d)
    svg.add(f'<g clip-path="url(#{cid})" style="mix-blend-mode:screen"><path d="{d}" fill="none" stroke="{color}" '
            f'stroke-width="{f(w)}" opacity="{f(op)}" transform="translate({f(dx)},{f(dy)})"/></g>')


def shaded(svg: SVG, d: str, fill: str, sh: str, sx: float, sy: float, line: str = LINE, sw: float = 3.2) -> str:
    cid = _clip(svg, d)
    svg.add(f'<path d="{d}" fill="{sh}"/>')
    svg.add(f'<path d="{d}" fill="{fill}" transform="translate({f(sx)},{f(sy)})" clip-path="url(#{cid})"/>')
    svg.add(f'<path d="{d}" fill="none" stroke="{line}" stroke-width="{f(sw)}" stroke-linejoin="round"/>')
    return cid


# ── face ─────────────────────────────────────────────────────────────────────
HEAD = ("M-0.92,-0.15 C-0.95,-0.8 -0.5,-1.08 0.02,-1.08 C0.55,-1.08 0.97,-0.78 0.93,-0.15 "
        "C0.92,0.26 0.88,0.5 0.77,0.72 C0.6,0.98 0.3,1.12 0.02,1.14 C-0.26,1.12 -0.56,0.98 -0.74,0.72 "
        "C-0.87,0.5 -0.91,0.26 -0.92,-0.15 Z")


def _eye(svg: SVG, p: Pose, ex: float, ey: float, side: int, persp: float) -> None:
    w, h = 0.44 * R * persp, 0.27 * R * p.eye_open
    tr = f"translate({f(ex)},{f(ey)}) scale({side},1)"
    white = (f"M{f(-0.5*w)},{f(0.18*h)} C{f(-0.36*w)},{f(-0.48*h)} {f(0.34*w)},{f(-0.6*h)} {f(0.56*w)},{f(-0.06*h)} "
             f"C{f(0.42*w)},{f(0.42*h)} {f(-0.24*w)},{f(0.56*h)} {f(-0.5*w)},{f(0.18*h)}Z")
    cid = svg.uid("ew")
    gid = svg.uid("eg")
    svg.defs.append(f'<clipPath id="{cid}"><path d="{white}"/></clipPath>')
    svg.defs.append(f'<radialGradient id="{gid}" cx="0.5" cy="0.75" r="0.7">'
                    f'<stop offset="0" stop-color="#d98a3e"/><stop offset="0.55" stop-color="{IRIS}"/>'
                    f'<stop offset="1" stop-color="#2a140a"/></radialGradient>')
    g = [f'<path d="{white}" fill="#fbf4ee"/>']
    lx, ly = p.look[0] * 0.22 * w * side, p.look[1] * 0.25 * h
    ir = 0.34 * w if p.eye_open < 1.2 else 0.28 * w
    icx, icy = 0.03 * w + lx, 0.06 * h + ly
    inner = [f'<circle cx="{f(icx)}" cy="{f(icy)}" r="{f(ir)}" fill="url(#{gid})" stroke="#2a140a" stroke-width="2"/>',
             f'<circle cx="{f(icx)}" cy="{f(icy)}" r="{f(ir*0.45)}" fill="#160a06"/>',
             f'<circle cx="{f(icx - 0.32*ir*side)}" cy="{f(icy - 0.38*ir)}" r="{f(ir*0.3)}" fill="#ffffff"/>',
             star4(icx + 0.3 * ir * side, icy + 0.35 * ir, ir * 0.22, "#ffffff"),
             # upper-lid shadow
             f'<path d="M{f(-0.7*w)},{f(-0.9*h)} L{f(0.7*w)},{f(-0.9*h)} L{f(0.7*w)},{f(-0.25*h)} Q0,{f(-0.15*h)} {f(-0.7*w)},{f(-0.1*h)}Z" fill="#5a2a14" opacity="0.28"/>']
    g.append(f'<g clip-path="url(#{cid})">{"".join(inner)}</g>')
    # lids: blink + squint, drawn in skin over the eye
    top_y = lerp(-0.58 * h, 0.32 * h, max(0.0, min(1.0, p.blink)))
    bot_y = lerp(0.52 * h, 0.12 * h, max(0.0, min(1.0, p.squint * 0.9 + p.blink * 0.2)))
    if p.blink > 0.02:
        g.append(f'<path d="M{f(-0.75*w)},{f(-1.2*h)} L{f(0.8*w)},{f(-1.2*h)} L{f(0.8*w)},{f(top_y-0.05*h)} '
                 f'Q0,{f(top_y + 0.1*h)} {f(-0.75*w)},{f(top_y + 0.2*h)}Z" fill="{SKIN}"/>')
    if p.squint > 0.02:
        g.append(f'<path d="M{f(-0.7*w)},{f(1.2*h)} L{f(0.75*w)},{f(1.2*h)} L{f(0.75*w)},{f(bot_y-0.2*h)} '
                 f'Q0,{f(bot_y)} {f(-0.7*w)},{f(bot_y)}Z" fill="{SKIN}"/>')
    # upper lash line (follows the lid)
    if p.blink > 0.02:
        lash = f"M{f(-0.55*w)},{f(top_y + 0.22*h)} Q0,{f(top_y + 0.06*h)} {f(0.62*w)},{f(top_y - 0.04*h)}"
    else:
        lash = f"M{f(-0.55*w)},{f(0.2*h)} C{f(-0.36*w)},{f(-0.52*h)} {f(0.36*w)},{f(-0.66*h)} {f(0.62*w)},{f(-0.1*h)}"
    g.append(stroke(lash, "#1a0d08", max(4, 0.12 * w)))
    g.append(stroke(f"M{f(0.56*w)},{f(-0.12*h if p.blink < 0.5 else top_y)} L{f(0.74*w)},{f(-0.3*h if p.blink < 0.5 else top_y-0.08*h)}", "#1a0d08", max(3, 0.07 * w)))
    if p.blink < 0.6:
        g.append(stroke(f"M{f(-0.32*w)},{f(-0.86*h)} Q{f(0.16*w)},{f(-1.12*h)} {f(0.56*w)},{f(-0.66*h)}", SKIN_SH, 2.6))
        g.append(stroke(f"M{f(-0.28*w)},{f(bot_y-0.02*h)} Q{f(0.18*w)},{f(bot_y + 0.06*h)} {f(0.48*w)},{f(bot_y - 0.24*h)}", "#5a2a14", 2.2, 'opacity="0.8"'))
    svg.add(f'<g transform="{tr}">{"".join(g)}</g>')


def _brow(svg: SVG, bx: float, by: float, side: int, raise_: float, tilt: float, persp: float) -> None:
    bw = 0.42 * R * persp
    d = (f"M{f(-0.5*bw)},{f(0.12*R)} C{f(-0.3*bw)},{f(-0.06*R)} {f(0.2*bw)},{f(-0.1*R)} {f(0.56*bw)},{f(-0.02*R)} "
         f"L{f(0.6*bw)},{f(0.03*R)} C{f(0.2*bw)},{f(-0.02*R)} {f(-0.26*bw)},{f(0.04*R)} {f(-0.48*bw)},{f(0.21*R)} Z")
    svg.add(f'<g transform="translate({f(bx)},{f(by - raise_)}) scale({side},1) rotate({f(-tilt)})">'
            f'<path d="{d}" fill="{HAIR}" stroke="{HAIR}" stroke-width="2" stroke-linejoin="round"/></g>')


def _mouth(svg: SVG, p: Pose, mx: float, my: float) -> None:
    s, o, rd = p.smile, max(0.0, min(1.0, p.mouth_open)), p.mouth_round
    hw = 0.2 * R * (1 + 0.25 * s) * (1 - 0.35 * rd)
    lift_l = 0.06 * R * s - 0.05 * R * p.smirk
    lift_r = 0.06 * R * s + 0.05 * R * p.smirk
    xl, yl = mx - hw, my - lift_l
    xr, yr = mx + hw, my - lift_r
    open_h = (0.05 + 0.2 * o + 0.12 * rd) * R if (o > 0.04 or rd > 0.3) else 0
    if open_h <= 0:
        d = f"M{f(xl)},{f(yl)} Q{f(mx)},{f(my + 0.06*R*s + 0.02*R)} {f(xr)},{f(yr)}"
        svg.add(stroke(d, "#5a2014", 4.2))
        svg.add(stroke(f"M{f(mx-0.06*R)},{f(my+0.1*R)} Q{f(mx)},{f(my+0.12*R)} {f(mx+0.06*R)},{f(my+0.1*R)}", SKIN_SH, 3, 'opacity="0.7"'))
        return
    up_c = my + 0.04 * R * s - 0.02 * R
    lo_c = my + open_h + 0.05 * R * max(s, 0)
    d = (f"M{f(xl)},{f(yl)} Q{f(mx)},{f(up_c)} {f(xr)},{f(yr)} "
         f"Q{f(mx + hw*0.6)},{f(lo_c)} {f(mx)},{f(lo_c)} Q{f(mx - hw*0.6)},{f(lo_c)} {f(xl)},{f(yl)}Z")
    cid = _clip(svg, d)
    svg.add(f'<path d="{d}" fill="#5c1420"/>')
    svg.add(f'<g clip-path="url(#{cid})">'
            f'<rect x="{f(mx-hw)}" y="{f(min(yl,yr)-0.1*R)}" width="{f(2*hw)}" height="{f(0.1*R + 0.05*R*(1-rd))}" fill="#fff8f2"/>'
            f'<ellipse cx="{f(mx)}" cy="{f(lo_c)}" rx="{f(hw*0.55)}" ry="{f(0.07*R + 0.05*R*o)}" fill="#e2606e"/></g>')
    svg.add(f'<path d="{d}" fill="none" stroke="#4a1810" stroke-width="3.6" stroke-linejoin="round"/>')


def draw_head(svg: SVG, p: Pose) -> None:
    turn = max(-1.0, min(1.0, p.turn))
    fx = turn * 0.12 * R                      # features shift toward the turn
    persp_l = 1 - max(0, turn) * 0.18         # far eye narrows
    persp_r = 1 + min(0, turn) * 0.18
    # ears
    for sd in (-1, 1):
        k = 1 - max(0, sd * turn) * 0.5
        d = H(f"M{sd*0.86},-0.02 C{sd*(0.86+0.2*k)},-0.16 {sd*(0.86+0.24*k)},0.32 {sd*0.84},0.42 Z")
        shaded(svg, d, SKIN, SKIN_SH, -3, -3)
        svg.add(stroke(H(f"M{sd*(0.9+0.06*k)},0.06 Q{sd*(0.9+0.12*k)},0.18 {sd*0.88},0.3"), SKIN_SH, 3))
    hd = H(HEAD)
    hcid = shaded(svg, hd, SKIN, SKIN_SH, -7 + turn * 4, -6, sw=3.4)
    # soft cheek/jaw shading + stubble shadow (beard area)
    svg.add(f'<g clip-path="url(#{hcid})">'
            f'<path d="{H("M-0.9,0.35 C-0.7,0.6 -0.35,0.62 -0.2,0.98 L-0.6,1.2 Z")}" fill="{SKIN_SH}" opacity="0.35"/>'
            f'<path d="{H("M-0.86,0.3 C-0.8,0.7 -0.4,1.0 0.02,1.04 C0.44,1.0 0.82,0.7 0.86,0.3 C0.8,0.62 0.5,0.9 0.02,0.95 C-0.48,0.9 -0.8,0.62 -0.86,0.3 Z")}" fill="{BEARD}" opacity="0.22"/>'
            f'<path d="{H("M-0.5,0.62 C-0.3,0.66 -0.2,0.6 0.02,0.6 C0.22,0.6 0.32,0.66 0.52,0.62 C0.5,0.9 0.3,1.08 0.02,1.1 C-0.26,1.08 -0.48,0.9 -0.5,0.62 Z")}" fill="{BEARD}" opacity="0.16"/>'
            f'</g>')
    # neck shadow under the jaw is drawn by the body; here: nose
    nx = fx * 1.2
    svg.add(stroke(H(f"M{0.05 + nx/R},0.3 L{0.08 + nx/R},0.48"), SKIN_SH, 3.4))
    svg.add(f'<path d="{H(f"M{-0.07 + nx/R},0.52 Q{0.0 + nx/R},0.58 {0.09 + nx/R},0.5")}" fill="none" stroke="#7a3f22" stroke-width="3.4" stroke-linecap="round"/>')
    svg.add(f'<ellipse cx="{f(nx + 0.03*R)}" cy="{f(0.44*R)}" rx="5" ry="7" fill="#f2c39a" opacity="0.7"/>')
    # eyes + brows
    ey = 0.2 * R
    _eye(svg, p, -0.4 * R + fx, ey, -1, persp_l)
    _eye(svg, p, 0.4 * R + fx, ey, 1, persp_r)
    _brow(svg, -0.4 * R + fx, -0.1 * R, -1, p.brow_l, p.brow_tilt, persp_l)
    _brow(svg, 0.4 * R + fx, -0.1 * R, 1, p.brow_r, p.brow_tilt, persp_r)
    # tilak
    svg.add(f'<ellipse cx="{f(-0.05*R + fx)}" cy="{f(-0.3*R)}" rx="5.5" ry="6.5" fill="#e8552a" stroke="#a8351a" stroke-width="1.5"/>')
    # mouth, then moustache + goatee on top
    mx, my = fx * 0.9, 0.74 * R
    _mouth(svg, p, mx, my)
    s = p.smile
    for sd in (-1, 1):
        lift = 0.05 * R * s + sd * 0.04 * R * p.smirk
        d = (f"M{f(mx + sd*0.02*R)},{f(0.61*R)} C{f(mx + sd*0.14*R)},{f(0.59*R)} {f(mx + sd*0.26*R)},{f(0.64*R - lift)} "
             f"{f(mx + sd*0.31*R)},{f(0.72*R - lift)} C{f(mx + sd*0.25*R)},{f(0.68*R - lift)} {f(mx + sd*0.14*R)},{f(0.67*R)} "
             f"{f(mx + sd*0.02*R)},{f(0.68*R)} Z")
        svg.add(f'<path d="{d}" fill="{BEARD}" stroke="{BEARD}" stroke-width="1.5" stroke-linejoin="round"/>')
    drop = 0.2 * R * max(0, p.mouth_open) + 0.1 * R * p.mouth_round
    goat = (f"M{f(mx-0.17*R)},{f(0.92*R + drop*0.6)} C{f(mx-0.14*R)},{f(1.06*R + drop)} {f(mx-0.06*R)},{f(1.17*R + drop)} {f(mx+0.0)},{f(1.19*R + drop)} "
            f"C{f(mx+0.07*R)},{f(1.17*R + drop)} {f(mx+0.15*R)},{f(1.06*R + drop)} {f(mx+0.18*R)},{f(0.92*R + drop*0.6)} "
            f"C{f(mx+0.08*R)},{f(0.98*R + drop*0.6)} {f(mx-0.08*R)},{f(0.98*R + drop*0.6)} {f(mx-0.17*R)},{f(0.92*R + drop*0.6)}Z")
    svg.add(f'<path d="{goat}" fill="{BEARD}" opacity="0.92"/>')
    svg.add(f'<path d="M{f(mx-0.04*R)},{f(0.86*R + drop*0.8)} L{f(mx+0.04*R)},{f(0.86*R + drop*0.8)} L{f(mx)},{f(0.95*R + drop*0.8)}Z" fill="{BEARD}"/>')
    # rim light on the face
    rim(svg, hd, p.rim_l, 5, 0, 5, 0.45 * p.rim_k)
    rim(svg, hd, p.rim_r, -5, 0, 5, 0.45 * p.rim_k)


def draw_hair(svg: SVG, p: Pose, back: bool) -> None:
    w = p.wind * (0.7 + 0.3 * math.sin(p.t * 9.0))
    if back:
        # undercut: short faded sides (behind ears line, over the skull)
        for sd in (-1, 1):
            d = H(f"M{sd*0.94},-0.05 C{sd*0.96},-0.4 {sd*0.86},-0.66 {sd*0.7},-0.8 L{sd*0.6},-0.5 C{sd*0.78},-0.4 {sd*0.86},-0.2 {sd*0.88},0.06 Z")
            svg.add(f'<path d="{d}" fill="{HAIR}" opacity="0.55"/>')
        return
    sk = 6 * w
    crown = [(-0.9, -0.42), (-1.02, -0.84), (-0.94, -1.16), (-0.72, -1.34), (-0.52, -1.56), (-0.3, -1.5),
             (-0.08, -1.68), (0.16, -1.58), (0.4, -1.7), (0.62, -1.54), (0.9, -1.5), (0.98, -1.24),
             (1.06, -0.98), (0.98, -0.72), (0.86, -0.5)]
    top = ("M-0.9,-0.42 " + zig(crown[1:], -0.045) + " "
           "Q0.78,-0.62 0.66,-0.62 Q0.56,-0.74 0.4,-0.7 Q0.28,-0.8 0.12,-0.74 Q-0.02,-0.82 -0.14,-0.72 "
           "Q-0.18,-0.5 -0.3,-0.36 Q-0.32,-0.56 -0.42,-0.62 Q-0.52,-0.42 -0.66,-0.34 Q-0.66,-0.52 -0.76,-0.6 Q-0.84,-0.5 -0.9,-0.42 Z")
    d = H(top)
    svg.add(f'<g transform="skewX({f(-sk)}) translate({f(sk*1.2)},0)">')
    cid = shaded(svg, d, HAIR, "#170d0a", -6, -6, line="#120806", sw=3)
    # strand clumps + highlights
    strands = ["M-0.56,-1.5 Q-0.4,-1.1 -0.24,-0.72", "M-0.12,-1.7 Q-0.04,-1.2 0.1,-0.78", "M0.36,-1.68 Q0.4,-1.2 0.42,-0.74",
               "M0.8,-1.5 Q0.78,-1.1 0.68,-0.66", "M-0.86,-1.0 Q-0.66,-0.76 -0.52,-0.46", "M0.1,-1.5 Q0.26,-1.3 0.24,-1.0"]
    svg.add(f'<g clip-path="url(#{cid})">' + "".join(stroke(H(s), "#120806", 3.2) for s in strands) +
            f'<path d="{H("M-0.58,-1.3 Q-0.42,-1.42 -0.22,-1.4 L-0.24,-1.32 Q-0.42,-1.32 -0.52,-1.22 Z")}" fill="{HAIR_HI}" opacity="0.85"/>'
            f'<path d="{H("M-0.04,-1.46 Q0.14,-1.52 0.32,-1.46 L0.3,-1.38 Q0.14,-1.42 -0.02,-1.38 Z")}" fill="{HAIR_HI}" opacity="0.85"/>'
            f'<path d="{H("M0.56,-1.34 Q0.76,-1.3 0.86,-1.12 L0.78,-1.1 Q0.7,-1.24 0.54,-1.26 Z")}" fill="{HAIR_HI}" opacity="0.7"/>'
            '</g>')
    rim(svg, d, p.rim_l, 5, 2, 6, 0.55 * p.rim_k)
    rim(svg, d, p.rim_r, -5, 2, 6, 0.55 * p.rim_k)
    # loose forehead strands
    svg.add(f'<path d="{H("M-0.16,-0.74 Q-0.3,-0.5 -0.22,-0.3 Q-0.36,-0.46 -0.3,-0.72 Z")}" fill="{HAIR}"/>')
    svg.add("</g>")


# ── body ─────────────────────────────────────────────────────────────────────
SH_Y = 2.05 * R
SH_X = 1.5 * R
L1, L2 = 1.42 * R, 1.3 * R


def arm_points(side: int, a1: float, a2: float):
    sx, sy = side * SH_X, SH_Y
    r1 = math.radians(a1)
    ex, ey = sx + side * L1 * math.sin(r1), sy + L1 * math.cos(r1)
    r2 = math.radians(a1 + a2)
    wx, wy = ex + side * L2 * math.sin(r2), ey + L2 * math.cos(r2)
    return (sx, sy), (ex, ey), (wx, wy), a1 + a2


def _hand(svg: SVG, x, y, ang_deg, side, kind):
    rot = -side * ang_deg if True else 0
    g = []
    if kind == "point":
        g.append(f'<rect x="-8" y="-62" width="16" height="44" rx="8" fill="{SKIN}" stroke="{LINE}" stroke-width="3"/>')
    if kind == "open":
        for i, dx in enumerate((-17, -6, 5, 16)):
            g.append(f'<rect x="{dx-6}" y="{-50 + abs(dx)*0.5}" width="12" height="36" rx="6" fill="{SKIN}" stroke="{LINE}" stroke-width="2.6"/>')
    palm = "M-22,-18 C-24,8 -14,26 2,26 C18,26 25,8 22,-18 C14,-28 -14,-28 -22,-18 Z"
    g.append(f'<path d="{palm}" fill="{SKIN}" stroke="{LINE}" stroke-width="3"/>')
    if kind in ("relaxed", "grip", "point"):
        g.append(stroke("M-14,8 Q-4,12 8,8 M-14,-2 Q-4,2 8,-2", SKIN_SH, 2.4))
    g.append(f'<path d="M{18*side},-10 C{30*side},-4 {32*side},10 {22*side},16 C{18*side},10 {14*side},4 {12*side},0 Z" fill="{SKIN}" stroke="{LINE}" stroke-width="2.6"/>')
    # hands point along the forearm direction (down = 0)
    svg.add(f'<g transform="translate({f(x)},{f(y)}) rotate({f(180 - side*ang_deg if kind in ("point","open") and ang_deg > 90 else -side*ang_deg*0.3)})">{"".join(g)}</g>')


def draw_arm(svg: SVG, p: Pose, side: int) -> None:
    a1, a2 = p.arm_l if side < 0 else p.arm_r
    (sx, sy), (ex, ey), (wx, wy), af = arm_points(side, a1, a2)
    ux, uy = lerp(sx, ex, 0.5), lerp(sy, ey, 0.5)
    svg.limb([(ux, uy), (ex, ey), (wx, wy)], 0.42 * R, SKIN, sw=3.2)
    # watch (viewer-left arm) / beaded bracelets (viewer-right arm)
    bx, by = lerp(ex, wx, 0.86), lerp(ey, wy, 0.86)
    ang = math.degrees(math.atan2(wy - ey, wx - ex)) - 90
    if side < 0:
        svg.add(f'<g transform="translate({f(bx)},{f(by)}) rotate({f(ang)})">'
                f'<rect x="-25" y="-10" width="50" height="20" rx="5" fill="{WATCH}"/>'
                f'<rect x="-19" y="-17" width="38" height="34" rx="9" fill="#26262c" stroke="#0c0c0f" stroke-width="3"/>'
                f'<rect x="-13" y="-11" width="26" height="22" rx="5" fill="#3a4a66"/>'
                f'<path d="M-9,-7 L4,-7" stroke="#9fd8ff" stroke-width="3" stroke-linecap="round"/></g>')
    else:
        beads = "".join(f'<circle cx="{x}" cy="0" r="5.2" fill="{c}" stroke="#1a0a0a" stroke-width="1.2"/>'
                        for x, c in zip(range(-20, 24, 9), ("#b51a1a", "#1a1a1a", "#b51a1a", "#1a1a1a", "#b51a1a")))
        svg.add(f'<g transform="translate({f(bx)},{f(by)}) rotate({f(ang)})">{beads}'
                f'<g transform="translate(0,12)">{beads}</g></g>')
    _hand(svg, wx, wy, af, side, p.hand_l if side < 0 else p.hand_r)
    # short loose sleeve: a trapezoid along the upper arm
    vx, vy = ex - sx, ey - sy
    ln = math.hypot(vx, vy) or 1
    nx, ny = -vy / ln, vx / ln
    cx_, cy_ = sx + vx * 0.6, sy + vy * 0.6
    w0, w1 = 0.4 * R, 0.36 * R
    d = (f"M{f(sx + nx*w0 - vx*0.12)},{f(sy + ny*w0 - vy*0.12)} L{f(cx_ + nx*w1)},{f(cy_ + ny*w1)} "
         f"Q{f(cx_ + vx*0.04)},{f(cy_ + vy*0.04)} {f(cx_ - nx*w1)},{f(cy_ - ny*w1)} "
         f"L{f(sx - nx*w0 - vx*0.12)},{f(sy - ny*w0 - vy*0.12)} Q{f(sx - vx*0.3)},{f(sy - vy*0.3)} "
         f"{f(sx + nx*w0 - vx*0.12)},{f(sy + ny*w0 - vy*0.12)} Z")
    shaded(svg, d, SHIRT, SHIRT_SH, -side * 8, -4)
    svg.add(stroke(f"M{f(cx_ + nx*w1*0.9 - vx*0.06)},{f(cy_ + ny*w1*0.9 - vy*0.06)} L{f(cx_ - nx*w1*0.9 - vx*0.06)},{f(cy_ - ny*w1*0.9 - vy*0.06)}", "#8c0f18", 4))


def _cup(svg: SVG, x, y, s=1.0, logo=True, flip=False):
    g = (f'<ellipse cx="0" cy="0" rx="{f(30*s)}" ry="{f(40*s)}" fill="{PHONES}" stroke="#09080c" stroke-width="3"/>'
         f'<ellipse cx="0" cy="0" rx="{f(22*s)}" ry="{f(31*s)}" fill="none" stroke="{PHONES_RED}" stroke-width="{f(4*s)}"/>'
         f'<ellipse cx="{f(-8*s)}" cy="{f(-14*s)}" rx="{f(6*s)}" ry="{f(10*s)}" fill="#ffffff" opacity="0.18"/>')
    if logo:
        g += f'<path d="M0,{f(-11*s)} L{f(10*s)},{f(8*s)} L{f(-10*s)},{f(8*s)}Z" fill="none" stroke="{PHONES_RED}" stroke-width="{f(3.6*s)}" stroke-linejoin="round"/>'
    svg.add(f'<g transform="translate({f(x)},{f(y)})">{g}</g>')


PH = {  # cup positions + band control point (R units), band in front?
    "neck": dict(l=(-0.72, 1.52), r=(0.72, 1.52), c=(0, 0.95), front=False, s=1.0),
    "hand": dict(l=(1.3, 2.6), r=(1.85, 2.55), c=(1.6, 1.9), front=True, s=0.95),
    "head": dict(l=(-1.0, 0.22), r=(1.0, 0.22), c=(0, -2.15), front=True, s=1.05),
}


def _phones_state(p: Pose):
    a, b = PH[p.phones], PH[p.phones_to]
    t = max(0.0, min(1.0, p.phones_t))
    e = t * t * (3 - 2 * t)
    L = lambda u, v: (lerp(u[0], v[0], e) * R, lerp(u[1], v[1], e) * R)
    return L(a["l"], b["l"]), L(a["r"], b["r"]), L(a["c"], b["c"]), (b["front"] if e > 0.5 else a["front"]), lerp(a["s"], b["s"], e)


def draw_phones(svg: SVG, p: Pose, layer: str) -> None:
    l, r_, c, front, s = _phones_state(p)
    band = f"M{f(l[0])},{f(l[1]-30*s)} Q{f(c[0])},{f(c[1])} {f(r_[0])},{f(r_[1]-30*s)}"
    if layer == "band_back" and not front:
        svg.add(stroke(band, "#09080c", 22))
        svg.add(stroke(band, PHONES, 15))
    if layer == "front":
        if front:
            svg.add(stroke(band, "#09080c", 22))
            svg.add(stroke(band, PHONES, 15))
            svg.add(stroke(band, "#4a4752", 4, 'opacity="0.7"'))
        _cup(svg, l[0], l[1], s, logo=False)
        _cup(svg, r_[0], r_[1], s, logo=True)


def draw_torso(svg: SVG, p: Pose, legs: bool) -> None:
    w = p.wind * (0.6 + 0.4 * math.sin(p.t * 7.0 + 1))
    if legs:
        for sd in (-1, 1):
            svg.limb([(sd * 0.6 * R, 4.3 * R), (sd * 0.66 * R, 6.0 * R), (sd * 0.7 * R, 7.55 * R)], 0.8 * R, JEANS, sw=3.2)
            svg.add(f'<path d="M{f(sd*0.66*R - 48)},{f(7.86*R)} C{f(sd*0.66*R - 50)},{f(7.5*R)} {f(sd*0.66*R + 40 + sd*14)},{f(7.46*R)} {f(sd*0.66*R + 52 + sd*16)},{f(7.86*R)} Z" fill="#f4f2f0" stroke="{LINE}" stroke-width="3"/>')
            svg.add(stroke(f"M{f(sd*0.66*R - 44)},{f(7.8*R)} L{f(sd*0.66*R + 48 + sd*14)},{f(7.8*R)}", PHONES_RED, 7))
    # neck
    nk = H("M-0.34,0.8 L0.34,0.8 L0.4,1.62 L-0.4,1.62 Z")
    shaded(svg, nk, SKIN, SKIN_SH, 0, -14)
    svg.add(f'<path d="{H("M-0.36,0.86 Q0,1.12 0.36,0.86 L0.38,1.02 Q0,1.3 -0.38,1.02 Z")}" fill="{SKIN_SH}" opacity="0.8"/>')
    # t-shirt body (loose, with a wind ripple on the hem)
    hem = 4.45 + 0.05 * w
    d = H(f"M-0.44,1.46 Q0,1.66 0.44,1.46 C0.9,1.62 1.36,1.74 1.56,1.92 C1.62,2.6 1.5,3.4 1.5,{hem-0.05} "
          f"Q0.8,{hem+0.04+0.06*w} 0,{hem} Q-0.8,{hem+0.06-0.06*w} -1.5,{hem-0.05} C-1.5,3.4 -1.62,2.6 -1.56,1.92 "
          f"C-1.36,1.74 -0.9,1.62 -0.44,1.46 Z")
    cid = shaded(svg, d, SHIRT, SHIRT_SH, -10, -8)
    svg.add(f'<g clip-path="url(#{cid})">'
            f'{stroke(H("M-0.9,2.4 Q-0.7,3.2 -0.95,4.2"), SHIRT_SH, 5)}{stroke(H("M0.9,2.5 Q0.7,3.3 0.98,4.2"), SHIRT_SH, 5)}'
            f'<path d="{H("M-1.6,3.9 L1.6,3.9 L1.6,4.6 L-1.6,4.6 Z")}" fill="{SHIRT_SH}" opacity="0.35"/></g>')
    # collar
    svg.add(stroke(H("M-0.46,1.46 Q0,1.72 0.46,1.46"), "#8c0f18", 14))
    # "THE END" print (brush-style)
    svg.add('<g filter="url(#brush)">'
            f'<text x="0" y="{f(2.86*R)}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="900" '
            f'font-style="italic" font-size="{f(0.56*R)}" fill="#fbf6f2" transform="rotate(-3 0 {f(2.86*R)})">THE</text>'
            f'<text x="0" y="{f(3.46*R)}" text-anchor="middle" font-family="Inter Display, Inter" font-weight="900" '
            f'font-style="italic" font-size="{f(0.56*R)}" fill="#fbf6f2" transform="rotate(-3 0 {f(3.46*R)})">END</text></g>')
    rim(svg, d, p.rim_l, 10, 0, 12, 0.6 * p.rim_k)
    rim(svg, d, p.rim_r, -10, 0, 12, 0.6 * p.rim_k)


BRUSH_FILTER = ('<filter id="brush" x="-10%" y="-10%" width="120%" height="120%">'
                '<feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="7" result="n"/>'
                '<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter>')


def draw_hero(svg: SVG, p: Pose) -> None:
    """Draw the whole rig at the origin (head centre). Caller positions it."""
    if BRUSH_FILTER not in svg.defs:
        svg.defs.append(BRUSH_FILTER)
    lean = p.lean
    draw_phones(svg, p, "band_back")
    # arms that hang behind the body first when lowered
    draw_torso(svg, p, legs=p.full_body)
    # head group (tilt + lean)
    svg.add(f'<g transform="translate(0,{f(lean*0.15*R)}) rotate({f(p.tilt)} 0 {f(1.2*R)}) scale({f(1+0.04*lean)})">')
    draw_hair(svg, p, back=True)
    draw_head(svg, p)
    draw_hair(svg, p, back=False)
    svg.add("</g>")
    draw_phones(svg, p, "front")
    draw_arm(svg, p, -1)
    draw_arm(svg, p, 1)
    if p.glow > 0:
        gid = svg.uid("gl")
        svg.defs.append(f'<radialGradient id="{gid}" cx="0.5" cy="0.45" r="0.5"><stop offset="0" stop-color="{p.glow_c}" stop-opacity="{f(0.55*p.glow)}"/>'
                        f'<stop offset="1" stop-color="{p.glow_c}" stop-opacity="0"/></radialGradient>')
        svg.add(f'<ellipse cx="0" cy="{f(1.2*R)}" rx="{f(2.4*R)}" ry="{f(3.0*R)}" fill="url(#{gid})" style="mix-blend-mode:screen"/>')
