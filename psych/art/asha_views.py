"""Asha: front, side (profile, facing right) and back views. Same canonical measurements as the ¾ master:
head drawn at translate(0,58) scale(1.06) (crown ≈ -205, eye line 58, chin ≈ 259), shoulders ≈ 356, bust ≈ 580,
waist ≈ 830, crotch ≈ 1250, kurti hem ≈ 1440-1480, knee ≈ 1785, ankle ≈ 2315, sole ≈ 2420."""
import sys
sys.path.insert(0, 'tools')
from brush import Doc, taper, lock_edge
from asha_q import (eye_art, braid, SKIN, SKIN_SH, SKIN_DP, SKIN_HI, LINE, HAIR, HAIR_MID, HAIR_HI, HAIR_LN, LIP_U, LIP_L, LIP_HI, IRIS)
from asha_body import (KURTI, KURTI_SH, KURTI_DP, KURTI_HI, TRIM, GOLD, DENIM, DENIM_SH, DENIM_HI, DENIM_LN, SHOE, SHOE_SH, SOLE, CLOTH_LN, bangles)
from hands5 import relaxed as relaxed5, phone as phone5

HEAD_T = "translate(0,58) scale(1.06)"

def P(z): return f"{z[0]:.1f},{z[1]:.1f}"

def sym(start, segs):
    """closed symmetric path: right half given as cubic segments from a point on the axis to a point on the axis;
    the left half is the mirror, traversed back."""
    pts = [start] + [p for s in segs for p in s]
    d = f"M {P(start)} " + " ".join(f"C {P(a)} {P(b)} {P(c)}" for a, b, c in segs)
    prev = [start] + [s[2] for s in segs]
    m = lambda z: (-z[0], z[1])
    for i in range(len(segs) - 1, -1, -1):
        a, b, c = segs[i]
        d += f" C {P(m(b))} {P(m(a))} {P(m(prev[i]))}"
    return d + " Z"

def mirror(d):
    """mirror an absolute path string across x=0"""
    import re
    out, toks = [], re.findall(r"[MLCQZAmlcqza]|-?\d+\.?\d*,-?\d+\.?\d*|-?\d+\.?\d*", d)
    for t in toks:
        if "," in t:
            x, y = t.split(","); out.append(f"{-float(x):.1f},{y}")
        else:
            out.append(t)
    return " ".join(out)

def lips_front(d, mouth='neutral'):
    up = "M -40,124 C -28,114 -12,108 -2,112 C 0,113 2,113 4,112 C 14,108 28,114 40,124 C 20,126 -20,126 -40,124 Z"
    lo = "M -36,125 C -18,127 18,127 36,125 C 28,142 14,150 0,150 C -14,150 -28,142 -36,125 Z"
    line = "M -44,124 C -20,127 20,127 44,124"
    if mouth == 'smile':
        up = "M -42,118 C -28,112 -12,108 -2,112 C 0,113 2,113 4,112 C 14,108 28,112 42,118 C 20,126 -20,126 -42,118 Z"
        lo = "M -38,120 C -18,128 18,128 38,120 C 30,140 14,148 0,148 C -14,148 -30,140 -38,120 Z"
        line = "M -48,114 C -20,130 20,130 48,114"
    return (d.shaded(lo, LIP_L, lights=[("M -14,134 C -4,130 8,130 14,134 C 6,138 -6,138 -14,134 Z", LIP_HI, .9)])
            + d.shaded(up, LIP_U) + taper(line, 1, 3.6, 1, fill='#4E1E17'))

# ─────────────────────────── FRONT ───────────────────────────
def head_front(d, E=None):
    E = E or {}; L = []
    back = sym((0, -236), [((-0, -236), (150, -246), (196, -130)), ((210, -60), (204, 10), (184, 60)), ((170, 90), (120, 100), (0, 100))])
    L.append(d.layer('hair_back', d.shaded(back, HAIR, [("M 150,-40 C 200,20 200,100 160,150 L 240,150 L 240,-40 Z", '#000', .3)], line=HAIR_LN, lw=2)
                     + "".join(taper(mirror(p) if k else p, .3, 3, .3, fill=HAIR_MID) for p in ["M 180,-60 C 194,-20 194,20 182,50"] for k in (0, 1))))
    neck = "M -62,124 C -58,190 -62,250 -76,330 L 76,330 C 62,250 58,190 62,124 Z"
    L.append(d.layer('neck', d.shaded(neck, SKIN, [("M -80,120 C -40,200 40,200 80,120 L 80,230 L -80,230 Z", SKIN_SH, 1),
                                                   ("M -80,250 L -40,250 C -44,280 -46,310 -48,340 L -80,340 Z", SKIN_SH, .6)], line=LINE, lw=2.2)))
    ears = ""
    for k in (0, 1):
        e = "M 146,-6 C 172,-16 186,8 182,34 C 178,58 164,74 146,70 C 140,50 140,12 146,-6 Z"
        e = mirror(e) if k else e
        ears += d.shaded(e, SKIN, [((mirror if k else (lambda z: z))("M 150,-10 C 160,20 158,50 146,72 L 130,72 L 130,-10 Z"), SKIN_SH, 1)], line=LINE, lw=2.2)
        ears += f'<circle cx="{-168 if k else 168}" cy="74" r="12" fill="none" stroke="#D8A23A" stroke-width="4"/>'
    L.append(d.layer('ears', ears))
    face = sym((0, -212), [((60, -212), (130, -190), (150, -120)), ((160, -80), (158, -30), (152, 10)), ((148, 60), (138, 100), (116, 138)), ((90, 170), (50, 190), (0, 192))])
    fsh = [("M -170,-80 C -150,-20 -146,60 -118,120 C -90,166 -40,190 0,196 L -200,240 Z", SKIN_SH, 1),
           ("M -160,-110 C -100,-96 -30,-110 0,-170 C 30,-110 100,-96 160,-110 L 160,-240 L -160,-240 Z", SKIN_SH, .85),
           ("M -18,26 C -22,46 -20,62 -10,72 C -14,58 -12,44 -8,26 Z", SKIN_SH, .5), ("M -30,152 C -10,160 10,160 30,152 C 16,168 -16,168 -30,152 Z", SKIN_SH, .6),
           ("M -110,-30 C -86,-46 -36,-48 -16,-26 C -40,-20 -84,-18 -110,-30 Z", SKIN_SH, .45), ("M 110,-30 C 86,-46 36,-48 16,-26 C 40,-20 84,-18 110,-30 Z", SKIN_SH, .35)]
    fhi = [("M -40,-90 C 0,-100 40,-96 70,-80 C 40,-82 0,-82 -40,-90 Z", SKIN_HI, .7), ("M 90,20 C 110,16 126,28 128,46 C 116,38 100,32 90,20 Z", SKIN_HI, .7),
           ("M 2,20 C 6,36 8,50 8,60 C 4,50 2,36 2,20 Z", SKIN_HI, .8), ("M -14,172 C 0,168 14,170 22,176 C 8,180 -4,178 -14,172 Z", SKIN_HI, .7)]
    L.append(d.layer('face', d.shaded(face, SKIN, fsh, fhi, line=LINE, lw=2.2)
                     + '<ellipse cx="-86" cy="62" rx="32" ry="17" fill="#E2735E" opacity="0.14"/><ellipse cx="86" cy="62" rx="32" ry="17" fill="#E2735E" opacity="0.14"/>'
                     + taper("M -150,-60 C -158,20 -146,90 -116,138 C -90,170 -40,192 0,192", 1, 5, 1.5, peak=.55, fill=LINE)))
    eyeR = ("M 26,6 C 40,-28 86,-34 102,-4 C 86,20 46,24 26,6 Z", 64, 0, 19, 22, "M 22,8 C 38,-34 88,-40 106,-6", "M 32,12 C 52,26 84,22 98,6",
            "M 30,-30 C 50,-50 88,-48 106,-24", ["M 102,-6 C 110,-14 116,-16 122,-16", "M 96,-16 C 102,-26 106,-28 112,-30"], (24, 104))
    def mir_eye(t):
        sh, cx, cy, rx, ry, la, lo, cr, fl, ext = t
        return (mirror(sh), -cx, cy, rx, ry, mirror(la), mirror(lo), mirror(cr), [mirror(f) for f in fl], (-ext[1], -ext[0]))
    E2 = dict(E); g = E.get('gaze', (0, 0))
    L.append(eye_art(d, E2, 'eye_right', *eyeR))
    L.append(eye_art(d, E2, 'eye_left', *mir_eye(eyeR)))
    up_, tilt = E.get('brow', 0) * 12, E.get('tilt', 0)
    bR = "M 22,-54 C 46,-72 90,-74 114,-50"
    L.append(d.layer('brows', f'<g transform="translate(0,{-up_}) rotate({tilt * 12},114,-50)">' + taper(bR, 3, 9, 2, peak=.4, fill='#2A170F') + '</g>'
                     + f'<g transform="translate(0,{-up_}) rotate({-tilt * 12},-114,-50)">' + taper(mirror(bR), 3, 9, 2, peak=.4, fill='#2A170F') + '</g>'))
    L.append(d.layer('nose', taper("M -8,-14 C -10,14 -12,40 -14,58", .5, 2.4, .8, fill=SKIN_DP, opacity=.5)
                     + taper("M -18,68 C -8,78 8,78 18,68", 1, 4, 1, fill=LINE) + taper("M -20,62 C -26,68 -24,76 -16,78", .5, 2.4, .5, fill=LINE, opacity=.7)
                     + taper("M 20,62 C 26,68 24,76 16,78", .5, 2.4, .5, fill=LINE, opacity=.7) + f'<ellipse cx="2" cy="60" rx="7" ry="5" fill="{SKIN_HI}" opacity=".9"/>'))
    L.append(d.layer('mouth', lips_front(d, E.get('mouth', 'neutral'))))
    cap = sym((0, -246), [((90, -262), (196, -216), (200, -110)), ((204, -50), (194, 10), (176, 50)), ((172, 10), (166, -40), (150, -80)),
                          ((126, -130), (70, -150), (2, -184))])
    ccap = [("M 2,-184 C 70,-150 126,-130 150,-80 L 160,-120 C 120,-160 60,-180 0,-210 Z", '#000', .35), ("M 176,50 C 190,0 196,-60 186,-120 L 230,-120 L 230,60 Z", '#000', .3)]
    locks = "".join(taper(p if k == 0 else mirror(p), .5, w, .5, peak=.4, fill=c) for p, w, c in [
        ("M 4,-234 C 70,-236 140,-200 170,-120", 6, HAIR_HI), ("M 6,-216 C 70,-206 130,-170 160,-90", 5, HAIR_MID),
        ("M 4,-200 C 60,-180 120,-140 150,-60", 4, HAIR_HI), ("M 20,-240 C 90,-244 170,-204 192,-110", 4, HAIR_MID)] for k in (0, 1))
    sheen = "".join(taper(p if k == 0 else mirror(p), .3, w, .3, fill='#8A5A40', opacity=.9) for p, w in [
        ("M 30,-228 C 70,-226 110,-210 140,-186", 5), ("M 150,-170 C 166,-150 178,-128 184,-104", 3)] for k in (0, 1))
    fly = "".join(taper(p, .2, 1.6, .2, fill=HAIR) for p in ["M -10,-246 C -20,-262 -34,-266 -46,-262", "M 30,-244 C 44,-258 58,-262 70,-258"])
    L.append(d.layer('hair_front', d.shaded(cap, HAIR, ccap, line=HAIR_LN, lw=2.2) + locks + sheen + fly
                     + '<path d="M 0,-246 L 0,-186" stroke="#8A5A40" stroke-width="1.4" opacity=".7"/>'))
    return "".join(L)

def body_front(d, E=None, head=True):
    L = []
    # braid behind her right shoulder, then forward over it (her right = viewer's left)
    sleeveR = ("M 210,352 C 262,346 286,384 288,440 C 292,520 284,580 284,640 C 286,720 296,780 298,830 C 300,900 296,980 292,1040 "
               "L 212,1048 C 214,980 216,900 214,840 C 214,790 206,740 206,700 C 204,620 204,540 206,480 C 206,420 200,380 210,352 Z")
    def arm(k):
        f = mirror if k else (lambda z: z)
        sl = f(sleeveR)
        sh = [(f("M 270,350 C 300,500 300,760 300,1060 L 340,1060 L 340,350 Z"), KURTI_SH, 1),
              (f("M 206,480 C 206,600 212,720 216,840 L 230,840 C 226,700 222,580 222,480 Z"), KURTI_SH, .7),
              (f("M 214,800 C 240,792 270,800 296,820 C 270,840 240,846 214,842 Z"), KURTI_DP, .22)]
        hi = [(f("M 226,372 C 246,366 266,372 278,390 C 260,390 240,392 226,402 Z"), KURTI_HI, .7)]
        folds = "".join(taper(f(p), .5, w, .5, fill=KURTI_DP, opacity=.8) for p, w in [
            ("M 216,808 C 240,800 266,806 290,822", 3), ("M 214,840 C 240,836 268,844 294,858", 2.5), ("M 240,380 C 230,400 220,420 214,440", 2)])
        fore = f("M 290,1000 C 290,1060 284,1120 278,1160 L 222,1162 C 220,1110 214,1050 214,1000 Z")
        hand = f'<g transform="translate({-250 if k else 250},1150) scale({.86 if k else -.86},.86)">{relaxed5(d)}</g>'
        return (d.shaded(fore, SKIN, [(f("M 300,1000 L 262,1000 C 260,1060 256,1120 254,1170 L 300,1170 Z"), SKIN_SH, 1)], line=LINE, lw=2.4) + hand
                + bangles(-250 if k else 250, 1132, 30) + d.shaded(sl, KURTI, sh, hi, line=CLOTH_LN, lw=2.6) + folds
                + taper(f("M 292,1036 C 264,1048 236,1050 212,1044"), 12, 14, 12, fill=TRIM) + taper(f("M 292,1022 C 264,1034 236,1036 212,1030"), 1.5, 2.5, 1.5, fill=GOLD))
    legR = ("M 236,1260 C 250,1440 222,1640 198,1772 C 190,1820 194,1870 200,1920 C 208,2000 190,2120 176,2220 C 170,2270 166,2300 164,2318 "
            "L 104,2322 C 100,2280 96,2230 96,2180 C 94,2100 98,2000 100,1930 C 100,1870 104,1830 104,1790 C 100,1640 30,1440 12,1260 Z")
    shoeR = "M 98,2300 C 90,2360 94,2414 124,2426 L 174,2426 C 204,2414 206,2360 170,2300 Z"
    def leg(k):
        f = mirror if k else (lambda z: z)
        return (d.shaded(f(legR), DENIM, [(f("M 236,1260 C 250,1440 222,1640 198,1772 C 190,1820 194,1870 200,1920 C 208,2000 190,2120 176,2220 L 166,2320 L 150,2320 C 160,2200 172,2050 168,1920 C 166,1840 170,1700 190,1500 Z"), DENIM_SH, 1)], line=DENIM_LN, lw=2.4)
                + taper(f("M 108,1790 C 130,1806 170,1806 196,1790"), .5, 3, .5, fill=DENIM_LN, opacity=.55) + taper(f("M 112,1830 C 136,1846 168,1846 192,1832"), .5, 2.2, .5, fill=DENIM_LN, opacity=.4)
                + taper(f("M 140,1480 C 150,1600 148,1700 140,1770"), .5, 3, .5, fill=DENIM_HI, opacity=.7) + taper(f("M 140,1900 C 146,2000 140,2120 132,2250"), .5, 2.5, .5, fill=DENIM_HI, opacity=.6)
                + taper(f("M 40,1300 C 70,1340 100,1350 130,1346"), .5, 2.5, .5, fill=DENIM_LN, opacity=.4)
                + d.shaded(f(shoeR), SHOE, [(f("M 80,2400 L 210,2400 L 210,2440 L 80,2440 Z"), SOLE, .9), (f("M 150,2300 C 190,2340 200,2400 180,2426 L 220,2426 L 220,2300 Z"), SHOE_SH, .8)], line=SOLE, lw=2.4)
                + f'<ellipse cx="{-136 if k else 136}" cy="2336" rx="22" ry="6" fill="{SHOE_SH}"/>')
    L.append(d.layer('leg_left', leg(1))); L.append(d.layer('leg_right', leg(0)))
    if head:
        L.append(d.layer('head', head_front(d, E), transform=HEAD_T))
    kurti = sym((0, 330), [((50, 330), (90, 326), (112, 330)), ((170, 338), (218, 350), (236, 380)), ((250, 420), (246, 500), (232, 560)),
                           ((222, 640), (198, 760), (180, 830)), ((196, 960), (250, 1150), (290, 1446)), ((250, 1470), (210, 1458), (170, 1470)),
                           ((120, 1488), (60, 1478), (0, 1486))])
    ksh = [("M -260,340 C -220,500 -200,700 -186,840 C -200,1000 -236,1250 -262,1480 L -330,1480 L -330,340 Z", KURTI_SH, 1),
           ("M -150,660 C -100,690 -40,690 -10,670 C -40,710 -110,712 -150,680 Z", KURTI_DP, .4), ("M 150,660 C 100,690 40,690 10,670 C 40,710 110,712 150,680 Z", KURTI_DP, .35),
           ("M -180,830 C -100,846 100,846 180,830 C 120,866 -120,866 -180,848 Z", KURTI_SH, .45),
           ("M -110,900 C -126,1060 -150,1260 -172,1470 L -146,1474 C -128,1260 -110,1060 -120,898 Z", KURTI_DP, .5),
           ("M -6,910 C -6,1080 -4,1280 -4,1484 L 20,1484 C 18,1280 10,1080 -16,908 Z", KURTI_DP, .4),
           ("M 100,900 C 118,1060 140,1260 160,1470 L 186,1466 C 164,1260 132,1060 110,898 Z", KURTI_DP, .45),
           ("M -60,334 C -20,364 20,364 60,334 L 60,354 C 20,384 -20,384 -60,354 Z", KURTI_SH, .5)]
    khi = [("M -150,470 C -110,480 -70,520 -60,580 C -90,540 -120,510 -150,470 Z", KURTI_HI, .5), ("M 150,470 C 110,480 70,520 60,580 C 90,540 120,510 150,470 Z", KURTI_HI, .7),
           ("M 40,1000 C 56,1150 70,1300 80,1460 C 60,1300 48,1150 40,1000 Z", KURTI_HI, .55)]
    folds = "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.75) for p, w in [
        ("M -114,900 C -132,1060 -154,1260 -168,1468", 3.5), ("M -10,910 C -8,1080 -6,1280 -4,1484", 3), ("M 104,900 C 124,1060 146,1260 168,1468", 3.5),
        ("M -150,700 C -120,760 -80,800 -40,830", 2), ("M 150,700 C 120,760 80,800 40,830", 2), ("M 200,1000 C 220,1150 240,1300 260,1450", 2.5),
        ("M -200,1000 C -220,1150 -240,1300 -260,1450", 2.5)])
    neckline = "M -78,328 C -60,410 60,410 78,328"
    emb = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{GOLD}"/>' for x, y in [(-72 + i * 12, 338 + 64 * (1 - ((i - 6) / 6) ** 2)) for i in range(13)])
    emb += "".join(f'<path d="M {x:.0f},{y + 10:.0f} l -6,10 l 6,10 l 6,-10 Z" fill="{TRIM}"/>' for x, y in [(-60 + i * 20, 340 + 62 * (1 - ((i * 20 - 60) / 74) ** 2)) for i in range(7)])
    placket = taper("M 0,404 L 0,590", 3, 4, 3, fill=TRIM) + "".join(f'<circle cx="0" cy="{y}" r="5" fill="{GOLD}"/>' for y in (440, 490, 540))
    HEM = "M -290,1446 C -250,1470 -210,1458 -170,1470 C -120,1488 -60,1478 0,1486 C 60,1478 120,1488 170,1470 C 210,1458 250,1470 290,1446"
    hem = taper(HEM, 15, 16, 15, fill=TRIM) + f'<path d="{HEM}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="2 22" stroke-linecap="round" transform="translate(0,-2)"/>'
    slits = taper("M -236,1170 C -252,1290 -266,1380 -276,1446", .5, 4, 2, fill=CLOTH_LN) + taper("M 236,1170 C 252,1290 266,1380 276,1446", .5, 4, 2, fill=CLOTH_LN)
    L.append(d.layer('torso', d.shaded(kurti, KURTI, ksh, khi, line=CLOTH_LN, lw=2.6) + folds + slits + taper(neckline, 6, 8, 6, fill=TRIM) + emb + placket + hem))
    L.append(d.layer('braid_full', braid(d, 0, 0, "M -150,190 C -176,330 -170,520 -140,760", n=17, w=42)))
    L.append(d.layer('arm_left', arm(1))); L.append(d.layer('arm_right', arm(0)))
    return "".join(L)

# ─────────────────────────── SIDE (profile, facing right; we see her left side) ───────────────────────────
PROFILE = ("M -150,-170 C -60,-230 90,-220 130,-140 C 140,-110 142,-80 136,-56 C 132,-40 132,-26 138,-14 C 150,10 162,40 170,62 "
           "C 172,70 166,76 156,76 C 150,78 146,84 148,92 C 152,100 154,108 150,114 C 148,118 146,122 150,126 C 154,132 152,142 144,146 "
           "C 138,150 136,156 140,164 C 144,176 140,190 124,196 C 90,206 50,200 20,184 C -20,170 -60,140 -80,100 C -110,80 -150,40 -170,-40 "
           "C -180,-100 -170,-150 -150,-170 Z")

def head_side(d, E=None):
    E = E or {}; L = []
    L.append(d.layer('neck', d.shaded("M -84,110 C -88,200 -96,260 -110,340 L 90,340 C 72,280 60,230 50,186 C 0,180 -60,150 -84,110 Z", SKIN,
                                       [("M -100,100 C -60,160 0,190 60,190 L 60,240 L -100,240 Z", SKIN_SH, 1)], line=LINE, lw=2.2)))
    fsh = [("M -200,-60 C -140,-40 -110,60 -60,140 C -20,176 40,196 120,200 L 120,240 L -200,240 Z", SKIN_SH, .9),
           ("M -150,-140 C -60,-110 40,-130 120,-150 L 120,-240 L -150,-240 Z", SKIN_SH, .85),
           ("M 90,-30 C 110,-40 130,-34 138,-16 C 120,-14 104,-18 90,-30 Z", SKIN_SH, .5)]
    fhi = [("M 60,-100 C 90,-104 116,-96 130,-80 C 110,-82 84,-88 60,-100 Z", SKIN_HI, .7), ("M 140,10 C 150,24 158,40 164,56 C 154,44 146,28 140,10 Z", SKIN_HI, .8),
           ("M 70,30 C 90,24 110,30 118,46 C 100,42 84,38 70,30 Z", SKIN_HI, .6)]
    L.append(d.layer('face', d.shaded(PROFILE, SKIN, fsh, fhi, line=LINE, lw=2.2)
                     + '<ellipse cx="82" cy="60" rx="30" ry="17" fill="#E2735E" opacity="0.14"/>'
                     + taper("M 20,184 C -20,170 -60,140 -80,100", 1, 5, 1.5, fill=LINE)
                     + taper("M 156,76 C 150,78 146,84 148,92", .5, 2.6, .5, fill=LINE) + taper("M 150,62 C 144,64 140,70 144,74", .5, 2.4, .5, fill=LINE, opacity=.8)))
    # lips (profile)
    m = E.get('mouth', 'neutral')
    if m in ('laugh', 'grin', 'talk'):      # profile, open: added for the illustrated episodes (neutral is unchanged)
        L.append(d.layer('mouth', d.shaded("M 126,110 C 138,104 150,108 154,116 C 160,130 156,146 144,150 C 132,150 124,138 126,110 Z", '#5A1E1A')
                         + d.shaded("M 128,110 C 138,106 150,108 154,116 L 130,118 Z", '#FBF6EE')
                         + taper("M 124,108 C 136,102 150,106 156,116", 1, 4, 1, fill=LIP_U) + taper("M 128,150 C 138,154 148,150 152,142", 1, 4, 1, fill=LIP_L)))
    elif m == 'smile':
        L.append(d.layer('mouth', d.shaded("M 132,108 C 140,104 148,106 150,114 C 148,118 146,122 150,126 L 130,122 Z", LIP_U)
                         + d.shaded("M 130,124 L 150,126 C 154,132 152,142 144,146 C 138,146 132,140 130,124 Z", LIP_L)
                         + taper("M 118,116 C 128,124 140,126 150,126", 1, 3.4, 1, fill='#4E1E17') + taper("M 116,108 C 114,114 116,120 120,122", .5, 2.4, .5, fill=LINE, opacity=.6)))
    else:
        L.append(d.layer('mouth', d.shaded("M 132,108 C 140,104 148,106 150,114 C 148,118 146,122 150,126 L 130,124 Z", LIP_U)
                         + d.shaded("M 130,126 L 150,126 C 154,132 152,142 144,146 C 138,146 132,140 130,126 Z", LIP_L)
                         + taper("M 124,124 C 134,126 142,126 150,126", 1, 3.2, 1, fill='#4E1E17')))
    shape = "M 84,-6 C 94,-24 114,-24 122,-4 C 114,8 96,10 84,-6 Z"
    L.append(eye_art(d, {**E, 'gaze': (.6, E.get('gaze', (0, 0))[1])}, 'eye', shape, 108, -4, 9, 16, "M 80,-8 C 92,-30 116,-30 126,-6", "M 90,4 C 102,10 114,8 120,0",
                     "M 84,-30 C 98,-42 118,-40 128,-28", ["M 82,-8 C 74,-14 68,-16 62,-14", "M 86,-18 C 80,-26 76,-28 70,-28"], (82, 124)))
    L.append(d.layer('brows', f'<g transform="translate(0,{-E.get("brow", 0) * 12})">' + taper("M 70,-50 C 92,-62 118,-60 134,-46", 3, 9, 2, peak=.35, fill='#2A170F') + '</g>'))
    # hair: cap + strands + nape knot (braid continues over her right shoulder, on the far side)
    cap = ("M 124,-148 C 110,-214 30,-256 -50,-252 C -152,-246 -228,-170 -230,-80 C -232,-10 -206,60 -160,112 C -140,132 -110,140 -88,128 "
           "C -96,100 -96,70 -76,48 C -60,30 -50,0 -48,-30 C -30,-80 30,-120 124,-148 Z")
    csh = [("M -230,-60 C -220,20 -190,80 -140,120 L -240,160 Z", '#000', .3), ("M -48,-30 C -30,-80 30,-120 124,-148 L 124,-130 C 40,-104 -20,-70 -36,-20 Z", '#000', .35)]
    strands = "".join(taper(p, .5, w, .5, peak=.35, fill=c) for p, w, c in [
        ("M 110,-170 C 20,-216 -130,-196 -136,96", 6, HAIR_HI), ("M 96,-146 C 10,-164 -96,-110 -118,100", 5, HAIR_MID),
        ("M 60,-212 C -50,-236 -190,-160 -150,98", 5, HAIR_HI), ("M -40,-248 C -170,-230 -232,-90 -158,104", 4, HAIR_MID),
        ("M 70,-128 C 0,-128 -76,-70 -100,104", 3.5, HAIR_HI)])
    strands += "".join(taper(p, .3, 2.2, .3, fill=HAIR_LN, opacity=.85) for p in [
        "M 104,-160 C 16,-196 -112,-160 -128,96", "M 20,-232 C -100,-226 -206,-130 -154,100", "M 84,-138 C 0,-144 -90,-90 -110,100"])
    sheen = "".join(taper(p, .3, w, .3, fill='#8A5A40', opacity=.9) for p, w in [("M 60,-214 C 20,-232 -40,-236 -100,-222", 5), ("M -130,-206 C -170,-184 -200,-150 -214,-110", 4)])
    knot = "M -150,92 C -180,110 -176,168 -136,180 C -100,190 -74,160 -80,128 C -88,100 -124,80 -150,92 Z"
    edge = lock_edge(cap, .04, .56, 9, bulge=9, side=-1, fill=HAIR, ink=HAIR_LN, hi=HAIR_MID)
    twist = "".join(taper(p, .3, 2.6, .3, fill=c) for p, c in [("M -160,110 C -140,120 -110,124 -86,118", HAIR_HI), ("M -168,140 C -140,150 -112,150 -84,140", HAIR_LN),
                                                                   ("M -160,166 C -136,172 -110,170 -92,160", HAIR_HI)])
    L.insert(0, d.layer('braid_root', braid(d, 0, 0, "M -128,168 C -112,222 -76,258 -24,278", n=3, w=36)))
    L.append(d.layer('hair', edge + d.shaded(cap, HAIR, csh, line=HAIR_LN, lw=2.2) + strands + sheen
                     + d.shaded(knot, HAIR, [("M -170,140 C -150,176 -110,186 -80,160 L -80,200 L -180,200 Z", '#000', .35)], line=HAIR_LN, lw=2)
                     + twist
                     + "".join(taper(p, .2, 1.6, .2, fill=HAIR) for p in ["M 0,-250 C -10,-266 -24,-270 -36,-266", "M -180,-200 C -196,-210 -206,-224 -208,-236"])))
    ear = "M -30,-26 C -60,-34 -74,-4 -70,24 C -66,50 -52,62 -34,58 C -26,40 -24,-6 -30,-26 Z"
    L.append(d.layer('ear', d.shaded(ear, SKIN, [("M -30,-26 C -26,-6 -26,40 -34,58 L -20,58 L -20,-26 Z", SKIN_SH, .8)], line=LINE, lw=2.2)
                     + taper("M -56,-6 C -64,10 -60,30 -48,40", 1, 3.5, 1, fill=SKIN_DP) + '<circle cx="-48" cy="70" r="12" fill="none" stroke="#D8A23A" stroke-width="4"/>'))
    return "".join(L)

def body_side(d, E=None, sit=False, head=True):
    L = []
    if not sit:
        far = "M -50,1260 C -70,1450 -40,1650 -20,1780 C -16,1840 -40,1920 -40,2000 C -40,2120 -24,2240 -16,2300 L 40,2306 C 46,2220 40,2120 44,2000 C 46,1900 54,1840 56,1780 C 70,1640 90,1440 80,1260 Z"
        near = "M -110,1260 C -126,1440 -90,1640 -64,1780 C -60,1820 -76,1880 -80,1960 C -84,2080 -52,2220 -40,2300 L 30,2310 C 40,2240 50,2140 52,2040 C 54,1940 44,1860 50,1790 C 60,1650 100,1460 104,1260 Z"
        L.append(d.layer('leg_far', d.shaded(far, DENIM_SH, line=DENIM_LN, lw=2.2)
                         + d.shaded("M -24,2286 C -40,2340 -30,2392 0,2402 L 120,2404 C 150,2404 156,2380 140,2366 C 110,2344 76,2324 46,2296 Z", SHOE_SH, [("M -40,2380 L 160,2382 L 160,2420 L -40,2420 Z", SOLE, .9)], line=SOLE, lw=2.2)))
        L.append(d.layer('leg_near', d.shaded(near, DENIM, [("M -110,1260 C -126,1440 -90,1640 -64,1780 C -60,1820 -76,1880 -80,1960 C -84,2080 -52,2220 -40,2300 L -10,2304 C -30,2200 -50,2080 -46,1960 C -44,1880 -30,1820 -30,1780 C -50,1640 -70,1440 -60,1260 Z", DENIM_SH, 1)], line=DENIM_LN, lw=2.4)
                         + taper("M 40,1770 C 56,1790 58,1810 50,1830", .5, 3, .5, fill=DENIM_LN, opacity=.6) + taper("M -64,1790 C -50,1800 -40,1800 -30,1794", .5, 2.5, .5, fill=DENIM_LN, opacity=.5)
                         + taper("M 70,1400 C 70,1560 60,1680 48,1760", .5, 3, .5, fill=DENIM_HI, opacity=.7)
                         + d.shaded("M -50,2290 C -66,2352 -54,2410 -20,2420 L 110,2422 C 144,2422 152,2396 134,2380 C 100,2356 62,2330 24,2300 Z", SHOE, [("M -70,2400 L 160,2402 L 160,2440 L -70,2440 Z", SOLE, .9)], line=SOLE, lw=2.4)))
    if sit:
        bed = ('<path d="M -700,1780 L 700,1780" stroke="#BFAE96" stroke-width="4"/>'
               '<rect x="-640" y="1590" width="40" height="190" rx="6" fill="#6A4430"/><rect x="300" y="1590" width="40" height="190" rx="6" fill="#6A4430"/>'
               '<rect x="-650" y="1470" width="1000" height="130" rx="18" fill="#8A5B3C" stroke="#5A3A24" stroke-width="3"/>'
               '<path d="M -640,1350 C -640,1336 -620,1330 -600,1332 L 300,1338 C 330,1338 346,1356 346,1384 L 346,1450 C 346,1466 330,1476 310,1476 L -620,1476 C -636,1476 -644,1466 -644,1450 Z" fill="#EFE7DA" stroke="#8C7A66" stroke-width="3"/>'
               '<path d="M -640,1366 C -400,1354 -100,1362 200,1352 C 236,1352 252,1380 250,1420 C 248,1450 236,1470 214,1476 L -640,1476 Z" fill="#7F9BB8" stroke="#5E7896" stroke-width="3"/>'
               '<path d="M -500,1376 C -470,1410 -440,1440 -420,1470 M -200,1370 C -190,1404 -180,1440 -170,1470 M 120,1360 C 150,1396 170,1436 180,1470" stroke="#6A86A6" stroke-width="4" fill="none" opacity=".8"/>'
               '<path d="M -620,1340 C -640,1290 -620,1250 -560,1246 L -360,1250 C -320,1252 -306,1290 -320,1336 Z" fill="#F6F1E8" stroke="#8C7A66" stroke-width="3"/>'
               '<path d="M -560,1262 C -500,1270 -420,1270 -360,1264" stroke="#D9CDBA" stroke-width="4" fill="none"/>')
        L.append(d.layer('bed', bed))
        legs = ""
        for dx, a, col, sh in ((-34, -40, DENIM_SH, DENIM_SH), (0, 70, DENIM, DENIM_SH)):   # far foot tucked back, near foot forward
            X = lambda v: v + dx
            leg = (f"M {X(-150)},1250 C {X(0)},1236 {X(200)},1252 {X(320)},1266 C {X(372)},1272 {X(398)},1296 {X(394)},1336 "
                   f"C {X(390 + a * .3)},1450 {X(390 + a * .7)},1580 {X(384 + a)},1690 L {X(318 + a)},1694 "
                   f"C {X(318 + a * .7)},1580 {X(306 + a * .3)},1470 {X(300)},1372 C {X(200)},1372 {X(40)},1362 {X(-150)},1342 Z")
            legs += d.shaded(leg, col, [(f"M {X(300)},1372 C {X(306 + a * .3)},1470 {X(318 + a * .7)},1580 {X(318 + a)},1694 L {X(344 + a)},1694 C {X(344 + a * .7)},1580 {X(334 + a * .3)},1470 {X(330)},1372 Z", sh, .8),
                                        (f"M {X(-110)},1316 C {X(40)},1334 {X(200)},1340 {X(320)},1338 L {X(320)},1380 L {X(-110)},1380 Z", sh, .7)], line=DENIM_LN, lw=2.4)
            legs += taper(f"M {X(334)},1308 C {X(354)},1318 {X(372)},1318 {X(388)},1306", .5, 3, .5, fill=DENIM_LN, opacity=.6)
            legs += taper(f"M {X(220)},1268 C {X(250)},1290 {X(260)},1320 {X(250)},1350", .5, 2.4, .5, fill=DENIM_LN, opacity=.4)
            fx = a
            legs += d.shaded(f"M {X(300 + fx)},1680 C {X(290 + fx)},1730 {X(300 + fx)},1770 {X(340 + fx)},1776 L {X(450 + fx)},1778 C {X(482 + fx)},1778 {X(488 + fx)},1754 {X(470 + fx)},1740 C {X(440 + fx)},1720 {X(410 + fx)},1702 {X(380 + fx)},1680 Z",
                             SHOE if dx == 0 else SHOE_SH, [(f"M {X(280 + fx)},1758 L {X(500 + fx)},1760 L {X(500 + fx)},1800 L {X(280 + fx)},1800 Z", SOLE, .9)], line=SOLE, lw=2.4)
        L.append(d.layer('legs', legs))
    n_before = len(L)
    if head:
        L.append(d.layer('head', head_side(d, E), transform=HEAD_T + (' rotate(5,0,240)' if sit else '')))
    if sit:   # kurti draped over the lap (thighs horizontal at hip height, knee at +x)
        kurti = ("M -40,326 C -80,340 -110,380 -112,440 C -116,560 -98,700 -86,830 C -96,950 -130,1060 -150,1180 C -150,1230 -120,1250 -60,1250 "
                 "C -40,1300 100,1304 250,1302 C 310,1302 370,1304 406,1292 C 402,1252 382,1236 332,1232 "
                 "C 262,1228 204,1218 172,1178 C 144,1100 132,960 126,830 C 134,780 150,720 168,700 C 194,676 206,610 196,560 C 186,500 156,430 120,380 C 100,350 70,332 50,326 Z")
        ksh = [("M -140,300 C -100,500 -90,700 -80,860 C -90,1000 -120,1120 -150,1260 L -200,1260 L -200,300 Z", KURTI_SH, 1),
               ("M -100,1300 C 60,1296 260,1300 406,1292 L 406,1320 L -100,1320 Z", KURTI_SH, .5), ("M 172,1178 C 220,1230 300,1240 380,1250 L 380,1264 C 300,1256 220,1250 160,1200 Z", KURTI_SH, .5),
               ("M 40,700 C 90,712 140,712 168,700 C 140,730 90,734 40,716 Z", KURTI_DP, .45)]
        folds = "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.8) for p, w in [
            ("M 20,1200 C 80,1240 180,1262 300,1270", 3), ("M 60,1140 C 100,1190 180,1226 260,1244", 2.5), ("M 400,1260 C 396,1272 392,1282 384,1290", 2.5),
            ("M -100,1000 C -116,1100 -134,1180 -146,1260", 3), ("M 330,1240 C 350,1260 370,1276 396,1284", 2.5), ("M 100,860 C 106,920 110,980 110,1040", 2),
            ("M 140,1000 C 150,1080 160,1140 176,1180", 2)])
        drape = d.shaded("M 364,1286 C 394,1306 410,1338 406,1374 C 390,1360 374,1330 356,1298 Z", KURTI, [("M 380,1300 C 400,1330 406,1350 404,1374 L 420,1374 L 420,1300 Z", KURTI_SH, .8)], line=CLOTH_LN, lw=2.4)
        folds += drape + taper("M 406,1374 C 396,1366 388,1356 380,1344", 6, 7, 6, fill=TRIM)
    else:
        kurti = ("M -40,326 C -80,340 -110,380 -112,440 C -116,560 -98,700 -86,830 C -100,960 -128,1180 -156,1446 C -100,1466 -20,1458 40,1472 "
                 "C 100,1482 160,1466 214,1478 C 190,1240 150,1000 126,830 C 134,780 150,720 168,700 C 194,676 206,610 196,560 "
                 "C 186,500 156,430 120,380 C 100,350 70,332 50,326 Z")
        ksh = [("M -140,300 C -100,500 -90,700 -80,860 C -92,1000 -116,1220 -130,1460 L -200,1460 L -200,300 Z", KURTI_SH, 1),
               ("M 40,700 C 90,712 140,712 168,700 C 140,730 90,734 40,716 Z", KURTI_DP, .45),
               ("M 60,900 C 80,1080 100,1260 112,1470 L 140,1470 C 124,1260 100,1080 72,898 Z", KURTI_DP, .45)]
        folds = "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.8) for p, w in [
            ("M -80,900 C -96,1060 -116,1260 -136,1450", 3), ("M 64,900 C 84,1080 104,1260 118,1468", 3), ("M 150,1000 C 168,1160 186,1320 200,1470", 2.5),
            ("M 168,704 C 140,760 110,800 80,840", 2)])
    khi = [("M 120,440 C 160,480 190,540 190,600 C 172,560 150,510 120,440 Z", KURTI_HI, .75)]
    hem = "" if sit else taper("M -156,1446 C -100,1466 -20,1458 40,1472 C 100,1482 160,1466 214,1478", 15, 16, 15, fill=TRIM)
    L.append(d.layer('torso', d.shaded(kurti, KURTI, ksh, khi, line=CLOTH_LN, lw=2.6) + folds + hem
                     + taper("M 46,330 C 70,360 96,380 120,384", 6, 8, 6, fill=TRIM)
                     + (taper("M -130,1306 C 60,1298 260,1306 406,1292", 12, 14, 12, fill=TRIM) if sit else "")))
    # arm (side view: hangs at the side, slightly forward; or rests on the lap when sitting)
    if sit:
        sleeve = ("M -60,350 C -110,354 -124,420 -120,480 C -118,580 -112,700 -100,800 C -96,850 -60,870 -20,850 "
                  "C -14,780 -16,700 -18,620 C -18,540 -14,460 -10,420 C -12,380 -30,352 -60,350 Z")
        L.append(d.layer('arm', d.shaded("M 60,959 L 176,1108 L 144,1132 L 20,991 Z", SKIN, [("M 20,991 L 144,1132 L 160,1120 L 40,975 Z", SKIN_SH, .8)], line=LINE, lw=2.4)
                         + f'<g transform="translate(160,1120) rotate(-38) scale(.86)">{relaxed5(d)}</g>' + bangles(150, 1106, 24)
                         + d.shaded(sleeve, KURTI, [("M -130,350 C -124,500 -116,640 -100,800 L -140,800 Z", KURTI_SH, 1)], line=CLOTH_LN, lw=2.6)
                         + d.shaded("M -25,813 L 91,970 L 31,1018 L -95,867 C -100,840 -60,800 -25,813 Z", KURTI, [("M -95,867 L 31,1018 L 50,1000 L -70,850 Z", KURTI_SH, .7)], line=CLOTH_LN, lw=2.6)
                         + taper("M -90,830 C -70,850 -50,856 -30,850", .5, 3, .5, fill=KURTI_DP, opacity=.8) + taper("M -70,860 C -50,880 -30,884 -10,876", .5, 2.5, .5, fill=KURTI_DP, opacity=.7)
                         + taper("M 91,970 L 31,1018", 12, 14, 12, fill=TRIM)))
    else:
        sleeve = ("M -60,350 C -112,352 -126,420 -122,480 C -120,580 -112,700 -110,820 C -108,900 -104,980 -100,1040 L -14,1046 "
                  "C -16,980 -16,900 -20,820 C -22,700 -20,580 -14,480 C -12,400 -26,352 -60,350 Z")
        fore = "M -96,1000 C -90,1060 -84,1120 -78,1160 L -26,1160 C -24,1110 -20,1050 -18,1000 Z"
        L.append(d.layer('arm', d.shaded(fore, SKIN, [("M -110,1000 L -70,1000 C -66,1060 -62,1120 -60,1170 L -110,1170 Z", SKIN_SH, 1)], line=LINE, lw=2.4)
                         + f'<g transform="translate(-52,1150) scale(.86)">{relaxed5(d)}</g>' + bangles(-52, 1132, 28)
                         + d.shaded(sleeve, KURTI, [("M -130,350 C -124,500 -116,700 -110,1050 L -150,1050 Z", KURTI_SH, 1), ("M -112,800 C -90,794 -50,800 -18,816 C -50,836 -90,840 -112,830 Z", KURTI_DP, .45)],
                                    [("M -90,370 C -70,362 -48,366 -34,380 C -54,382 -74,386 -90,398 Z", KURTI_HI, .7)], line=CLOTH_LN, lw=2.6)
                         + taper("M -110,810 C -80,804 -50,808 -22,822", .5, 3, .5, fill=KURTI_DP, opacity=.8) + taper("M -108,846 C -80,842 -50,848 -24,860", .5, 2.5, .5, fill=KURTI_DP, opacity=.7)
                         + taper("M -102,1036 C -72,1048 -42,1050 -14,1042", 12, 14, 12, fill=TRIM) + taper("M -102,1022 C -72,1034 -42,1036 -14,1028", 1.5, 2.5, 1.5, fill=GOLD)))
    if sit:
        L[n_before:] = [f'<g transform="rotate(7,40,1300)">' + "".join(L[n_before:]) + '</g>']
    return "".join(L)

# ─────────────────────────── BACK ───────────────────────────
def head_back(d, E=None):
    L = []
    L.append(d.layer('neck', d.shaded("M -62,100 C -58,190 -62,250 -76,330 L 76,330 C 62,250 58,190 62,100 Z", SKIN, [("M -80,100 L -30,100 C -34,200 -40,280 -44,340 L -80,340 Z", SKIN_SH, 1)], line=LINE, lw=2.2)))
    ears = ""
    for k in (0, 1):
        e = "M 140,-6 C 166,-16 182,8 178,34 C 174,58 160,74 140,70 Z"
        ears += d.shaded(mirror(e) if k else e, SKIN, [((mirror if k else (lambda z: z))("M 150,-10 L 190,-10 L 190,80 L 150,80 Z"), SKIN_SH, .7)], line=LINE, lw=2.2)
        ears += f'<circle cx="{-162 if k else 162}" cy="74" r="12" fill="none" stroke="#D8A23A" stroke-width="4"/>'
    L.append(d.layer('ears', ears))
    mass = sym((0, -252), [((80, -256), (162, -236), (186, -160)), ((206, -80), (186, 30), (124, 86)), ((84, 120), (44, 130), (0, 132))])
    strands = "".join(taper(p if k == 0 else mirror(p), .5, w, .5, peak=.45, fill=c) for p, w, c in [
        ("M 10,-246 C 120,-240 190,-140 30,128", 5, HAIR_HI), ("M 12,-220 C 100,-200 150,-90 24,126", 5, HAIR_MID), ("M 8,-190 C 60,-150 80,-40 16,124", 4, HAIR_HI),
        ("M 150,-170 C 196,-90 160,40 40,130", 4, HAIR_MID), ("M 186,-80 C 190,0 150,70 52,134", 3.5, HAIR_HI)] for k in (0, 1))
    strands += "".join(taper(p if k == 0 else mirror(p), .3, 2.2, .3, fill=HAIR_LN, opacity=.85) for p in
                       ["M 40,-240 C 150,-210 170,-70 28,126", "M 120,-200 C 186,-120 150,30 36,128", "M 6,-200 C 40,-120 40,0 10,122"] for k in (0, 1))
    edge = lock_edge(mass, .04, .40, 6, bulge=5, side=-1, fill=HAIR, ink=HAIR_LN, hi=HAIR_MID) + lock_edge(mass, .60, .96, 6, bulge=5, side=-1, fill=HAIR, ink=HAIR_LN, hi=HAIR_MID)
    sheen = "".join(taper(p if k == 0 else mirror(p), .3, w, .3, fill='#8A5A40', opacity=.9) for p, w in [("M 20,-236 C 70,-232 120,-214 150,-186", 5)] for k in (0, 1))
    knot = "M -40,110 C -60,150 -40,196 0,200 C 40,204 64,170 54,130 C 46,100 -20,90 -40,110 Z"
    L.append(d.layer('hair', edge + d.shaded(mass, HAIR, [("M -150,-100 C -200,-20 -190,60 -150,110 L -240,120 L -240,-100 Z", '#000', .3)], line=HAIR_LN, lw=2.2) + strands + sheen
                     + d.shaded(knot, HAIR, [("M -50,160 C -20,200 30,206 60,170 L 60,220 L -60,220 Z", '#000', .35)], line=HAIR_LN, lw=2)
                     + taper("M -36,118 C -10,104 24,108 48,126", .3, 3, .3, fill=HAIR_HI) + taper("M -44,146 C -14,156 22,156 54,144", .3, 2.4, .3, fill=HAIR_LN)
                     + taper("M -36,174 C -12,186 22,186 46,172", .3, 2.6, .3, fill=HAIR_HI)))
    return "".join(L)

def body_back(d, E=None):
    L = []
    legR = ("M 236,1260 C 250,1440 222,1640 198,1772 C 190,1820 194,1870 204,1940 C 214,2030 192,2140 176,2230 C 170,2270 166,2300 164,2318 "
            "L 104,2322 C 100,2280 96,2230 94,2180 C 90,2100 92,2000 98,1940 C 100,1870 104,1830 104,1790 C 100,1640 30,1440 12,1260 Z")
    for k in (1, 0):
        f = mirror if k else (lambda z: z)
        L.append(d.layer('leg_' + ('right' if k else 'left'), d.shaded(f(legR), DENIM, [(f("M 236,1260 C 250,1440 222,1640 198,1772 C 190,1820 194,1870 204,1940 C 214,2030 192,2140 176,2230 L 166,2320 L 150,2320 C 160,2200 172,2050 168,1920 C 166,1840 170,1700 190,1500 Z"), DENIM_SH, 1)], line=DENIM_LN, lw=2.4)
                         + taper(f("M 112,1800 C 136,1790 166,1790 194,1800"), .5, 3, .5, fill=DENIM_LN, opacity=.55) + taper(f("M 116,1826 C 140,1836 168,1836 190,1826"), .5, 2.2, .5, fill=DENIM_LN, opacity=.4)
                         + d.shaded(f("M 100,2300 C 94,2350 98,2406 126,2420 L 172,2420 C 200,2406 204,2350 168,2300 Z"), SHOE, [(f("M 80,2396 L 210,2396 L 210,2440 L 80,2440 Z"), SOLE, .9)], line=SOLE, lw=2.4)))
    L.append(d.layer('head', head_back(d, E), transform=HEAD_T))
    kurti = sym((0, 326), [((50, 322), (90, 322), (112, 326)), ((170, 336), (218, 350), (236, 380)), ((250, 420), (246, 500), (232, 560)),
                           ((222, 640), (198, 760), (180, 830)), ((196, 960), (250, 1150), (290, 1446)), ((250, 1470), (210, 1458), (170, 1470)),
                           ((120, 1488), (60, 1478), (0, 1486))])
    ksh = [("M -260,340 C -220,500 -200,700 -186,840 C -200,1000 -236,1250 -262,1480 L -330,1480 L -330,340 Z", KURTI_SH, 1),
           ("M -150,470 C -100,520 -60,560 -40,620 C -80,580 -120,540 -150,500 Z", KURTI_SH, .4), ("M 150,470 C 100,520 60,560 40,620 C 80,580 120,540 150,500 Z", KURTI_SH, .5),
           ("M -180,830 C -100,846 100,846 180,830 C 120,866 -120,866 -180,848 Z", KURTI_SH, .45)]
    folds = "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.75) for p, w in [
        ("M -110,900 C -126,1060 -150,1260 -168,1468", 3.5), ("M 0,910 C 0,1080 0,1280 0,1484", 3), ("M 110,900 C 126,1060 150,1260 168,1468", 3.5),
        ("M 0,350 L 0,830", 2), ("M -120,840 C -80,820 -40,816 0,820", 2), ("M 120,840 C 80,820 40,816 0,820", 2)])
    HEM = "M -290,1446 C -250,1470 -210,1458 -170,1470 C -120,1488 -60,1478 0,1486 C 60,1478 120,1488 170,1470 C 210,1458 250,1470 290,1446"
    L.append(d.layer('torso', d.shaded(kurti, KURTI, ksh, line=CLOTH_LN, lw=2.6) + folds + taper(HEM, 15, 16, 15, fill=TRIM) + taper("M -70,326 C -30,344 30,344 70,326", 6, 8, 6, fill=TRIM)))
    # braid: from the nape knot over her right shoulder (viewer's right in back view)
    L.append(d.layer('braid', braid(d, 0, 0, "M 8,236 C 40,276 116,316 178,364", n=6, w=40)))
    sleeveR = ("M 210,352 C 262,346 286,384 288,440 C 292,520 284,580 284,640 C 286,720 296,780 298,830 C 300,900 296,980 292,1040 "
               "L 212,1048 C 214,980 216,900 214,840 C 214,790 206,740 206,700 C 204,620 204,540 206,480 C 206,420 200,380 210,352 Z")
    for k in (0, 1):
        f = mirror if k else (lambda z: z)
        fore = f("M 290,1000 C 290,1060 284,1120 278,1160 L 222,1162 C 220,1110 214,1050 214,1000 Z")
        L.append(d.layer('arm_' + ('left' if k else 'right'), d.shaded(fore, SKIN, [(f("M 300,1000 L 262,1000 C 260,1060 256,1120 254,1170 L 300,1170 Z"), SKIN_SH, .8)], line=LINE, lw=2.4)
                         + f'<g transform="translate({-250 if k else 250},1150) scale({-.86 if k else .86},.86)">{relaxed5(d)}</g>' + bangles(-250 if k else 250, 1132, 30)
                         + d.shaded(f(sleeveR), KURTI, [(f("M 270,350 C 300,500 300,760 300,1060 L 340,1060 L 340,350 Z"), KURTI_SH, 1)], line=CLOTH_LN, lw=2.6)
                         + taper(f("M 216,808 C 240,800 266,806 290,822"), .5, 3, .5, fill=KURTI_DP, opacity=.8)
                         + taper(f("M 292,1036 C 264,1048 236,1050 212,1044"), 12, 14, 12, fill=TRIM)))
    return "".join(L)
