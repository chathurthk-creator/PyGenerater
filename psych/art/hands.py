"""Asha's hand library: a hand-built rig of palm + jointed fingers (3 phalanges each) + thumb.
Each pose is a set of joint angles, so the same drawn hand produces relaxed, open, pointing, fist, holding and waving
shapes, and the poses can be interpolated for gestures. Wrist at (0,0); the hand points down (+y)."""
import math, sys
sys.path.insert(0, 'tools')
from brush import taper, K
from asha_q import SKIN, SKIN_SH, SKIN_DP, SKIN_HI, LINE

FINGERS = [  # name, base (x,y), phalanx lengths, width
    ('pinky', (-19, 86), (32, 22, 18), 22),
    ('ring', (-7, 93), (40, 27, 22), 25),
    ('middle', (5, 96), (44, 29, 24), 26),
    ('index', (17, 92), (40, 27, 22), 25),
]
POSES = {   # per finger: three bend angles (deg, + = curl toward palm side / +x); thumb: two angles + spread
    'relaxed': {'pinky': (-6, 24, 26), 'ring': (-2, 20, 24), 'middle': (2, 16, 20), 'index': (6, 12, 16), 'thumb': (24, 10), 'spread': 0},
    'open':    {'pinky': (-22, 4, 4), 'ring': (-9, 2, 2), 'middle': (2, 0, 0), 'index': (14, 2, 2), 'thumb': (62, 10), 'spread': 1},
    'point':   {'pinky': (40, 90, 80), 'ring': (40, 95, 80), 'middle': (40, 95, 80), 'index': (8, 2, 2), 'thumb': (40, 60), 'spread': 0},
    'fist':    {'pinky': (55, 95, 80), 'ring': (55, 95, 85), 'middle': (55, 95, 85), 'index': (55, 95, 85), 'thumb': (60, 70), 'spread': 0},
    'hold':    {'pinky': (40, 60, 50), 'ring': (38, 55, 45), 'middle': (34, 50, 40), 'index': (30, 45, 35), 'thumb': (70, 20), 'spread': 0},
    'wave':    {'pinky': (-26, 8, 6), 'ring': (-11, 4, 4), 'middle': (2, 2, 2), 'index': (16, 4, 4), 'thumb': (70, 14), 'spread': 1.3},
    'gesture': {'pinky': (10, 30, 24), 'ring': (6, 22, 18), 'middle': (2, 14, 10), 'index': (2, 6, 6), 'thumb': (40, 10), 'spread': .6},
}

def _chain(base, lens, angs, base_ang=0):
    pts = [base]; a = base_ang
    for l, da in zip(lens, angs):
        a += da
        x, y = pts[-1]
        pts.append((x + math.sin(math.radians(a)) * l, y + math.cos(math.radians(a)) * l))
    return pts

def _finger(pts, w, sk, ln, tip_nail=True):
    """outline pass + fill pass for a three-segment finger (rounded joints, slight taper)."""
    out_l, out_f = [], []
    for i in range(3):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        ww = w * (1 - .1 * i) * K[0] ** 0
        out_l.append(f'<path d="M {x0:.1f},{y0:.1f} L {x1:.1f},{y1:.1f}" stroke="{ln}" stroke-width="{ww + 4.6 * K[0]:.1f}" stroke-linecap="round"/>')
        out_f.append(f'<path d="M {x0:.1f},{y0:.1f} L {x1:.1f},{y1:.1f}" stroke="{sk}" stroke-width="{ww:.1f}" stroke-linecap="round"/>')
    crease = ""
    for i in (1, 2):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i + 1]
        dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
        x, y = pts[i]; ww = w * .3
        crease += taper(f"M {x - nx * ww:.1f},{y - ny * ww:.1f} L {x + nx * ww:.1f},{y + ny * ww:.1f}", .3, 1.6, .3, fill=SKIN_DP, opacity=.6)
    return "".join(out_l), "".join(out_f) + crease

def hand(pose='relaxed', sk=SKIN, sh=SKIN_SH, flip=1, ln=LINE):
    P = POSES[pose]; spread = P['spread']
    fingers = []
    for name, (bx, by), lens, w in FINGERS:
        base_ang = {'pinky': -8, 'ring': -3, 'middle': 1, 'index': 6}[name] * spread
        fingers.append((name, _chain((bx, by), lens, P[name], base_ang), w))
    palm = "M -22,0 C -30,30 -33,64 -30,90 C -20,104 8,108 28,94 C 34,66 30,30 22,0 Z"
    g = [f'<path d="{palm}" fill="{sk}" stroke="{ln}" stroke-width="{4.6 * K[0] / 2 * 2:.1f}" stroke-linejoin="round"/>']
    order = ['pinky', 'ring', 'middle', 'index']
    for name in order:
        _, pts, w = next(f for f in fingers if f[0] == name)
        col = sh if name in ('pinky', 'ring') else sk
        ol, fl = _finger(pts, w, col, ln)
        g.append(ol + fl)
    # cover finger roots so the palm reads as one form, then palm shading + knuckles
    g.append(f'<path d="M -29,56 C -31,78 -29,90 -21,96 C -4,104 16,102 27,92 C 31,78 31,64 29,56 Z" fill="{sk}"/>')
    g.append(f'<path d="M -22,0 C -30,30 -33,64 -30,90 C -26,96 -22,98 -18,100 C -24,70 -22,30 -12,0 Z" fill="{sh}" opacity=".8"/>')
    g.append(taper("M -24,88 C -10,98 10,100 26,88", .5, 2.2, .5, fill=SKIN_DP, opacity=.55))
    g.append(f'<ellipse cx="2" cy="42" rx="11" ry="22" fill="{SKIN_HI}" opacity=".45"/>')
    # thumb (two segments) in front
    t = P['thumb']; tp = _chain((20, 18), (40, 30), (t[0], t[1]))
    ol, fl = _finger([tp[0], tp[1], ((tp[1][0] + tp[2][0]) / 2, (tp[1][1] + tp[2][1]) / 2), tp[2]], 28, sk, ln)
    g.append(ol + fl)
    g.append(f'<path d="M 10,6 C 18,20 24,34 24,46 L 31,40 L 26,6 Z" fill="{sk}"/>')
    return f'<g transform="scale({flip},1)">{"".join(g)}</g>'

if __name__ == '__main__':
    from brush import Doc
    d = Doc(1700, 420, bg='#F2EBE0')
    body = "".join(f'<g transform="translate({140 + i * 235},70) scale(1.15)">{hand(p)}</g><text x="{140 + i * 235}" y="400" text-anchor="middle" font-family="Inter" font-size="24" fill="#4A3F36">{p}</text>' for i, p in enumerate(POSES))
    open('out/asha_hands.svg', 'w').write(d.svg(body))
