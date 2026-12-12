# Objective prosody measures per file: pitch movement (semitone SD, 10-90% span), pause pattern, speaking rate.
import sys, json, numpy as np, librosa
def analyse(f, words):
    y,sr=librosa.load(f,sr=16000)
    f0,vf,_=librosa.pyin(y,fmin=60,fmax=500,sr=sr,frame_length=1024,hop_length=160)
    f0=f0[vf & ~np.isnan(f0)]
    st=12*np.log2(f0/np.median(f0)) if len(f0) else np.array([0])
    rms=librosa.feature.rms(y=y,frame_length=400,hop_length=160)[0]; thr=max(rms.max()*0.03,1e-4)
    sil=rms<thr; pauses=[]; run=0
    for s in sil:
        if s: run+=1
        else:
            if run*0.01>=0.12: pauses.append(run*0.01)
            run=0
    i=np.where(~sil)[0]; speech_span=(i[-1]-i[0])*0.01 if len(i) else 0
    internal=[p for p in pauses][1:] if pauses and sil[0] else pauses
    return dict(dur=round(len(y)/sr,2), st_sd=round(float(st.std()),2), st_span=round(float(np.percentile(st,90)-np.percentile(st,10)),2),
                pauses=[round(p,2) for p in internal], wpm=round(words/speech_span*60) if speech_span else 0)
if __name__=='__main__':
    print(json.dumps({f:analyse(f,int(w)) for f,w in zip(sys.argv[1::2],sys.argv[2::2])}))
