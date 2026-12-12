import sys, re, numpy as np, soundfile as sf
sys.path.insert(0,'/tmp/claude-0/s/422331066858/scratchpad'); from lines import *
from kokoro_onnx import Kokoro
from kokoro_onnx.tokenizer import Tokenizer
K='/tmp/claude-0/s/422331066858/scratchpad/kokoro/'; k=Kokoro(K+'kokoro-v1.0.onnx',K+'voices-v1.0.bin'); tok=Tokenizer()
OUT='/tmp/claude-0/s/422331066858/scratchpad/aud2/'
FIX={'ˈæpəz':'ˈʌpɑːz','ˈæpə':'ˈʌpɑː','ˈækə':'ˈʌkɑː','ˈæmə':'ˈʌmɑː'}   # akka/Appa/Amma: UCK-kah, UP-pah, UM-mah
def ph(t):
    p=tok.phonemize(t.replace('HALO','Halo').replace('Okafor','Oh-kah-for'),'en-us')
    for a,b in FIX.items(): p=p.replace(a,b)
    return p
def trim(a,sr,th=0.006):
    i=np.where(np.abs(a)>th)[0]; return a[max(0,i[0]-int(.02*sr)):i[-1]+int(.06*sr)] if len(i) else a
def render(voice, base, segs):
    out=[]; sr=24000
    for t,sm,p in segs:
        a,sr=k.create(ph(t),voice=voice,speed=base*sm,is_phonemes=True)
        out+=[trim(a,sr),np.zeros(int(p*sr),np.float32)]
    a=np.concatenate(out); return a/np.abs(a).max()*0.8, sr
def flat(voice, base, segs):  # old method: whole text in one call, one speed
    a,sr=k.create(' '.join(t for t,_,_ in segs),voice=voice,speed=base); return a/np.abs(a).max()*0.8, sr
CAST={'narrator':(NARRATOR,'am_michael',0.96),'ira':(IRA,'af_nicole',0.97),'halo':(HALO,'af_heart',0.90)}
st=lambda n:k.get_voice_style(n)
MEERA_V={'af_bella':('af_bella',0.92),'af_sarah':('af_sarah',0.92),'hf_alpha':('hf_alpha',0.92),
         'blend_hfalpha_afheart':(st('hf_alpha')*0.65+st('af_heart')*0.35,0.92)}
for role,(L,v,b) in CAST.items():
    for sid,kind,segs in L:
        a,sr=render(v,b,segs); sf.write(f'{OUT}kokoro2_{role}_{sid}.wav',a,sr)
        a,sr=flat(v,b,segs); sf.write(f'{OUT}kokoro1_{role}_{sid}.wav',a,sr)
for name,(v,b) in MEERA_V.items():
    for sid,kind,segs in MEERA:
        a,sr=render(v,b,segs); sf.write(f'{OUT}kokoro2_meera-{name}_{sid}.wav',a,sr)
print('done')
