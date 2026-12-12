import json,re,sys,numpy as np
sys.path.insert(0,'/tmp/claude-0/s/422331066858/scratchpad'); from lines import *
ref={}
for role,L in [('narrator',NARRATOR),('halo',HALO),('ira',IRA),('meera',MEERA)]:
    for sid,k,segs in L: ref[(role,sid)]=' '.join(t for t,_,_ in segs)
N={'41':'forty one','17':'seventeen','2':'two','4':'four','310':'three hundred ten'}
def norm(s):
    s=s.lower().replace('-',' ')
    s=' '.join(N.get(w,w) for w in re.sub(r"[^a-z0-9' ]"," ",s).split()); return s.split()
def wer(r,h):
    d=np.zeros((len(r)+1,len(h)+1),int); d[:,0]=range(len(r)+1); d[0,:]=range(len(h)+1)
    for i in range(1,len(r)+1):
        for j in range(1,len(h)+1): d[i,j]=min(d[i-1,j]+1,d[i,j-1]+1,d[i-1,j-1]+(r[i-1]!=h[j-1]))
    return d[-1,-1]/len(r)
out={}
for fn in sys.argv[1:]:
    for f,t in json.load(open(fn)).items():
        b=f.split('/')[-1][:-4]; m=re.match(r'([a-z0-9]+)_(.+)_([A-Z]\d)$',b); eng,role,sid=m.groups()
        w=wer(norm(ref[(role.split('-')[0],sid)]),norm(t)); out[b]=(round(w,2),t)
json.dump(out,open('asr_scored.json','w'),indent=0)
for b,(w,t) in sorted(out.items()):
    if w>0: print(b,w,'|',t)
