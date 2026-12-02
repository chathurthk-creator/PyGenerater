"""Asha, ¾ view head (facing right). Hand-authored bezier artwork, layered for animation."""
import math, sys
sys.path.insert(0, 'tools')
from brush import Doc, taper

SKIN, SKIN_SH, SKIN_DP, SKIN_HI = '#C98D66', '#AE6E4D', '#8F5439', '#E2AA84'
LINE = '#4A2419'
HAIR, HAIR_MID, HAIR_HI, HAIR_LN = '#24150F', '#3E261B', '#6E4632', '#120906'
LIP_U, LIP_L, LIP_HI = '#9C4A3D', '#BC6656', '#DC8F7E'
IRIS, IRIS_DK = '#6B4126', '#2E1A0E'

def braid(d: Doc, x0, y0, pts, n=9, w=34):
    """A three-strand braid along a path: a tapered rope with overlapping herringbone lobes (each lobe shaded)."""
    from svgpathtools import parse_path
    p = parse_path(pts); L = p.length(); out = [taper(pts, w * .9, w * 1.05, w * .55, peak=.3, fill=HAIR_LN)]
    f = lambda z: f"{z.real:.1f},{z.imag:.1f}"
    for i in range(n):
        s0 = (i + .5) / n; t = p.ilength(s0 * L, s_tol=1e-3)
        c = p.point(t); tg = p.unit_tangent(t); nv = tg * 1j
        ww = w * (1 - 0.4 * s0); hh = L / n
        side = 1 if i % 2 == 0 else -1
        ang = math.degrees(math.atan2(tg.imag, tg.real)) + side * 38
        cc = c + nv * side * ww * .22
        rx, ry = hh * .95, ww * .52
        lobe = f'<ellipse cx="{cc.real:.1f}" cy="{cc.imag:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" transform="rotate({ang:.1f},{cc.real:.1f},{cc.imag:.1f})"'
        cid = d.uid("bl")
        d.defs.append(f'<clipPath id="{cid}">{lobe}/></clipPath>')
        out.append(f'{lobe} fill="{HAIR}" stroke="{HAIR_LN}" stroke-width="1.6"/>')
        out.append(f'<g clip-path="url(#{cid})"><ellipse cx="{(cc - nv * side * ry * .9).real:.1f}" cy="{(cc - nv * side * ry * .9).imag:.1f}" rx="{rx:.1f}" ry="{ry * .8:.1f}" '
                   f'transform="rotate({ang:.1f},{(cc - nv * side * ry * .9).real:.1f},{(cc - nv * side * ry * .9).imag:.1f})" fill="#000" opacity=".35"/></g>')
        a1 = cc - tg * rx * .45 + nv * side * ry * .05; b1 = cc + tg * rx * .5 + nv * side * ry * .2
        out.append(taper(f"M {f(a1)} Q {f(cc + nv * side * ry * .35)} {f(b1)}", .4, 3, .4, fill=HAIR_HI))
    end = p.point(1); tg = p.unit_tangent(1)
    tie = f"M {f(end - tg * 6 + tg * 1j * 9)} L {f(end + tg * 8 + tg * 1j * 8)} L {f(end + tg * 8 - tg * 1j * 8)} L {f(end - tg * 6 - tg * 1j * 9)} Z"
    tail = f"M {f(end + tg * 6 + tg * 1j * 9)} C {f(end + tg * 30 + tg * 1j * 16)} {f(end + tg * 44 + tg * 1j * 4)} {f(end + tg * 56)} C {f(end + tg * 40 - tg * 1j * 6)} {f(end + tg * 30 - tg * 1j * 14)} {f(end + tg * 6 - tg * 1j * 9)} Z"
    out.append(d.shaded(tail, HAIR, line=HAIR_LN, lw=1.6))
    out.append(taper(f"M {f(end + tg * 10)} Q {f(end + tg * 30 + tg * 1j * 6)} {f(end + tg * 48)}", .5, 2.5, .3, fill=HAIR_HI))
    out.append(f'<path d="{tie}" fill="#B5462F" stroke="{HAIR_LN}" stroke-width="1.5"/>')
    return "".join(out)


def eye_art(d, E, eid, shape, cx, cy, rx, ry, lash, lower, crease, flick, ext, sc=.88):
    gx, gy = E.get('gaze', (0, 0)); lid = E.get('lid', .08); closed = E.get('closed')
    if closed:
        x0, x1 = ext
        arc = (f"M {x0},{cy + 2} Q {(x0 + x1) / 2},{cy - 22} {x1},{cy + 4}" if closed == 'happy'
               else f"M {x0},{cy - 2} Q {(x0 + x1) / 2},{cy + 16} {x1},{cy}")
        return d.layer(eid, f'<g transform="translate({cx},{cy}) scale({sc}) translate({-cx},{-cy})">' + taper(arc, 2, 7, 2, fill='#1A0C08') + taper(crease, .5, 2.2, .5, fill=SKIN_DP, opacity=.6)
                       + "".join(taper(f, 3, 2.5, .5, peak=.1, fill='#1A0C08') for f in flick[:1]) + '</g>')
    c = d.clip(shape); ix, iy = cx + gx * rx * .55, cy + gy * ry * .35
    dy = lid * ry * 1.7
    lidshape = f'<g transform="translate(0,{dy:.1f})"><path d="{lash} L {ext[1] + 30},{cy - 80} L {ext[0] - 30},{cy - 80} Z" fill="{SKIN}"/></g>' if lid > .05 else ""
    lowlid = f'<ellipse cx="{cx}" cy="{cy + ry * 1.9 - E.get("cheek", 0) * ry * .8}" rx="{rx * 3}" ry="{ry}" fill="{SKIN}"/>' if E.get('cheek') else ""
    g = (f'<path d="{shape}" fill="#FBF4EA"/>'
         f'<g clip-path="url(#{c})"><path d="{shape}" fill="none" stroke="#D9C5B0" stroke-width="10" transform="translate(0,-5)"/>'
         f'<ellipse cx="{ix}" cy="{iy}" rx="{rx}" ry="{ry}" fill="{IRIS}"/>'
         f'<ellipse cx="{ix}" cy="{iy - ry * .25}" rx="{rx}" ry="{ry * .75}" fill="{IRIS_DK}" opacity=".55"/>'
         f'<ellipse cx="{ix}" cy="{iy + ry * .35}" rx="{rx * .7}" ry="{ry * .45}" fill="#A0693E" opacity=".7"/>'
         f'<ellipse cx="{ix}" cy="{iy}" rx="{rx * .45}" ry="{ry * .47}" fill="#0E0603"/>'
         f'<ellipse cx="{ix}" cy="{iy}" rx="{rx}" ry="{ry}" fill="none" stroke="#1A0C05" stroke-width="2.2"/>'
         f'<ellipse cx="{ix - rx * .35}" cy="{iy - ry * .38}" rx="{rx * .26}" ry="{ry * .24}" fill="#FFF"/>'
         f'<circle cx="{ix + rx * .4}" cy="{iy + ry * .35}" r="{rx * .1}" fill="#FFF" opacity=".85"/>{lidshape}{lowlid}</g>')
    g += f'<g transform="translate(0,{dy:.1f})">' + taper(lash, 1.5, 8.5, 2.5, peak=.4, fill='#1A0C08') + "".join(taper(f, 4, 3, .5, peak=.1, fill='#1A0C08') for f in flick) + '</g>'
    g += f'<g transform="translate(0,{-E.get("cheek", 0) * ry * .5:.1f})">' + taper(lower, .5, 2.4, .5, fill=LINE, opacity=.65) + '</g>'
    g += taper(crease, .5, 2.6, .5, fill=SKIN_DP, opacity=.8)
    return d.layer(eid, f'<g transform="translate({cx},{cy}) scale({sc}) translate({-cx},{-cy})">{g}</g>')


def _lips(d, up, lo, line, hi=True):
    return (d.shaded(lo, LIP_L, lights=[("M 30,132 C 40,128 56,128 64,131 C 54,136 38,137 30,132 Z", LIP_HI, .9)] if hi else [])
            + d.shaded(up, LIP_U) + taper(line, 1, 3.8, 1, fill='#4E1E17'))

def _open(d, outer, teeth_y, tongue=True, top_lip=None):
    c = d.clip(outer)
    g = f'<path d="{outer}" fill="#5A1E1A"/><g clip-path="url(#{c})"><rect x="-20" y="{teeth_y - 40}" width="130" height="40" fill="#FBF6EE"/>'
    g += f'<rect x="-20" y="{teeth_y - 2}" width="130" height="4" fill="#E3D6C6"/>' if False else ""
    g += (f'<ellipse cx="46" cy="{teeth_y + 44}" rx="30" ry="18" fill="#C45E55"/>' if tongue else "") + '</g>'
    g += f'<path d="{outer}" fill="none" stroke="#7A3328" stroke-width="{2.6}"/>'
    if top_lip: g += taper(top_lip, 2, 7, 2, fill=LIP_U)
    return g

MOUTHS = {
    'neutral': lambda d: _lips(d, "M 2,126 C 16,114 34,106 48,111 C 52,112 54,113 57,112 C 64,106 78,110 88,121 C 66,124 30,126 2,126 Z",
                               "M 6,127 C 30,128 66,126 86,122 C 80,142 60,152 44,150 C 26,148 12,138 6,127 Z", "M -2,126 C 30,129 62,127 92,119"),
    'smile': lambda d: _lips(d, "M 0,118 C 16,112 34,108 48,112 C 52,113 54,113 57,112 C 64,108 78,106 92,110 C 66,124 28,126 0,118 Z",
                             "M 4,120 C 28,128 64,126 88,114 C 82,136 60,148 44,146 C 24,144 10,134 4,120 Z", "M -6,114 C 26,130 62,128 96,106")
                     + taper("M -8,108 C -10,114 -8,120 -4,124", .5, 3, .5, fill='#7A3A2A', opacity=.7) + taper("M 96,100 C 100,106 100,112 96,116", .5, 3, .5, fill='#7A3A2A', opacity=.7),
    'laugh': lambda d: _open(d, "M 0,116 C 28,126 64,124 92,108 C 88,144 68,164 46,164 C 22,164 4,144 0,116 Z", 129, True, "M -2,116 C 28,126 64,124 94,107")
                     + taper("M -10,104 C -12,112 -10,118 -6,122", .5, 3, .5, fill='#7A3A2A', opacity=.7),
    'worried': lambda d: _lips(d, "M 12,128 C 24,120 38,116 48,119 C 54,120 56,120 60,119 C 68,116 78,120 84,128 C 64,128 30,130 12,128 Z",
                               "M 14,129 C 30,130 64,130 82,129 C 76,140 60,144 46,144 C 32,144 20,138 14,129 Z", "M 6,132 C 30,126 62,126 90,132"),
    'o': lambda d: _open(d, "M 32,120 C 42,112 60,112 68,124 C 72,140 62,152 48,152 C 36,152 26,140 32,120 Z", 112, False)
                   + '<path d="M 32,120 C 42,112 60,112 68,124 C 72,140 62,152 48,152 C 36,152 26,140 32,120 Z" fill="none" stroke="#B45A4C" stroke-width="6"/>',
    'sheepish': lambda d: _lips(d, "M 6,126 C 20,120 34,120 48,122 C 60,120 76,114 90,110 C 70,122 30,128 6,126 Z",
                                "M 8,128 C 30,130 62,126 86,114 C 80,132 60,140 44,140 C 28,140 14,136 8,128 Z", "M 2,128 C 20,122 34,130 50,124 C 64,120 78,118 94,108", hi=False),
    'confused': lambda d: _lips(d, "M 8,122 C 20,116 36,114 48,118 C 54,119 58,118 62,117 C 70,115 80,118 90,126 C 66,124 30,124 8,122 Z",
                                "M 10,123 C 30,126 66,126 88,127 C 80,140 60,146 46,144 C 28,142 14,134 10,123 Z", "M 4,120 C 30,126 56,124 70,120 C 78,119 86,122 94,128"),
}

def head_q(d: Doc, E=None):
    E = E or {}
    L = []
    FACE = ("M -160,-40 C -164,30 -148,84 -114,122 C -80,160 -22,190 30,190 C 66,189 90,172 100,146 C 108,124 118,100 126,80 "
            "C 134,60 142,40 141,18 C 140,-2 135,-22 137,-42 C 142,-84 136,-140 96,-178 C 46,-216 -98,-214 -148,-150 C -164,-122 -164,-82 -160,-40 Z")
    # --- hair behind the head ---
    back = ("M -160,-160 C -236,-100 -238,30 -196,112 C -180,144 -158,166 -130,176 C -110,150 -100,120 -100,90 "
            "C -60,40 80,-20 150,-40 C 168,-120 130,-226 20,-238 C -70,-246 -130,-206 -160,-150 Z")
    bstr = "".join(taper(p, .3, w, .3, fill=c, opacity=.9) for p, w, c in [
        ("M -150,-150 C -200,-110 -214,-40 -206,30", 4, HAIR_HI), ("M -170,-120 C -204,-60 -210,10 -192,80", 2.5, HAIR_MID),
        ("M -190,40 C -186,80 -172,120 -150,150", 2.5, HAIR_MID), ("M -130,-190 C -170,-170 -196,-130 -210,-80", 2.5, HAIR_HI)])
    knot = "M -176,96 C -196,120 -186,168 -150,176 C -120,182 -100,160 -104,132 C -110,104 -150,84 -176,96 Z"
    L.append(d.layer('hair_back', d.shaded(back, HAIR, shadows=[("M -230,40 C -180,110 -136,150 -100,176 L -240,220 Z", '#000', .3)], line=HAIR_LN, lw=2) + bstr
                     + d.shaded(knot, HAIR, [("M -190,140 C -170,170 -140,180 -110,160 L -110,200 L -200,200 Z", '#000', .35)], line=HAIR_LN, lw=2)
                     + taper("M -170,110 C -150,100 -126,106 -112,124", .3, 3, .3, fill=HAIR_HI) + taper("M -176,140 C -156,150 -134,150 -116,140", .3, 2.5, .3, fill=HAIR_MID)))
    # --- neck ---
    neck = "M -86,124 C -80,190 -84,250 -100,320 L 60,320 C 44,262 38,206 44,170 Z"
    L.append(d.layer('neck', d.shaded(neck, SKIN, shadows=[("M -110,110 C -70,210 10,214 60,160 L 70,250 L -130,250 Z", SKIN_SH, 1),
                                                           ("M -120,110 C -90,170 -40,190 20,186 L 60,170 L 60,190 C 0,210 -80,200 -130,150 Z", SKIN_DP, .5)], line=LINE, lw=2.2)))
    # --- ear (near side) ---
    ear = "M -146,-8 C -172,-16 -188,8 -182,34 C -178,58 -164,74 -146,70 C -140,50 -140,12 -146,-8 Z"
    L.append(d.layer('ear', d.shaded(ear, SKIN, shadows=[("M -150,-10 C -160,20 -158,50 -146,72 L -130,72 L -130,-10 Z", SKIN_SH, 1)], line=LINE, lw=2.2)
                     + taper("M -168,10 C -176,24 -172,44 -160,54", 1, 3.5, 1, fill=SKIN_DP)
                     + taper("M -160,22 C -164,30 -162,38 -156,42", .5, 2.5, .5, fill=SKIN_DP)
                     + '<circle cx="-168" cy="74" r="12" fill="none" stroke="#D8A23A" stroke-width="4"/>'
                     + '<path d="M -178,70 A 12,12 0 0 1 -168,62" fill="none" stroke="#F6D782" stroke-width="2"/>'))
    ear_layer = L.pop()
    # --- face ---
    face_sh = [
        ("M -168,-70 C -140,-20 -132,54 -104,104 C -74,150 -22,176 30,190 L 30,240 L -220,240 L -220,-70 Z", SKIN_SH, 1),     # turn-away side
        ("M -150,-90 C -100,-96 -30,-96 20,-150 C 50,-110 110,-96 150,-60 L 160,-240 L -160,-240 Z", SKIN_SH, .85),      # hair cast shadow
        ("M 36,30 C 34,48 38,64 50,74 C 44,60 44,46 44,30 Z", SKIN_SH, .45),                                                  # nose side
        ("M 20,150 C 40,160 64,160 84,150 C 70,170 40,172 20,150 Z", SKIN_SH, .7),                                           # under lip
        ("M -100,-30 C -80,-46 -20,-48 10,-26 C -20,-20 -70,-18 -100,-30 Z", SKIN_SH, .5),                                    # near socket
        ("M 58,-26 C 80,-40 110,-38 128,-26 C 108,-20 80,-18 58,-26 Z", SKIN_SH, .5),                                         # far socket
    ]
    face_hi = [
        ("M 0,-86 C 30,-96 70,-92 100,-74 C 70,-78 30,-78 0,-86 Z", SKIN_HI, .7),
        ("M 92,10 C 110,4 126,14 128,34 C 116,26 100,22 92,10 Z", SKIN_HI, .8),
        ("M 52,30 C 58,42 64,52 68,58 C 62,50 56,42 52,30 Z", SKIN_HI, .9),
        ("M 40,172 C 56,170 72,172 80,180 C 66,182 50,180 40,172 Z", SKIN_HI, .7),
    ]
    L.append(d.layer('face', d.shaded(FACE, SKIN, face_sh, face_hi, line=LINE, lw=2.2)
                     + f'<ellipse cx="-40" cy="62" rx="34" ry="18" fill="#E2735E" opacity="0.14"/><ellipse cx="108" cy="62" rx="22" ry="17" fill="#E2735E" opacity="0.22"/>'
                     + taper("M -162,-30 C -164,30 -148,84 -114,122 C -80,160 -22,190 30,190", 1, 5.5, 1.5, peak=.55, fill=LINE)))
    # --- eyes (gaze, lids, closed 'happy' and 'soft' variants) ---
    gx, gy = E.get('gaze', (0, 0)); lid = E.get('lid', .08); closed = E.get('closed')
    eye = lambda *a: eye_art(d, E, *a)
    L.append(eye('eye_near', "M -78,-2 C -66,-32 -18,-38 4,6 C -12,24 -56,26 -78,-2 Z", -34, 0, 20, 22,
                 "M -84,-4 C -68,-36 -18,-42 6,6", "M -72,8 C -52,24 -14,22 0,12", "M -76,-30 C -56,-50 -16,-50 4,-26",
                 ["M -78,-6 C -86,-14 -92,-16 -100,-16", "M -72,-16 C -78,-26 -82,-28 -88,-30"], (-80, 6)))
    L.append(eye('eye_far', "M 60,6 C 70,-28 106,-30 118,-4 C 106,20 76,24 60,6 Z", 92, 0, 16, 21,
                 "M 58,8 C 68,-32 108,-34 120,-6", "M 64,12 C 80,24 104,20 114,6", "M 64,-30 C 80,-46 108,-44 122,-28",
                 ["M 118,-6 C 126,-12 130,-14 136,-14", "M 114,-16 C 120,-24 124,-26 128,-28"], (60, 120)))
    # --- brows: raise, inner tilt (worry), asymmetry ---
    up_, tilt, asym = E.get('brow', 0) * 12, E.get('tilt', 0), E.get('asym', 0)
    L.append(d.layer('brows',
        f'<g transform="translate(0,{-up_ - asym * 8:.1f}) rotate({-tilt * 14:.1f},-94,-46)">' + taper("M -94,-46 C -74,-68 -34,-74 -2,-58", 3, 10, 4, peak=.45, fill='#2A170F') + '</g>'
        + f'<g transform="translate(0,{-up_ + asym * 8:.1f}) rotate({tilt * 14:.1f},130,-54)">' + taper("M 58,-58 C 82,-72 112,-70 130,-54", 4, 8, 1.5, peak=.35, fill='#2A170F') + '</g>'
        + (taper("M -8,-60 C -4,-50 0,-44 4,-40", .3, 2, .3, fill=SKIN_DP, opacity=.6) if tilt > .5 else "")))
    # --- nose ---
    L.append(d.layer('nose', taper("M 40,-18 C 46,12 60,38 72,56", .5, 2.6, 1, fill=SKIN_DP, opacity=.55)
                     + taper("M 48,70 C 58,80 76,80 84,66", 1, 4.5, 1, fill=LINE)
                     + taper("M 50,62 C 42,68 44,78 54,79", 1, 3, .5, fill=LINE, opacity=.8)
                     + f'<ellipse cx="72" cy="60" rx="7" ry="5" fill="{SKIN_HI}" opacity=".9"/>'))
    # --- blush ---
    if E.get('blush'):
        L.append(d.layer('blush', f'<ellipse cx="-38" cy="56" rx="44" ry="20" fill="#E0604E" opacity="{.35 * E["blush"]}"/><ellipse cx="108" cy="52" rx="22" ry="16" fill="#E0604E" opacity="{.35 * E["blush"]}"/>'
                         + "".join(taper(f"M {x},{44} L {x - 8},{62}", .5, 2.2, .5, fill='#C04A3A', opacity=.7) for x in (-56, -42, -28))))
    # --- mouth set ---
    L.append(d.layer('mouth', MOUTHS[E.get('mouth', 'neutral')](d)))
    # --- hair front: centre part, locks sweeping back, a loose face-framing lock ---
    cap = ("M 22,-242 C -70,-264 -188,-222 -200,-104 C -200,-40 -190,16 -170,52 C -170,10 -164,-30 -150,-60 C -130,-100 -96,-118 -50,-124 "
           "C -14,-128 10,-146 24,-176 C 44,-140 84,-124 120,-104 C 140,-88 146,-64 144,-40 C 166,-84 178,-162 134,-208 C 104,-236 64,-246 22,-242 Z")
    caps = [("M -190,-100 C -160,-60 -150,-20 -166,50 L -220,60 L -220,-120 Z", '#000', .3),
            ("M -50,-124 C -14,-128 10,-146 24,-176 C 44,-140 84,-124 120,-104 L 120,-120 C 80,-140 44,-160 24,-196 C 4,-160 -20,-146 -60,-138 Z", '#000', .35)]
    locks = []
    for k, (d0, w) in enumerate([("M 16,-208 C -40,-206 -110,-180 -150,-120", 7), ("M 10,-196 C -46,-186 -116,-150 -160,-80", 6),
                                 ("M 2,-182 C -50,-166 -116,-120 -150,-40", 5), ("M 30,-210 C 70,-200 110,-174 134,-132", 6),
                                 ("M 34,-196 C 70,-178 110,-150 138,-96", 5), ("M -20,-214 C -80,-212 -150,-180 -176,-110", 5)]):
        locks.append(taper(d0, .5, w, .5, peak=.4, fill=HAIR_HI if k % 2 == 0 else HAIR_MID))
    for d0 in ["M 6,-200 C -30,-196 -80,-178 -120,-150", "M 40,-204 C 76,-190 104,-170 122,-146", "M -40,-170 C -90,-150 -130,-110 -150,-70"]:
        locks.append(taper(d0, .3, 2.2, .3, fill='#9A6A50', opacity=.8))
    sheen = "".join(taper(p, .3, w, .3, fill='#8A5A40', opacity=.9) for p, w in [
        ("M -150,-150 C -130,-176 -100,-196 -70,-206", 5), ("M -62,-208 C -40,-216 -20,-222 0,-224", 4.5), ("M 40,-224 C 64,-222 90,-212 112,-196", 5),
        ("M -160,-130 C -150,-146 -138,-160 -124,-170", 3), ("M 118,-190 C 130,-180 140,-166 146,-152", 3), ("M -96,-188 C -80,-198 -62,-204 -44,-208", 2.5)])
    fly = "".join(taper(p, .2, 1.6, .2, fill=HAIR) for p in ["M 10,-240 C 0,-256 -12,-262 -26,-260", "M 40,-240 C 52,-256 66,-260 78,-256", "M -120,-214 C -134,-226 -148,-228 -160,-222"])
    frame = "M 126,-128 C 162,-92 172,-30 160,30 C 156,50 150,62 142,70 C 150,24 148,-36 120,-104 Z"
    frame2 = "M -150,-60 C -170,-20 -172,30 -164,70 C -160,40 -156,0 -140,-40 Z"
    wisps = taper("M 120,-110 C 150,-60 152,0 146,50", .3, 2, .3, fill=HAIR_HI) + taper("M 22,-200 C 30,-186 40,-176 52,-170", .3, 2, .3, fill=HAIR_LN)
    L.append(d.layer('hair_front', d.shaded(cap, HAIR, caps, line=HAIR_LN, lw=2.2) + "".join(locks)
                     + d.shaded(frame, HAIR, [("M 150,-60 C 164,0 156,40 142,70 L 180,70 L 180,-60 Z", '#000', .3)], line=HAIR_LN, lw=2)
                     + d.shaded(frame2, HAIR, line=HAIR_LN, lw=2) + wisps + sheen + fly
                     + taper("M -60,-200 C -100,-190 -140,-160 -164,-120", .3, 3, .3, fill='#9A6A50', opacity=.6)))
    L.append(ear_layer)
    # --- braid gathered at the near-side nape, falling forward over the shoulder ---
    L.append(d.layer('braid', braid(d, 0, 0, "M -146,110 C -160,190 -140,280 -104,380", n=11, w=40)))
    return "".join(L)

EXPR = {
  'Neutral': {},
  'Happy': {'brow': .3, 'cheek': .5, 'mouth': 'smile'},
  'Laughing': {'brow': .35, 'closed': 'happy', 'mouth': 'laugh', 'blush': .25},
  'Overthinking': {'brow': .2, 'tilt': .55, 'lid': .3, 'gaze': (-.5, .6), 'mouth': 'worried'},
  'Embarrassed': {'brow': .15, 'tilt': .4, 'lid': .4, 'gaze': (-.7, .7), 'mouth': 'sheepish', 'blush': .55},
  'Confused': {'asym': .55, 'gaze': (.4, -.4), 'lid': .12, 'mouth': 'confused'},
  'Relieved': {'brow': .1, 'tilt': .2, 'closed': 'soft', 'mouth': 'smile'},
  'Surprised': {'brow': .75, 'lid': 0, 'mouth': 'o'},
}

if __name__ == '__main__':
    d = Doc(800, 900, bg='#F2EBE0')
    body = d.layer('asha_head_q', head_q(d), transform="translate(400,380)")
    open('out/asha_head_q.svg', 'w').write(d.svg(body))
    import brush
    d = Doc(2000, 1060, bg='#F2EBE0')
    parts = []
    for i, (name, E) in enumerate(EXPR.items()):
        x, y = 260 + (i % 4) * 490, 270 + (i // 4) * 500
        parts.append(f'<g transform="translate({x},{y}) scale(0.82)">{head_q(d, E)}</g>'
                     f'<text x="{x}" y="{y + 225}" text-anchor="middle" font-family="Inter, sans-serif" font-size="28" fill="#4A3F36">{name}</text>')
    open('out/asha_expressions.svg', 'w').write(d.svg("".join(parts)))
