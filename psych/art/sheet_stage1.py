"""Stage 1 sheet for Asha: hero ¾ full body, 8 expressions, hand library, palette."""
import sys
sys.path.insert(0, 'tools')
import brush
from brush import Doc
from asha_q import head_q, EXPR
from asha_body import body_q, KURTI, TRIM, GOLD, DENIM, SHOE
from asha_q import SKIN, HAIR, LIP_L
from hands5 import POSES5

d = Doc(2400, 1500, bg='#F2EBE0')
T = lambda x, y, s, size=26, w=500, fill='#4A3F36', anchor='middle': f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Inter, sans-serif" font-weight="{w}" font-size="{size}" fill="{fill}">{s}</text>'
parts = [T(60, 80, 'Asha', 58, 700, '#2A1F1B', 'start'),
         T(60, 122, 'About 30 · warm, observant, a quiet over-thinker · master artwork v5 (hands, body form, clothing folds, hair volume)', 26, 500, '#7A6D60', 'start')]
brush.K[0] = 1.7
parts.append(d.layer('hero', body_q(d), transform="translate(380,250) scale(0.47)"))
parts.append(T(380, 1440, '¾ view · layered for rigging (head, braid, arms, legs, torso as separate parts)', 20, 500, '#7A6D60'))
brush.K[0] = 1.0
for i, (name, E) in enumerate(EXPR.items()):
    x, y = 900 + (i % 4) * 370, 330 + (i // 4) * 400
    parts.append(f'<clipPath id="ex{i}"><rect x="{x - 170}" y="{y - 190}" width="340" height="360" rx="24"/></clipPath>'
                 f'<rect x="{x - 170}" y="{y - 190}" width="340" height="360" rx="24" fill="#EAE0D0"/>'
                 f'<g clip-path="url(#ex{i})"><g transform="translate({x - 10},{y + 10}) scale(0.68)">{head_q(d, E)}</g></g>' + T(x, y + 205, name, 24))
parts.append(T(1455, 1010, 'Hand set: each pose is its own drawing (swap hands, as in professional cut-out rigs)', 22, 600))
for i, (p, (fn, dx, dy)) in enumerate(POSES5.items()):
    x = 980 + i * 190
    parts.append(f'<g transform="translate({x + dx * .62},{1050 + dy * .62}) scale(.62)">{fn(d)}</g>' + T(x, 1330, p, 20))
for i, (c, n) in enumerate([(SKIN, 'skin'), (HAIR, 'hair'), (LIP_L, 'lips'), (KURTI, 'kurti'), (TRIM, 'trim'), (GOLD, 'gold'), (DENIM, 'denim'), (SHOE, 'flats')]):
    x = 930 + i * 140
    parts.append(f'<circle cx="{x}" cy="1400" r="26" fill="{c}" stroke="#00000022"/>' + T(x, 1452, n, 18))
open('out/asha_stage1_sheet.svg', 'w').write(d.svg("".join(parts)))
