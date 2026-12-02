import sys
sys.path.insert(0, 'tools')
import brush
from brush import Doc
from asha_body import body_q
from asha_views import body_front, body_side, body_back
brush.K[0] = 1.7
d = Doc(2400, 1500, bg='#F2EBE0')
S, Y0 = .5, 230
T = lambda x, y, s, size=26, w=500, fill='#4A3F36', a='middle': f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter, sans-serif" font-weight="{w}" font-size="{size}" fill="{fill}">{s}</text>'
parts = [T(60, 80, 'Asha · turnaround', 54, 700, '#2A1F1B', 'start'), T(60, 120, 'Front, ¾, side and back drawn on the same measurements (guide lines)', 26, 500, '#7A6D60', 'start')]
for y, lab in [(-205, 'crown'), (58, 'eyes'), (259, 'chin'), (356, 'shoulder'), (830, 'waist'), (1250, 'hips'), (1460, 'hem'), (1785, 'knee'), (2315, 'ankle'), (2420, 'sole')]:
    yy = Y0 + y * S
    parts.append(f'<line x1="140" y1="{yy}" x2="2340" y2="{yy}" stroke="#C9B8A0" stroke-width="1.5" stroke-dasharray="6 8"/>' + T(60, yy + 8, lab, 18, 500, '#9A8D80', 'start'))
for i, (name, fn) in enumerate([('Front', body_front), ('¾', body_q), ('Side', body_side), ('Back', body_back)]):
    x = 470 + i * 540
    parts.append(f'<g transform="translate({x},{Y0}) scale({S})">{fn(d)}</g>' + T(x, 1480, name, 28, 600))
open('out/asha_turnaround.svg', 'w').write(d.svg("".join(parts)))
