"""Compare an offline Whisper transcript of every recorded line with the approved text (story.py)."""
import json, re, difflib, sys, os
VO = sys.argv[1]
r = {x['file']: x for x in json.load(open(os.path.join(VO, 'vo_report.json')))}; a = json.load(open(os.path.join(VO, 'asr.json')))
REP = {'41': 'forty one', '42': 'forty two', '43': 'forty three', '45': 'forty five', '17': 'seventeen', '19': 'nineteen', '40': 'forty',
       '312': 'three hundred and twelve', '310': 'three hundred and ten', '11': 'eleven', '3': 'three', '2': 'two', '4': 'four',
       '100': 'a hundred', '1': 'one', '22': 'twenty two', '30': 'thirty'}
def norm(s):
    w = re.sub(r"[^a-z0-9' ]", " ", s.lower().replace('-', ' ')).split()
    return ' '.join(REP.get(x, x) for x in w).replace('mira', 'meera').replace("'", "").split()
rows = []
for f, t in sorted(a.items()):
    k = os.path.basename(f)[:-4]; ref = norm(r[k]['text']); hyp = norm(t)
    ops = [(o, ' '.join(ref[i1:i2]), ' '.join(hyp[j1:j2])) for o, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ref, hyp).get_opcodes() if o != 'equal']
    rows.append(dict(file=k, words=len(ref), diffs=ops, transcript=t))
json.dump(rows, open(os.path.join(VO, 'script_check.json'), 'w'), indent=1)
bad = [x for x in rows if x['diffs']]
for x in bad: print(x['file'], x['diffs'])
print(f"{len(rows)} lines, {sum(x['words'] for x in rows)} words; {len(bad)} lines where the transcript differs")
