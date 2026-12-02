"""Asha full body, ¾ view (facing right). Layered parts named for rigging: each limb is its own layer with its pivot."""
import sys
sys.path.insert(0, 'tools')
import brush
from brush import Doc, taper
from hands import hand
from asha_q import head_q, braid, SKIN, SKIN_SH, SKIN_DP, SKIN_HI, LINE, HAIR, HAIR_LN

KURTI, KURTI_SH, KURTI_DP, KURTI_HI = '#D9A23C', '#B98228', '#966419', '#EEC46A'
TRIM, GOLD = '#9A3B2A', '#F0CF72'
DENIM, DENIM_SH, DENIM_HI, DENIM_LN = '#3A5482', '#2B406A', '#5B76A6', '#1C2A48'
SHOE, SHOE_SH, SOLE = '#A8693F', '#82502F', '#5A3520'
CLOTH_LN = '#5E3A14'

def relaxed_hand(d, flip=1, sk=SKIN, sh=SKIN_SH):
    """Relaxed hanging hand seen from the outside: back of hand, curled fingers, thumb forward. Wrist at (0,0)."""
    hand = ("M -38,0 C -46,40 -50,90 -46,130 C -44,160 -40,190 -30,220 C -24,240 -10,252 4,248 C 18,244 26,228 28,212 "
            "C 34,182 38,150 40,122 C 52,112 62,98 66,80 C 72,100 70,132 60,162 C 56,172 46,172 44,160 C 46,132 44,104 36,84 C 34,54 32,24 30,0 Z")
    g = d.shaded(hand, sk, shadows=[("M -60,0 L -30,0 C -36,60 -36,140 -20,230 L -60,260 Z", sh, 1),
                                    ("M 36,84 C 44,104 46,132 44,160 L 80,160 L 80,80 Z", sh, .6)],
                 lights=[("M 0,30 C 14,60 18,100 14,130 C 6,100 2,60 0,30 Z", SKIN_HI, .7)], line=LINE, lw=2.4)
    for x0, x1, y1 in [(-30, -22, 228), (-12, -6, 242), (8, 12, 238)]:
        g += taper(f"M {x0},140 C {x0 + 2},180 {x1},210 {x1 + 2},{y1}", .5, 2.6, .5, fill=SKIN_DP, opacity=.8)
    g += taper("M -36,128 C -20,136 10,136 34,124", .5, 2, .5, fill=SKIN_DP, opacity=.5)
    g += taper("M 50,150 C 52,158 54,164 58,166", .5, 2, .5, fill=SKIN_DP)
    return f'<g transform="scale({flip},1)">{g}</g>'

def bangles(cx, cy, w):
    return "".join(f'<path d="M {cx - w},{cy + i * 9} Q {cx},{cy + 14 + i * 9} {cx + w},{cy + i * 9}" fill="none" stroke="{GOLD if i % 2 == 0 else "#C99A3A"}" stroke-width="5" stroke-linecap="round"/>' for i in range(2))

def body_q(d: Doc, E=None):
    L = []
    # far arm (behind)
    far_sleeve = "M 150,350 C 196,360 220,420 222,520 C 226,640 232,760 236,880 C 238,960 238,1010 236,1040 L 176,1046 C 176,1000 172,940 168,880 C 162,760 150,640 140,520 Z"
    far_fore = "M 180,1000 C 186,1060 196,1120 204,1160 L 244,1156 C 240,1110 238,1050 236,1000 Z"
    L.append(d.layer('arm_far', d.shaded(far_fore, SKIN_SH, line=LINE, lw=2.2)
                     + f'<g transform="translate(222,1150) rotate(-4) scale(1.15)">{hand("relaxed", SKIN_SH, SKIN_DP)}</g>'
                     + d.shaded(far_sleeve, KURTI_SH, line=CLOTH_LN, lw=2.2)
                     + taper("M 174,1040 L 238,1034", 6, 8, 6, fill=TRIM)))
    # legs (jeans) and shoes
    def leg(name, outer, shade, shoe, shoe_sh, extra=""):
        return d.layer(name, d.shaded(outer, DENIM, [shade], line=DENIM_LN, lw=2.4) + extra + d.shaded(shoe, SHOE, [shoe_sh], line=SOLE, lw=2.4))
    L.append(leg('leg_far', "M 20,1250 C 34,1420 66,1650 80,1780 C 88,1860 78,1960 88,2060 C 94,2160 98,2260 100,2300 L 166,2306 C 168,2240 176,2140 178,2040 C 180,1950 170,1860 176,1790 C 190,1650 214,1420 220,1250 Z",
                 ("M 20,1250 C 34,1420 66,1650 80,1780 C 88,1860 78,1960 88,2060 C 94,2160 98,2260 100,2300 L 124,2300 C 120,2200 112,2080 112,2000 C 112,1900 108,1820 104,1780 C 92,1640 76,1420 70,1250 Z", DENIM_SH, 1),
                 "M 94,2282 C 88,2332 100,2376 138,2384 L 244,2388 C 276,2388 282,2362 264,2348 C 234,2326 198,2312 168,2292 Z",
                 ("M 80,2366 L 290,2368 L 290,2410 L 80,2410 Z", SOLE, .9),
                 taper("M 84,1786 C 104,1798 140,1798 172,1788", .5, 3, .5, fill=DENIM_LN, opacity=.6)))
    L.append(leg('leg_near', "M -236,1250 C -246,1420 -200,1650 -172,1780 C -160,1860 -180,1960 -166,2060 C -156,2160 -142,2260 -138,2310 L -62,2318 C -60,2240 -46,2140 -46,2040 C -46,1950 -58,1860 -50,1790 C -36,1650 -10,1420 0,1250 Z",
                 ("M -236,1250 C -246,1420 -200,1650 -172,1780 C -160,1860 -180,1960 -166,2060 C -156,2160 -142,2260 -138,2310 L -104,2314 C -112,2200 -126,2100 -128,2000 C -130,1900 -124,1840 -120,1780 C -140,1640 -176,1420 -170,1250 Z", DENIM_SH, 1),
                 "M -146,2296 C -158,2360 -138,2410 -92,2420 L 24,2422 C 62,2422 72,2394 54,2376 C 22,2352 -14,2330 -52,2306 Z",
                 ("M -160,2400 L 80,2402 L 80,2450 L -160,2450 Z", SOLE, .9),
                 taper("M -168,1786 C -136,1802 -86,1802 -52,1788", .5, 3.5, .5, fill=DENIM_LN, opacity=.6)
                 + taper("M -160,1840 C -130,1856 -90,1856 -60,1842", .5, 2.5, .5, fill=DENIM_LN, opacity=.4)
                 + taper("M -100,1330 C -96,1500 -104,1650 -116,1770", .5, 3, .5, fill=DENIM_HI, opacity=.7)
                 + taper("M -104,1900 C -98,2000 -96,2120 -96,2250", .5, 2.5, .5, fill=DENIM_HI, opacity=.6)))
    L.append(d.layer('head', head_q(d, E or {}), transform='translate(0,30) scale(1.06)'))
    # kurti (torso), with yoke, embroidery, side slit, hem border and fabric folds
    kurti = ("M -60,290 C -120,300 -190,310 -215,345 C -235,380 -236,460 -222,540 C -206,640 -180,740 -178,820 C -190,960 -250,1150 -300,1440 "
             "C -160,1500 80,1510 250,1450 C 220,1200 170,980 162,830 C 168,760 196,660 202,560 C 206,470 192,400 166,345 C 140,315 90,300 60,290 Z")
    ksh = [("M -260,300 C -200,500 -170,700 -150,880 C -170,1050 -190,1250 -200,1500 L -320,1500 L -320,300 Z", KURTI_SH, 1),
           ("M 120,600 C 150,640 170,700 170,760 C 150,720 130,680 110,660 Z", KURTI_SH, .8),
           ("M -180,820 C -100,836 60,840 162,826 C 120,850 -100,850 -180,836 Z", KURTI_SH, .5)]
    khi = [("M 60,420 C 110,460 150,560 150,660 C 130,580 100,500 60,420 Z", KURTI_HI, .7),
           ("M 40,1000 C 70,1150 90,1300 100,1440 C 80,1300 60,1150 40,1000 Z", KURTI_HI, .6)]
    folds = "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.7) for p, w in [
        ("M -120,940 C -140,1080 -170,1250 -190,1440", 4), ("M -20,960 C -30,1120 -40,1300 -50,1470", 3.5),
        ("M 80,950 C 96,1100 116,1280 140,1460", 3.5), ("M 140,1100 C 160,1250 176,1360 190,1450", 2.5),
        ("M -180,520 C -150,560 -130,600 -120,650", 3), ("M -170,880 C -120,900 -60,906 0,904", 2)])
    yoke = ("M -60,292 C -40,350 70,352 66,292 C 40,300 -30,302 -60,292 Z")
    neckline = ("M -78,288 C -60,380 90,386 84,288")
    emb = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{GOLD}"/>' for x, y in
                  [(-74 + i * 13.5, 300 + 70 * (1 - ((i - 6) / 6) ** 2)) for i in range(13)])
    emb += "".join(f'<path d="M {x:.0f},{y + 10:.0f} l -6,10 l 6,10 l 6,-10 Z" fill="{TRIM}"/>' for x, y in
                   [(-60 + i * 22, 304 + 70 * (1 - ((i * 22 - 72) / 82) ** 2)) for i in range(7)])
    placket = taper("M 6,370 L 6,560", 3, 4, 3, fill=TRIM) + "".join(f'<circle cx="6" cy="{y}" r="5" fill="{GOLD}"/>' for y in (400, 450, 500))
    hem = taper("M -300,1440 C -160,1500 80,1510 250,1450", 14, 16, 14, fill=TRIM) + taper("M -296,1418 C -160,1478 80,1488 246,1428", 2, 3, 2, fill=GOLD)
    hem += "".join(f'<circle cx="{-276 + i * 31}" cy="{1462 + 20 * (1 - ((i * 31 - 260) / 270) ** 2) - 8}" r="3.5" fill="{GOLD}"/>' for i in range(17))
    slit = taper("M -232,1160 C -250,1280 -262,1380 -270,1440", .5, 4, 2, fill=CLOTH_LN)
    L.append(d.layer('torso', d.shaded(kurti, KURTI, ksh, khi, line=CLOTH_LN, lw=2.6) + folds + slit
                     + taper(neckline, 6, 8, 6, fill=TRIM) + emb + placket + hem))
    # braid forward over the near shoulder
    L.append(d.layer('braid_full', braid(d, 0, 0, "M -150,150 C -182,300 -172,500 -130,740", n=17, w=42)))
    # near arm: sleeve to mid-forearm, forearm, hand, bangles
    sleeve = ("M -200,344 C -250,350 -270,420 -272,520 C -276,640 -278,760 -280,880 C -282,960 -280,1010 -276,1044 L -196,1052 "
              "C -194,1000 -190,940 -186,880 C -180,760 -176,640 -170,540 C -166,460 -170,390 -200,344 Z")
    ssh = [("M -300,340 C -260,480 -254,700 -250,1060 L -320,1060 L -320,340 Z", KURTI_SH, 1)]
    sfold = "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.8) for p, w in [
        ("M -270,800 C -250,820 -220,826 -196,818", 3.5), ("M -272,850 C -248,870 -216,872 -190,862", 2.5), ("M -240,500 C -236,600 -236,700 -240,780", 2.5)])
    fore = "M -270,1000 C -266,1060 -258,1130 -252,1180 L -196,1182 C -196,1120 -194,1050 -194,1000 Z"
    L.append(d.layer('arm_near', d.shaded(fore, SKIN, [("M -280,1000 L -246,1000 C -242,1060 -236,1130 -232,1190 L -280,1190 Z", SKIN_SH, 1)], line=LINE, lw=2.4)
                     + f'<g transform="translate(-224,1172) rotate(3) scale(1.3)">{hand("relaxed")}</g>' + bangles(-224, 1150, 34)
                     + d.shaded(sleeve, KURTI, ssh, line=CLOTH_LN, lw=2.6) + sfold
                     + taper("M -280,1040 C -250,1052 -220,1054 -192,1048", 12, 14, 12, fill=TRIM) + taper("M -280,1026 C -250,1038 -220,1040 -192,1034", 1.5, 2.5, 1.5, fill=GOLD)))
    return "".join(L)

if __name__ == '__main__':
    brush.K[0] = 1.6
    d = Doc(1100, 1360, bg='#F2EBE0')
    open('out/asha_body_q.svg', 'w').write(d.svg(d.layer('asha_q', body_q(d), transform="translate(560,170) scale(0.46)")))
