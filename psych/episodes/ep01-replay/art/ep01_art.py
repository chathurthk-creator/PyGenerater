"""Episode 1 illustrations (static, layered). Uses only the locked Asha v7 / Kabir v2 drawings.

Each illustration is a 2880×1620 canvas (1.5× of 1080p, headroom for camera moves) exported as up to three
transparent PNG layers for parallax: bg (environment), ch (characters), fg (foreground props / lighting).
Run: python ep01_art.py [IL01 IL02 ...]   → psych/remotion/public/ep01/<ID>/{bg,ch,fg}.png + <ID>.svg sources
"""
import base64, os, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = ROOT / 'psych' / 'art'
sys.path.insert(0, str(ART / 'tools')); sys.path.insert(0, str(ART))
os.chdir(ART)
import brush
from brush import Doc, taper
import asha_q, asha_body, asha_views
import kabir, kabir_views
from asha_q import head_q as a_head_q
from asha_views import head_front as a_head_front, body_side as a_body_side, body_back as a_body_back, mirror
from asha_body import body_q as a_body_q
from hands5 import phone as a_phone, relaxed as a_relaxed
from asha_q import SKIN, SKIN_SH, LINE
from asha_body import KURTI, KURTI_SH, CLOTH_LN, TRIM, bangles

W, H = 2880, 1620
OUT = ROOT / 'psych' / 'remotion' / 'public' / 'ep01'
SRC = HERE / 'svg'

# ───────────────────────── helpers ─────────────────────────
def defs(d):
    d.defs.append('''
<filter id="gNight" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0.52 0 0 0 0.02  0 0.56 0 0 0.03  0 0 0.70 0 0.09  0 0 0 1 0"/></filter>
<filter id="gDim" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0.40 0 0 0 0.01  0 0.42 0 0 0.02  0 0 0.52 0 0.05  0 0 0 1 0"/></filter>
<filter id="gWarm" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="1.02 0 0 0 0.02  0 0.96 0 0 0.01  0 0 0.84 0 0  0 0 0 1 0"/></filter>
<filter id="gMorning" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="1.03 0 0 0 0.02  0 1.01 0 0 0.02  0 0 0.97 0 0.03  0 0 0 1 0"/></filter>
<filter id="toWhite"><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 0"/></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="blur14"><feGaussianBlur stdDeviation="14"/></filter>
<filter id="blur30"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="soft3"><feGaussianBlur stdDeviation="3"/></filter>
''')

def glow(cx, cy, r, col, op, gid):
    return (f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient><rect x="0" y="0" width="{W}" height="{H}" fill="url(#{gid})"/>')

def lit_char(d, cid, body, grade, lights=()):
    """character group with a colour grade + light glows masked to the character's own silhouette"""
    d.defs.append(f'<g id="{cid}">{body}</g><mask id="{cid}m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><use href="#{cid}" filter="url(#toWhite)"/></mask>')
    g = f'<g filter="url(#{grade})"><use href="#{cid}"/></g>'
    if lights:
        g += f'<g mask="url(#{cid}m)">' + "".join(glow(*l, gid=f"{cid}L{i}") for i, l in enumerate(lights)) + '</g>'
    return g

def strip_layers(svg, names):
    for n in names:
        svg = re.sub(rf'<g inkscape:groupmode="layer" inkscape:label="{n}" id="{n}"[^>]*>.*?</g>', '', svg, flags=re.S)
    return svg

def T(x, y, s, size, fill, w=600, anchor='middle', extra=''):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter, sans-serif" font-weight="{w}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'

# ───────────────────────── environments ─────────────────────────
def bedroom_night(d, wide=True):
    g = []
    g.append(f'<linearGradient id="bnWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#171B2B"/><stop offset="1" stop-color="#262B3F"/></linearGradient>'
             f'<rect width="{W}" height="1320" fill="url(#bnWall)"/>')
    g.append(glow(560, 860, 820, '#FFB25E', .30, 'bnLamp'))
    # window, night city, moon
    g.append('<rect x="1690" y="210" width="820" height="800" rx="8" fill="#2A3044"/>'
             '<linearGradient id="bnSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#121C38"/><stop offset="1" stop-color="#34466F"/></linearGradient>'
             '<rect x="1720" y="240" width="760" height="740" fill="url(#bnSky)"/>')
    g.append(glow(2290, 380, 220, '#F5ECD2', .35, 'bnMoonG') + '<circle cx="2290" cy="380" r="48" fill="#F4EDD8"/><circle cx="2272" cy="368" r="9" fill="#E2D9BE"/><circle cx="2304" cy="398" r="6" fill="#E2D9BE"/>')
    bx = [(1720, 120, 300), (1830, 90, 220), (1910, 140, 360), (2040, 110, 260), (2140, 130, 330), (2260, 100, 240), (2350, 130, 300)]
    for i, (x, w, h) in enumerate(bx):
        y = 980 - h
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#1A2238"/>')
        for r in range(3, h - 20, 34):
            for c in range(12, w - 14, 26):
                if (r * 7 + c * 3 + i * 11) % 5 in (0, 2):
                    g.append(f'<rect x="{x + c}" y="{y + r}" width="9" height="13" fill="#F2C46E" opacity="{.55 + ((r + c) % 3) * .15:.2f}"/>')
    g.append('<path d="M 2100,240 L 2100,980 M 1720,610 L 2480,610" stroke="#2A3044" stroke-width="18"/>'
             '<rect x="1670" y="990" width="860" height="34" rx="6" fill="#343A50"/>')
    # curtains with folds
    for x0, x1 in ((1560, 1770), (2430, 2650)):
        cur = f"M {x0},170 L {x1},170 C {x1 - 10},500 {x1 + 14},900 {x1 - 6},1250 L {x0 + 10},1250 C {x0 - 10},900 {x0 + 12},500 {x0},170 Z"
        g.append(d.shaded(cur, '#36405E', [(f"M {x0},170 L {x0 + 70},170 L {x0 + 60},1250 L {x0},1250 Z", '#000', .25)], line='#141827', lw=2.4))
        for k in range(1, 5):
            x = x0 + (x1 - x0) * k / 5
            g.append(taper(f"M {x},180 C {x - 8},500 {x + 10},900 {x - 4},1240", .5, 5, 1, fill='#232A41', opacity=.8))
    g.append('<rect x="1520" y="160" width="1170" height="16" rx="8" fill="#5A4A3A"/>')
    # picture frames and a shelf
    g.append('<rect x="1080" y="300" width="250" height="190" rx="4" fill="#3B3226" stroke="#121520" stroke-width="4"/><rect x="1100" y="320" width="210" height="150" fill="#4A5878"/>'
             '<path d="M 1100,470 L 1170,390 L 1220,440 L 1260,400 L 1310,470 Z" fill="#33405E"/>'
             '<rect x="1380" y="360" width="140" height="180" rx="4" fill="#3B3226" stroke="#121520" stroke-width="4"/><rect x="1396" y="376" width="108" height="148" fill="#6A5A48"/>')
    # floor
    g.append('<rect y="1300" width="2880" height="320" fill="#241C1A"/>' + "".join(f'<path d="M 0,{1320 + i * 46} L 2880,{1320 + i * 46}" stroke="#1A1413" stroke-width="3"/>' for i in range(7)))
    g.append('<ellipse cx="1650" cy="1470" rx="980" ry="110" fill="#3A3550" opacity=".9"/><ellipse cx="1650" cy="1470" rx="900" ry="90" fill="none" stroke="#4A4565" stroke-width="10" stroke-dasharray="30 18"/>')
    # nightstand + lamp + clock + glass
    g.append(d.shaded("M 360,1000 L 780,1000 L 780,1380 L 360,1380 Z", '#4C3427', [("M 360,1000 L 440,1000 L 440,1380 L 360,1380 Z", '#000', .3)], line='#1A110C', lw=3)
             + '<rect x="390" y="1080" width="360" height="110" rx="6" fill="#43301F" stroke="#1A110C" stroke-width="3"/><circle cx="570" cy="1135" r="10" fill="#C9A060"/>'
             + '<rect x="340" y="980" width="460" height="30" rx="6" fill="#5C4030" stroke="#1A110C" stroke-width="3"/>')
    g.append('<path d="M 520,980 L 600,980 L 590,940 L 530,940 Z" fill="#7A6A5A"/><rect x="553" y="840" width="14" height="110" fill="#8A7A66"/>'
             + glow(560, 790, 300, '#FFC277', .45, 'bnShadeG')
             + '<path d="M 440,860 L 680,860 L 630,700 L 490,700 Z" fill="#F0B866" stroke="#7A4A20" stroke-width="3"/><path d="M 440,860 L 680,860 L 672,836 L 448,836 Z" fill="#E09A48"/>')
    g.append('<rect x="640" y="920" width="130" height="64" rx="10" fill="#15161C" stroke="#05060A" stroke-width="3"/>'
             + T(705, 968, '2:07', 40, '#FF7A4A', 700, extra='style="letter-spacing:2px"'))
    g.append('<path d="M 410,920 L 470,920 L 464,984 L 416,984 Z" fill="#9FB6D6" opacity=".55" stroke="#C9D8EE" stroke-width="2"/><rect x="416" y="950" width="48" height="32" fill="#7F9BC0" opacity=".6"/>')
    # bed (side-on; headboard at the left)
    g.append(d.shaded("M 790,640 C 790,610 810,600 840,600 L 900,600 C 930,600 940,620 940,650 L 940,1290 L 790,1290 Z", '#4A3226', [("M 790,640 L 830,640 L 830,1290 L 790,1290 Z", '#000', .3)], line='#160F0B', lw=3)
             + '<rect x="900" y="1150" width="1700" height="130" rx="10" fill="#3E2B21" stroke="#160F0B" stroke-width="3"/><rect x="930" y="1280" width="40" height="60" fill="#2E1F17"/><rect x="2530" y="1280" width="40" height="60" fill="#2E1F17"/>'
             + '<rect x="930" y="1050" width="1660" height="120" rx="26" fill="#7B8199"/>')
    return "".join(g)

def blanket(d, top, fill='#566690', shade='#3C4A72', hi='#7384AE'):
    body = top + " L 2600,1060 C 2610,1120 2600,1190 2590,1230 L 950,1230 C 940,1180 944,1120 960,1080 Z"
    g = d.shaded(body, fill, [("M 940,1150 L 2620,1150 L 2620,1240 L 940,1240 Z", shade, .9), ("M 2000,900 C 2100,1000 2150,1100 2140,1230 L 2300,1230 L 2240,900 Z", shade, .5)],
                 [("M 1300,900 C 1500,880 1700,930 1880,900 C 1700,950 1500,930 1300,940 Z", hi, .6)], line='#1C2338', lw=3)
    g += "".join(taper(p, .5, w, .5, fill=shade, opacity=.9) for p, w in [("M 1450,980 C 1480,1060 1500,1140 1490,1220", 4), ("M 1780,960 C 1830,1040 1850,1120 1840,1220", 4),
                                                                         ("M 2250,980 C 2290,1060 2310,1140 2300,1220", 3.5), ("M 1150,1110 C 1300,1130 1500,1130 1700,1120", 3)])
    return g

def cafe_interior(d, blur=False):
    g = []
    g.append('<linearGradient id="cfWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A4E34"/><stop offset=".55" stop-color="#B07A50"/><stop offset="1" stop-color="#8A5A3C"/></linearGradient>'
             f'<rect width="{W}" height="{H}" fill="url(#cfWall)"/>')
    g.append('<rect y="1060" width="2880" height="560" fill="#4E3324"/>' + "".join(f'<rect x="{x}" y="1060" width="6" height="560" fill="#3A251A"/>' for x in range(0, 2880, 160))
             + '<rect y="1046" width="2880" height="22" fill="#6A4630"/>')
    # floor (checker tiles in gentle perspective)
    g.append('<path d="M 0,1410 L 2880,1410 L 2880,1620 L 0,1620 Z" fill="#5A3E2C"/><rect y="1404" width="2880" height="14" fill="#3A2618"/>'
             + "".join(f'<path d="M {x},1418 L {x * 1.25 - 360},1620" stroke="#4A3022" stroke-width="4"/>' for x in range(0, 2880, 180))
             + "".join(f'<path d="M 0,{y} L 2880,{y}" stroke="#4A3022" stroke-width="4"/>' for y in (1460, 1520, 1590)))
    # window to the night street
    g.append('<rect x="120" y="230" width="820" height="760" rx="6" fill="#3A2618"/>'
             '<linearGradient id="cfNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1C2440"/><stop offset="1" stop-color="#3B4870"/></linearGradient>'
             '<rect x="150" y="260" width="760" height="700" fill="url(#cfNight)"/>')
    for i, (x, y, r, c) in enumerate([(260, 820, 40, '#F5C878'), (420, 760, 26, '#F0A860'), (640, 840, 50, '#F5D490'), (780, 700, 22, '#C8D8F0'), (330, 640, 18, '#F0B870'),
                                      (560, 620, 30, '#F5C878'), (860, 860, 34, '#F0A860'), (500, 900, 22, '#FFD9A0')]):
        g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".55" filter="url(#blur8)"/>')
    g.append('<path d="M 530,260 L 530,960 M 150,600 L 910,600" stroke="#3A2618" stroke-width="16"/>'
             + T(530, 470, 'THE CORNER CUP', 46, '#F3D9A8', 700, extra='opacity=".35" transform="scale(-1,1) translate(-1060,0)" style="letter-spacing:6px"'))
    # shelves with jars, cups and plants
    for y in (420, 640, 860):
        g.append(f'<rect x="1880" y="{y}" width="840" height="20" rx="4" fill="#5A3A26" stroke="#2A1A10" stroke-width="3"/>')
        for k, x in enumerate(range(1910, 2700, 110)):
            kind = (k + y // 220) % 4
            if kind == 0:
                g.append(f'<rect x="{x}" y="{y - 90}" width="62" height="90" rx="10" fill="#C8B49A" opacity=".85" stroke="#5A4630" stroke-width="3"/><rect x="{x + 4}" y="{y - 50}" width="54" height="46" fill="#6A4A2A"/>')
            elif kind == 1:
                g.append(f'<path d="M {x},{y - 60} L {x + 60},{y - 60} L {x + 54},{y} L {x + 6},{y} Z" fill="#E8DCC8" stroke="#5A4630" stroke-width="3"/><path d="M {x + 60},{y - 46} q 18,6 0,26" stroke="#5A4630" stroke-width="5" fill="none"/>')
            elif kind == 2:
                g.append(f'<path d="M {x + 6},{y} L {x + 54},{y} L {x + 50},{y - 44} L {x + 10},{y - 44} Z" fill="#9A5A3A" stroke="#3A2010" stroke-width="3"/>'
                         + "".join(f'<path d="M {x + 30},{y - 44} q {dx},-50 {dx * 2},-70" stroke="#4E7A4A" stroke-width="8" fill="none" stroke-linecap="round"/>' for dx in (-14, -4, 8, 16)))
            else:
                g.append(f'<rect x="{x}" y="{y - 110}" width="24" height="110" fill="#7A4A3A"/><rect x="{x + 26}" y="{y - 96}" width="22" height="96" fill="#4A5A7A"/><rect x="{x + 50}" y="{y - 120}" width="20" height="120" fill="#A08050"/>')
    # framed art on the back wall
    g.append('<rect x="1180" y="300" width="300" height="220" rx="4" fill="#3A2416" stroke="#1E120A" stroke-width="5"/><rect x="1200" y="320" width="260" height="180" fill="#E0B878"/>'
             '<circle cx="1290" cy="400" r="40" fill="#C86A3A"/><path d="M 1200,500 C 1260,440 1340,470 1460,420 L 1460,500 Z" fill="#7A8A5A"/>')
    # pendant lamps + string lights
    for x in (720, 1440, 2160):
        g.append(f'<path d="M {x},0 L {x},250" stroke="#2A1A10" stroke-width="5"/>' + glow(x, 330, 520, '#FFC27A', .38, f'cfP{x}')
                 + f'<path d="M {x - 90},330 L {x + 90},330 L {x + 40},250 L {x - 40},250 Z" fill="#2F4A3C" stroke="#14201A" stroke-width="3"/><ellipse cx="{x}" cy="334" rx="46" ry="12" fill="#FFE6B0"/>')
    pts = [(i * 120, 120 + 40 * ((i % 6) - 3) ** 2 / 9) for i in range(25)]
    g.append('<path d="M ' + " L ".join(f"{x},{y:.0f}" for x, y in pts) + '" stroke="#2A1A10" stroke-width="3" fill="none"/>'
             + "".join(f'<circle cx="{x}" cy="{y + 14:.0f}" r="9" fill="#FFE2A0"/><circle cx="{x}" cy="{y + 14:.0f}" r="22" fill="#FFD27A" opacity=".25"/>' for x, y in pts[1::2]))
    body = "".join(g)
    return f'<g filter="url(#blur14)">{body}</g>' if blur else body

def cafe_table(d, cx=1440, y=1250, rx=700):
    g = (f'<ellipse cx="{cx}" cy="{y + 40}" rx="{rx}" ry="90" fill="#4A2E1E"/><ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="90" fill="#8A5A3A" stroke="#2E1A0E" stroke-width="4"/>'
         f'<ellipse cx="{cx - 120}" cy="{y - 20}" rx="{rx * .55}" ry="40" fill="#A06C46" opacity=".6"/>'
         f'<rect x="{cx - 50}" y="{y + 100}" width="100" height="420" fill="#3A2416"/>')
    for mx, col in ((cx - 260, '#E8DCC8'), (cx + 230, '#3F6B7A')):
        g += (f'<path d="M {mx - 44},{y - 90} L {mx + 44},{y - 90} L {mx + 36},{y - 10} C {mx + 30},{y} {mx - 30},{y} {mx - 36},{y - 10} Z" fill="{col}" stroke="#2A1A10" stroke-width="4"/>'
              f'<path d="M {mx + 42},{y - 76} q 30,6 26,30 q -4,18 -32,18" stroke="#2A1A10" stroke-width="5" fill="none"/><ellipse cx="{mx}" cy="{y - 90}" rx="44" ry="9" fill="#5A3420"/>'
              + "".join(taper(f"M {mx + dx},{y - 110} C {mx + dx - 14},{y - 150} {mx + dx + 14},{y - 180} {mx + dx},{y - 220}", .2, 4, .2, fill='#FFF4E0', opacity=.35) for dx in (-12, 10)))
    g += f'<ellipse cx="{cx}" cy="{y - 4}" rx="90" ry="22" fill="#F2EBE0" stroke="#2A1A10" stroke-width="3"/><path d="M {cx - 40},{y - 14} C {cx - 20},{y - 40} {cx + 20},{y - 40} {cx + 40},{y - 14} Z" fill="#C88A48" stroke="#5A3418" stroke-width="3"/>'
    return g

def cafe_chair_back(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><path d="M -40,0 C -46,-200 -50,-360 -44,-520 M 60,0 C 56,-200 54,-360 58,-520" stroke="#5A3A24" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<path d="M -46,-400 C 0,-410 30,-410 58,-400 M -46,-300 C 0,-310 30,-310 58,-300" stroke="#6A4630" stroke-width="16" fill="none"/></g>')

# ───────────────────────── illustrations ─────────────────────────
def asha_lying(d, E, hand='phone'):
    """Asha lying on her side facing us, head on the pillow (approved front head, rotated), body under the blanket."""
    g = '<path d="M 900,930 C 900,900 930,890 980,890 L 1290,896 C 1330,898 1340,930 1336,980 L 1330,1060 L 900,1060 Z" fill="#B9BFD0" stroke="#1C2338" stroke-width="3"/>'
    g += taper("M 940,1000 C 1050,1010 1200,1010 1320,1000", .5, 4, .5, fill='#8E95AC', opacity=.8)
    head = a_head_front(d, E)
    g += f'<g transform="translate(1120,935) rotate(-78) scale(.62)">{head}</g>'
    g += blanket(d, "M 1230,980 C 1250,900 1330,860 1420,872 C 1520,884 1600,930 1700,940 C 1800,950 1880,880 1980,880 C 2100,882 2160,940 2260,950 C 2380,962 2480,980 2600,1000")
    if hand == 'phone':
        g += (f'<path d="M 1330,1060 L 1430,1030 L 1440,1070 L 1340,1100 Z" fill="{KURTI}" stroke="{CLOTH_LN}" stroke-width="3"/>'
              + f'<g transform="translate(1440,1046) rotate(-100) scale(.68)">{a_phone(d)}</g>')
    else:
        g += f'<g transform="translate(1330,940) rotate(-70) scale(.5)">{a_relaxed(d)}</g>' + bangles(1325, 940, 14)
    return g

def il01(d):    # night bedroom, Asha awake in bed
    brush.K[0] = 1.5
    ch = lit_char(d, 'c01', asha_lying(d, {'brow': .15, 'tilt': .45, 'lid': .25, 'gaze': (.3, .5), 'mouth': 'worried'}), 'gNight',
                  [(1300, 960, 420, '#A8C6FF', .55), (600, 860, 900, '#FFB25E', .18)])
    fg = glow(1460, 990, 260, '#BFD8FF', .28, 'p01')
    return {'bg': bedroom_night(d), 'ch': ch, 'fg': fg}

def il02(d):    # bedside clock macro
    g = [f'<rect width="{W}" height="{H}" fill="#14161F"/>', glow(700, 300, 1200, '#FFB25E', .25, 'c2a')]
    for x, y, r in [(2200, 300, 90), (2450, 520, 60), (2000, 620, 70), (2600, 240, 40), (1800, 360, 50)]:
        g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F2C46E" opacity=".35" filter="url(#blur30)"/>')
    g.append('<path d="M 0,1080 L 2880,980 L 2880,1620 L 0,1620 Z" fill="#4C3427"/><path d="M 0,1080 L 2880,980 L 2880,1010 L 0,1112 Z" fill="#6A4A34"/>'
             + "".join(f'<path d="M 0,{1150 + i * 70} L 2880,{1050 + i * 70}" stroke="#3E2A1F" stroke-width="3"/>' for i in range(7)))
    g.append('<path d="M 900,520 L 1980,500 L 2000,1030 L 880,1060 Z" fill="#101116" stroke="#000" stroke-width="6"/><path d="M 940,560 L 1940,542 L 1956,990 L 924,1016 Z" fill="#1A0D0A"/>'
             + glow(1440, 780, 700, '#FF6A3A', .22, 'c2b')
             + T(1440, 900, '2:07', 360, '#FF7A4A', 700, extra='transform="rotate(-1,1440,800)" style="letter-spacing:12px"')
             + T(1440, 900, '2:07', 360, '#FF7A4A', 700, extra='transform="rotate(-1,1440,800)" filter="url(#blur14)" opacity=".7" style="letter-spacing:12px"')
             + T(1880, 600, 'AM', 50, '#FF7A4A', 700, extra='opacity=".7"'))
    g.append('<path d="M 300,560 L 620,560 L 600,1110 L 320,1110 Z" fill="#9FB6D6" opacity=".4" stroke="#DCE6F4" stroke-width="4"/><path d="M 326,800 L 596,800 L 600,1110 L 320,1110 Z" fill="#7F9BC0" opacity=".5"/>'
             '<path d="M 340,600 L 360,1080" stroke="#FFFFFF" stroke-width="10" opacity=".25"/>')
    g.append('<path d="M 2160,1110 L 2700,1080 L 2720,1150 L 2180,1182 Z" fill="#20232C" stroke="#05060A" stroke-width="4"/>')
    return {'bg': "".join(g)}

def il03(d):    # café exterior at dusk, two silhouettes inside
    g = ['<linearGradient id="exSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A2E5A"/><stop offset="1" stop-color="#8A6A8A"/></linearGradient>'
         f'<rect width="{W}" height="{H}" fill="url(#exSky)"/>']
    g.append('<rect x="0" y="120" width="560" height="1200" fill="#3A3048"/><rect x="2380" y="80" width="500" height="1240" fill="#3A3048"/>'
             + "".join(f'<rect x="{x}" y="{y}" width="60" height="80" fill="{c}" opacity=".85"/>' for x, y, c in [(80, 260, '#F5C878'), (240, 260, '#2A2440'), (400, 400, '#F0B060'), (80, 560, '#2A2440'), (2460, 220, '#F5C878'), (2660, 420, '#F0B060'), (2460, 620, '#2A2440')]))
    g.append('<rect x="560" y="160" width="1820" height="1160" fill="#5E4A44"/>' + "".join(f'<path d="M 560,{y} L 2380,{y}" stroke="#4E3C38" stroke-width="3"/>' for y in range(200, 1320, 60)))
    g.append('<rect x="760" y="560" width="1420" height="620" rx="6" fill="#2A1A12"/>' + glow(1470, 880, 900, '#FFC070', .9, 'exIn')
             + '<rect x="790" y="590" width="1360" height="560" fill="#F0B06A" opacity=".55"/>')
    g.append('<path d="M 1220,1150 C 1200,1000 1230,900 1290,880 C 1270,840 1280,800 1320,790 C 1360,786 1376,820 1366,860 C 1400,880 1420,960 1410,1150 Z" fill="#3A2214" opacity=".9"/>'
             '<path d="M 1560,1150 C 1550,1000 1580,900 1640,876 C 1620,830 1640,790 1680,786 C 1724,786 1736,830 1720,870 C 1760,900 1780,980 1770,1150 Z" fill="#3A2214" opacity=".9"/>'
             '<ellipse cx="1500" cy="1040" rx="260" ry="30" fill="#4A2A18"/>')
    g.append('<path d="M 1470,590 L 1470,1150 M 790,860 L 2150,860" stroke="#2A1A12" stroke-width="14"/>')
    g.append('<path d="M 700,440 L 2240,440 L 2300,560 L 640,560 Z" fill="#2F5A4A" stroke="#14201A" stroke-width="4"/>' + "".join(f'<path d="M {700 + i * 110},440 L {660 + i * 118},560" stroke="#F0E4C8" stroke-width="30" opacity=".85"/>' for i in range(0, 15, 2))
             + '<rect x="1060" y="250" width="820" height="140" rx="12" fill="#2A1A12" stroke="#C99A5A" stroke-width="6"/>' + T(1470, 345, 'THE CORNER CUP', 74, '#F3D9A8', 700, extra='style="letter-spacing:8px"'))
    pts = [(560 + i * 76, 470 + 26 * ((i % 8) - 4) ** 2 / 16) for i in range(25)]
    g.append('<path d="M ' + " L ".join(f"{x},{y:.0f}" for x, y in pts) + '" stroke="#1A1210" stroke-width="3" fill="none"/>' + "".join(f'<circle cx="{x}" cy="{y + 10:.0f}" r="8" fill="#FFE2A0"/><circle cx="{x}" cy="{y + 10:.0f}" r="22" fill="#FFD27A" opacity=".3"/>' for x, y in pts))
    g.append('<rect y="1320" width="2880" height="300" fill="#3A3442"/><rect y="1316" width="2880" height="16" fill="#5A5262"/>' + "".join(f'<path d="M {x},1330 L {x - 60},1620" stroke="#2E2836" stroke-width="4"/>' for x in range(100, 2880, 260)))
    g.append('<path d="M 2290,1320 L 2290,500" stroke="#20202A" stroke-width="22"/><path d="M 2290,520 C 2250,480 2200,480 2170,500" stroke="#20202A" stroke-width="14" fill="none"/>' + glow(2170, 540, 300, '#FFD890', .6, 'exLamp') + '<path d="M 2130,500 L 2210,500 L 2196,540 L 2144,540 Z" fill="#FFE6B0"/>')
    fg = ('<path d="M 600,1320 L 720,1320 L 700,1180 L 620,1180 Z" fill="#7A4A30" stroke="#2A1A10" stroke-width="4"/>' + "".join(f'<path d="M 660,1180 q {dx},-80 {dx * 2},-130" stroke="#3E6A3E" stroke-width="16" fill="none" stroke-linecap="round"/>' for dx in (-30, -10, 10, 30))
          + '<path d="M 2200,1320 L 2320,1320 L 2300,1180 L 2220,1180 Z" fill="#7A4A30" stroke="#2A1A10" stroke-width="4"/>' + "".join(f'<path d="M 2260,1180 q {dx},-80 {dx * 2},-130" stroke="#3E6A3E" stroke-width="16" fill="none" stroke-linecap="round"/>' for dx in (-30, -10, 10, 30)))
    return {'bg': "".join(g), 'fg': fg}

def asha_seated_side(d, E):
    svg = a_body_side(d, E, sit=True)
    return strip_layers(svg, ['bed'])

def il04(d, Ea=None, Ek=None):    # café two-shot
    brush.K[0] = 1.6
    Ea = Ea or {'mouth': 'smile', 'brow': .2, 'lid': .15}
    Ek = Ek or {'brow': .35, 'closed': 'happy', 'mouth': 'laugh'}
    asha = cafe_chair_back(-130, 1300, 2.0) + asha_seated_side(d, Ea)
    kab = kabir.body_q(d, Ek, 'sit')
    ch = lit_char(d, 'c04a', f'<g transform="translate(860,700) scale(.44)">{asha}</g>', 'gWarm', [(1440, 300, 1300, '#FFD08A', .18)])
    ch += lit_char(d, 'c04k', f'<g transform="translate(2050,690) scale(-.44,.44)">{kab}</g>', 'gWarm', [(1440, 300, 1300, '#FFD08A', .18)])
    return {'bg': cafe_interior(d), 'ch': ch, 'fg': cafe_table(d)}

def closeup(d, who, E, pose='stand', bg_blur=True, x=1440, y=420, s=1.05, mirror_=False, grade='gWarm', env='cafe'):
    brush.K[0] = 1.15
    body = a_body_q(d, E, pose) if who == 'asha' else kabir.body_q(d, E, pose)
    tr = f'translate({x},{y}) scale({-s if mirror_ else s},{s})'
    lights = [(1440, 200, 1500, '#FFD08A', .16)] if env == 'cafe' else [(x + 300, y + 400, 900, '#A8C6FF', .25)]
    ch = lit_char(d, f'cu{who}{abs(hash(str(E))) % 9999}', f'<g transform="{tr}">{body}</g>', grade, lights)
    bg = cafe_interior(d, blur=True) if env == 'cafe' else f'<g filter="url(#blur14)">{bedroom_night(d)}</g>'
    return {'bg': bg, 'ch': ch}

def il05(d):  return closeup(d, 'asha', {'brow': .45, 'mouth': 'laugh', 'lid': 0, 'cheek': .2}, x=1500, y=360)              # the sentence: eager, a little too quick
def il06(d):  return closeup(d, 'kabir', {'brow': .1, 'lid': .45, 'gaze': (-.3, .8), 'mouth': 'neutral'}, x=1380, y=330, mirror_=True)   # the pause
def il09(d):  return closeup(d, 'kabir', {'brow': .4, 'mouth': 'talk'}, pose='talk', x=1560, y=300, s=.95, mirror_=True)    # telling the story with his hands
def il10(d):  return closeup(d, 'asha', {'brow': .35, 'closed': 'happy', 'mouth': 'laugh', 'blush': .25}, x=1400, y=360)  # laughing
def il11(d):  return closeup(d, 'kabir', {'asym': .5, 'gaze': (.6, -.6), 'lid': .2, 'mouth': 'confused'}, x=1380, y=330, mirror_=True)  # thinking of leaving his job
def il12(d):  return closeup(d, 'kabir', {'brow': .3, 'cheek': .8, 'lid': .22, 'mouth': 'grin'}, x=1380, y=330, mirror_=True)  # "Yeah, that's fair" (laughs)

def il07(d):  # Asha on the bed edge, 2 AM
    brush.K[0] = 1.6
    body = a_body_side(d, {'brow': .15, 'tilt': .5, 'lid': .35, 'gaze': (0, .6), 'mouth': 'worried'}, sit=True)
    body = strip_layers(body, ['bed'])
    ch = lit_char(d, 'c07', f'<g transform="translate(1180,560) scale(.5)">{body}</g>', 'gNight', [(2100, 600, 900, '#9DB8F0', .22), (560, 860, 900, '#FFB25E', .2)])
    bed = blanket(d, "M 960,1060 C 1100,1040 1300,1050 1500,1046 C 1800,1040 2200,1050 2600,1060")
    return {'bg': bedroom_night(d) + f'<g filter="url(#gNight)">{bed}</g>', 'ch': ch}

def il08(d):  # title art
    g = ['<linearGradient id="tSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1428"/><stop offset="1" stop-color="#26355C"/></linearGradient>'
         f'<rect width="{W}" height="{H}" fill="url(#tSky)"/>', glow(2050, 520, 700, '#F5ECD2', .25, 'tm'), '<circle cx="2050" cy="520" r="120" fill="#F4EDD8"/>',
         '<circle cx="2010" cy="490" r="20" fill="#E2D9BE"/><circle cx="2090" cy="560" r="14" fill="#E2D9BE"/>']
    for i, (x, w, h) in enumerate([(0, 300, 420), (280, 200, 300), (460, 340, 520), (780, 220, 360), (980, 300, 460), (1260, 260, 300), (1500, 380, 560), (1860, 240, 340), (2080, 320, 480), (2380, 260, 380), (2620, 260, 520)]):
        y = 1620 - h
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#141A2E"/>')
        for r in range(30, h - 20, 46):
            for c in range(20, w - 20, 40):
                if (r * 5 + c * 7 + i * 13) % 6 in (0, 3):
                    g.append(f'<rect x="{x + c}" y="{y + r}" width="14" height="20" fill="#F2C46E" opacity=".7"/>')
    g.append(f'<rect width="{W}" height="{H}" fill="#000" opacity=".25"/>')
    return {'bg': "".join(g)}

def il14(d):  # in bed, hand on chest (the body reacts)
    brush.K[0] = 1.5
    ch = lit_char(d, 'c14', asha_lying(d, {'brow': .2, 'tilt': .6, 'lid': .15, 'gaze': (0, 0), 'mouth': 'worried', 'blush': .4}, hand='chest'), 'gNight',
                  [(1200, 900, 500, '#A8C6FF', .35), (600, 860, 900, '#FFB25E', .18)])
    return {'bg': bedroom_night(d), 'ch': ch}

def il15(d):  # the edit room
    brush.K[0] = 1.3
    g = [f'<rect width="{W}" height="{H}" fill="#0B0D14"/>', glow(1800, 640, 1300, '#6A8AC8', .28, 'erG')]
    frame = OUT / 'IL04' / 'composite.jpg'
    img = ''
    if frame.exists():
        img = f'<image href="data:image/jpeg;base64,{base64.b64encode(frame.read_bytes()).decode()}" x="1260" y="300" width="1080" height="608" preserveAspectRatio="xMidYMid slice" opacity=".92"/>'
    g.append('<rect x="1220" y="260" width="1160" height="690" rx="18" fill="#05060A" stroke="#2A2E3A" stroke-width="8"/>' + img
             + '<rect x="1260" y="860" width="1080" height="48" fill="#000" opacity=".55"/><rect x="1290" y="880" width="1020" height="8" rx="4" fill="#3A3F4E"/><rect x="1290" y="880" width="640" height="8" rx="4" fill="#E2574C"/><circle cx="1930" cy="884" r="16" fill="#F2EBE0"/>'
             + '<path d="M 1760,950 L 1840,950 L 1860,1080 L 1740,1080 Z" fill="#14161E"/>')
    g.append('<path d="M 0,1150 L 2880,1110 L 2880,1620 L 0,1620 Z" fill="#1A1A22"/><path d="M 0,1150 L 2880,1110 L 2880,1130 L 0,1172 Z" fill="#2E3240"/>' + glow(1800, 1140, 900, '#8AA8E0', .2, 'erDesk'))
    g.append('<path d="M 1960,1120 L 2160,1116 L 2170,1170 L 1950,1176 Z" fill="#20232C" stroke="#05060A" stroke-width="3"/>'
             '<path d="M 2300,1060 L 2360,1060 L 2354,1130 L 2306,1130 Z" fill="#E8DCC8" opacity=".5"/>')
    back = a_body_back(d, {})
    ch = lit_char(d, 'c15', f'<g transform="translate(820,560) scale(.62)">{back}</g>', 'gDim', [(1800, 600, 900, '#9DB8F0', .45)])
    return {'bg': "".join(g), 'ch': ch}

ILL = {'IL01': il01, 'IL02': il02, 'IL03': il03, 'IL04': il04, 'IL05': il05, 'IL06': il06, 'IL07': il07, 'IL08': il08,
       'IL09': il09, 'IL10': il10, 'IL11': il11, 'IL12': il12, 'IL14': il14, 'IL15': il15}

def build(ID):
    d = Doc(W, H); defs(d)
    layers = ILL[ID](d)
    out = OUT / ID; out.mkdir(parents=True, exist_ok=True); SRC.mkdir(exist_ok=True)
    full = "".join(d.layer(k, layers[k]) for k in ('bg', 'ch', 'fg') if k in layers)
    (SRC / f'{ID}.svg').write_text(d.svg(full))           # editable master (all layers)
    for k in ('bg', 'ch', 'fg'):
        if k in layers:
            p = SRC / f'{ID}_{k}.svg'; p.write_text(d.svg(d.layer(k, layers[k])))
            subprocess.run(['node', str(ART / 'tools' / 'render.js'), str(p), str(out / f'{k}.png'), '1', 'transparent'], check=True)
    subprocess.run(['node', str(ART / 'tools' / 'render.js'), str(SRC / f'{ID}.svg'), str(out / 'composite.png'), '1'], check=True)
    from PIL import Image
    Image.open(out / 'composite.png').convert('RGB').resize((960, 540)).save(out / 'composite.jpg', quality=88)
    print(ID, 'ok')

if __name__ == '__main__':
    for ID in (sys.argv[1:] or list(ILL)):
        build(ID)
