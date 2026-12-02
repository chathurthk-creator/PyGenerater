import sys
sys.path.insert(0, 'tools')
import brush
from brush import Doc
from asha_body import body_q
from asha_views import body_side
brush.K[0] = 1.7
d = Doc(2400, 1500, bg='#F2EBE0')
T = lambda x, y, s, size=26, w=500, fill='#4A3F36', a='middle': f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter, sans-serif" font-weight="{w}" font-size="{size}" fill="{fill}">{s}</text>'
parts = [T(60, 80, 'Asha · practical poses', 54, 700, '#2A1F1B', 'start'), T(60, 120, 'Same drawn parts as the turnaround, re-posed (folds redrawn where the pose changes them)', 26, 500, '#7A6D60', 'start')]
parts.append(f'<g transform="translate(420,240) scale(.5)">{body_q(d)}</g>' + T(420, 1470, 'Standing naturally', 28, 600))
parts.append(f'<g transform="translate(1180,330) scale(.6)">{body_side(d, {"mouth": "smile", "brow": .1, "lid": .22}, sit=True)}</g>' + T(1200, 1470, 'Sitting on the bed', 28, 600))
parts.append(f'<g transform="translate(1960,240) scale(.5)">{body_q(d, {"gaze": (-.75, 1), "lid": .42, "brow": .05, "tilt": .2, "mouth": "neutral"}, pose="phone")}</g>' + T(1960, 1470, 'Looking at her phone', 28, 600))
open('out/asha_poses.svg', 'w').write(d.svg("".join(parts)))
