"""Asha's hands v5: each pose is its own drawing (swap-hand set, as in professional cut-out rigs).
Every pose: silhouette, painted shadow/light shapes, tapered interior lines (finger separations, knuckles, creases,
nails). Coordinates: wrist at (0,0). Down-hanging poses grow +y; raised poses grow -y; side poses grow +x."""
import sys
sys.path.insert(0, 'tools')
from brush import Doc, taper
from asha_q import SKIN, SKIN_SH, SKIN_DP, SKIN_HI, LINE

NAIL = '#E7B79A'

def ln(d, a=.4, b=2.6, c=.4, op=.85, col=None):
    return taper(d, a, b, c, fill=col or SKIN_DP, opacity=op)

def nail(cx, cy, rx, ry, rot=0):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot},{cx},{cy})" fill="{NAIL}" stroke="{SKIN_DP}" stroke-width="1.2"/>'
            f'<ellipse cx="{cx - rx * .25}" cy="{cy - ry * .3}" rx="{rx * .35}" ry="{ry * .25}" transform="rotate({rot},{cx},{cy})" fill="#FFF" opacity=".5"/>')

def thumb(d, sil, edge, sh=(), hi=()):
    """thumb merges into the hand: fill + shading without a closing outline, ink only along its free edge"""
    return d.shaded(sil, SKIN, list(sh), list(hi)) + taper(edge, 1.2, 3.4, 1.2, fill=LINE)

def relaxed(d):
    """Hanging, back of hand toward the viewer, fingers softly curled forward, thumb in front."""
    sil = ("M -34,0 C -40,40 -47,80 -46,112 C -48,140 -46,168 -40,190 C -36,202 -26,204 -22,194 "
           "C -22,206 -18,226 -10,234 C -2,240 8,236 8,224 C 8,236 14,252 24,256 C 34,258 40,250 38,238 "
           "C 42,242 50,250 58,246 C 66,240 66,228 60,216 C 56,190 58,160 60,132 C 56,100 44,60 34,0 Z")
    sh = [("M -34,0 C -40,40 -47,80 -46,112 C -48,140 -46,168 -40,190 L -24,194 C -30,160 -30,120 -22,80 C -18,50 -16,20 -14,0 Z", SKIN_SH, 1),
          ("M -40,180 C -20,200 20,240 60,230 L 70,270 L -50,270 Z", SKIN_SH, .55)]
    hi = [("M 4,20 C 16,50 22,80 20,104 C 12,80 6,50 4,20 Z", SKIN_HI, .7), ("M 30,140 C 36,170 40,200 38,226 C 32,200 30,170 30,140 Z", SKIN_HI, .45)]
    g = d.shaded(sil, SKIN, sh, hi, line=LINE, lw=2.4)
    g += ln("M -30,124 C -30,150 -26,172 -22,192") + ln("M -10,128 C -8,160 0,196 7,222") + ln("M 14,126 C 18,160 28,200 37,236")
    g += ln("M -40,110 C -30,104 -24,110 -18,116 C -10,108 0,110 6,118 C 14,110 24,112 30,120 C 38,112 48,114 56,122", .3, 1.8, .3, op=.6)
    g += ln("M -40,158 C -34,160 -28,160 -24,156", .3, 1.6, .3, op=.6) + ln("M -18,176 C -10,180 -2,180 4,176", .3, 1.6, .3, op=.6) + ln("M 12,190 C 20,196 28,196 36,190", .3, 1.6, .3, op=.6)
    g += nail(52, 236, 7, 9, -30)
    thumb_ = "M 26,22 C 50,38 70,70 78,108 C 82,126 80,142 70,146 C 60,148 54,138 52,124 C 48,100 40,80 22,62 Z"
    g += thumb(d, thumb_, "M 40,34 C 60,52 74,80 78,108 C 82,126 80,142 70,146 C 60,148 54,138 52,124 C 50,110 46,96 40,86",
               [("M 20,60 C 40,80 48,100 52,124 C 54,138 60,148 70,146 L 40,160 L 10,70 Z", SKIN_SH, .8)],
               [("M 50,60 C 62,76 70,96 72,112 C 64,96 58,80 50,60 Z", SKIN_HI, .6)])
    g += nail(70, 134, 6, 8, -15) + ln("M 54,92 C 60,96 66,96 72,92", .3, 1.5, .3, op=.6)
    return g

def open_palm(d):
    """Palm toward the viewer, fingers up and slightly fanned (wave / 'stop' / greeting)."""
    sil = ("M -36,0 C -42,-24 -48,-64 -48,-104 C -48,-120 -50,-132 -52,-146 C -54,-168 -58,-192 -60,-206 C -62,-222 -42,-226 -40,-210 "
           "C -38,-192 -36,-170 -32,-154 C -34,-190 -36,-228 -34,-250 C -32,-268 -12,-268 -12,-250 C -12,-220 -10,-188 -8,-160 "
           "C -8,-210 -6,-250 -4,-272 C -2,-290 20,-288 20,-270 C 20,-240 18,-200 16,-160 C 22,-200 28,-234 32,-250 C 36,-266 56,-262 54,-246 "
           "C 50,-220 46,-180 44,-140 C 46,-120 48,-106 54,-98 C 66,-112 82,-138 94,-152 C 106,-166 124,-152 114,-136 "
           "C 100,-110 82,-72 62,-40 C 54,-24 44,-10 36,0 Z")
    sh = [("M -36,0 C -42,-24 -48,-64 -48,-104 L -30,-104 C -28,-70 -24,-30 -20,0 Z", SKIN_SH, 1),
          ("M -20,-150 C 0,-140 30,-138 46,-144 L 46,-130 C 30,-126 0,-128 -24,-138 Z", SKIN_SH, .5),
          ("M 40,-110 C 60,-80 60,-40 40,-10 L 70,-10 L 80,-100 Z", SKIN_SH, .55)]
    hi = [("M -20,-30 C -10,-60 10,-70 30,-60 C 20,-40 0,-28 -20,-30 Z", SKIN_HI, .6)]
    g = d.shaded(sil, SKIN, sh, hi, line=LINE, lw=2.4)
    g += ln("M -24,-36 C -4,-50 20,-56 40,-72", .4, 2.4, .4, op=.7) + ln("M -40,-96 C -20,-104 8,-104 30,-100", .4, 2.4, .4, op=.7)
    g += ln("M 36,-102 C 24,-80 22,-50 30,-20", .4, 2.4, .4, op=.7)
    for x0, y0, x1, y1 in [(-56, -180, -38, -184), (-34, -214, -14, -214), (-6, -228, 18, -228), (28, -214, 50, -210),
                            (-54, -158, -36, -160), (-34, -184, -12, -184), (-6, -196, 18, -196), (32, -186, 50, -182), (84, -134, 98, -122)]:
        g += ln(f"M {x0},{y0} Q {(x0 + x1) / 2},{y0 + 3} {x1},{y1}", .3, 1.8, .3, op=.7)
    return g

def point(d):
    """Side view, index finger pointing forward (+x), others curled, thumb resting on the middle finger."""
    sil = ("M 0,-30 C 30,-36 60,-36 84,-30 C 110,-28 140,-26 168,-24 C 182,-24 184,-8 170,-6 C 140,-6 114,-4 98,-2 "
           "C 104,8 106,22 98,32 C 90,42 72,46 58,42 C 50,54 34,58 22,52 C 12,46 4,36 0,30 Z")
    sh = [("M 0,10 C 30,16 60,20 100,10 L 110,60 L 0,60 Z", SKIN_SH, .9), ("M 96,-6 C 130,-4 160,-4 176,-8 L 180,4 L 96,4 Z", SKIN_SH, .6)]
    hi = [("M 20,-24 C 50,-30 80,-30 100,-24 C 80,-20 50,-20 20,-24 Z", SKIN_HI, .7), ("M 110,-22 C 130,-22 150,-22 166,-20 C 150,-16 130,-16 110,-22 Z", SKIN_HI, .6)]
    g = d.shaded(sil, SKIN, sh, hi, line=LINE, lw=2.4)
    g += ln("M 98,-2 C 92,10 88,24 80,36", .4, 2.2, .4) + ln("M 76,10 C 74,24 66,36 56,42", .4, 2.2, .4) + ln("M 128,-26 C 130,-18 130,-12 128,-6", .3, 1.6, .3, op=.6)
    g += nail(162, -18, 8, 4.5, 2) + ln("M 84,-30 C 88,-34 92,-34 96,-30", .3, 1.6, .3, op=.6)
    g += thumb(d, "M 14,-16 C 44,-8 70,-2 88,4 C 98,8 98,20 86,20 C 66,20 40,18 14,14 Z", "M 40,-8 C 60,-4 78,0 88,4 C 98,8 98,20 86,20 C 70,20 52,18 40,16",
               [("M 14,10 C 50,14 70,18 90,16 L 90,24 L 14,24 Z", SKIN_SH, .8)]) + nail(86, 10, 6, 4, 5)
    return g

def fist(d):
    """Side view fist, knuckles forward (+x), thumb wrapped across."""
    sil = ("M 0,-30 C 30,-38 60,-40 86,-34 C 100,-32 106,-20 102,-12 C 108,-8 110,4 104,10 C 108,16 108,28 100,32 "
           "C 102,40 96,48 86,48 C 66,52 46,54 30,50 C 16,46 6,38 0,30 Z")
    sh = [("M 0,14 C 30,22 70,24 108,6 L 110,60 L 0,60 Z", SKIN_SH, .9)]
    hi = [("M 20,-28 C 50,-34 80,-34 96,-26 C 80,-24 50,-22 20,-28 Z", SKIN_HI, .7)]
    g = d.shaded(sil, SKIN, sh, hi, line=LINE, lw=2.4)
    for y0, y1 in ((-12, -10), (10, 12), (32, 34)):
        g += ln(f"M 80,{y0} C 90,{y0 - 1} 98,{y1} 102,{y1}", .4, 2.2, .4)
    g += ln("M 84,-34 C 90,-28 92,-22 90,-16", .3, 1.6, .3, op=.6)
    g += thumb(d, "M 10,-16 C 44,-10 74,-4 90,2 C 100,6 98,18 88,18 C 66,16 40,12 10,10 Z", "M 40,-10 C 60,-6 78,-2 90,2 C 100,6 98,18 88,18 C 72,17 56,15 40,13",
               [("M 10,8 C 50,12 70,16 92,14 L 92,24 L 10,24 Z", SKIN_SH, .8)]) + nail(88, 9, 6, 4, 5)
    return g

def phone(d):
    """Holding a phone upright, screen toward Asha (we see the back and her fingers wrapping the edge)."""
    body = '<rect x="-40" y="-190" width="96" height="190" rx="14" fill="#2C2F38" stroke="#14161B" stroke-width="3"/><rect x="-30" y="-178" width="24" height="30" rx="7" fill="#1A1C22"/><circle cx="-18" cy="-170" r="5" fill="#3A3F4C"/><circle cx="-18" cy="-156" r="5" fill="#3A3F4C"/>'
    palm = ("M -30,40 C -36,10 -40,-30 -40,-60 C -36,-72 -30,-74 -24,-64 C -24,-80 -22,-96 -14,-98 C -4,-98 -2,-84 -4,-66 "
            "L 40,-66 C 52,-60 60,-40 58,-10 C 56,10 46,30 36,40 Z")
    g = body + d.shaded(palm, SKIN, [("M -30,40 C -36,10 -40,-30 -40,-60 L -26,-56 C -24,-20 -18,10 -10,40 Z", SKIN_SH, 1)],
                        [("M 10,-50 C 26,-46 40,-30 44,-10 C 32,-24 22,-36 10,-50 Z", SKIN_HI, .6)], line=LINE, lw=2.4)
    for y in (-150, -122, -94):     # fingertips curling round the left edge
        tip = f"M -40,{y} C -54,{y - 2} -58,{y + 18} -46,{y + 24} L -40,{y + 24} Z"
        g += d.shaded(tip, SKIN, [(f"M -60,{y + 10} L -40,{y + 10} L -40,{y + 30} L -60,{y + 30} Z", SKIN_SH, .7)], line=LINE, lw=2.2)
    g += thumb(d, "M 44,-60 C 52,-84 54,-104 54,-118 C 54,-132 40,-132 38,-120 C 36,-104 30,-88 14,-70 Z",
               "M 48,-76 C 52,-92 54,-106 54,-118 C 54,-132 40,-132 38,-120 C 36,-106 32,-94 26,-82",
               [("M 14,-70 C 30,-88 36,-104 38,-120 L 26,-120 L 4,-74 Z", SKIN_SH, .7)]) + nail(46, -122, 5, 7, 5)
    g += ln("M 0,-66 C 10,-58 24,-56 36,-62", .3, 1.8, .3, op=.6)
    return g

def _finger(path, w0, w1, fill=None):
    """a finger as a tapered, inked brush shape"""
    fill = fill or SKIN
    return taper(path, w0 + 5, w0 + 5, w1 + 5, peak=.2, fill=LINE) + taper(path, w0, w0, w1, peak=.2, fill=fill)

def present(d):
    """Side view, palm up, offered forward (+x): the explaining gesture. Fingers drawn separately and fanned."""
    g = ""
    for path, w, col in [("M 80,8 C 100,12 120,11 136,6", 21, SKIN_SH), ("M 84,0 C 108,3 132,1 152,-6", 23, SKIN_SH),
                         ("M 86,-8 C 112,-7 138,-12 160,-20", 24, SKIN), ("M 84,-17 C 108,-19 132,-25 150,-36", 23, SKIN)]:
        g += _finger(path, w, w * .8, col)
    g += nail(150, -35, 6, 4, -35) + nail(158, -19, 6, 4, -20)
    palm = "M 0,-26 C 30,-30 70,-30 100,-26 C 108,-10 106,8 96,18 C 60,22 30,20 0,12 Z"
    g += d.shaded(palm, SKIN, [("M 0,0 C 40,10 70,12 96,6 L 96,30 L 0,30 Z", SKIN_SH, .8)], [("M 20,-22 C 50,-26 76,-26 90,-22 C 70,-18 44,-18 20,-22 Z", SKIN_HI, .6)], line=LINE, lw=2.4)
    g += ln("M 60,-20 C 70,-10 76,0 80,10", .3, 1.8, .3, op=.6)
    g += thumb(d, "M 10,-28 C 40,-40 60,-56 76,-64 C 88,-68 94,-58 86,-50 C 74,-40 64,-30 56,-20 L 10,-14 Z",
               "M 36,-36 C 52,-46 64,-58 76,-64 C 88,-68 94,-58 86,-50 C 76,-42 66,-32 58,-22",
               [("M 56,-20 C 64,-30 74,-40 86,-50 L 94,-36 L 60,-10 Z", SKIN_SH, .7)]) + nail(84, -60, 6, 4, -40)
    return g

def phone(d):
    """Holding a phone upright, screen toward Asha: palm cradles the back, fingertips wrap the left edge,
    the little finger supports the base, the thumb steadies the right edge."""
    body = ('<rect x="-40" y="-196" width="96" height="190" rx="14" fill="#2C2F38" stroke="#14161B" stroke-width="3"/>'
            '<rect x="-30" y="-184" width="26" height="32" rx="8" fill="#1A1C22"/><circle cx="-17" cy="-175" r="5" fill="#3A3F4C"/><circle cx="-17" cy="-160" r="5" fill="#3A3F4C"/>'
            '<path d="M -36,-190 L -36,-12" stroke="#4A4F5C" stroke-width="2" opacity=".6"/>')
    g = body
    for y, ln_ in ((-150, 34), (-118, 36), (-86, 34)):      # index/middle/ring wrap round the left edge
        g += _finger(f"M -18,{y + 8} C -34,{y + 8} -46,{y + 2} -50,{y - 10}", 22, 19)
    g += nail(-52, -165, 4, 6, 10) + nail(-52, -133, 4, 6, 10)
    palm = "M -34,40 C -40,10 -44,-30 -42,-62 C -30,-72 30,-72 44,-62 C 58,-50 62,-20 58,6 C 54,24 46,36 36,44 Z"
    g += d.shaded(palm, SKIN, [("M -34,40 C -40,10 -44,-30 -42,-62 L -26,-60 C -26,-20 -20,10 -12,44 Z", SKIN_SH, 1)],
                  [("M 10,-50 C 26,-46 40,-30 44,-10 C 32,-24 22,-36 10,-50 Z", SKIN_HI, .6)], line=LINE, lw=2.4)
    g += thumb(d, "M 40,-60 C 54,-80 64,-104 66,-124 C 68,-138 54,-140 50,-128 C 46,-110 36,-90 16,-70 Z",
               "M 52,-74 C 60,-90 64,-108 66,-124 C 68,-138 54,-140 50,-128 C 46,-114 40,-100 32,-86",
               [("M 16,-70 C 36,-90 46,-110 50,-128 L 38,-128 L 6,-74 Z", SKIN_SH, .7)]) + nail(59, -128, 5, 7, 10)
    g += ln("M 0,-62 C 12,-54 26,-52 38,-58", .3, 1.8, .3, op=.6)
    return g

POSES5 = {'relaxed': (relaxed, 0, 0), 'open / wave': (open_palm, 0, 290), 'point': (point, -90, 30), 'fist': (fist, -60, 30),
          'phone': (phone, 0, 200), 'explaining': (present, -90, 40)}

if __name__ == '__main__':
    d = Doc(2000, 560, bg='#F2EBE0')
    out = []
    for i, (name, (fn, dx, dy)) in enumerate(POSES5.items()):
        x = 170 + i * 330
        out.append(f'<g transform="translate({x + dx},{90 + dy}) scale(1.25)">{fn(d)}</g>'
                   f'<text x="{x}" y="530" text-anchor="middle" font-family="Inter, sans-serif" font-size="26" fill="#4A3F36">{name}</text>')
    open('out/asha_hands5.svg', 'w').write(d.svg("".join(out)))
