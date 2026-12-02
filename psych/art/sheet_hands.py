import sys
sys.path.insert(0, 'tools')
from brush import Doc
from hands5 import POSES5
d = Doc(2400, 760, bg='#F2EBE0')
T = lambda x, y, s, size=26, w=500, fill='#4A3F36', a='middle': f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter, sans-serif" font-weight="{w}" font-size="{size}" fill="{fill}">{s}</text>'
p = [T(60, 80, 'Asha · hand library', 54, 700, '#2A1F1B', 'start'), T(60, 120, 'Swap-hand drawings; each also mirrors for the other hand', 26, 500, '#7A6D60', 'start')]
for i, (n, (fn, dx, dy)) in enumerate(POSES5.items()):
    x = 230 + i * 390
    p.append(f'<g transform="translate({x + dx * 1.5},{200 + dy * 1.5}) scale(1.5)">{fn(d)}</g>' + T(x, 730, n, 28, 600))
open('out/asha_hand_sheet.svg', 'w').write(d.svg("".join(p)))
