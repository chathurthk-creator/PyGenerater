"""Kabir: about 32, friendly and expressive. Drawn with the same system as Asha v7 (tapered ink, flat-cel shadow and
highlight shapes, light from screen-right, named layers) but with his own shapes: squarer face, trimmed beard,
heavier brows, short wavy hair with faded sides, broader build, rolled-sleeve denim shirt over a white tee, beige
chinos and white sneakers.

Measurements (body units): crown -222, eye line 62, chin 280, shoulder 372, waist 880, hips 1300, knee 1840,
ankle 2392, sole 2504. Head transform: translate(0,62) scale(1.06)."""
import sys, contextlib
sys.path.insert(0, 'tools')
from brush import Doc, taper, lock_edge
import asha_q, hands5
from asha_q import eye_art, MOUTHS
from asha_views import sym, mirror

SKIN, SKIN_SH, SKIN_DP, SKIN_HI = '#B07A52', '#8E5A39', '#734428', '#CB9670'
LINE = '#43220F'
HAIR, HAIR_MID, HAIR_HI, HAIR_LN = '#1B120D', '#33241B', '#5E4232', '#0D0704'
LIP_U, LIP_L, LIP_HI = '#7A4231', '#93543F', '#B07662'
SHIRT, SHIRT_SH, SHIRT_DP, SHIRT_HI, SHIRT_LN = '#4F7DAB', '#3C6591', '#2C4E76', '#77A0C8', '#1F3858'
TEE, TEE_SH = '#F3EFE7', '#D6CFC1'
CHINO, CHINO_SH, CHINO_DP, CHINO_HI, CHINO_LN = '#CDB78F', '#AE9670', '#8E7853', '#E2D0AC', '#5E4B30'
SNK, SNK_SH, SNK_SOLE, SNK_LN = '#F5F2EC', '#D7D0C3', '#E6DFD2', '#6E6458'
STRAP, WFACE = '#3A2A20', '#DADDE2'
HEAD_T = "translate(0,62) scale(1.06)"

@contextlib.contextmanager
def palette():
    """Kabir's skin and lip colours for the shared eye, mouth and hand drawing functions."""
    names = dict(SKIN=SKIN, SKIN_SH=SKIN_SH, SKIN_DP=SKIN_DP, SKIN_HI=SKIN_HI, LINE=LINE, LIP_U=LIP_U, LIP_L=LIP_L, LIP_HI=LIP_HI,
                 IRIS='#4A2C17', IRIS_DK='#1E1008', NAIL='#C79A7C')
    saved = []
    for mod in (asha_q, hands5):
        for k, v in names.items():
            if hasattr(mod, k):
                saved.append((mod, k, getattr(mod, k))); setattr(mod, k, v)
    try:
        yield
    finally:
        for mod, k, v in saved:
            setattr(mod, k, v)

def hand(fn_name, d, broad=True):
    """Kabir's own hand drawings (kabir_hands.py)."""
    import kabir_hands as kh
    return getattr(kh, fn_name)(d)

def fade_fill(d):
    """soft vertical blend for the faded sides: dark hair at the top melting into the skin"""
    if not any('id="kfade"' in x for x in d.defs):
        d.defs.append(f'<linearGradient id="kfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HAIR}" stop-opacity=".95"/>'
                      '<stop offset=".45" stop-color="#3B2A1F" stop-opacity=".75"/><stop offset="1" stop-color="#7A5640" stop-opacity=".3"/></linearGradient>'
                      f'<linearGradient id="kfadeH" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{HAIR}" stop-opacity=".95"/>'
                      '<stop offset=".5" stop-color="#3B2A1F" stop-opacity=".7"/><stop offset="1" stop-color="#7A5640" stop-opacity=".25"/></linearGradient>')
    return 'url(#kfade)'

def stubble(points, d=None):
    """short hair ticks that texture the fade"""
    return "".join(taper(f"M {x},{y} l {dx},{dy}", .2, 1.5, .2, fill=HAIR, opacity=.55) for x, y, dx, dy in points)

def watch(x, y, ang=0, w=30):
    return (f'<g transform="translate({x},{y}) rotate({ang})"><rect x="{-w / 2 - 2}" y="-12" width="{w + 4}" height="24" rx="6" fill="{STRAP}"/>'
            f'<rect x="-11" y="-14" width="22" height="28" rx="5" fill="#8C9097" stroke="#2A2A2A" stroke-width="2"/><rect x="-8" y="-11" width="16" height="22" rx="3" fill="{WFACE}"/></g>')

def mouth(d, name, x=46, y=126):
    with palette():
        m = MOUTHS[name](d)
    return f'<g transform="translate(2,8) translate({x},{y}) scale(1.05,.8) translate({-x},{-y})">{m}</g>'

EXPR = {
    'Neutral': {},
    'Happy': {'brow': .3, 'cheek': .8, 'lid': .22, 'mouth': 'grin'},
    'Laughing': {'brow': .35, 'closed': 'happy', 'mouth': 'laugh'},
    'Concerned': {'brow': .15, 'tilt': .6, 'lid': .2, 'gaze': (-.2, .3), 'mouth': 'worried'},
    'Surprised': {'brow': .8, 'lid': 0, 'mouth': 'o'},
    'Thoughtful': {'asym': .5, 'gaze': (.6, -.6), 'lid': .2, 'mouth': 'confused'},
    'Explaining': {'brow': .4, 'mouth': 'talk'},
    'Sheepish': {'brow': .35, 'tilt': .6, 'lid': .45, 'gaze': (-.85, .85), 'mouth': 'sheepgrin', 'blush': .6, 'rot': -6},
}
MOUTHS.setdefault('grin', lambda d: asha_q._open(d, "M -2,112 C 28,126 64,124 96,102 C 90,128 70,142 46,142 C 22,142 4,132 -2,112 Z", 136, False,
                                                  "M -4,112 C 28,126 64,124 98,101") + taper("M -8,104 C -10,110 -8,116 -4,120", .5, 3, .5, fill='#5A2A1A', opacity=.7)
                                  + taper("M 100,96 C 104,102 104,108 100,112", .5, 3, .5, fill='#5A2A1A', opacity=.7))
MOUTHS.setdefault('sheepgrin', lambda d: asha_q._lips(d, "M 8,128 C 22,122 36,122 48,124 C 60,120 76,112 92,104 C 72,120 30,130 8,128 Z",
                                                      "M 10,130 C 30,132 64,126 90,108 C 84,128 62,140 44,140 C 28,140 14,138 10,130 Z",
                                                      "M 4,130 C 24,126 40,130 52,126 C 66,120 80,112 96,102", hi=False)
                                      + taper("M 98,96 C 102,102 102,108 98,112", .5, 3, .5, fill='#5A2A1A', opacity=.7))
if 'talk' not in MOUTHS:
    MOUTHS['talk'] = lambda d: asha_q._open(d, "M 6,118 C 30,126 62,124 88,112 C 84,138 66,150 46,150 C 26,150 10,138 6,118 Z", 128, True,
                                            "M 4,118 C 30,126 62,124 90,111")

# ═════════════════════════════ ¾ HEAD ═════════════════════════════
def head_q(d, E=None):
    E = E or {}; L = []
    neck = "M -110,128 C -104,200 -108,262 -122,350 L 88,350 C 70,288 62,226 68,178 Z"
    L.append(d.layer('neck', d.shaded(neck, SKIN, [("M -126,120 C -80,220 10,226 70,170 L 80,260 L -140,260 Z", SKIN_SH, 1)], line=LINE, lw=2.4)))
    FACE = ("M -168,-40 C -172,40 -160,100 -126,146 C -96,182 -30,204 30,204 C 70,204 98,186 110,160 C 118,136 126,110 134,86 "
            "C 142,62 148,40 147,18 C 146,-4 141,-24 143,-44 C 148,-86 140,-146 98,-184 C 46,-222 -104,-220 -156,-152 C -172,-124 -172,-84 -168,-40 Z")
    fsh = [("M -176,-70 C -150,-20 -140,60 -112,118 C -80,166 -20,190 30,204 L 30,250 L -230,250 L -230,-70 Z", SKIN_SH, 1),
           ("M -160,-110 C -100,-118 -20,-120 30,-150 C 70,-120 120,-110 160,-80 L 170,-250 L -170,-250 Z", SKIN_SH, .85),
           ("M 36,30 C 32,50 38,68 54,80 C 46,64 46,48 46,30 Z", SKIN_SH, .5),
           ("M -104,-26 C -80,-40 -24,-42 6,-22 C -24,-16 -76,-14 -104,-26 Z", SKIN_SH, .5), ("M 60,-22 C 82,-34 112,-32 130,-20 C 110,-14 82,-12 60,-22 Z", SKIN_SH, .5)]
    fhi = [("M 0,-96 C 40,-106 80,-100 110,-82 C 76,-86 36,-86 0,-96 Z", SKIN_HI, .7), ("M 96,14 C 114,8 130,18 132,38 C 120,30 104,26 96,14 Z", SKIN_HI, .8),
           ("M 56,28 C 64,44 72,56 78,64 C 70,56 62,44 56,28 Z", SKIN_HI, .9)]
    L.append(d.layer('face', d.shaded(FACE, SKIN, fsh, fhi, line=LINE, lw=2.4)
                     + taper("M -166,-30 C -170,40 -158,100 -126,146 C -94,180 -30,204 30,204", 1, 6, 1.5, peak=.55, fill=LINE)))
    beard = ("M -160,20 C -164,66 -150,116 -122,152 C -92,188 -32,210 30,210 C 70,210 98,192 110,164 C 118,142 126,114 132,94 "
             "C 124,104 116,114 108,126 C 100,142 90,152 78,158 C 64,166 30,168 14,162 C 2,156 -6,148 -10,140 C -44,140 -84,130 -110,110 C -134,90 -150,56 -160,20 Z")
    stub = "".join(taper(p, .3, 2.2, .3, fill=HAIR_MID, opacity=.9) for p in [
        "M -150,60 C -140,100 -116,140 -76,172", "M -96,140 C -60,166 -10,184 40,190", "M 60,190 C 86,184 104,168 112,146", "M -40,140 C -10,160 30,170 70,168"])
    edge = "".join(taper(p, .2, 3, .2, fill=HAIR, opacity=.55) for p in ["M -150,56 C -130,96 -76,130 -10,140", "M 108,126 C 116,114 124,104 132,94"])
    moust = "M 8,128 C 22,120 40,117 50,121 C 60,117 78,120 92,126 C 78,126 64,124 50,127 C 36,124 22,126 8,128 Z"
    L.append(d.layer('beard', d.shaded(beard, HAIR, [("M -170,0 C -160,100 -120,170 -40,206 L -40,240 L -200,240 Z", '#000', .25)], line=HAIR_LN, lw=1.6) + stub + edge
                     + d.shaded(moust, HAIR, line=HAIR_LN, lw=1.4)))
    with palette():
        eye = lambda *a: eye_art(d, E, *a, sc=.86)
        L.append(eye('eye_near', "M -80,0 C -68,-26 -22,-32 2,6 C -14,22 -56,24 -80,0 Z", -36, 0, 19, 20,
                     "M -84,-2 C -70,-32 -20,-38 4,6", "M -74,8 C -52,22 -16,20 -2,12", "M -80,-28 C -58,-44 -18,-46 4,-24", [], (-82, 4)))
        L.append(eye('eye_far', "M 62,6 C 72,-24 104,-26 116,-2 C 104,18 78,22 62,6 Z", 90, 0, 15, 19,
                     "M 60,8 C 70,-28 106,-30 118,-4", "M 66,12 C 82,22 104,18 112,6", "M 64,-28 C 82,-42 108,-40 122,-26", [], (62, 118)))
    up_, tilt, asym = E.get('brow', 0) * 12, E.get('tilt', 0), E.get('asym', 0)
    L.append(d.layer('brows',
        f'<g transform="translate(0,{-up_ - asym * 8:.1f}) rotate({-tilt * 12:.1f},-100,-40)">' + taper("M -102,-38 C -78,-58 -36,-62 2,-48", 6, 13, 7, peak=.45, fill=HAIR) + '</g>'
        + f'<g transform="translate(0,{-up_ + asym * 8:.1f}) rotate({tilt * 12:.1f},134,-46)">' + taper("M 56,-50 C 82,-62 112,-60 134,-46", 8, 12, 3, peak=.35, fill=HAIR) + '</g>'))
    L.append(d.layer('nose', taper("M 40,-18 C 48,16 64,44 80,62", .5, 3, 1, fill=SKIN_DP, opacity=.55)
                     + taper("M 50,80 C 62,92 84,92 94,74", 1.2, 5, 1.2, fill=LINE) + taper("M 52,70 C 42,76 44,88 56,90", 1, 3.4, .5, fill=LINE, opacity=.85)
                     + f'<ellipse cx="80" cy="64" rx="8" ry="6" fill="{SKIN_HI}" opacity=".9"/>'))
    if E.get('blush'):
        L.append(d.layer('blush', f'<ellipse cx="-40" cy="50" rx="40" ry="16" fill="#D0604A" opacity="{.3 * E["blush"]}"/><ellipse cx="110" cy="46" rx="20" ry="14" fill="#D0604A" opacity="{.3 * E["blush"]}"/>'))
    L.append(d.layer('mouth', mouth(d, E.get('mouth', 'neutral'))))
    # ear
    ear = "M -150,-10 C -178,-20 -196,6 -192,34 C -188,62 -172,80 -150,76 C -144,54 -144,12 -150,-10 Z"
    L.append(d.layer('ear', d.shaded(ear, SKIN, [("M -154,-14 C -164,20 -162,54 -150,78 L -132,78 L -132,-14 Z", SKIN_SH, 1)], line=LINE, lw=2.4)
                     + taper("M -176,12 C -184,26 -180,48 -168,58", 1, 4, 1, fill=SKIN_DP) + taper("M -168,24 C -172,32 -170,40 -164,44", .5, 2.5, .5, fill=SKIN_DP)))
    # hair: short, wavy on top, faded at the sides
    fade = "M -178,-130 C -190,-70 -188,-10 -166,26 C -158,20 -154,10 -152,-4 C -156,-40 -154,-80 -144,-118 Z"
    top = ("M -158,-96 C -178,-170 -120,-252 -14,-264 C 84,-274 156,-232 166,-150 C 170,-110 158,-80 150,-56 C 144,-88 132,-112 114,-128 "
           "C 84,-124 46,-132 18,-150 C -20,-132 -70,-124 -110,-118 C -130,-112 -146,-104 -158,-96 Z")
    tsh = [("M -158,-96 C -170,-150 -150,-200 -110,-230 L -200,-240 L -200,-80 Z", '#000', .3), ("M 114,-128 C 84,-124 46,-132 18,-150 L 18,-170 C 50,-150 90,-146 130,-150 Z", '#000', .35)]
    waves = "".join(taper(p, .4, w, .4, peak=.45, fill=c) for p, w, c in [
        ("M -120,-200 C -90,-236 -50,-226 -20,-246 C 10,-262 50,-254 80,-246", 6, HAIR_HI), ("M -140,-150 C -110,-190 -70,-176 -40,-204 C -10,-226 30,-214 60,-218", 5, HAIR_MID),
        ("M 70,-236 C 100,-226 120,-206 140,-196 C 152,-180 156,-160 158,-140", 5, HAIR_HI), ("M -40,-180 C -10,-196 20,-180 50,-196 C 80,-206 110,-190 130,-170", 4, HAIR_HI),
        ("M -130,-120 C -100,-150 -70,-140 -40,-160", 3, HAIR_MID),
        ("M -150,-176 C -130,-214 -96,-204 -70,-226", 3.5, HAIR_HI), ("M 100,-214 C 120,-196 134,-176 150,-170", 3, HAIR_HI), ("M -60,-150 C -30,-166 0,-150 30,-166", 3, HAIR_MID)])
    curl = "".join(taper(p, .3, 2.4, .3, fill=HAIR_LN, opacity=.8) for p in ["M -100,-214 C -76,-230 -50,-216 -30,-232", "M 0,-236 C 24,-248 46,-236 68,-246", "M 20,-196 C 44,-206 66,-194 90,-206"])
    fringe = d.shaded("M 40,-140 C 70,-156 110,-152 130,-126 C 110,-132 90,-130 74,-120 C 64,-128 52,-134 40,-140 Z", HAIR, line=HAIR_LN, lw=1.8)
    import random; rnd = random.Random(7)
    ticks = stubble([(-176 + rnd.random() * 26, -120 + rnd.random() * 140, 3 + rnd.random() * 4, 6 + rnd.random() * 4) for _ in range(26)])
    L.append(d.layer('hair', f'<path d="{fade}" fill="{fade_fill(d)}"/>' + ticks
                     + lock_edge(top, .02, .62, 10, bulge=11, side=-1, fill=HAIR, ink=HAIR_LN, hi=HAIR_MID)
                     + d.shaded(top, HAIR, tsh, line=HAIR_LN, lw=2.4) + waves + curl + fringe))
    return "".join(L)

# ═════════════════════════════ ¾ BODY (stand / talk / phone) ═════════════════════════════
def shoe(d, path, sole, cap, laces=()):
    return d.shaded(path, SNK, [(sole, SNK_SOLE, 1), (cap, SNK_SH, .7)], line=SNK_LN, lw=2.4) + "".join(taper(l, 2, 3, 2, fill='#BDB3A4') for l in laces)

def body_q(d, E=None, pose='stand'):
    L = []
    # far arm (behind the torso): rolled sleeve, forearm, watch, hand
    far_sl = "M 186,390 C 236,396 262,460 266,540 C 270,640 274,760 278,880 L 212,890 C 206,770 198,650 188,540 Z"
    L.append(d.layer('arm_far', d.shaded("M 214,930 C 220,1020 226,1110 234,1200 L 286,1196 C 284,1110 282,1020 282,930 Z", SKIN_SH, line=LINE, lw=2.4)
                     + f'<g transform="translate(258,1190) scale(.92)"><g style="filter:brightness(.82)">{hand("relaxed", d)}</g></g>' + watch(258, 1172, -4, 44)
                     + d.shaded(far_sl, SHIRT_SH, line=SHIRT_LN, lw=2.4)
                     + d.shaded("M 208,882 C 236,874 264,876 284,884 L 286,936 C 262,928 236,928 210,936 Z", SHIRT_SH, [("M 208,914 L 288,912 L 288,940 L 208,940 Z", SHIRT_DP, .7)], line=SHIRT_LN, lw=2.2)))
    # legs (chinos) and sneakers
    near = ("M -262,1290 C -268,1460 -232,1680 -208,1840 C -202,1900 -208,1980 -200,2080 C -192,2200 -180,2320 -174,2392 L -62,2398 "
            "C -60,2320 -56,2200 -58,2080 C -60,1980 -66,1900 -60,1840 C -44,1680 -14,1460 -4,1290 Z")
    far = ("M 20,1290 C 30,1460 60,1680 76,1840 C 82,1900 76,1980 82,2080 C 88,2200 92,2320 96,2384 L 188,2390 "
           "C 192,2320 196,2200 198,2080 C 200,1980 192,1900 198,1840 C 212,1680 234,1460 238,1290 Z")
    L.append(d.layer('leg_far', d.shaded(far, CHINO, [("M 20,1290 C 30,1460 60,1680 76,1840 C 82,1900 76,1980 82,2080 C 88,2200 92,2320 96,2384 L 126,2386 C 122,2300 118,2180 116,2080 C 114,1980 118,1900 112,1840 C 100,1680 80,1460 70,1290 Z", CHINO_SH, 1)], line=CHINO_LN, lw=2.4)
                     + taper("M 84,1846 C 110,1860 150,1860 192,1846", .5, 3, .5, fill=CHINO_DP, opacity=.6) + taper("M 100,2330 C 130,2346 160,2346 186,2334", .5, 3, .5, fill=CHINO_DP, opacity=.6)
                     + shoe(d, "M 84,2360 C 76,2416 90,2470 130,2478 L 270,2480 C 306,2480 314,2452 296,2434 C 262,2410 226,2392 190,2366 Z",
                            "M 70,2448 L 320,2450 L 320,2500 L 70,2500 Z", "M 230,2400 C 270,2420 300,2440 300,2460 L 330,2460 L 330,2390 Z",
                            ["M 150,2386 L 176,2392", "M 160,2402 L 188,2408"])))
    L.append(d.layer('leg_near', d.shaded(near, CHINO, [("M -262,1290 C -268,1460 -232,1680 -208,1840 C -202,1900 -208,1980 -200,2080 C -192,2200 -180,2320 -174,2392 L -132,2394 C -140,2300 -150,2180 -152,2080 C -154,1980 -146,1900 -150,1840 C -170,1680 -194,1460 -196,1290 Z", CHINO_SH, 1)], line=CHINO_LN, lw=2.4)
                     + "".join(taper(p, .5, w, .5, fill=CHINO_DP, opacity=.6) for p, w in [("M -204,1846 C -170,1864 -110,1864 -62,1846", 3.5), ("M -196,1890 C -160,1906 -110,1906 -70,1892", 2.5),
                                                                                         ("M -170,2334 C -136,2350 -96,2350 -64,2338", 3), ("M -230,1320 C -214,1360 -196,1400 -180,1440", 3),
                                                                                         ("M -120,1300 C -116,1500 -120,1680 -130,1820", 2.5)])
                     + taper("M -110,1340 C -100,1520 -104,1680 -114,1820", .5, 3, .5, fill=CHINO_HI, opacity=.8)
                     + shoe(d, "M -186,2370 C -200,2430 -186,2490 -140,2500 L 20,2502 C 66,2502 78,2470 58,2446 C 20,2420 -20,2400 -60,2376 Z",
                            "M -200,2470 L 90,2472 L 90,2520 L -200,2520 Z", "M 0,2420 C 40,2440 66,2456 66,2476 L 96,2476 L 96,2400 Z",
                            ["M -120,2392 L -92,2398", "M -110,2408 L -80,2414", "M -100,2424 L -70,2430"])))
    # head
    L.append(d.layer('head', head_q(d, E), transform=HEAD_T + (' rotate(13,0,200)' if pose == 'phone' else ' rotate(-3,0,200)' if pose in ('talk', 'sit') else '')))
    # shirt over the white tee
    shirt = ("M -70,346 C -140,354 -232,360 -272,390 C -302,414 -308,474 -298,564 C -288,684 -272,804 -264,904 C -264,1004 -272,1154 -278,1304 "
             "C -150,1328 60,1334 240,1306 C 232,1164 222,1004 216,904 C 216,804 228,684 234,584 C 238,484 224,424 198,388 C 168,356 112,348 76,346 Z")
    ssh = [("M -300,380 C -250,560 -230,760 -222,920 C -228,1080 -236,1200 -240,1320 L -330,1320 L -330,380 Z", SHIRT_SH, 1),
           ("M -264,880 C -150,900 60,904 216,884 C 150,920 -150,924 -264,904 Z", SHIRT_SH, .45),
           ("M 150,620 C 176,660 196,720 200,780 C 180,740 160,690 140,660 Z", SHIRT_SH, .6)]
    shi = [("M 110,430 C 160,470 196,540 200,610 C 180,560 150,500 110,430 Z", SHIRT_HI, .6), ("M -120,1000 C -116,1120 -118,1220 -124,1310 C -104,1220 -104,1120 -120,1000 Z", SHIRT_HI, .4)]
    folds = "".join(taper(p, .5, w, .5, fill=SHIRT_DP, opacity=.8) for p, w in [
        ("M -250,930 C -180,940 -110,946 -40,944", 2.5), ("M 120,940 C 150,960 180,990 200,1030", 2.5), ("M -200,1100 C -190,1180 -186,1250 -190,1310", 2.5),
        ("M 160,1060 C 170,1140 180,1220 190,1300", 2), ("M -230,560 C -200,600 -180,640 -170,690", 2.5)])
    tee = "M -24,352 C -10,430 -2,520 2,620 C 12,820 26,1100 34,1322 L 98,1318 C 100,1100 110,820 120,620 C 126,520 110,430 80,356 Z"
    plackets = taper("M -24,356 C -10,430 -2,520 2,620 C 12,820 26,1100 34,1322", 3, 3.5, 3, fill=SHIRT_DP) + taper("M 80,356 C 110,430 126,520 120,620 C 110,820 100,1100 98,1318", 3, 3.5, 3, fill=SHIRT_DP)
    buttons = "".join(f'<circle cx="{(128, 118, 110, 106)[i]}" cy="{y}" r="6" fill="#E8E2D6" stroke="{SHIRT_DP}" stroke-width="1.5"/>' for i, y in enumerate((700, 880, 1060, 1240)))
    pocket = (d.shaded("M -206,520 L -112,516 L -110,624 C -140,632 -180,632 -202,626 Z", SHIRT, [("M -206,520 L -112,516 L -112,548 L -206,552 Z", SHIRT_SH, .8)], line=SHIRT_LN, lw=2)
              + taper("M -206,552 L -112,548", 1, 2, 1, fill=SHIRT_DP) + '<circle cx="-158" cy="540" r="4.5" fill="#E8E2D6"/>')
    collar = (d.shaded("M -86,330 C -104,364 -108,404 -98,436 C -66,424 -34,402 -10,380 C -36,370 -60,354 -86,330 Z", SHIRT, [("M -98,436 C -66,424 -34,402 -10,380 L -20,370 C -46,392 -76,410 -100,420 Z", SHIRT_SH, .8)], line=SHIRT_LN, lw=2.2)
              + d.shaded("M 80,334 C 106,354 124,386 130,416 C 104,414 84,398 70,382 Z", SHIRT_SH, line=SHIRT_LN, lw=2.2))
    teeneck = taper("M -12,354 C 12,384 50,386 72,356", 4, 5, 4, fill=TEE_SH)
    hem = taper("M -278,1304 C -150,1328 60,1334 240,1306", 4, 5, 4, fill=SHIRT_DP)
    L.append(d.layer('torso', d.shaded(shirt, SHIRT, ssh, shi, line=SHIRT_LN, lw=2.8) + folds
                     + d.shaded(tee, TEE, [("M -24,352 C -10,430 -2,520 2,620 C 12,820 26,1100 34,1322 L 56,1322 C 46,1100 32,820 24,620 C 20,520 12,430 0,352 Z", TEE_SH, .9), ("M 30,600 C 60,620 90,620 120,600 L 120,620 C 90,640 60,640 30,620 Z", TEE_SH, .5)], line=None) + plackets + buttons + teeneck
                     + pocket + collar + hem))
    # near arm
    up = ("M -170,372 C -230,360 -296,380 -308,450 C -318,520 -316,600 -318,680 C -320,760 -330,830 -318,880 C -300,906 -262,906 -240,890 "
          "C -226,830 -220,760 -216,700 C -212,620 -208,540 -204,470 C -200,420 -188,390 -170,372 Z")
    upsh = [("M -330,380 C -300,560 -300,760 -300,900 L -350,900 L -350,380 Z", SHIRT_SH, 1)]
    uphi = [("M -260,396 C -236,386 -212,390 -196,406 C -218,406 -240,410 -260,422 Z", SHIRT_HI, .7)]
    upf = "".join(taper(p, .5, w, .5, fill=SHIRT_DP, opacity=.8) for p, w in [("M -280,480 C -276,580 -276,680 -284,780", 2.5), ("M -196,388 C -230,404 -262,436 -282,480", 2)])
    if pose == 'stand':
        sl = ("M -170,372 C -230,360 -296,380 -308,450 C -318,520 -316,600 -318,680 C -320,760 -326,840 -326,900 L -228,910 "
              "C -226,850 -222,780 -218,700 C -214,620 -208,540 -204,470 C -200,420 -188,390 -170,372 Z")
        L.append(d.layer('arm_near', d.shaded("M -330,940 C -334,1020 -320,1110 -306,1210 L -238,1212 C -232,1120 -226,1030 -224,950 Z", SKIN,
                                              [("M -340,940 L -292,940 C -288,1030 -282,1120 -280,1214 L -340,1214 Z", SKIN_SH, 1)],
                                              [("M -276,980 C -266,1040 -262,1100 -264,1160 C -276,1100 -280,1040 -276,980 Z", SKIN_HI, .6)], line=LINE, lw=2.4)
                         + f'<g transform="translate(-272,1200) rotate(2) scale(.98)">{hand("relaxed", d)}</g>'
                         + d.shaded(sl, SHIRT, upsh, uphi, line=SHIRT_LN, lw=2.6) + upf
                         + d.shaded("M -334,890 C -300,878 -252,884 -222,898 L -220,950 C -250,940 -300,936 -336,946 Z", SHIRT, [("M -336,920 L -220,926 L -220,952 L -336,948 Z", SHIRT_SH, .7)], line=SHIRT_LN, lw=2.4)
                         + taper("M -330,918 C -296,912 -256,916 -222,926", .5, 2.5, .5, fill=SHIRT_DP)))
    elif pose == 'talk':     # forearm forward, palm up: explaining
        L.append(d.layer('arm_near', d.shaded("M -255,830 L 6,876 L -2,930 L -265,902 Z", SKIN, [("M -265,902 L -2,930 L 2,904 L -260,866 Z", SKIN_SH, .8)], line=LINE, lw=2.4)
                         + f'<g transform="translate(0,902) rotate(4) scale(1.25)">{hand("present", d)}</g>'
                         + d.shaded(up, SHIRT, upsh, uphi, line=SHIRT_LN, lw=2.6) + upf
                         + f'<g transform="translate(-262,866) rotate(8)">' + d.shaded("M -22,-44 C -10,-48 12,-48 24,-44 L 24,44 C 12,48 -10,48 -22,44 Z", SHIRT, [("M 6,-46 L 26,-46 L 26,46 L 6,46 Z", SHIRT_SH, .7)], line=SHIRT_LN, lw=2.4)
                         + taper("M 2,-44 L 2,44", .5, 2.5, .5, fill=SHIRT_DP) + '</g>'
                         + "".join(taper(p, .5, w, .5, fill=SHIRT_DP, opacity=.8) for p, w in [("M -300,820 C -284,840 -266,850 -246,852", 3), ("M -306,846 C -290,866 -270,874 -250,874", 2.5)])))
    elif pose == 'sit':      # forearm resting on the thigh, hand near the knee
        L.append(d.layer('arm_near', d.shaded("M -229,886 L -115,1169 L -165,1191 L -291,914 Z", SKIN, [("M -291,914 L -165,1191 L -140,1180 L -262,898 Z", SKIN_SH, .8)], line=LINE, lw=2.4)
                         + f'<g transform="translate(-140,1180) rotate(-23) scale(1.0)">{hand("relaxed", d)}</g>'
                         + d.shaded(up, SHIRT, upsh, uphi, line=SHIRT_LN, lw=2.6) + upf
                         + f'<g transform="translate(-262,898) rotate(-23)">' + d.shaded("M -24,-44 C -10,-48 12,-48 26,-44 L 26,44 C 12,48 -10,48 -24,44 Z", SHIRT, [("M 6,-46 L 28,-46 L 28,46 L 6,46 Z", SHIRT_SH, .7)], line=SHIRT_LN, lw=2.4)
                         + taper("M 2,-44 L 2,44", .5, 2.5, .5, fill=SHIRT_DP) + '</g>'
                         + taper("M -306,846 C -292,866 -276,880 -258,886", .5, 3, .5, fill=SHIRT_DP, opacity=.8)))
    else:                    # phone
        L.append(d.layer('arm_near', d.shaded("M -281,810 L -73,698 L -47,742 L -247,868 Z", SKIN, [("M -247,868 L -47,742 L -60,720 L -264,839 Z", SKIN_SH, .8)], line=LINE, lw=2.4)
                         + f'<g transform="translate(-60,720) rotate(-6) scale(1.08)">{hand("phone", d)}</g>'
                         + d.shaded(up, SHIRT, upsh, uphi, line=SHIRT_LN, lw=2.6) + upf
                         + f'<g transform="translate(-264,839) rotate(-30)">' + d.shaded("M -22,-44 C -10,-48 12,-48 24,-44 L 24,44 C 12,48 -10,48 -22,44 Z", SHIRT, [("M 6,-46 L 26,-46 L 26,46 L 6,46 Z", SHIRT_SH, .7)], line=SHIRT_LN, lw=2.4)
                         + taper("M 2,-44 L 2,44", .5, 2.5, .5, fill=SHIRT_DP) + '</g>'
                         + "".join(taper(p, .5, w, .5, fill=SHIRT_DP, opacity=.8) for p, w in [("M -306,812 C -290,820 -276,830 -262,846", 3), ("M -310,840 C -296,852 -282,862 -266,872", 2.5)])))
    if pose == 'sit':
        L = [x for x in L if not any(f'id="{n}"' in x for n in ('leg_far', 'leg_near', 'arm_far'))]
        L = sit_lower(d) + L
    return "".join(L)

def sit_lower(d):
    """¾ seated: café chair, far arm resting on the far knee, thighs coming toward the viewer, shins down, feet planted."""
    out = []
    out.append(d.layer('chair_back', '<path d="M -330,1330 C -340,1150 -346,1000 -340,860 M -250,1320 C -256,1150 -260,1000 -256,880" stroke="#6A4430" stroke-width="22" fill="none" stroke-linecap="round"/>'
                       '<path d="M -340,960 C -310,952 -280,952 -256,960 M -342,1080 C -310,1072 -280,1072 -258,1080" stroke="#7A5038" stroke-width="14" fill="none"/>'))
    out.append(d.layer('arm_far', d.shaded("M 214,930 C 240,1010 270,1080 300,1150 L 352,1130 C 326,1060 300,990 282,926 Z", SKIN_SH, line=LINE, lw=2.4)
                       + f'<g transform="translate(326,1142) rotate(-20) scale(.95)"><g style="filter:brightness(.82)">{hand("relaxed", d)}</g></g>' + watch(318, 1122, -20, 46)
                       + d.shaded("M 186,390 C 236,396 262,460 266,540 C 270,640 274,760 278,880 L 212,890 C 206,770 198,650 188,540 Z", SHIRT_SH, line=SHIRT_LN, lw=2.4)
                       + d.shaded("M 208,882 C 236,874 264,876 284,884 L 286,936 C 262,928 236,928 210,936 Z", SHIRT_SH, [("M 208,914 L 288,912 L 288,940 L 208,940 Z", SHIRT_DP, .7)], line=SHIRT_LN, lw=2.2)))
    out.append(d.layer('chair_seat', '<path d="M -360,1330 L 150,1306 L 290,1366 L -230,1398 Z" fill="#9A6A44" stroke="#5A3A24" stroke-width="3"/>'
                       '<path d="M -230,1398 L 290,1366 L 290,1392 L -230,1426 Z" fill="#7A5038" stroke="#5A3A24" stroke-width="3"/>'
                       '<path d="M -340,1340 L -350,2010 M -222,1424 L -232,2030 M 280,1390 L 290,1990" stroke="#6A4430" stroke-width="18" stroke-linecap="round"/>'
                       '<path d="M -700,2030 L 800,2030" stroke="#BFAE96" stroke-width="4"/>'))
    far = ("M -20,1246 C 100,1256 254,1296 366,1338 C 416,1358 434,1392 428,1436 C 424,1580 424,1720 422,1850 L 330,1854 "
           "C 328,1720 324,1600 318,1494 C 254,1474 120,1434 -10,1414 Z")
    out.append(d.layer('leg_far', d.shaded(far, CHINO_SH, [("M 318,1494 C 324,1600 328,1720 330,1854 L 356,1854 C 354,1720 350,1600 344,1490 Z", CHINO_DP, .5)], line=CHINO_LN, lw=2.4)
                       + taper("M 340,1400 C 370,1410 396,1420 412,1440", .5, 3, .5, fill=CHINO_DP, opacity=.6)
                       + shoe(d, "M 330,1836 C 320,1888 332,1936 368,1944 L 500,1946 C 532,1946 540,1920 524,1906 C 494,1884 462,1866 426,1842 Z",
                              "M 316,1924 L 550,1926 L 550,1962 L 316,1962 Z", "M 470,1880 C 506,1898 530,1912 530,1930 L 556,1930 L 556,1870 Z")))
    near = ("M -276,1236 C -150,1246 40,1310 154,1370 C 208,1398 230,1440 220,1500 C 214,1640 212,1780 210,1900 L 96,1906 "
            "C 92,1780 88,1650 82,1556 C 30,1530 -100,1470 -236,1452 Z")
    out.append(d.layer('leg_near', d.shaded(near, CHINO, [("M 82,1556 C 88,1650 92,1780 96,1906 L 128,1906 C 126,1780 122,1650 116,1556 Z", CHINO_SH, .8),
                                                         ("M -236,1452 C -100,1470 30,1530 82,1556 L 86,1576 C 20,1552 -100,1494 -244,1478 Z", CHINO_SH, .7)],
                                            [("M -150,1290 C -60,1310 40,1350 120,1400 C 40,1366 -60,1330 -150,1290 Z", CHINO_HI, .7)], line=CHINO_LN, lw=2.4)
                       + "".join(taper(p, .5, w, .5, fill=CHINO_DP, opacity=.65) for p, w in [("M 130,1404 C 160,1420 188,1440 204,1470", 3.5), ("M 40,1360 C 70,1390 90,1430 96,1480", 2.6),
                                                                                           ("M -120,1300 C -80,1340 -60,1380 -54,1430", 2.4), ("M 112,1860 C 140,1872 170,1872 196,1860", 3)])
                       + shoe(d, "M 100,1886 C 88,1944 102,1996 142,2004 L 290,2006 C 326,2006 334,1978 316,1962 C 282,1938 246,1916 206,1892 Z",
                              "M 86,1984 L 344,1986 L 344,2026 L 86,2026 Z", "M 254,1934 C 292,1952 316,1966 316,1986 L 344,1986 L 344,1924 Z",
                              ["M 150,1906 L 176,1912", "M 160,1922 L 188,1928", "M 170,1938 L 198,1944"])))
    return out

if __name__ == '__main__':
    import brush
    d = Doc(2400, 1200, bg='#F2EBE0')
    p = []
    for i, (n, E) in enumerate(EXPR.items()):
        x, y = 260 + (i % 4) * 600, 300 + (i // 4) * 520
        p.append(f'<g transform="translate({x},{y}) scale(.86)">{head_q(d, E)}</g><text x="{x}" y="{y + 240}" text-anchor="middle" font-family="Inter" font-size="28">{n}</text>')
    open('out/kabir_expr_test.svg', 'w').write(d.svg("".join(p)))
    brush.K[0] = 1.7
    d2 = Doc(1600, 1400, bg='#F2EBE0')
    d2b = "".join(f'<g transform="translate({300 + i * 500},120) scale(.48)">{body_q(d2, {"mouth": "talk", "brow": .3} if ps == "talk" else ({"gaze": (-.7, 1), "lid": .42} if ps == "phone" else {}), ps)}</g>' for i, ps in enumerate(['stand', 'talk', 'phone']))
    open('out/kabir_body_test.svg', 'w').write(d2.svg(d2b))
