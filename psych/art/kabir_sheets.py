import sys
sys.path.insert(0, 'tools')
import brush
from brush import Doc
from kabir import body_q, head_q, EXPR, hand, SKIN, HAIR, SHIRT, TEE, CHINO, SNK, LIP_L
from kabir_views import body_front, body_side, body_back, chair_and_legs
T = lambda x, y, s, size=26, w=500, fill='#4A3F36', a='middle': f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter, sans-serif" font-weight="{w}" font-size="{size}" fill="{fill}">{s}</text>'

def turnaround():
    brush.K[0] = 1.7
    d = Doc(2400, 1600, bg='#F2EBE0'); S, Y0 = .5, 262
    p = [T(60, 80, 'Kabir · turnaround', 54, 700, '#2A1F1B', 'start'), T(60, 120, 'Front, ¾, side and back on shared measurement guides (same drawing system as Asha v7)', 26, 500, '#7A6D60', 'start')]
    for y, lab in [(-222, 'crown'), (62, 'eyes'), (280, 'chin'), (372, 'shoulder'), (880, 'waist'), (1300, 'hips'), (1840, 'knee'), (2392, 'ankle'), (2504, 'sole')]:
        yy = Y0 + y * S
        p.append(f'<line x1="140" y1="{yy}" x2="2340" y2="{yy}" stroke="#C9B8A0" stroke-width="1.5" stroke-dasharray="6 8"/>' + T(60, yy + 8, lab, 18, 500, '#9A8D80', 'start'))
    for i, (n, fn) in enumerate([('Front', body_front), ('¾', body_q), ('Side', body_side), ('Back', body_back)]):
        x = 470 + i * 540
        p.append(f'<g transform="translate({x},{Y0}) scale({S})">{fn(d)}</g>' + T(x, 1585, n, 28, 600))
    open('out/kabir_turnaround.svg', 'w').write(d.svg("".join(p)))

def expressions():
    brush.K[0] = 1.0
    d = Doc(2400, 1300, bg='#F2EBE0')
    p = [T(60, 80, 'Kabir · expressions', 54, 700, '#2A1F1B', 'start'), T(60, 120, 'Natural, readable, not exaggerated', 26, 500, '#7A6D60', 'start')]
    for i, (n, E) in enumerate(EXPR.items()):
        x, y = 320 + (i % 4) * 580, 420 + (i // 4) * 560
        p.append(f'<clipPath id="t{i}"><rect x="{x - 260}" y="{y - 250}" width="520" height="470" rx="28"/></clipPath><rect x="{x - 260}" y="{y - 250}" width="520" height="470" rx="28" fill="#EAE0D0"/>'
                 f'<g clip-path="url(#t{i})"><g transform="translate({x - 10},{y + 20}) rotate({E.get('rot', 0)},0,200) scale(.9)">{head_q(d, E)}</g></g>' + T(x, y + 262, n, 28, 600))
    open('out/kabir_expr_sheet.svg', 'w').write(d.svg("".join(p)))

def hands():
    brush.K[0] = 1.0
    d = Doc(2400, 820, bg='#F2EBE0')
    p = [T(60, 80, 'Kabir · hand library', 54, 700, '#2A1F1B', 'start'), T(60, 120, 'Separate drawing per pose: broader palms and fingers than Asha, his skin tone; mirrors for the other hand', 26, 500, '#7A6D60', 'start')]
    poses = [('relaxed', 'relaxed', 0, 0), ('open / wave', 'open_palm', 0, 290), ('point', 'point', -90, 30), ('fist', 'fist', -60, 30), ('phone', 'phone', 0, 200), ('explaining', 'present', -90, 40)]
    for i, (n, fn, dx, dy) in enumerate(poses):
        x = 230 + i * 390
        p.append(f'<g transform="translate({x + dx * 1.5},{200 + dy * 1.5}) scale(1.5)">{hand(fn, d)}</g>' + T(x, 790, n, 28, 600))
    open('out/kabir_hand_sheet.svg', 'w').write(d.svg("".join(p)))

def poses():
    brush.K[0] = 1.7
    d = Doc(2800, 1620, bg='#F2EBE0')
    p = [T(60, 80, 'Kabir · practical poses', 54, 700, '#2A1F1B', 'start'), T(60, 120, 'Same drawn parts as the turnaround, re-posed', 26, 500, '#7A6D60', 'start')]
    p.append(f'<g transform="translate(330,280) scale(.5)">{body_q(d)}</g>' + T(330, 1600, 'Standing', 28, 600))
    p.append(f'<g transform="translate(1000,330) scale(.5)">{body_q(d, {"mouth": "grin", "brow": .2, "cheek": .5, "lid": .2}, "sit")}</g>' + T(1040, 1600, 'Sitting (¾)', 28, 600))
    p.append(f'<g transform="translate(1720,280) scale(.5)">{body_q(d, {"mouth": "talk", "brow": .35}, "talk")}</g>' + T(1740, 1600, 'Talking', 28, 600))
    p.append(f'<g transform="translate(2420,280) scale(.5)">{body_q(d, {"gaze": (-.75, 1), "lid": .42, "mouth": "neutral"}, "phone")}</g>' + T(2420, 1600, 'Using his phone', 28, 600))
    open('out/kabir_poses.svg', 'w').write(d.svg("".join(p)))

if __name__ == '__main__':
    for f in (turnaround, expressions, hands, poses):
        f()
