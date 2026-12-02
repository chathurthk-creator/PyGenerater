"""Asha full body, ¾ view (facing right). Layered parts named for rigging: each limb is its own layer with its pivot."""
import sys
sys.path.insert(0, 'tools')
import brush
from brush import Doc, taper
from hands import hand
from hands5 import relaxed as relaxed5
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

def body_q(d: Doc, E=None, pose='stand'):
    L = []
    # far arm (behind)
    far_sleeve = "M 150,350 C 196,360 220,420 222,520 C 226,640 232,760 236,880 C 238,960 238,1010 236,1040 L 176,1046 C 176,1000 172,940 168,880 C 162,760 150,640 140,520 Z"
    far_fore = "M 180,1000 C 186,1060 196,1120 204,1160 L 244,1156 C 240,1110 238,1050 236,1000 Z"
    L.append(d.layer('arm_far', d.shaded(far_fore, SKIN_SH, line=LINE, lw=2.2)
                     + f'<g transform="translate(222,1146) rotate(-4) scale(.8)" opacity="1"><g style="filter:brightness(.82)">{relaxed5(d)}</g></g>'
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
    L.append(d.layer('head', head_q(d, E or {}), transform='translate(0,58) scale(1.06)' + (' rotate(13,0,200)' if pose == 'phone' else '')))
    # kurti (torso), with yoke, embroidery, side slit, hem border and fabric folds
    kurti = ("M -56,318 C -110,326 -170,336 -200,356 C -228,372 -244,400 -246,440 C -244,520 -226,600 -212,660 C -200,720 -186,780 -182,830 "
             "C -194,940 -236,1120 -288,1420 C -250,1440 -220,1450 -190,1440 C -150,1470 -110,1478 -60,1466 C -10,1486 50,1488 100,1470 "
             "C 150,1478 200,1470 252,1440 C 230,1220 184,1000 168,840 C 170,780 180,720 192,700 C 214,680 228,620 222,560 "
             "C 214,500 196,430 180,380 C 160,350 110,330 60,318 Z")
    ksh = [("M -260,300 C -210,480 -170,700 -150,860 C -168,1040 -196,1250 -210,1500 L -330,1500 L -330,300 Z", KURTI_SH, 1),
           ("M 60,690 C 120,704 170,706 194,700 C 172,734 110,736 60,714 Z", KURTI_DP, .45),
           ("M -150,840 C -80,860 80,862 168,846 C 120,880 -100,880 -150,862 Z", KURTI_SH, .45),
           ("M -120,900 C -142,1050 -170,1250 -196,1446 L -168,1452 C -148,1260 -126,1060 -120,898 Z", KURTI_DP, .55),
           ("M -20,910 C -28,1080 -40,1280 -56,1470 L -30,1474 C -18,1280 -10,1080 -20,908 Z", KURTI_DP, .45),
           ("M 70,900 C 86,1080 100,1280 112,1468 L 140,1470 C 124,1270 104,1080 70,898 Z", KURTI_DP, .4),
           ("M 150,980 C 170,1140 190,1300 206,1452 L 230,1446 C 212,1290 190,1130 150,978 Z", KURTI_SH, .7),
           ("M -60,330 C -20,360 40,360 80,330 L 80,350 C 40,380 -20,380 -60,350 Z", KURTI_SH, .5)]
    khi = [("M 120,470 C 170,500 206,560 204,620 C 186,580 160,530 120,470 Z", KURTI_HI, .75),
           ("M 100,560 C 120,600 150,640 186,662 C 140,650 110,610 100,560 Z", KURTI_HI, .35),
           ("M 30,1000 C 50,1150 66,1300 76,1450 C 56,1300 40,1150 30,1000 Z", KURTI_HI, .55),
           ("M -80,960 C -86,1100 -96,1280 -110,1450 C -84,1280 -72,1100 -80,960 Z", KURTI_HI, .35)]
    folds = "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.75) for p, w in [
        ("M 190,704 C 150,740 110,790 70,840", 2.5), ("M 180,760 C 150,790 120,820 90,846", 2),
        ("M -160,880 C -120,872 -80,870 -40,872", 2), ("M -110,900 C -136,1050 -166,1250 -192,1444", 3.5),
        ("M -14,910 C -22,1080 -34,1280 -50,1470", 3), ("M 76,900 C 92,1080 106,1280 120,1468", 3),
        ("M 156,980 C 176,1140 196,1300 212,1450", 2.5), ("M -200,600 C -170,630 -150,660 -140,700", 2.5)])
    yoke = ("M -60,322 C -40,350 70,352 66,292 C 40,300 -30,302 -60,292 Z")
    neckline = ("M -74,318 C -56,400 90,404 82,318")
    emb = "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{GOLD}"/>' for x, y in
                  [(-70 + i * 12.5, 330 + 66 * (1 - ((i - 6) / 6) ** 2)) for i in range(13)])
    emb += "".join(f'<path d="M {x:.0f},{y + 10:.0f} l -6,10 l 6,10 l 6,-10 Z" fill="{TRIM}"/>' for x, y in
                   [(-56 + i * 21, 334 + 64 * (1 - ((i * 21 - 63) / 76) ** 2)) for i in range(7)])
    placket = taper("M 8,400 L 10,580", 3, 4, 3, fill=TRIM) + "".join(f'<circle cx="9" cy="{y}" r="5" fill="{GOLD}"/>' for y in (430, 480, 530))
    HEM = "M -288,1420 C -250,1440 -220,1450 -190,1440 C -150,1470 -110,1478 -60,1466 C -10,1486 50,1488 100,1470 C 150,1478 200,1470 252,1440"
    hem = taper(HEM, 15, 16, 15, fill=TRIM) + f'<path d="{HEM}" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="2 22" stroke-linecap="round" transform="translate(0,-2)"/>'
    slit = taper("M -228,1160 C -246,1280 -258,1360 -266,1430", .5, 4, 2, fill=CLOTH_LN)
    L.append(d.layer('torso', d.shaded(kurti, KURTI, ksh, khi, line=CLOTH_LN, lw=2.6) + folds + slit
                     + taper(neckline, 6, 8, 6, fill=TRIM) + emb + placket + hem))
    # braid forward over the near shoulder
    L.append(d.layer('braid_full', braid(d, 0, 0, "M -150,178 C -182,330 -172,520 -130,760", n=17, w=42)))
    # near arm: sleeve to mid-forearm, forearm, hand, bangles
    if pose == 'phone':
        from hands5 import phone as phone5
        up = ("M -150,350 C -200,338 -252,360 -264,420 C -274,480 -274,560 -278,640 C -282,700 -286,760 -284,800 C -280,840 -250,850 -214,830 "
              "C -196,780 -190,720 -186,660 C -182,600 -178,540 -174,480 C -168,420 -150,380 -150,350 Z")
        L.append(d.layer('arm_near', d.shaded("M -151,717 L -29,682 L -11,718 L -129,763 Z", SKIN, [("M -129,763 L -11,718 L -20,700 L -140,740 Z", SKIN_SH, .8)], line=LINE, lw=2.4)
                         + f'<g transform="translate(-20,700) rotate(-8) scale(1.0)">{phone5(d)}</g>' + bangles(-34, 700, 22)
                         + d.shaded(up, KURTI, [("M -300,340 C -262,480 -262,700 -270,830 L -320,830 L -320,340 Z", KURTI_SH, 1)],
                                    [("M -232,390 C -212,380 -190,384 -176,400 C -196,400 -216,404 -232,416 Z", KURTI_HI, .7)], line=CLOTH_LN, lw=2.6)
                         + d.shaded("M -267,774 C -220,756 -175,738 -138,718 L -108,782 C -150,800 -195,825 -233,846 C -270,850 -290,800 -267,774 Z", KURTI,
                                    [("M -233,846 C -195,825 -150,800 -108,782 L -114,768 C -160,788 -205,812 -248,834 Z", KURTI_SH, .8)], line=CLOTH_LN, lw=2.6)
                         + "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.8) for p, w in [("M -262,792 C -240,786 -222,782 -204,782", 3), ("M -266,816 C -246,812 -228,812 -212,814", 2.5),
                                                                                              ("M -240,500 C -236,600 -238,700 -246,770", 2.5), ("M -168,366 C -200,380 -232,410 -248,446", 2)])
                         + taper("M -138,718 L -108,782", 12, 14, 12, fill=TRIM)))
        return "".join(L)
    sleeve = ("M -150,350 C -200,338 -252,360 -264,420 C -274,480 -274,560 -278,640 C -284,720 -292,790 -292,830 "
              "C -294,900 -288,980 -282,1040 L -198,1050 C -194,980 -190,900 -194,840 C -188,800 -182,760 -184,720 "
              "C -182,640 -178,560 -174,480 C -168,420 -150,380 -150,350 Z")
    ssh = [("M -300,340 C -262,480 -258,700 -256,1060 L -320,1060 L -320,340 Z", KURTI_SH, 1),
           ("M -194,800 C -220,790 -250,800 -276,820 C -250,840 -220,850 -194,846 Z", KURTI_DP, .22),
           ("M -180,470 C -186,560 -188,640 -186,720 L -170,720 L -166,470 Z", KURTI_SH, .6)]
    shi = [("M -232,390 C -212,380 -190,384 -176,400 C -196,400 -216,404 -232,416 Z", KURTI_HI, .7),
           ("M -220,880 C -214,940 -212,990 -214,1030 C -224,990 -226,940 -220,880 Z", KURTI_HI, .5)]
    sfold = "".join(taper(p, .5, w, .5, fill=KURTI_DP, opacity=.8) for p, w in [
        ("M -196,806 C -220,800 -246,806 -266,818", 3), ("M -194,836 C -222,834 -250,842 -270,856", 2.5),
        ("M -198,768 C -214,770 -228,776 -238,786", 2), ("M -168,366 C -200,380 -232,410 -248,446", 2),
        ("M -262,880 C -250,940 -246,990 -250,1030", 2)])
    fore = "M -276,1000 C -272,1060 -264,1120 -258,1160 L -200,1162 C -198,1110 -196,1050 -196,1000 Z"
    L.append(d.layer('arm_near', d.shaded(fore, SKIN, [("M -290,1000 L -252,1000 C -248,1060 -242,1120 -240,1170 L -290,1170 Z", SKIN_SH, 1)], line=LINE, lw=2.4)
                     + f'<g transform="translate(-228,1150) rotate(2) scale(.86)">{relaxed5(d)}</g>' + bangles(-229, 1132, 32)
                     + d.shaded(sleeve, KURTI, ssh, shi, line=CLOTH_LN, lw=2.6) + sfold
                     + taper("M -284,1036 C -252,1050 -222,1052 -196,1046", 12, 14, 12, fill=TRIM) + taper("M -284,1022 C -252,1036 -222,1038 -196,1032", 1.5, 2.5, 1.5, fill=GOLD)))
    return "".join(L)

if __name__ == '__main__':
    brush.K[0] = 1.6
    d = Doc(1100, 1360, bg='#F2EBE0')
    open('out/asha_body_q.svg', 'w').write(d.svg(d.layer('asha_q', body_q(d), transform="translate(560,170) scale(0.46)")))
