"""Episode 1, section 1 (cold open, title, chapter 1): shot list, narration track and subtitles from REAL take
timings. Each take comes from narration/real/<ID>.* (your recording, processed) if present, else narration/ai_temp/<ID>.wav
(temporary AI). Writes public/ep01/section1.json, build/section1_voice.wav and build/section1.srt.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PUB = ROOT / 'psych' / 'remotion' / 'public' / 'ep01'
B = HERE / 'build'; B.mkdir(exist_ok=True)
SR = 48000
LEAD, GAP, TITLE = 1.5, 0.8, 8.0
ORDER = ['N01', 'N02', 'N03', 'N04', 'TITLE', 'N05', 'N06', 'N07', 'N08', 'N09']

def load_take(tid):
    real = sorted((HERE / 'narration' / 'real').glob(f'{tid}*.wav')) if (HERE / 'narration' / 'real').exists() else []
    if real:
        raise SystemExit('real takes: run voice.py + alignment first (not used yet)')
    a, sr = sf.read(HERE / 'narration' / 'ai_temp' / f'{tid}.wav', dtype='float32')
    return a, json.loads((HERE / 'narration' / 'ai_temp' / f'{tid}.json').read_text())

def main():
    t, tk, subs, clips = LEAD, {}, [], []
    for k in ORDER:
        if k == 'TITLE':
            tk[k] = [t, t + TITLE]; t += TITLE; continue
        a, meta = load_take(k)
        tk[k] = [round(t, 2), round(t + len(a) / SR, 2)]
        clips.append((t, a))
        cur = None
        for p in meta['phrases']:                 # subtitles: exact script phrases, merged to 3–10 words per line
            a0, b0, txt = t + p['start'], t + p['end'], p['text']
            if cur and len((cur[2] + ' ' + txt).split()) <= 10 and a0 - cur[1] < 0.75:
                cur = [cur[0], b0, cur[2] + ' ' + txt]
            else:
                if cur: subs.append(cur)
                cur = [a0, b0, txt]
        subs.append(cur)
        t += len(a) / SR + GAP
    total = round(t + 2.0, 2)
    voice = np.zeros(int(total * SR), np.float32)
    for at, a in clips:
        i = int(at * SR); voice[i:i + len(a)] += a
    sf.write(B / 'section1_voice.wav', voice, SR)
    at = lambda k, f: round(tk[k][0] + (tk[k][1] - tk[k][0]) * f, 2)
    S = []
    def shot(img, a, b, c0, c1, fx=None, lower=None, text=None, tr='cut'):
        S.append({'img': img, 'start': round(a, 2), 'end': round(b, 2), 'from': c0, 'to': c1, 'fx': fx, 'lower': lower, 'text': text, 'in': tr,
                  'layers': ['bg'] if img not in ('TIMELINE',) else []})
    C = lambda s, x, y: {'s': s, 'x': x, 'y': y}
    # cold open
    shot('IL01', 0, at('N01', .45), C(1.0, .5, .5), C(1.18, .42, .45), tr='fade')
    shot('IL02', at('N01', .45), at('N01', .75), C(1.04, .48, .5), C(1.2, .48, .48))
    shot('IL01', at('N01', .75), tk['N01'][1] + .4, C(1.22, .45, .42), C(1.3, .45, .42), tr='dissolve')
    shot('IL03', tk['N02'][0] - .2, at('N02', .3), C(1.08, .4, .5), C(1.15, .55, .55), tr='dissolve')
    shot('IL04', at('N02', .3), at('N02', .55), C(1.05, .5, .5), C(1.15, .5, .45))
    shot('IL05', at('N02', .55), tk['N02'][1] + .3, C(1.05, .5, .45), C(1.25, .47, .35))
    shot('IL05', tk['N03'][0] - .2, at('N03', .45), C(1.25, .47, .35), C(1.3, .47, .35), fx='replay', tr='replay')
    shot('IL06', at('N03', .45), at('N03', .75), C(1.1, .6, .4), C(1.3, .62, .35), fx='replay2')
    shot('IL01', at('N03', .75), tk['N03'][1] + .3, C(1.25, .45, .42), C(1.3, .45, .42))
    shot('IL07', tk['N04'][0] - .2, at('N04', .55), C(1.28, .53, .32), C(1.08, .5, .45))
    shot('IL08', at('N04', .55), tk['N04'][1] + .4, C(1.0, .5, .5), C(1.08, .6, .4), tr='dissolve')
    shot('IL08', tk['TITLE'][0], tk['TITLE'][1], C(1.08, .6, .4), C(1.15, .65, .38), text='TITLE', tr='cut')
    # chapter 1
    shot('IL03', tk['N05'][0] - .4, at('N05', .3), C(1.12, .55, .5), C(1.0, .5, .5), tr='fade')
    shot('IL04', at('N05', .3), at('N05', .55), C(1.0, .5, .5), C(1.12, .5, .45), tr='dissolve')
    shot('IL09', at('N05', .55), at('N05', .82), C(1.15, .62, .4), C(1.2, .38, .42))
    shot('IL10', at('N05', .82), tk['N05'][1] + .3, C(1.1, .42, .38), C(1.22, .42, .35))
    shot('IL11', tk['N06'][0] - .2, at('N06', .3), C(1.08, .6, .4), C(1.22, .62, .36))
    shot('IL05', at('N06', .3), at('N06', .55), C(1.1, .47, .4), C(1.25, .47, .35))
    shot('IL06', at('N06', .55), at('N06', .78), C(1.18, .62, .36), C(1.24, .62, .35))
    shot('IL12', at('N06', .78), tk['N06'][1] + .3, C(1.25, .62, .38), C(1.08, .58, .42), tr='dissolve')
    shot('TIMELINE', tk['N07'][0] - .2, at('N07', .55), None, None)
    shot('IL14', at('N07', .55), tk['N07'][1] + .3, C(1.05, .45, .5), C(1.25, .38, .45), tr='dissolve')
    shot('IL15', tk['N08'][0] - .3, at('N08', .5), C(1.0, .5, .5), C(1.12, .45, .45), lower=['Clark & Wells (1995)', 'Post-event processing'], tr='dissolve')
    shot('IL15', at('N08', .5), tk['N08'][1] + .2, C(1.15, .72, .42), C(1.25, .74, .42))
    shot('IL16', tk['N09'][0] - .2, at('N09', .5), C(1.05, .5, .45), C(1.2, .5, .5), fx='rewind', tr='replay')
    shot('IL14', at('N09', .5), total, C(1.15, .65, .3), C(1.28, .7, .25), fx='darken', tr='cut')
    data = {'fps': 30, 'duration': total, 'takes': tk, 'shots': S, 'subs': [[round(a, 2), round(b, 2), x.replace('*', '')] for a, b, x in subs],
            'estimated': False, 'tag': 'REVIEW · temporary AI narration'}
    (PUB / 'section1.json').write_text(json.dumps(data, indent=1))
    ts = lambda x: f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{int(x % 60):02d},{int(round(x % 1 * 1000)) % 1000:03d}"
    (B / 'section1.srt').write_text("".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(data['subs'])))
    print('duration', total, 's;', len(S), 'shots; longest', max(round(s['end'] - s['start'], 1) for s in S), 's;', len(subs), 'subs')

if __name__ == '__main__':
    main()
