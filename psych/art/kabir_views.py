"""Kabir: front, side (profile facing right, we see his left side; watch on the left wrist) and back views,
plus the sitting pose. Same measurements as kabir.py."""
import sys
sys.path.insert(0, 'tools')
from brush import Doc, taper, lock_edge
from asha_views import sym, mirror
from asha_q import eye_art
from kabir import *   # palette, helpers, HEAD_T, hand, watch, mouth, palette()

I = lambda z: z

def lips_front(d, mouth_='neutral'):
    up = "M -40,132 C -26,124 -10,120 0,123 C 10,120 26,124 40,132 C 20,134 -20,134 -40,132 Z"
    lo = "M -36,133 C -18,135 18,135 36,133 C 28,146 14,152 0,152 C -14,152 -28,146 -36,133 Z"
    line = "M -44,132 C -20,135 20,135 44,132"
    if mouth_ == 'smile':
        up = "M -42,128 C -26,122 -10,120 0,123 C 10,120 26,122 42,128 C 20,134 -20,134 -42,128 Z"
        lo = "M -38,130 C -18,138 18,138 38,130 C 30,146 14,152 0,152 C -14,152 -30,146 -38,130 Z"
        line = "M -48,124 C -20,140 20,140 48,124"
    return d.shaded(lo, LIP_L, lights=[("M -14,142 C -4,139 8,139 14,142 C 6,146 -6,146 -14,142 Z", LIP_HI, .8)]) + d.shaded(up, LIP_U) + taper(line, 1, 3.6, 1, fill='#3E1A12')

# ─────────── FRONT ───────────
def head_front(d, E=None):
    E = E or {}; L = []
    L.append(d.layer('neck', d.shaded("M -80,130 C -76,200 -80,262 -94,350 L 94,350 C 80,262 76,200 80,130 Z", SKIN,
                                       [("M -100,124 C -50,220 50,220 100,124 L 100,250 L -100,250 Z", SKIN_SH, 1), ("M -100,260 L -56,260 C -60,300 -62,330 -64,360 L -100,360 Z", SKIN_SH, .6)], line=LINE, lw=2.4)))
    ears = ""
    for k in (0, 1):
        f = mirror if k else I
        ears += d.shaded(f("M 160,-10 C 188,-20 204,6 200,34 C 196,62 180,80 160,76 C 154,54 154,12 160,-10 Z"), SKIN, [(f("M 166,-14 C 176,20 174,54 160,78 L 144,78 L 144,-14 Z"), SKIN_SH, 1)], line=LINE, lw=2.4)
        ears += taper(f("M 184,12 C 192,26 188,48 176,58"), 1, 3.6, 1, fill=SKIN_DP)
    L.append(d.layer('ears', ears))
    face = sym((0, -216), [((64, -216), (140, -194), (162, -120)), ((172, -80), (170, -30), (166, 10)), ((162, 66), (154, 116), (130, 154)), ((100, 190), (56, 208), (0, 208))])
    fsh = [("M -180,-80 C -160,-20 -158,70 -130,130 C -100,180 -40,204 0,210 L -220,250 Z", SKIN_SH, 1),
           ("M -170,-110 C -110,-120 -40,-126 0,-150 C 40,-126 110,-120 170,-110 L 170,-250 L -170,-250 Z", SKIN_SH, .85),
           ("M -22,28 C -26,48 -24,66 -12,78 C -16,62 -14,46 -10,28 Z", SKIN_SH, .5),
           ("M -112,-26 C -86,-40 -36,-42 -16,-22 C -40,-16 -86,-14 -112,-26 Z", SKIN_SH, .45), ("M 112,-26 C 86,-40 36,-42 16,-22 C 40,-16 86,-14 112,-26 Z", SKIN_SH, .35)]
    fhi = [("M -40,-96 C 0,-106 40,-102 74,-86 C 40,-88 0,-88 -40,-96 Z", SKIN_HI, .7), ("M 100,14 C 120,10 136,22 138,40 C 126,32 110,26 100,14 Z", SKIN_HI, .7), ("M 2,20 C 6,38 8,52 8,62 C 4,52 2,38 2,20 Z", SKIN_HI, .8)]
    L.append(d.layer('face', d.shaded(face, SKIN, fsh, fhi, line=LINE, lw=2.4)))
    beard = sym((0, 214), [((62, 214), (134, 192), (158, 136)), ((168, 96), (170, 50), (166, 10)), ((160, 50), (150, 96), (128, 120)),
                           ((100, 140), (70, 138), (50, 146)), ((40, 160), (24, 168), (0, 168))])
    stub = "".join(taper(mirror(p) if k else p, .3, 2.2, .3, fill=HAIR_MID, opacity=.9) for p in ["M 150,90 C 140,140 110,180 60,200", "M 100,150 C 80,180 40,196 10,200"] for k in (0, 1))
    moust = sym((0, 118), [((18, 110), (40, 110), (56, 124)), ((44, 126), (22, 122), (0, 126))])
    L.append(d.layer('beard', d.shaded(beard, HAIR, [("M -170,20 C -160,120 -120,190 -40,212 L -40,240 L -200,240 Z", '#000', .25)], line=HAIR_LN, lw=1.6) + stub + d.shaded(moust, HAIR, line=HAIR_LN, lw=1.4)))
    eyeR = ("M 28,6 C 42,-22 84,-28 100,-2 C 84,18 48,22 28,6 Z", 64, 0, 18, 20, "M 24,8 C 40,-28 86,-34 104,-4", "M 34,12 C 52,24 82,20 96,6",
            "M 30,-28 C 52,-44 86,-42 104,-22", [], (26, 102))
    def mir(t):
        sh, cx, cy, rx, ry, la, lo, cr, fl, ext = t
        return (mirror(sh), -cx, cy, rx, ry, mirror(la), mirror(lo), mirror(cr), [], (-ext[1], -ext[0]))
    with palette():
        L.append(eye_art(d, E, 'eye_right', *eyeR, sc=.86)); L.append(eye_art(d, E, 'eye_left', *mir(eyeR), sc=.86))
    up_, tilt = E.get('brow', 0) * 12, E.get('tilt', 0)
    bR = "M 18,-44 C 44,-60 90,-62 118,-42"
    L.append(d.layer('brows', f'<g transform="translate(0,{-up_}) rotate({tilt * 12},118,-42)">' + taper(bR, 7, 13, 4, peak=.4, fill=HAIR) + '</g>'
                     + f'<g transform="translate(0,{-up_}) rotate({-tilt * 12},-118,-42)">' + taper(mirror(bR), 7, 13, 4, peak=.4, fill=HAIR) + '</g>'))
    L.append(d.layer('nose', taper("M -8,-14 C -10,16 -12,44 -16,62", .5, 2.6, .8, fill=SKIN_DP, opacity=.5) + taper("M -22,76 C -10,88 10,88 22,76", 1.2, 4.6, 1.2, fill=LINE)
                     + taper("M -26,68 C -32,76 -28,84 -20,86", .5, 2.6, .5, fill=LINE, opacity=.8) + taper("M 26,68 C 32,76 28,84 20,86", .5, 2.6, .5, fill=LINE, opacity=.8)
                     + f'<ellipse cx="2" cy="64" rx="8" ry="6" fill="{SKIN_HI}" opacity=".9"/>'))
    L.append(d.layer('mouth', lips_front(d, E.get('mouth', 'neutral'))))
    top = sym((0, -272), [((90, -276), (170, -240), (178, -150)), ((182, -110), (174, -84), (166, -62)), ((150, -100), (120, -134), (60, -142)), ((30, -146), (12, -152), (0, -150))])
    import random; rnd = random.Random(3)
    fade = "".join(f'<path d="{(mirror if k else I)("M 168,-80 C 178,-30 176,4 168,22 C 160,24 154,18 152,8 C 154,-24 154,-50 146,-84 Z")}" fill="{fade_fill(d)}"/>' for k in (0, 1))
    fade += "".join(stubble([((1 if k else -1) * -(150 + rnd.random() * 22), -70 + rnd.random() * 86, 3, 7)]) for k in (0, 1) for _ in range(14))
    waves = "".join(taper(mirror(p) if k else p, .4, w, .4, fill=c) for p, w, c in [
        ("M 4,-264 C 40,-250 60,-262 100,-246 C 130,-234 150,-210 164,-180", 6, HAIR_HI), ("M 4,-222 C 40,-210 70,-222 104,-206 C 130,-194 146,-170 156,-140", 5, HAIR_MID),
        ("M 10,-186 C 40,-176 70,-186 100,-172", 4, HAIR_HI)] for k in (0, 1))
    L.append(d.layer('hair', fade + lock_edge(top, .03, .97, 16, bulge=10, side=-1, fill=HAIR, ink=HAIR_LN, hi=HAIR_MID)
                     + d.shaded(top, HAIR, [("M -178,-150 C -170,-220 -110,-260 -40,-270 L -200,-280 Z", '#000', .3)], line=HAIR_LN, lw=2.4) + waves
                     + d.shaded("M -40,-150 C -10,-170 30,-170 60,-146 C 40,-150 20,-146 6,-136 C -8,-144 -24,-148 -40,-150 Z", HAIR, line=HAIR_LN, lw=1.8)))
    return "".join(L)

def body_front(d, E=None):
    L = []
    legR = ("M 252,1300 C 264,1480 240,1680 222,1840 C 216,1900 218,1980 222,2060 C 228,2200 218,2320 214,2392 L 110,2398 "
            "C 106,2320 102,2200 106,2060 C 108,1980 110,1900 110,1840 C 106,1680 48,1480 12,1300 Z")
    for k in (1, 0):
        f = mirror if k else I
        L.append(d.layer('leg_' + ('right' if k else 'left'), d.shaded(f(legR), CHINO, [(f("M 252,1300 C 264,1480 240,1680 222,1840 C 216,1900 218,1980 222,2060 C 228,2200 218,2320 214,2392 L 196,2394 C 200,2250 206,2100 196,1960 C 190,1860 200,1700 220,1500 Z"), CHINO_SH, 1)], line=CHINO_LN, lw=2.4)
                         + taper(f("M 114,1846 C 140,1862 186,1862 216,1846"), .5, 3, .5, fill=CHINO_DP, opacity=.55) + taper(f("M 116,2334 C 146,2350 186,2350 212,2338"), .5, 3, .5, fill=CHINO_DP, opacity=.6)
                         + taper(f("M 150,1420 C 160,1560 158,1700 150,1830"), .5, 3, .5, fill=CHINO_HI, opacity=.8) + taper(f("M 40,1320 C 70,1360 110,1370 140,1364"), .5, 2.5, .5, fill=CHINO_DP, opacity=.45)
                         + d.shaded(f("M 102,2372 C 90,2440 96,2498 132,2506 L 196,2506 C 232,2498 238,2440 224,2372 Z"), SNK, [(f("M 84,2478 L 244,2478 L 244,2520 L 84,2520 Z"), SNK_SOLE, 1)], line=SNK_LN, lw=2.4)
                         + "".join(taper(f(l), 2, 3, 2, fill='#BDB3A4') for l in ["M 140,2400 L 186,2400", "M 138,2420 L 188,2420", "M 136,2440 L 190,2440"])))
    L.append(d.layer('head', head_front(d, E), transform=HEAD_T))
    shirt = sym((0, 346), [((60, 342), (110, 342), (132, 348)), ((192, 360), (252, 370), (274, 400)), ((294, 440), (292, 520), (280, 600)),
                           ((266, 700), (246, 820), (238, 900)), ((238, 1000), (246, 1150), (252, 1304)), ((170, 1322), (80, 1326), (0, 1326))])
    ssh = [("M -290,380 C -250,560 -240,760 -236,920 C -238,1080 -246,1200 -250,1320 L -330,1320 L -330,380 Z", SHIRT_SH, 1),
           ("M -238,890 C -150,910 150,910 238,890 C 150,930 -150,930 -238,910 Z", SHIRT_SH, .4)]
    shi = [("M 150,430 C 200,470 230,540 234,610 C 214,560 184,500 150,430 Z", SHIRT_HI, .6)]
    folds = "".join(taper(mirror(p) if k else p, .5, w, .5, fill=SHIRT_DP, opacity=.8) for p, w in [("M 230,930 C 180,950 120,956 70,952", 2.5), ("M 200,1100 C 196,1180 196,1250 200,1310", 2.2),
                                                                                                    ("M 240,560 C 210,600 194,640 186,690", 2.4)] for k in (0, 1))
    tee = "M -52,350 C -50,500 -46,900 -40,1326 L 40,1326 C 46,900 50,500 52,350 Z"
    plk = "".join(taper((mirror if k else I)("M 52,354 C 50,500 46,900 40,1324"), 3, 3.5, 3, fill=SHIRT_DP) for k in (0, 1))
    btn = "".join(f'<circle cx="56" cy="{y}" r="6" fill="#E8E2D6" stroke="{SHIRT_DP}" stroke-width="1.5"/>' for y in (700, 880, 1060, 1240))
    pockets = "".join(d.shaded((mirror if k else I)("M 96,520 L 196,516 L 198,628 C 168,636 124,636 100,630 Z"), SHIRT, [((mirror if k else I)("M 96,520 L 196,516 L 196,550 L 96,554 Z"), SHIRT_SH, .8)], line=SHIRT_LN, lw=2)
                      + f'<circle cx="{-146 if k else 146}" cy="540" r="4.5" fill="#E8E2D6"/>' for k in (0, 1))
    collars = "".join(d.shaded((mirror if k else I)("M 40,330 C 70,350 108,358 132,350 C 120,392 98,422 66,440 C 56,410 46,376 40,330 Z"), SHIRT,
                               [((mirror if k else I)("M 66,440 C 98,422 120,392 132,350 L 140,370 C 120,410 96,436 70,450 Z"), SHIRT_SH, .8)], line=SHIRT_LN, lw=2.2) for k in (0, 1))
    L.append(d.layer('torso', d.shaded(shirt, SHIRT, ssh, shi, line=SHIRT_LN, lw=2.8) + folds
                     + d.shaded(tee, TEE, [("M -52,350 C -50,500 -46,900 -40,1326 L -20,1326 C -26,900 -30,500 -30,350 Z", TEE_SH, .9)]) + taper("M -50,352 C -20,384 20,384 50,352", 4, 5, 4, fill=TEE_SH)
                     + plk + btn + pockets + collars + taper("M -252,1304 C -170,1322 170,1322 252,1304", 4, 5, 4, fill=SHIRT_DP)))
    slR = ("M 252,370 C 302,364 334,404 338,470 C 344,560 338,640 338,720 C 338,790 344,850 346,890 L 254,900 C 252,850 252,790 252,720 "
           "C 250,640 246,560 248,500 C 248,440 242,400 252,370 Z")
    for k in (1, 0):
        f = mirror if k else I
        L.append(d.layer('arm_' + ('right' if k else 'left'),
                         d.shaded(f("M 258,936 C 258,1020 266,1120 274,1214 L 334,1214 C 340,1120 348,1020 350,940 Z"), SKIN, [(f("M 360,940 L 320,940 C 316,1030 312,1120 310,1220 L 360,1220 Z"), SKIN_SH, 1)],
                                  [(f("M 286,980 C 292,1040 294,1100 292,1160 C 284,1100 282,1040 286,980 Z"), SKIN_HI, .6)], line=LINE, lw=2.4)
                         + f'<g transform="translate({-302 if k else 302},1206) scale({.98 if k else -.98},.98)">{hand("relaxed", d)}</g>'
                         + ("" if k else watch(302, 1188, 0, 52))
                         + d.shaded(f(slR), SHIRT, [(f("M 320,370 C 350,520 350,760 350,900 L 380,900 L 380,370 Z"), SHIRT_SH, 1)], [(f("M 266,392 C 290,384 314,390 328,408 C 306,408 284,410 266,420 Z"), SHIRT_HI, .7)], line=SHIRT_LN, lw=2.6)
                         + taper(f("M 270,480 C 266,580 266,680 274,780"), .5, 2.5, .5, fill=SHIRT_DP, opacity=.8)
                         + d.shaded(f("M 250,886 C 282,876 324,878 352,890 L 354,942 C 324,932 282,930 248,940 Z"), SHIRT, [(f("M 248,914 L 354,918 L 354,944 L 248,942 Z"), SHIRT_SH, .7)], line=SHIRT_LN, lw=2.4)
                         + taper(f("M 252,912 C 282,906 322,908 352,918"), .5, 2.5, .5, fill=SHIRT_DP)))
    return "".join(L)

# ─────────── SIDE ───────────
PROFILE = ("M -160,-170 C -60,-236 96,-226 136,-140 C 146,-110 148,-80 142,-56 C 138,-40 138,-26 144,-14 C 158,12 172,44 180,68 "
           "C 182,78 174,84 162,84 C 156,86 152,92 154,100 C 158,108 160,116 156,122 C 154,126 152,130 156,134 C 160,140 158,150 150,154 "
           "C 144,158 142,164 146,172 C 150,186 146,204 128,210 C 90,220 40,214 10,198 C -30,184 -70,150 -90,110 C -120,90 -160,40 -178,-40 "
           "C -188,-100 -180,-150 -160,-170 Z")

def head_side(d, E=None):
    E = E or {}; L = []
    L.append(d.layer('neck', d.shaded("M -96,110 C -100,200 -108,270 -124,360 L 108,360 C 88,290 74,236 62,196 C 10,190 -60,160 -96,110 Z", SKIN,
                                       [("M -110,100 C -60,170 10,200 70,200 L 70,250 L -110,250 Z", SKIN_SH, 1)], line=LINE, lw=2.4)
                     + taper("M 40,240 C 50,256 54,270 52,286", .5, 3, .5, fill=SKIN_DP, opacity=.7)))
    L.append(d.layer('face', d.shaded(PROFILE, SKIN, [("M -210,-60 C -150,-40 -120,60 -70,140 C -30,180 40,200 130,210 L 130,250 L -210,250 Z", SKIN_SH, .9),
                                                      ("M -160,-140 C -60,-120 40,-130 130,-150 L 130,-250 L -160,-250 Z", SKIN_SH, .85)],
                                       [("M 60,-100 C 90,-104 116,-96 130,-80 C 110,-82 84,-88 60,-100 Z", SKIN_HI, .7), ("M 146,10 C 158,26 168,44 174,62 C 162,48 152,30 146,10 Z", SKIN_HI, .8)], line=LINE, lw=2.4)
                     + taper("M 162,84 C 156,86 152,92 154,100", .5, 2.8, .5, fill=LINE) + taper("M 156,68 C 148,70 144,78 150,82", .5, 2.6, .5, fill=LINE, opacity=.8)))
    beard = ("M -40,-6 C -52,46 -72,96 -92,110 C -60,162 0,208 60,216 C 100,222 140,216 152,198 C 156,182 150,172 146,168 C 136,166 130,160 126,152 "
             "C 112,148 98,142 86,130 C 56,124 20,100 -6,60 C -18,40 -28,14 -40,-6 Z")
    L.append(d.layer('beard', d.shaded(beard, HAIR, [("M -100,110 C -40,190 40,220 120,218 L 120,240 L -100,240 Z", '#000', .25)], line=HAIR_LN, lw=1.6)
                     + "".join(taper(p, .3, 2.2, .3, fill=HAIR_MID, opacity=.9) for p in ["M -60,80 C -30,140 30,190 100,206", "M -30,40 C 0,100 50,150 120,170"])
                     + d.shaded("M 130,118 C 142,110 156,110 160,118 C 150,124 140,124 130,118 Z", HAIR, line=HAIR_LN, lw=1.2)))
    L.append(d.layer('mouth', d.shaded("M 136,118 C 144,114 152,116 156,122 L 136,128 Z", LIP_U) + d.shaded("M 134,130 L 156,134 C 160,140 158,150 150,154 C 142,152 136,146 134,130 Z", LIP_L)
                     + taper("M 126,130 C 136,132 146,132 156,134", 1, 3.2, 1, fill='#3E1A12')))
    with palette():
        L.append(eye_art(d, {**E, 'gaze': (.6, E.get('gaze', (0, 0))[1])}, 'eye', "M 84,-6 C 94,-22 114,-22 122,-4 C 114,8 96,10 84,-6 Z", 108, -4, 9, 15,
                         "M 80,-8 C 92,-28 116,-28 126,-6", "M 90,4 C 102,10 114,8 120,0", "M 84,-28 C 98,-40 118,-38 128,-26", [], (82, 124), sc=.86))
    L.append(d.layer('brows', f'<g transform="translate(0,{-E.get("brow", 0) * 12})">' + taper("M 64,-44 C 90,-58 118,-56 138,-42", 7, 13, 4, peak=.35, fill=HAIR) + '</g>'))
    top = ("M 136,-148 C 124,-226 40,-276 -54,-270 C -160,-262 -238,-190 -236,-90 C -234,-40 -222,0 -204,30 L -170,10 C -176,-30 -170,-70 -150,-96 "
           "C -100,-120 -20,-136 136,-148 Z")
    fade = "M -150,-96 C -180,-60 -196,-10 -204,30 C -176,80 -134,106 -98,106 C -102,60 -98,20 -86,-20 C -100,-52 -122,-80 -150,-96 Z"
    waves = "".join(taper(p, .4, w, .4, fill=c) for p, w, c in [("M 120,-170 C 80,-200 60,-190 20,-220 C -20,-246 -70,-240 -110,-250", 6, HAIR_HI),
                                                              ("M 110,-150 C 70,-170 40,-160 0,-180 C -40,-200 -90,-196 -140,-210", 5, HAIR_MID),
                                                              ("M -150,-220 C -190,-190 -210,-150 -220,-100", 4, HAIR_HI)])
    import random; rnd = random.Random(5)
    cf = d.clip(fade)
    L.append(d.layer('hair', f'<path d="{fade}" fill="url(#kfadeH)"/>' + (fade_fill(d) and '') + f'<g clip-path="url(#{cf})">' + stubble([(-200 + rnd.random() * 110, -80 + rnd.random() * 180, 5, 6) for _ in range(30)]) + '</g>' + lock_edge(top, .02, .66, 13, bulge=11, side=-1, fill=HAIR, ink=HAIR_LN, hi=HAIR_MID)
                     + d.shaded(top, HAIR, [("M -236,-90 C -230,-40 -220,0 -204,30 L -250,40 Z", '#000', .3)], line=HAIR_LN, lw=2.4) + waves
                     + d.shaded("M 136,-148 C 150,-130 154,-112 150,-96 C 140,-110 126,-124 110,-132 Z", HAIR, line=HAIR_LN, lw=1.8)))
    L.append(d.layer('ear', d.shaded("M -30,-28 C -62,-36 -78,-4 -74,26 C -70,54 -54,66 -34,62 C -26,42 -24,-6 -30,-28 Z", SKIN, [("M -30,-28 C -26,-6 -26,42 -34,62 L -18,62 L -18,-28 Z", SKIN_SH, .8)], line=LINE, lw=2.4)
                     + taper("M -58,-6 C -66,10 -62,32 -50,42", 1, 3.6, 1, fill=SKIN_DP)))
    return "".join(L)

def body_side(d, E=None, sit=False):
    L = []
    if not sit:
        far = "M -60,1300 C -76,1480 -48,1680 -30,1840 C -26,1900 -40,1980 -40,2060 C -40,2200 -30,2320 -26,2384 L 50,2390 C 56,2320 56,2200 58,2060 C 60,1980 66,1900 68,1840 C 82,1680 100,1480 92,1300 Z"
        near = "M -124,1300 C -138,1480 -100,1680 -78,1840 C -74,1900 -88,1980 -90,2060 C -92,2200 -62,2320 -54,2390 L 40,2398 C 48,2320 58,2200 60,2080 C 62,1980 54,1900 60,1840 C 72,1680 112,1480 116,1300 Z"
        L.append(d.layer('leg_far', d.shaded(far, CHINO_SH, line=CHINO_LN, lw=2.2)
                         + shoe(d, "M -40,2366 C -54,2424 -42,2476 -6,2484 L 140,2486 C 176,2486 184,2458 166,2442 C 132,2418 92,2396 50,2372 Z", "M -60,2462 L 190,2464 L 190,2500 L -60,2500 Z", "M 100,2410 C 140,2430 170,2446 170,2466 L 200,2466 L 200,2400 Z")))
        L.append(d.layer('leg_near', d.shaded(near, CHINO, [("M -124,1300 C -138,1480 -100,1680 -78,1840 C -74,1900 -88,1980 -90,2060 C -92,2200 -62,2320 -54,2390 L -20,2394 C -36,2300 -52,2180 -50,2060 C -48,1980 -34,1900 -36,1840 C -56,1680 -80,1480 -72,1300 Z", CHINO_SH, 1)], line=CHINO_LN, lw=2.4)
                         + taper("M 50,1830 C 64,1850 66,1870 58,1890", .5, 3, .5, fill=CHINO_DP, opacity=.6) + taper("M -76,1850 C -60,1860 -46,1860 -34,1852", .5, 2.6, .5, fill=CHINO_DP, opacity=.55)
                         + taper("M -50,2330 C -20,2344 10,2344 36,2334", .5, 3, .5, fill=CHINO_DP, opacity=.6) + taper("M 80,1420 C 80,1580 70,1700 58,1820", .5, 3, .5, fill=CHINO_HI, opacity=.8)
                         + taper("M 90,1330 C 80,1370 70,1400 56,1430", .5, 2.5, .5, fill=CHINO_DP, opacity=.6)
                         + shoe(d, "M -66,2374 C -82,2436 -70,2496 -30,2506 L 130,2508 C 170,2508 180,2478 160,2460 C 124,2434 86,2410 44,2382 Z", "M -84,2482 L 190,2484 L 190,2520 L -84,2520 Z", "M 100,2430 C 140,2450 166,2466 166,2486 L 196,2486 L 196,2420 Z",
                                ["M -10,2396 L 16,2404", "M 2,2412 L 28,2420"])))
    n0 = len(L)
    L.append(d.layer('head', head_side(d, E), transform=HEAD_T + (' rotate(4,0,240)' if sit else '')))
    shirt = ("M -50,350 C -110,366 -140,420 -140,500 C -140,640 -132,800 -128,920 C -130,1060 -136,1200 -140,1316 L 152,1322 "
             "C 148,1200 144,1060 142,930 C 150,820 166,700 172,600 C 176,500 156,420 106,370 C 86,356 64,350 44,346 Z")
    if sit:
        shirt = ("M -50,350 C -110,366 -140,420 -140,500 C -140,640 -132,800 -128,920 C -132,1060 -150,1200 -170,1300 C -170,1340 -140,1360 -110,1360 "
                 "L 200,1344 C 240,1340 260,1320 250,1290 C 220,1250 180,1200 160,1120 C 150,1060 144,1000 142,930 C 150,820 166,700 172,600 "
                 "C 176,500 156,420 106,370 C 86,356 64,350 44,346 Z")
    ssh = [("M -150,330 C -110,540 -100,760 -96,940 C -100,1100 -116,1220 -130,1330 L -200,1330 L -200,330 Z", SHIRT_SH, 1), ("M 150,640 C 164,700 166,760 160,820 C 150,770 146,710 136,660 Z", SHIRT_SH, .5)]
    shi = [("M 110,430 C 150,470 168,540 168,600 C 150,560 130,500 110,430 Z", SHIRT_HI, .6)]
    folds = "".join(taper(p, .5, w, .5, fill=SHIRT_DP, opacity=.8) for p, w in ([("M -120,950 C -60,960 40,964 130,950", 2.5), ("M 120,1000 C 130,1080 136,1160 140,1300", 2.2)] if not sit
                                                                                 else [("M -110,1000 C -60,1040 60,1080 150,1120", 2.6), ("M -130,1180 C -40,1250 80,1290 200,1310", 2.6), ("M 160,1130 C 190,1200 220,1250 246,1290", 2.2)]))
    L.append(d.layer('torso', d.shaded(shirt, SHIRT, ssh, shi, line=SHIRT_LN, lw=2.8) + folds
                     + d.shaded("M 44,346 C 70,350 90,358 106,370 C 120,384 128,400 132,420 C 110,410 84,392 60,370 Z", TEE, line=None)
                     + d.shaded("M 30,330 C 60,346 90,370 110,404 C 84,404 60,390 40,370 Z", SHIRT, [("M 40,370 C 60,390 84,404 110,404 L 106,416 C 80,416 56,402 36,384 Z", SHIRT_SH, .8)], line=SHIRT_LN, lw=2.2)
                     + taper("M -140,1316 L 152,1322" if not sit else "M -110,1360 L 200,1344", 4, 5, 4, fill=SHIRT_DP)
                     + d.shaded("M 40,520 L 120,512 L 124,616 C 100,624 66,624 44,618 Z", SHIRT, [("M 40,520 L 120,512 L 120,544 L 40,552 Z", SHIRT_SH, .8)], line=SHIRT_LN, lw=2)))
    sl = ("M -60,368 C -118,372 -140,440 -136,500 C -132,600 -128,720 -124,840 C -124,870 -120,890 -116,900 L -6,906 "
          "C -8,880 -10,860 -12,840 C -14,740 -16,620 -12,500 C -10,420 -24,372 -60,368 Z")
    cuff = "M -122,890 C -90,880 -40,884 -4,898 L -2,950 C -40,940 -90,936 -124,946 Z"
    if not sit:
        L.append(d.layer('arm', d.shaded("M -116,944 C -112,1030 -104,1120 -98,1206 L -30,1206 C -28,1120 -16,1030 -10,948 Z", SKIN, [("M -126,940 L -80,940 C -76,1030 -72,1120 -72,1210 L -126,1210 Z", SKIN_SH, 1)], line=LINE, lw=2.4)
                         + f'<g transform="translate(-62,1198) scale(.98)">{hand("relaxed", d)}</g>' + watch(-62, 1180, 0, 54)
                         + d.shaded(sl, SHIRT, [("M -150,368 C -134,500 -128,700 -120,906 L -170,906 Z", SHIRT_SH, 1)], [("M -96,388 C -74,380 -50,384 -34,400 C -56,402 -78,406 -96,418 Z", SHIRT_HI, .7)], line=SHIRT_LN, lw=2.6)
                         + taper("M -70,480 C -66,580 -66,680 -74,800", .5, 2.5, .5, fill=SHIRT_DP, opacity=.8)
                         + d.shaded(cuff, SHIRT, [("M -124,920 L -2,924 L -2,952 L -124,948 Z", SHIRT_SH, .7)], line=SHIRT_LN, lw=2.4) + taper("M -120,916 C -80,910 -40,914 -4,924", .5, 2.5, .5, fill=SHIRT_DP)))
    else:   # forearm resting on the thigh
        slu = ("M -60,368 C -118,372 -140,440 -136,500 C -132,600 -128,720 -118,820 C -110,870 -70,890 -30,876 C -20,800 -18,700 -16,620 "
               "C -16,540 -12,460 -10,420 C -12,380 -30,370 -60,368 Z")
        L.append(d.layer('arm', d.shaded("M -40,850 L 210,1110 L 176,1146 L -80,896 Z", SKIN, [("M -80,896 L 176,1146 L 192,1130 L -60,870 Z", SKIN_SH, .8)], line=LINE, lw=2.4)
                         + f'<g transform="translate(196,1130) rotate(-44) scale(.98)">{hand("relaxed", d)}</g>' + watch(186, 1118, -44, 50)
                         + d.shaded(slu, SHIRT, [("M -150,368 C -134,500 -128,700 -116,840 L -170,840 Z", SHIRT_SH, 1)], line=SHIRT_LN, lw=2.6)
                         + f'<g transform="translate(-46,872) rotate(-44)">' + d.shaded("M -22,-50 C -10,-54 12,-54 24,-50 L 24,50 C 12,54 -10,54 -22,50 Z", SHIRT, [("M 6,-52 L 26,-52 L 26,52 L 6,52 Z", SHIRT_SH, .7)], line=SHIRT_LN, lw=2.4) + taper("M 2,-50 L 2,50", .5, 2.5, .5, fill=SHIRT_DP) + '</g>'
                         + taper("M -120,800 C -100,830 -80,846 -56,852", .5, 3, .5, fill=SHIRT_DP, opacity=.8)))
        L[n0:] = [f'<g transform="rotate(6,30,1350)">' + "".join(L[n0:]) + '</g>']
    return "".join(L)

def chair_and_legs(d):
    """café chair + seated legs (thighs to the knee, shins angled, one foot forward)"""
    chair = ('<path d="M -700,1990 L 760,1990" stroke="#BFAE96" stroke-width="4"/>'
             '<rect x="-260" y="1400" width="420" height="34" rx="10" fill="#9A6A44" stroke="#5A3A24" stroke-width="3"/>'
             '<path d="M -240,1434 L -270,1990 M -230,1434 L -240,1990 M 140,1434 L 170,1990 M 130,1434 L 120,1990" stroke="#6A4430" stroke-width="18" stroke-linecap="round"/>'
             '<path d="M -250,1400 C -270,1200 -270,1000 -250,860" stroke="#6A4430" stroke-width="20" fill="none" stroke-linecap="round"/>'
             '<path d="M -262,1000 C -230,990 -200,990 -176,1000 M -262,1120 C -230,1110 -200,1110 -176,1120" stroke="#7A5038" stroke-width="12" fill="none"/>')
    legs = ""
    for dx, a, col, sh in ((-40, -50, CHINO_SH, CHINO_SH), (0, 80, CHINO, CHINO_SH)):
        X = lambda v: v + dx
        leg = (f"M {X(-150)},1300 C {X(0)},1290 {X(260)},1300 {X(400)},1320 C {X(456)},1328 {X(482)},1352 {X(478)},1396 "
               f"C {X(474 + a * .3)},1540 {X(474 + a * .7)},1700 {X(468 + a)},1880 L {X(380 + a)},1884 "
               f"C {X(380 + a * .7)},1700 {X(372 + a * .3)},1560 {X(370)},1440 C {X(260)},1440 {X(40)},1420 {X(-150)},1404 Z")
        legs += d.shaded(leg, col, [(f"M {X(370)},1440 C {X(372 + a * .3)},1560 {X(380 + a * .7)},1700 {X(380 + a)},1884 L {X(412 + a)},1884 C {X(412 + a * .7)},1700 {X(404 + a * .3)},1560 {X(400)},1440 Z", sh, .8),
                                    (f"M {X(-150)},1370 C {X(40)},1392 {X(260)},1400 {X(400)},1396 L {X(400)},1446 L {X(-150)},1446 Z", sh, .7)], line=CHINO_LN, lw=2.4)
        legs += taper(f"M {X(406)},1366 C {X(430)},1378 {X(454)},1378 {X(472)},1364", .5, 3, .5, fill=CHINO_DP, opacity=.6)
        legs += taper(f"M {X(260)},1318 C {X(300)},1340 {X(316)},1380 {X(306)},1420", .5, 2.5, .5, fill=CHINO_DP, opacity=.5)
        legs += taper(f"M {X(384 + a)},1840 C {X(410 + a)},1852 {X(440 + a)},1852 {X(466 + a)},1840", .5, 3, .5, fill=CHINO_DP, opacity=.6)
        legs += shoe(d, f"M {X(370 + a)},1866 C {X(356 + a)},1924 {X(368 + a)},1980 {X(406 + a)},1988 L {X(560 + a)},1990 C {X(598 + a)},1990 {X(606 + a)},1962 {X(588 + a)},1946 C {X(552 + a)},1920 {X(514 + a)},1898 {X(474 + a)},1872 Z",
                     f"M {X(350 + a)},1966 L {X(620 + a)},1968 L {X(620 + a)},2006 L {X(350 + a)},2006 Z", f"M {X(530 + a)},1916 C {X(570 + a)},1936 {X(596 + a)},1950 {X(596 + a)},1970 L {X(626 + a)},1970 L {X(626 + a)},1900 Z")
    return d.layer('chair', chair) + d.layer('legs', legs)

# ─────────── BACK ───────────
def head_back(d, E=None):
    L = []
    L.append(d.layer('neck', d.shaded("M -82,90 C -78,190 -82,262 -96,350 L 96,350 C 82,262 78,190 82,90 Z", SKIN, [("M -100,90 L -50,90 C -54,200 -60,290 -64,360 L -100,360 Z", SKIN_SH, 1)], line=LINE, lw=2.4)))
    ears = "".join(d.shaded((mirror if k else I)("M 156,-10 C 184,-20 200,6 196,34 C 192,62 176,80 156,76 Z"), SKIN, [((mirror if k else I)("M 166,-14 L 210,-14 L 210,84 L 166,84 Z"), SKIN_SH, .7)], line=LINE, lw=2.4) for k in (0, 1))
    L.append(d.layer('ears', ears))
    top = sym((0, -272), [((96, -276), (180, -236), (184, -150)), ((188, -90), (176, -50), (166, -20)), ((120, -10), (60, -4), (0, -4))])
    fade = sym((0, -10), [((80, -10), (160, -24), (168, 0)), ((172, 50), (140, 96), (86, 110)), ((40, 120), (20, 120), (0, 120))])
    waves = "".join(taper(mirror(p) if k else p, .4, w, .4, fill=c) for p, w, c in [("M 4,-262 C 50,-250 80,-260 120,-236 C 150,-214 170,-180 176,-140", 6, HAIR_HI),
                                                                                  ("M 4,-210 C 50,-200 80,-210 116,-186 C 140,-166 154,-130 160,-90", 5, HAIR_MID),
                                                                                  ("M 4,-150 C 50,-140 80,-148 116,-120 C 136,-100 146,-70 150,-40", 4, HAIR_HI), ("M 30,-240 C 70,-226 100,-236 140,-206", 3, HAIR_MID),
        ("M 20,-180 C 60,-170 96,-178 130,-150", 3, HAIR_MID), ("M 10,-100 C 50,-92 90,-96 130,-70", 3, HAIR_HI)] for k in (0, 1))
    waves += "".join(taper(mirror(p) if k else p, .3, 2.2, .3, fill=HAIR_LN, opacity=.8) for p in ["M 6,-236 C 60,-222 96,-230 136,-198", "M 6,-176 C 50,-166 90,-172 126,-140"] for k in (0, 1))
    import random; rnd = random.Random(9)
    cf = d.clip(fade)
    L.append(d.layer('hair', f'<path d="{fade}" fill="{SKIN}"/><path d="{fade}" fill="{fade_fill(d)}"/>' + f'<g clip-path="url(#{cf})">' + stubble([(-160 + rnd.random() * 320, -6 + rnd.random() * 110, 1, 8) for _ in range(46)]) + '</g>'
                     + lock_edge(top, .03, .97, 16, bulge=10, side=-1, fill=HAIR, ink=HAIR_LN, hi=HAIR_MID)
                     + d.shaded(top, HAIR, [("M -184,-150 C -180,-90 -176,-50 -166,-20 L -230,-20 L -230,-150 Z", '#000', .3)], line=HAIR_LN, lw=2.4) + waves))
    return "".join(L)

def body_back(d, E=None):
    L = []
    legR = ("M 252,1300 C 264,1480 240,1680 222,1840 C 216,1900 220,1990 226,2070 C 230,2200 218,2320 214,2392 L 110,2398 "
            "C 106,2320 100,2200 102,2070 C 104,1990 110,1900 110,1840 C 106,1680 48,1480 12,1300 Z")
    for k in (1, 0):
        f = mirror if k else I
        L.append(d.layer('leg_' + ('left' if k else 'right'), d.shaded(f(legR), CHINO, [(f("M -20,1300 L 110,1300 C 112,1500 120,1700 110,1840 C 104,1990 102,2200 110,2398 L -20,2398 Z") if not k else f("M 252,1300 C 264,1480 240,1680 222,1840 C 216,1900 220,1990 226,2070 C 230,2200 218,2320 214,2392 L 196,2394 C 200,2250 206,2100 196,1960 C 190,1860 200,1700 220,1500 Z"), CHINO_SH, .9)], line=CHINO_LN, lw=2.4)
                         + taper(f("M 116,1830 C 146,1818 186,1818 216,1830"), .5, 3, .5, fill=CHINO_DP, opacity=.55) + taper(f("M 120,1856 C 148,1868 184,1868 210,1856"), .5, 2.4, .5, fill=CHINO_DP, opacity=.4)
                         + d.shaded(f("M 104,2370 C 94,2430 100,2494 132,2506 L 196,2506 C 228,2494 234,2430 220,2370 Z"), SNK, [(f("M 84,2476 L 244,2476 L 244,2520 L 84,2520 Z"), SNK_SOLE, 1), (f("M 130,2440 L 196,2440 L 196,2476 L 130,2476 Z"), CHINO_SH, .6)], line=SNK_LN, lw=2.4)))
    L.append(d.layer('head', head_back(d, E), transform=HEAD_T))
    shirt = sym((0, 342), [((60, 340), (110, 340), (132, 346)), ((192, 358), (252, 370), (274, 400)), ((294, 440), (292, 520), (280, 600)),
                           ((266, 700), (246, 820), (238, 900)), ((238, 1000), (246, 1150), (252, 1304)), ((170, 1322), (80, 1326), (0, 1326))])
    L.append(d.layer('torso', d.shaded(shirt, SHIRT, [("M -290,380 C -250,560 -240,760 -236,920 C -238,1080 -246,1200 -250,1320 L -330,1320 L -330,380 Z", SHIRT_SH, 1),
                                                      ("M -238,890 C -150,910 150,910 238,890 C 150,930 -150,930 -238,910 Z", SHIRT_SH, .4)], line=SHIRT_LN, lw=2.8)
                     + taper("M -250,470 C -120,490 120,490 250,470", 1, 3, 1, fill=SHIRT_DP) + taper("M 0,490 L 0,560", 1, 2.5, 1, fill=SHIRT_DP)
                     + "".join(taper(p, .5, 2.5, .5, fill=SHIRT_DP, opacity=.8) for p in ["M -20,560 C -10,700 0,800 0,880", "M -160,980 C -150,1100 -150,1200 -156,1310", "M 160,980 C 150,1100 150,1200 156,1310"])
                     + d.shaded("M -90,328 C -40,346 40,346 90,328 L 96,356 C 40,374 -40,374 -96,356 Z", SHIRT, [("M -96,346 C -40,364 40,364 96,346 L 96,358 C 40,376 -40,376 -96,358 Z", SHIRT_SH, .7)], line=SHIRT_LN, lw=2.2)
                     + taper("M -252,1304 C -170,1322 170,1322 252,1304", 4, 5, 4, fill=SHIRT_DP)))
    slR = ("M 252,370 C 302,364 334,404 338,470 C 344,560 338,640 338,720 C 338,790 344,850 346,890 L 254,900 C 252,850 252,790 252,720 "
           "C 250,640 246,560 248,500 C 248,440 242,400 252,370 Z")
    for k in (0, 1):
        f = mirror if k else I
        L.append(d.layer('arm_' + ('left' if k else 'right'),
                         d.shaded(f("M 258,936 C 258,1020 266,1120 274,1214 L 334,1214 C 340,1120 348,1020 350,940 Z"), SKIN, [(f("M 250,940 L 290,940 C 292,1030 294,1120 296,1220 L 250,1220 Z") if k == 0 else f("M 360,940 L 320,940 C 316,1030 312,1120 310,1220 L 360,1220 Z"), SKIN_SH, .9)], line=LINE, lw=2.4)
                         + f'<g transform="translate({-302 if k else 302},1206) scale({-.98 if k else .98},.98)">{hand("relaxed", d)}</g>' + (watch(-302, 1188, 0, 52) if k else "")
                         + d.shaded(f(slR), SHIRT, [(f("M 320,370 C 350,520 350,760 350,900 L 380,900 L 380,370 Z") if k else f("M 270,370 C 250,520 254,760 256,900 L 220,900 L 220,370 Z"), SHIRT_SH, 1)], line=SHIRT_LN, lw=2.6)
                         + d.shaded(f("M 250,886 C 282,876 324,878 352,890 L 354,942 C 324,932 282,930 248,940 Z"), SHIRT, [(f("M 248,914 L 354,918 L 354,944 L 248,942 Z"), SHIRT_SH, .7)], line=SHIRT_LN, lw=2.4)))
    return "".join(L)
