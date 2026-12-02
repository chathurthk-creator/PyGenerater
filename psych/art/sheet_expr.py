import sys
sys.path.insert(0, 'tools')
from brush import Doc
from asha_q import head_q, EXPR
d = Doc(2400, 1300, bg='#F2EBE0')
T = lambda x, y, s, size=26, w=500, fill='#4A3F36', a='middle': f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter, sans-serif" font-weight="{w}" font-size="{size}" fill="{fill}">{s}</text>'
p = [T(60, 80, 'Asha · expressions', 54, 700, '#2A1F1B', 'start'), T(60, 120, 'Refined: slightly smaller eyes, quieter brows and mouths for overthinking, embarrassment, confusion and relief', 26, 500, '#7A6D60', 'start')]
for i, (n, E) in enumerate(EXPR.items()):
    x, y = 320 + (i % 4) * 580, 420 + (i // 4) * 560
    p.append(f'<clipPath id="t{i}"><rect x="{x - 260}" y="{y - 250}" width="520" height="470" rx="28"/></clipPath><rect x="{x - 260}" y="{y - 250}" width="520" height="470" rx="28" fill="#EAE0D0"/>'
             f'<g clip-path="url(#t{i})"><g transform="translate({x - 10},{y + 10}) scale(.95)">{head_q(d, E)}</g></g>' + T(x, y + 262, n, 28, 600))
open('out/asha_expr_sheet.svg', 'w').write(d.svg("".join(p)))
