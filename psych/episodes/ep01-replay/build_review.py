"""Episode 1 review section (cold open, title, chapter 1): timing, shots and subtitles.

Until the narration is recorded, timing is ESTIMATED from the script using the approved voice profile
(articulation about 155 wpm; pause marks / = 0.5 s, // = 1.1 s, /// = 2.0 s). When takes N01–N09 arrive, run
with --audio to replace the estimates with Whisper word timings from the real recordings.
Writes psych/remotion/public/ep01/review.json and build/review.srt.
"""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PUB = ROOT / 'psych' / 'remotion' / 'public' / 'ep01'
WPS = 155 / 60
PAUSE = {'/': .5, '//': 1.1, '///': 2.0}
LEAD = 1.2

def takes():
    s = (HERE / 'SCRIPT.md').read_text()
    out = {}
    for m in re.finditer(r'\*\*(N\d+b?)\*\*\n(.*?)(?=\n\n|\Z)', s, re.S):
        out[m.group(1)] = " ".join(l.strip() for l in m.group(2).splitlines())
    return out

def estimate(text, t0):
    """phrases (split on pause marks) with estimated start/end times"""
    parts = re.split(r'\s*(///|//|/)\s*', text.replace('*', ''))
    t, cues = t0, []
    for i in range(0, len(parts), 2):
        ph = parts[i].strip()
        if ph:
            dur = max(.6, len(ph.split()) / WPS)
            cues.append([round(t, 2), round(t + dur, 2), ph]); t += dur
        if i + 1 < len(parts):
            t += PAUSE[parts[i + 1]]
    return cues, t

def merge_cues(cues, maxw=9):
    """subtitle cues: join short phrases inside a take so each cue is 2–9 words"""
    out = []
    for c in cues:
        if out and len(out[-1][2].split()) + len(c[2].split()) <= maxw and c[0] - out[-1][1] < .7:
            out[-1] = [out[-1][0], c[1], out[-1][2] + ' ' + c[2]]
        else:
            out.append(list(c))
    return out

def main():
    T = takes()
    order = ['N01', 'N02', 'N03', 'N04', 'TITLE', 'N05', 'N06', 'N07', 'N08', 'N09']
    t, tk, subs = LEAD, {}, []
    for k in order:
        if k == 'TITLE':
            tk[k] = [t, t + 9.0]; t += 9.0; continue
        cues, end = estimate(T[k], t)
        tk[k] = [round(t, 2), round(end, 2)]
        subs += merge_cues(cues)
        t = end + .6
    total = t + 2.5
    def at(k, f):   # a time inside a take, as a fraction of it
        a, b = tk[k]; return round(a + (b - a) * f, 2)
    # camera: s = zoom (1 = whole 2880×1620 canvas fills the frame), x/y = focus point on the canvas (0–1)
    S = []
    ZMAX = 1.3      # ChatGPT images are flat and about 1672 px wide: keep zooms gentle so they stay sharp

    def cap(c):
        if not c: return c
        z = min(c['s'], ZMAX)
        return {'s': z, 'x': .5 + (c['x'] - .5) * min(1, (z - 1) / max(.01, c['s'] - 1)) if c['s'] > 1 else .5, 'y': .5 + (c['y'] - .5) * min(1, (z - 1) / max(.01, c['s'] - 1)) if c['s'] > 1 else .5}

    def shot(img, a, b, c0, c1, fx=None, lower=None, text=None, tr='cut'):
        c0, c1 = cap(c0), cap(c1)
        S.append({'img': img, 'start': a, 'end': b, 'from': c0, 'to': c1, 'fx': fx, 'lower': lower, 'text': text, 'in': tr})
    shot('IL01', 0, at('N01', .38), {'s': 1.0, 'x': .5, 'y': .5}, {'s': 1.18, 'x': .45, 'y': .55}, tr='fade')
    shot('IL02', at('N01', .38), at('N01', .62), {'s': 1.04, 'x': .5, 'y': .5}, {'s': 1.22, 'x': .5, 'y': .5})
    shot('IL01', at('N01', .62), tk['N01'][1] + .3, {'s': 2.2, 'x': .41, 'y': .58}, {'s': 2.45, 'x': .42, 'y': .58}, tr='dissolve')
    shot('IL03', tk['N02'][0] - .3, at('N02', .3), {'s': 1.12, 'x': .42, 'y': .52}, {'s': 1.12, 'x': .58, 'y': .52}, tr='dissolve')
    shot('IL04', at('N02', .3), at('N02', .55), {'s': 1.3, 'x': .5, 'y': .55}, {'s': 1.4, 'x': .5, 'y': .55})
    shot('IL05', at('N02', .55), tk['N02'][1] + .3, {'s': 1.45, 'x': .52, 'y': .34}, {'s': 1.6, 'x': .52, 'y': .34})
    shot('IL05', tk['N03'][0] - .2, at('N03', .45), {'s': 1.6, 'x': .52, 'y': .34}, {'s': 1.72, 'x': .52, 'y': .34}, fx='replay', tr='replay')
    shot('IL06', at('N03', .45), at('N03', .78), {'s': 1.55, 'x': .48, 'y': .33}, {'s': 1.72, 'x': .48, 'y': .33}, fx='replay2')
    shot('IL01', at('N03', .78), tk['N03'][1] + .3, {'s': 2.45, 'x': .42, 'y': .58}, {'s': 2.55, 'x': .42, 'y': .58})
    shot('IL07', tk['N04'][0] - .2, at('N04', .55), {'s': 1.45, 'x': .45, 'y': .5}, {'s': 1.15, 'x': .48, 'y': .5}, tr='cut')
    shot('IL12', at('N04', .55), tk['N04'][1] + 1.0, {'s': 1.4, 'x': .48, 'y': .36}, {'s': 1.55, 'x': .48, 'y': .34}, tr='dissolve')
    shot('IL08', tk['TITLE'][0], tk['TITLE'][1], {'s': 1.0, 'x': .5, 'y': .5}, {'s': 1.1, 'x': .55, 'y': .45}, text='TITLE', tr='fade')
    shot('IL03', tk['N05'][0] - .4, at('N05', .28), {'s': 1.12, 'x': .55, 'y': .5}, {'s': 1.3, 'x': .5, 'y': .55}, tr='fade')
    shot('IL04', at('N05', .28), at('N05', .58), {'s': 1.15, 'x': .5, 'y': .52}, {'s': 1.3, 'x': .5, 'y': .55}, tr='dissolve')
    shot('IL09', at('N05', .58), at('N05', .84), {'s': 1.35, 'x': .52, 'y': .42}, {'s': 1.45, 'x': .5, 'y': .42})
    shot('IL10', at('N05', .84), tk['N05'][1] + .3, {'s': 1.5, 'x': .49, 'y': .34}, {'s': 1.6, 'x': .49, 'y': .34})
    shot('IL11', tk['N06'][0] - .2, at('N06', .32), {'s': 1.5, 'x': .48, 'y': .34}, {'s': 1.62, 'x': .48, 'y': .34})
    shot('IL05', at('N06', .32), at('N06', .6), {'s': 1.6, 'x': .52, 'y': .34}, {'s': 1.78, 'x': .52, 'y': .34})
    shot('IL06', at('N06', .6), at('N06', .78), {'s': 1.7, 'x': .48, 'y': .33}, {'s': 1.78, 'x': .48, 'y': .33})
    shot('IL12', at('N06', .78), tk['N06'][1] + .3, {'s': 1.25, 'x': .5, 'y': .45}, {'s': 1.08, 'x': .5, 'y': .48}, tr='dissolve')
    shot('TIMELINE', tk['N07'][0] - .2, at('N07', .55), None, None, tr='cut')
    shot('IL14', at('N07', .55), tk['N07'][1] + .3, {'s': 1.6, 'x': .44, 'y': .56}, {'s': 2.0, 'x': .42, 'y': .57}, tr='dissolve')
    shot('IL15', tk['N08'][0] - .3, at('N08', .5), {'s': 1.05, 'x': .45, 'y': .5}, {'s': 1.15, 'x': .5, 'y': .49}, lower=['Clark & Wells (1995)', 'Post-event processing'], tr='dissolve')
    shot('IL16', at('N08', .5), tk['N08'][1] + .2, {'s': 1.05, 'x': .5, 'y': .5}, {'s': 1.2, 'x': .5, 'y': .5}, fx='rewind', tr='cut')
    shot('IL06', tk['N09'][0] - .2, at('N09', .45), {'s': 1.6, 'x': .48, 'y': .33}, {'s': 1.75, 'x': .48, 'y': .33}, fx='replay2', tr='replay')
    shot('IL05', at('N09', .45), at('N09', .75), {'s': 1.7, 'x': .52, 'y': .34}, {'s': 1.8, 'x': .52, 'y': .34}, fx='replay2')
    shot('IL14', at('N09', .75), total, {'s': 1.7, 'x': .43, 'y': .56}, {'s': 1.95, 'x': .42, 'y': .57}, fx='darken', tr='cut')
    for sh in S:
        sh['layers'] = [k for k in ('bg', 'ch', 'fg') if (PUB / sh['img'] / f'{k}.png').exists()]
    data = {'fps': 30, 'duration': round(total, 2), 'takes': tk, 'shots': S, 'subs': subs, 'estimated': True}
    PUB.mkdir(parents=True, exist_ok=True)
    (PUB / 'review.json').write_text(json.dumps(data, indent=1))
    B = HERE / 'build'; B.mkdir(exist_ok=True)
    ts = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(round(x % 1 * 1000)):03d}"
    (B / 'review.srt').write_text("".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{t}\n\n" for i, (a, b, t) in enumerate(subs)))
    print('longest shot', max(round(x['end'] - x['start'], 1) for x in S), 's')
    print('duration', round(total, 1), 's;', len(S), 'shots;', len(subs), 'subtitle cues')

if __name__ == '__main__':
    main()
